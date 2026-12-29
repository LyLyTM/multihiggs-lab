"""Exact toy models around arXiv:2612.40839 headline numbers.

Only the abstract was read. No TRSM parameter scan, ScannerS/HiggsTools
constraint, cross-section calculation or detector simulation is
reproduced. Everything beyond the headline numbers is a clearly
labelled self-built formalisation.
"""
from fractions import Fraction
import math

# Headline numbers from the abstract (arXiv:2612.40839, 24 Dec 2026).
SQRT_S_TEV = Fraction(3)
SIGMA_PROD_FB = Fraction(17)            # production cross section reaches about 17 fb
HH_RATE_FB = (Fraction(1), Fraction(10))  # Higgs-to-Higgs rates O(1--10) fb
CASCADE_RATE_FB = (Fraction(1, 10), Fraction(1, 5))  # 0.1--0.2 fb
FOUR_W_RATE_FB = Fraction(2)
LUMI_AB = Fraction(1)                   # 1 ab^-1
FB_PER_AB = Fraction(1000)              # 1 ab^-1 = 1000 fb^-1
Z_BBLL = Fraction(52, 10)               # 5.2
Z_MULTIB = Fraction(53, 10)             # 5.3
N_TOPOLOGIES = 6
FINAL_PARTICLES = (4, 6, 8)
N_BENCHMARKS = 4
N_CHANNELS = 3                          # h1h1, h1h2, h2h2


def events(rate_fb, lumi_ab=LUMI_AB):
    """Expected events = rate[fb] * luminosity[ab^-1] * 1000."""
    return Fraction(rate_fb) * Fraction(lumi_ab) * FB_PER_AB


def fraction_of_production(rate_fb):
    return Fraction(rate_fb) / SIGMA_PROD_FB


def poisson_rel_fluctuation(n_events):
    return 1.0 / math.sqrt(float(n_events))


def lumi_for_z(z_target, z_at_1ab):
    """Toy scaling Z ~ sqrt(L) (signal and background both scale)."""
    return (Fraction(z_target) / Fraction(z_at_1ab)) ** 2


def z_at_lumi(z_at_1ab, lumi_ab):
    return float(z_at_1ab) * math.sqrt(float(lumi_ab))


def rate_factor_for_z(z_target, z_now):
    """Toy: background fixed, Z ~ signal rate, so rate scales linearly."""
    return Fraction(z_target) / Fraction(z_now)


def z_naive(s, b):
    return s / math.sqrt(b)


def z_asimov(s, b):
    return math.sqrt(2.0 * ((s + b) * math.log1p(s / b) - s))


def s_over_b_for_z(z, b):
    """Signal needed for naive Z at given background."""
    return float(z) * math.sqrt(b)


def br_census(step_denominator=10):
    """Count (br11, br12, br22) on a 1/step grid with sum <= 1.

    Toy: the three Higgs-to-Higgs branching ratios compete for the
    same h3 width, so their rates cannot all sit at the 10 fb top of
    the O(1--10) fb band at once (3*10 = 30 fb > 17 fb production).
    """
    n = step_denominator
    total = 0
    all_in_band = 0  # each rate in [1,10] fb, i.e. BR in [1/17, 10/17]
    for i in range(n + 1):
        for j in range(n + 1 - i):
            for k in range(n + 1 - i - j):
                total += 1
                rates = [Fraction(x, n) * SIGMA_PROD_FB for x in (i, j, k)]
                if all(HH_RATE_FB[0] <= r <= HH_RATE_FB[1] for r in rates):
                    all_in_band += 1
    return total, all_in_band


def max_simultaneous_rate(n_channels=N_CHANNELS):
    """If n channels share the 17 fb production equally."""
    return SIGMA_PROD_FB / n_channels


def normal_sf(z):
    return 0.5 * math.erfc(z / math.sqrt(2.0))


def global_z_bonferroni(z_local, n_trials):
    """Bonferroni-corrected global significance (toy look-elsewhere)."""
    p_global = min(1.0, n_trials * normal_sf(z_local))
    # invert via bisection
    lo, hi = 0.0, 12.0
    for _ in range(200):
        mid = (lo + hi) / 2
        if normal_sf(mid) > p_global:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def census_z_scaling():
    """Grid of luminosities; count where each channel reaches 5 sigma."""
    rows = []
    for num in range(1, 41):  # 0.05 .. 2.00 ab^-1 in 0.05 steps
        lumi = Fraction(num, 20)
        rows.append((lumi, z_at_lumi(Z_BBLL, lumi) >= 5.0,
                     z_at_lumi(Z_MULTIB, lumi) >= 5.0))
    return rows
