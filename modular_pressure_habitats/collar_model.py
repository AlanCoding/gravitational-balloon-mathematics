"""Axisymmetric, geometrically linear spherical-shell / elastic hoop model.

The governing ODEs come from the strain energy written in collar_model.md.
This is a one-dimensional boundary-value model, not a three-dimensional joint
or weld model. SI units throughout. scipy is needed for the ODE solution.
"""
from dataclasses import dataclass
import math
import numpy as np
from scipy.integrate import solve_bvp


@dataclass(frozen=True)
class Design:
    radii: tuple = (10000., 20000.)
    opening: float = 100.
    pressure: float = 100000.
    young: float = 200e9
    poisson: float = .3
    nominal_stress: float = 180e6
    allowable: float = 200e6
    ring_young: float = 200e9
    ring_area: float = 750.
    factors: tuple = (1., 1.)
    end_lengths: float = 12.
    # Reaction eccentricity relative to each shell midsurface [m].
    # Zero is a centered idealization; a nonzero value applies M_s = e N_s.
    offsets: tuple = (0., 0.)
    seat: str = 'elastic_ring'
    ring_width_fraction: float = .1
    # Ideal limits for visualizing the mechanism; finite collars use 'elastic'.
    radial_model: str = 'elastic'

    @property
    def thicknesses(self):
        return tuple(self.pressure*r/(2*self.nominal_stress) for r in self.radii)

    def validate(self):
        if not (0 < self.poisson < .5 and 0 < self.opening < min(self.radii)):
            raise ValueError('Invalid geometry or Poisson ratio')
        if min(self.pressure, self.young, self.ring_young,
               self.nominal_stress, self.allowable, *self.factors) <= 0:
            raise ValueError('All stiffnesses, loads, and dimensions must be positive')
        if self.radial_model not in ('elastic', 'unreinforced', 'rigid'):
            raise ValueError('Unknown radial restraint model')
        if self.ring_area < 0 or (self.radial_model == 'elastic' and self.ring_area == 0):
            raise ValueError('A finite elastic ring requires positive area')
        if self.radial_model != 'elastic' and self.ring_area != 0:
            raise ValueError('Ideal limits have no specified material cross-section')
        if self.radial_model != 'elastic' and self.seat != 'elastic_ring':
            raise ValueError('Ideal limits use the continuous joint rotation conditions')
        if self.seat not in ('elastic_ring', 'clamped', 'moment'):
            raise ValueError('Unknown collar boundary model')
        if self.seat != 'moment' and any(self.offsets):
            raise ValueError('Offsets are only supported with a prescribed-moment seat')
        if not 0 < self.ring_width_fraction < .3:
            raise ValueError('Ring width must be positive and small relative to radius')


def matched_area(design):
    """Exact undisturbed membrane / extensible-hoop match for common E,nu,S0."""
    q = sum(design.pressure*r/2 * math.sqrt(1-(design.opening/r)**2)
            for r in design.radii)
    strain = (1-design.poisson)*design.nominal_stress/design.young
    return design.opening*q/(design.ring_young*strain)


def solve(design=Design(), tol=2e-6, mesh=250):
    design.validate()
    p, E, nu = design.pressure, design.young, design.poisson
    S0, a = design.nominal_stress, design.opening
    ring_width = design.ring_width_fraction*a
    ring_depth = design.ring_area/ring_width
    ring_I = ring_width*ring_depth**3/12
    ring_K = design.ring_young*ring_I/a**2
    shells = []
    for R, t0, factor in zip(design.radii, design.thicknesses, design.factors):
        length = math.sqrt(R*t0*factor)
        theta0 = math.asin(a/R)
        theta1 = min(math.pi/2, theta0+design.end_lengths*length/R)
        if (theta1-theta0)*R < 5*length:
            raise ValueError('Insufficient surrounding shell for this local model')
        scale = np.array([S0*R/E, S0*R/E, S0/E, S0*t0, S0*t0*t0, S0*t0])
        shells.append((R, t0, factor, length, theta0, theta1, scale))

    def section(x, shell):
        R, t0, factor, length, th0, th1, scale = shell
        theta = th0+(th1-th0)*x
        distance = R*(theta-th0)
        # Constant thick landing for one bending length, cosine taper over three.
        z = np.clip((distance/length-1)/3, 0, 1)
        shape = .5*(1+np.cos(np.pi*z))
        t = t0*(1+(factor-1)*shape)
        return theta, distance, t

    def evaluate(x, ys, shell):
        R, _, _, _, _, _, scale = shell
        theta, distance, t = section(x, shell)
        u, w, beta, Ns, Ms, Q = ys*scale[:, None]
        c = 1/np.tan(theta)/R
        C, D = E*t/(1-nu**2), E*t**3/(12*(1-nu**2))
        ephi = c*u+w/R
        es = Ns/C-nu*ephi
        Nphi = C*(ephi+nu*es)
        ks = Ms/D-nu*c*beta
        Mphi = D*(c*beta+nu*ks)
        return (u, w, beta, Ns, Ms, Q, Nphi, Mphi, es, ks,
                theta, distance, t)

    def ode(x, y):
        blocks = []
        for i, shell in enumerate(shells):
            R, _, _, _, th0, th1, scale = shell
            u,w,beta,Ns,Ms,Q,Nphi,Mphi,es,ks,theta,_,_ = evaluate(x, y[6*i:6*i+6], shell)
            c = 1/np.tan(theta)/R
            derivatives = np.array([es-w/R, u/R-beta, ks,
                                    c*(Nphi-Ns)-Q/R,
                                    c*(Mphi-Ms)+Q,
                                    (Ns+Nphi)/R-p-c*Q])
            blocks.append(derivatives*(R*(th1-th0))/scale[:, None])
        return np.vstack(blocks)

    def bc(ya, yb):
        residual, radial_displacements, radial_forces, rotations, moments = [], [], [], [], []
        for i, shell in enumerate(shells):
            R,t0,_,_,theta,_,scale = shell
            u,w,beta,Ns,Ms,Q = ya[6*i:6*i+6]*scale
            # Free relative axial position of the lobes: enforce axial force,
            # not an artificial imposed separation displacement.
            residual.append((Ns*math.sin(theta)-Q*math.cos(theta)-p*a/2)/(S0*t0))
            # Two explicit analytical boundary idealizations, not an assumed Kt.
            if design.seat != 'elastic_ring' or design.radial_model == 'rigid':
                residual.append(beta/(S0/E) if design.seat == 'clamped' or design.radial_model == 'rigid' else
                                (Ms-design.offsets[i]*Ns)/(S0*t0*t0))
            rotations.append(beta)
            moments.append(Ms)
            radial_displacements.append(u*math.cos(theta)+w*math.sin(theta))
            radial_forces.append(Ns*math.cos(theta)+Q*math.sin(theta))
            # Far from the collar: intact spherical membrane inflation.
            residual.extend([yb[6*i], yb[6*i+1]-(1-nu), yb[6*i+2]])
        displacement_scale = a*S0/E
        residual.append((radial_displacements[0]-radial_displacements[1])/displacement_scale)
        if design.radial_model == 'unreinforced':
            residual.append(sum(radial_forces)/(S0*sum(design.thicknesses)))
        elif design.radial_model == 'rigid':
            residual.append(radial_displacements[0]/displacement_scale)
        else:
            residual.append((radial_displacements[0]-a*a*sum(radial_forces)/
                             (design.ring_young*design.ring_area))/displacement_scale)
        if design.seat == 'elastic_ring' and design.radial_model != 'rigid':
            psi = (rotations[1]-rotations[0])/2
            residual.append((rotations[0]+rotations[1])/(S0/E))
            residual.append((ring_K*psi+moments[0]-moments[1])/
                            (S0*design.thicknesses[0]**2))
        return np.array(residual)

    x = np.linspace(0, 1, mesh)
    y = np.zeros((12, mesh))
    for i in range(2):
        y[6*i+1] = 1-nu
        y[6*i+3] = 1
    solution = solve_bvp(ode, bc, x, y, tol=tol, max_nodes=12000)
    if not solution.success:
        raise RuntimeError(solution.message)
    x = np.linspace(0, 1, 4001)
    profiles = []
    for i, shell in enumerate(shells):
        u,w,beta,Ns,Ms,Q,Nphi,Mphi,es,ks,theta,distance,t = evaluate(x, solution.sol(x)[6*i:6*i+6], shell)
        face_s = np.array([Ns/t+6*Ms/t**2, Ns/t-6*Ms/t**2])
        face_phi = np.array([Nphi/t+6*Mphi/t**2, Nphi/t-6*Mphi/t**2])
        vm = np.sqrt(face_s**2-face_s*face_phi+face_phi**2)
        # Additional through-thickness shear estimate at the midsurface.
        vm_mid = np.sqrt((Ns/t)**2-(Ns/t)*(Nphi/t)+(Nphi/t)**2+3*(1.5*Q/t)**2)
        envelope = np.maximum(vm.max(axis=0), vm_mid)
        for zeta in np.linspace(-1, 1, 41):
            ss = Ns/t+zeta*6*Ms/t**2
            sp = Nphi/t+zeta*6*Mphi/t**2
            shear = 1.5*Q/t*(1-zeta*zeta)
            envelope = np.maximum(envelope, np.sqrt(ss*ss-ss*sp+sp*sp+3*shear*shear))
        profiles.append(dict(distance=distance, t=t, Ns=Ns, Nphi=Nphi, Ms=Ms,
                             Mphi=Mphi, Q=Q, face_s=face_s, face_phi=face_phi,
                             vm=vm, vm_mid=vm_mid, u=u, w=w, beta=beta,
                             envelope=envelope,
                             peak=float(envelope.max()),
                             peak_distance=float(distance[np.argmax(envelope)]),
                             axial_residual=float(np.max(np.abs(
                                 np.sin(theta)*(Ns*np.sin(theta)-Q*np.cos(theta))-
                                 p*shell[0]*np.sin(theta)**2/2)))/(S0*shell[1])))
    edge = solution.sol(0)
    qsum = 0.
    for i, shell in enumerate(shells):
        _,_,_,_,theta,_,scale = shell
        u,w,beta,Ns,Ms,Q = edge[6*i:6*i+6]*scale
        qsum += Ns*math.cos(theta)+Q*math.sin(theta)
    ring_stress = a*qsum/design.ring_area if design.radial_model == 'elastic' else None
    psi = (edge[8]-edge[2])*(S0/E)/2 if design.seat == 'elastic_ring' else 0.
    ring_bending = design.ring_young*abs(psi)*ring_depth/(2*a) if design.radial_model == 'elastic' else None
    axial_ring_stress = p*a/(2*ring_width)
    ring_vm = (max(math.sqrt(sh**2-sh*axial_ring_stress+axial_ring_stress**2)
                   for sh in [ring_stress-ring_bending, ring_stress+ring_bending])
               if design.radial_model == 'elastic' else None)
    theta0 = shells[0][4]
    u0,w0 = edge[:2]*shells[0][6][:2]
    radial_motion = u0*math.cos(theta0)+w0*math.sin(theta0)
    return dict(profiles=profiles, ring_stress=ring_stress,
                ring_bending_stress=ring_bending, ring_equivalent_stress=ring_vm,
                ring_rotation=psi, ring_width=ring_width, ring_depth=ring_depth,
                radial_motion=radial_motion, hoop_force=a*qsum,
                residual=float(np.max(np.abs(bc(solution.y[:, 0], solution.y[:, -1])))),
                nodes=solution.x.size)


if __name__ == '__main__':
    from dataclasses import replace
    d = Design()
    for area in [750., matched_area(d)]:
        for factor in [1., 1.25, 1.5, 2., 3.]:
            result = solve(replace(d, ring_area=area, factors=(factor, factor)))
            print(area, factor, [round(q['peak']/1e6, 3) for q in result['profiles']],
                  'ring', round(result['ring_stress']/1e6, 3), flush=True)
