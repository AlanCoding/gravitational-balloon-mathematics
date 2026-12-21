"""Physical and geometric checks for the first-pass calculation."""
import math
import unittest

import numpy as np

from analyze import emission_rays, port_loads, ray_distance, view_factors


class AnalysisChecks(unittest.TestCase):
    def test_pressure_force_balance(self):
        p, r, a = 100000, 10000, 100
        loads = port_loads(p, r, a, 200e6)
        # Axial component of spherical meridional tension at a circular cut.
        self.assertAlmostEqual(2*math.pi*a*loads['membrane_N_per_m']*(a/r),
                               loads['passage_thrust_N'], delta=loads['passage_thrust_N']*1e-12)
        self.assertAlmostEqual(loads['shell_thickness_m'], 2.5)
        # Radial ring balance, T/a = N*cos(theta).
        self.assertAlmostEqual(loads['ideal_ring_tension_N']/a,
                               loads['membrane_N_per_m']*math.sqrt(1-(a/r)**2),
                               delta=loads['membrane_N_per_m']*1e-12)

    def test_known_ray_intersections(self):
        pts = np.array([[0., 0, 0]]*3)
        dirs = np.array([[1., 0, 0], [-1., 0, 0], [0., 1, 0]])
        dist = ray_distance(pts, dirs, [3, 0, 0], 1)
        self.assertEqual(dist[0], 2)
        self.assertTrue(np.isinf(dist[1:]).all())

    def test_lambertian_sampler(self):
        n, d = emission_rays(np.random.default_rng(5), 100000)
        np.testing.assert_allclose(np.linalg.norm(n, axis=1), 1, atol=1e-12)
        np.testing.assert_allclose(np.linalg.norm(d, axis=1), 1, atol=1e-12)
        mu = np.sum(n*d, axis=1)
        self.assertTrue(np.all(mu >= 0))
        self.assertAlmostEqual(float(mu.mean()), 2/3, delta=.003)
        np.testing.assert_allclose(n.mean(axis=0), 0, atol=.008)

    def test_isolated_and_overlap(self):
        self.assertEqual(view_factors([[0, 0, 0]], [1], 1000)['retained_fraction'], 1)
        with self.assertRaises(ValueError):
            view_factors([[0, 0, 0], [1, 0, 0]], [1, 1], 1000)

    def test_reciprocity_unequal_spheres(self):
        count = 300000
        result = view_factors([[0, 0, 0], [3, 0, 0]], [1, 2], count)
        f = np.array(result['view_factors'])
        # A1 F12 = A2 F21, allowing independent ray-count sampling uncertainty.
        uncertainty = math.sqrt(f[0, 1]*(1-f[0, 1])/count + 16*f[1, 0]*(1-f[1, 0])/count)
        self.assertLess(abs(f[0, 1]-4*f[1, 0]), 6*uncertainty)

    def test_scale_and_translation_invariance(self):
        x = view_factors([[0, 0, 0], [2, 0, 0]], [1, 1], 10000)
        y = view_factors([[10, 20, 30], [30, 20, 30]], [10, 10], 10000)
        self.assertEqual(x['view_factors'], y['view_factors'])

    def test_far_field(self):
        # For D >> R: F12 approaches projected area / (4*pi*D^2).
        count = 500000
        f = view_factors([[0, 0, 0], [10, 0, 0]], [1, 1], count)['view_factors'][0][1]
        expected = 1/(4*10**2)
        # Permit six sampling standard deviations plus 5% finite-distance error.
        self.assertLess(abs(f-expected), 6*math.sqrt(expected*(1-expected)/count)+.05*expected)


if __name__ == '__main__':
    unittest.main()
