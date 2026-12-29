import math
import unittest
from fractions import Fraction

from multihiggs_lab import (
    CASCADE_RATE_FB, FINAL_PARTICLES, FOUR_W_RATE_FB, HH_RATE_FB,
    N_BENCHMARKS, N_TOPOLOGIES, SIGMA_PROD_FB, Z_BBLL, Z_MULTIB,
    br_census, census_z_scaling, events, fraction_of_production,
    global_z_bonferroni, lumi_for_z, max_simultaneous_rate, normal_sf,
    poisson_rel_fluctuation, rate_factor_for_z, s_over_b_for_z,
    z_asimov, z_at_lumi, z_naive,
)


class TestEvents(unittest.TestCase):
    def test_production_events(self):
        self.assertEqual(events(SIGMA_PROD_FB), 17000)

    def test_hh_band_events(self):
        self.assertEqual(events(HH_RATE_FB[0]), 1000)
        self.assertEqual(events(HH_RATE_FB[1]), 10000)

    def test_cascade_events(self):
        self.assertEqual(events(CASCADE_RATE_FB[0]), 100)
        self.assertEqual(events(CASCADE_RATE_FB[1]), 200)

    def test_four_w_events(self):
        self.assertEqual(events(FOUR_W_RATE_FB), 2000)

    def test_fraction_of_production(self):
        self.assertEqual(fraction_of_production(1), Fraction(1, 17))
        self.assertEqual(fraction_of_production(10), Fraction(10, 17))
        self.assertEqual(fraction_of_production(Fraction(1, 10)), Fraction(1, 170))
        self.assertEqual(fraction_of_production(2), Fraction(2, 17))

    def test_poisson(self):
        self.assertAlmostEqual(poisson_rel_fluctuation(10000), 0.01)
        self.assertAlmostEqual(poisson_rel_fluctuation(100), 0.1)
        self.assertAlmostEqual(poisson_rel_fluctuation(17000), 0.00767, places=5)


class TestBranchingCompetition(unittest.TestCase):
    def test_three_channels_cannot_all_top_band(self):
        self.assertGreater(3 * HH_RATE_FB[1], SIGMA_PROD_FB)
        self.assertEqual(max_simultaneous_rate(), Fraction(17, 3))
        self.assertLess(max_simultaneous_rate(), HH_RATE_FB[1])

    def test_br_census(self):
        total, in_band = br_census(10)
        self.assertEqual(total, 286)  # C(13,3)
        self.assertGreater(in_band, 0)
        self.assertLess(in_band, total)

    def test_br_census_fine(self):
        total, _ = br_census(20)
        self.assertEqual(total, 1771)  # C(23,3)


class TestSignificanceScaling(unittest.TestCase):
    def test_lumi_for_5sigma(self):
        self.assertEqual(lumi_for_z(5, Z_BBLL), Fraction(625, 676))
        self.assertEqual(lumi_for_z(5, Z_MULTIB), Fraction(2500, 2809))

    def test_lumi_for_3sigma(self):
        self.assertEqual(lumi_for_z(3, Z_BBLL), Fraction(225, 676))
        self.assertEqual(lumi_for_z(3, Z_MULTIB), Fraction(900, 2809))

    def test_z_ratio_and_lumi_saving(self):
        self.assertEqual(Z_MULTIB / Z_BBLL, Fraction(53, 52))
        saving = 1 - lumi_for_z(5, Z_MULTIB) / lumi_for_z(5, Z_BBLL)
        self.assertEqual(saving, 1 - Fraction(2704, 2809))

    def test_z_at_lumi(self):
        self.assertAlmostEqual(z_at_lumi(Z_BBLL, 1), 5.2)
        self.assertAlmostEqual(z_at_lumi(Z_BBLL, 4), 10.4)
        self.assertAlmostEqual(z_at_lumi(Z_MULTIB, Fraction(1, 4)), 2.65)

    def test_rate_factor(self):
        self.assertEqual(rate_factor_for_z(5, Z_BBLL), Fraction(25, 26))
        self.assertEqual(rate_factor_for_z(5, Z_MULTIB), Fraction(50, 53))

    def test_census(self):
        rows = census_z_scaling()
        self.assertEqual(len(rows), 40)
        bbll = sum(1 for _, a, _ in rows if a)
        multib = sum(1 for _, _, b in rows if b)
        # threshold 0.9246 -> lumi >= 0.95 (num>=19); 0.8900 -> >=0.90 (num>=18)
        self.assertEqual(bbll, 22)
        self.assertEqual(multib, 23)


class TestAsimovVsNaive(unittest.TestCase):
    def test_naive_overestimates(self):
        for s, b in [(50, 30), (40, 15), (100, 100), (10, 100)]:
            self.assertGreater(z_naive(s, b), z_asimov(s, b))

    def test_small_s_over_b_agree(self):
        self.assertAlmostEqual(z_naive(1, 10000), z_asimov(1, 10000), places=4)

    def test_signal_needed(self):
        self.assertAlmostEqual(s_over_b_for_z(5.2, 100), 52.0)
        self.assertAlmostEqual(s_over_b_for_z(5.3, 100), 53.0)


class TestLookElsewhere(unittest.TestCase):
    def test_trials(self):
        self.assertEqual(N_TOPOLOGIES * N_BENCHMARKS, 24)
        self.assertEqual(FINAL_PARTICLES, (4, 6, 8))

    def test_global_below_local(self):
        for z in (5.2, 5.3):
            self.assertLess(global_z_bonferroni(z, 24), z)
            self.assertGreater(global_z_bonferroni(z, 24), 4.5)

    def test_no_trials_identity(self):
        self.assertAlmostEqual(global_z_bonferroni(5.2, 1), 5.2, places=6)

    def test_normal_sf_5sigma(self):
        self.assertAlmostEqual(normal_sf(5.0), 2.867e-7, delta=1e-9)


if __name__ == "__main__":
    unittest.main()
