import unittest
from dataclasses import replace
import numpy as np
from collar_model import Design, matched_area, solve


class CollarChecks(unittest.TestCase):
    def test_exact_membrane_match_both_seats(self):
        d = Design()
        for seat in ['elastic_ring', 'clamped', 'moment']:
            result = solve(replace(d, ring_area=matched_area(d), seat=seat))
            self.assertAlmostEqual(result['ring_stress'], (1-d.poisson)*d.nominal_stress, delta=10.)
            for profile in result['profiles']:
                np.testing.assert_allclose(profile['envelope'], d.nominal_stress, rtol=2e-7)
                self.assertLess(np.max(np.abs(profile['Ms'])), 10.)

    def test_force_balance(self):
        result = solve(Design(factors=(1.15, 1.15)))
        self.assertLess(result['residual'], 1e-7)
        for profile in result['profiles']:
            self.assertLess(profile['axial_residual'], 1e-6)

    def test_elastic_ring_moment_balance(self):
        d = Design(opening=1000, ring_area=7500, factors=(2.7, 2.7))
        result = solve(d)
        inertia = result['ring_width']*result['ring_depth']**3/12
        restoring = d.ring_young*inertia/d.opening**2*result['ring_rotation']
        transferred = result['profiles'][1]['Ms'][0]-result['profiles'][0]['Ms'][0]
        self.assertAlmostEqual(restoring/transferred, 1., places=7)

    def test_geometric_scaling(self):
        d = Design(opening=300, ring_area=2250, factors=(1.4, 1.4))
        a = solve(d)
        b = solve(replace(d, radii=tuple(2*r for r in d.radii), opening=2*d.opening,
                          ring_area=4*d.ring_area))
        for p, q in zip(a['profiles'], b['profiles']):
            np.testing.assert_allclose(p['envelope'], q['envelope'], rtol=1e-6)
        self.assertAlmostEqual(b['radial_motion']/a['radial_motion'], 2, places=6)

    def test_swap_spheres(self):
        d = Design(factors=(1.2, 1.4))
        a = solve(d)
        b = solve(replace(d, radii=d.radii[::-1], factors=d.factors[::-1]))
        self.assertAlmostEqual(a['ring_stress']/b['ring_stress'], 1, places=7)
        for p, q in zip(a['profiles'], b['profiles'][::-1]):
            self.assertAlmostEqual(p['peak']/q['peak'], 1, places=7)

    def test_domain_and_tolerance(self):
        d = Design(opening=1000, ring_area=7500, factors=(2.4, 2.4))
        a = solve(d)
        b = solve(replace(d, end_lengths=18), tol=2e-8, mesh=500)
        for p, q in zip(a['profiles'], b['profiles']):
            self.assertLess(abs(p['peak']/q['peak']-1), .001)
        self.assertLess(abs(a['ring_stress']/b['ring_stress']-1), .001)

    def test_restraint_limits_and_shape_signs(self):
        d = Design(radii=(10000.,10000.), opening=300., pressure=1000., nominal_stress=1.8e6)
        area = matched_area(d)
        free_radius = d.opening*(1-d.poisson)*d.nominal_stress/d.young
        free_normal = d.radii[0]*(1-d.poisson)*d.nominal_stress/d.young
        bare = solve(replace(d,ring_area=0,radial_model='unreinforced'))
        rigid = solve(replace(d,ring_area=0,radial_model='rigid'))
        soft = solve(replace(d,ring_area=.5*area))
        stiff = solve(replace(d,ring_area=2*area))
        self.assertAlmostEqual(bare['hoop_force'],0.,delta=1e-3)
        self.assertAlmostEqual(rigid['radial_motion'],0.,delta=1e-12)
        self.assertIsNone(bare['ring_stress'])
        self.assertIsNone(rigid['ring_stress'])
        self.assertGreater(bare['radial_motion'],soft['radial_motion'])
        self.assertGreater(soft['radial_motion'],free_radius)
        self.assertLess(stiff['radial_motion'],free_radius)
        self.assertGreater(soft['profiles'][0]['w'][0],free_normal)
        self.assertLess(stiff['profiles'][0]['w'][0],free_normal)
        # Compare exact limits against positive-area limits under symmetric angles.
        near_zero=solve(replace(d,ring_area=1e-5*area,seat='clamped'))
        near_rigid=solve(replace(d,ring_area=1e5*area,seat='clamped'))
        self.assertLess(abs(near_zero['radial_motion']/bare['radial_motion']-1),1e-4)
        self.assertLess(abs(near_rigid['hoop_force']/rigid['hoop_force']-1),1e-4)


if __name__ == '__main__':
    unittest.main()
