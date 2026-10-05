"""N2 refuted: verify the witnesses in detail AND check N1's step law on them."""
import sys
from fractions import Fraction
sys.path.insert(0, '.')
from independent_converge_check import Orbit, orbit
from n2_hunt import steps  # noqa  -- reuses the same generator definition

def mant(ob, k): return Fraction((ob.xs[k] + 1) >> ob.a[k])
def bfr(ob, k):  return Fraction(ob.xs[k] + 1, ob.xs[k]) ** 24

# full hunt again but keep only the non-dropping non-cascade steps
seeds = list(range(1, 400000, 2))
witnesses = []
for seed in seeds:
    try: ob = Orbit(orbit(seed))
    except RuntimeError: continue
    for p, h, ks, D, nx, hn in steps(ob):
        if hn >= D:
            witnesses.append((seed, p, h, ks, D, nx, hn))
print(f"non-dropping NON-CASCADE undercuts found = {len(witnesses)}")
strict = [w for w in witnesses if w[6] > w[4]]
print(f"of which target strictly DEEPER than repay = {len(strict)}: {strict}")

# detailed audit of the strictly-deeper witnesses
for seed, p, h, ks, D, nx, hn in strict:
    ob = Orbit(orbit(seed))
    K, anchors = ob.analysis_window()
    ok_anchor = nx in anchors and anchors[anchors.index(p)+1] == nx
    print(f"\nseed={seed}: p={p}(h={h},x={ob.xs[p]})  k*={ks}(D={D},x={ob.xs[ks]})"
          f"  p'={nx}(h'={hn},x={ob.xs[nx]})")
    print(f"  K={K} anchors={anchors} next-anchor-check={ok_anchor}")
    print(f"  pd(p)={ob.pd[p]} pd(k*)={ob.pd[ks]} pd(p')={ob.pd[nx]}")
    print(f"  Phi(p')<Phi(k*) : {ob.phi(nx) < ob.phi(ks)}   (undercut sign)")
    print(f"  first pd after p = {next(k for k in range(p+1,len(ob.xs)) if ob.pd[k])}"
          f"  (Lemma A says k*={ks})")
    mp, mk, mn = mant(ob, p), mant(ob, ks), mant(ob, nx)
    print(f"  m(p)={mp} m(k*)={mk} m(p')={mn}")
    dl4 = mk**24 * 2**h <= mp**24 * 2**31
    stepl = Fraction(mn**24 * 2**h) <= Fraction(mp**24 * 2**31) * bfr(ob, nx)
    dl1 = 3*D >= 5*h - 2
    floor_ = ob.phi_y(nx)/ob.phi_y(ks) < bfr(ob, nx)/bfr(ob, ks)
    print(f"  DL-1 (3D>=5h-2): {dl1} | DL-4: {dl4} | FLOOR bridge: {floor_}"
          f" | N1 NON-DROPPING STEP LAW: {stepl}")
    assert dl1 and dl4 and floor_ and stepl, (seed, "N1 ingredient FAILED")
print("\nN1 step law holds on every strictly-deeper witness.")
