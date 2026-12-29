"""Print the toy-model tables behind the README findings."""
import sys
from fractions import Fraction
sys.path.insert(0, ".")
from multihiggs_lab import *  # noqa

print("== Events at 1 ab^-1 (rate[fb] x 1000) ==")
for name, r in [("production h3", SIGMA_PROD_FB), ("HH low", HH_RATE_FB[0]),
                ("HH high", HH_RATE_FB[1]), ("cascade low", CASCADE_RATE_FB[0]),
                ("cascade high", CASCADE_RATE_FB[1]), ("4W", FOUR_W_RATE_FB)]:
    n = events(r)
    print(f"{name:14s} {float(r):6.2f} fb  N={int(n):6d}  frac_prod={float(fraction_of_production(r)):.4f}"
          f"  poisson={poisson_rel_fluctuation(n)*100:.2f}%")

print("\n== Branching competition ==")
print(f"3 channels at band top: {3*HH_RATE_FB[1]} fb > production {SIGMA_PROD_FB} fb")
print(f"equal share cap: {max_simultaneous_rate()} = {float(max_simultaneous_rate()):.3f} fb/channel")
for step in (10, 20):
    total, in_band = br_census(step)
    print(f"BR census step 1/{step}: {in_band}/{total} triples all in [1,10] fb band")

print("\n== Significance scaling Z ~ sqrt(L) ==")
for name, z in [("bbll", Z_BBLL), ("multi-b", Z_MULTIB)]:
    for target in (3, 5):
        lumi = lumi_for_z(target, z)
        print(f"{name}: {target} sigma at L={lumi} = {float(lumi):.4f} ab^-1")
    print(f"{name}: rate factor to exactly 5 sigma (fixed bkg) = {rate_factor_for_z(5, z)}")

print("\n== Naive S/sqrt(B) vs Asimov (toy S,B grid) ==")
for s, b in [(50, 30), (40, 15), (52, 100), (53, 100), (100, 100), (10, 100), (200, 100)]:
    print(f"S={s:4d} B={b:4d}  naive={z_naive(s,b):.3f}  asimov={z_asimov(s,b):.3f}"
          f"  ratio={z_naive(s,b)/z_asimov(s,b):.3f}")

print("\n== Look-elsewhere (Bonferroni toy) ==")
for z in (5.2, 5.3):
    for trials in (1, 6, 24):
        print(f"Z_local={z} trials={trials:2d}  Z_global={global_z_bonferroni(z, trials):.3f}")

print("\n== Census: luminosity grid 0.05..2.00 ab^-1 ==")
rows = census_z_scaling()
print(f"bbll >=5 sigma in {sum(a for _,a,_ in rows)}/40 cells; "
      f"multi-b >=5 sigma in {sum(b for _,_,b in rows)}/40 cells")
