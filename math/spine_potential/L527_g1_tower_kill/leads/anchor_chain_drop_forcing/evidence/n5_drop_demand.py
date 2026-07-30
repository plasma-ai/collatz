"""N5: the globally additive DEPTH-DROP DEMAND, telescoped over the anchor chain.

Per-step law (all steps, dropping or not), from DL-4 + the FLOOR bridge:
    24 H_{i+1} < 24 H_i + 31 - h_i + 39 (D_i - h_{i+1}) + b(x_{p'_{i+1}})
Telescoped with H >= 0:
    39 * sum_{i<N} (D_i - h_{i+1})  >  sum_{i<N} h_i - 31 N - 24 H_0 - C_FLOOR
and since non-dropping steps contribute <= 0 to the left sum, the DROPPING
steps alone must supply it.

Checked here exactly: the per-step law on every step, and the telescoped
display on every window's full chain, with C_FLOOR replaced by the window's
own realized bridge total.  Also splits the drop total into the INTERNAL part
(target inside the repay block, hence paid at rate delta_13 in actual Phi) and
the EXTERNAL part (target beyond the repay exit).
"""
import sys
from fractions import Fraction
sys.path.insert(0, '.')
from independent_converge_check import Orbit, orbit, battery

def mant(ob, k): return Fraction((ob.xs[k] + 1) >> ob.a[k])
def bfr(ob, k):  return Fraction(ob.xs[k] + 1, ob.xs[k]) ** 24

def chain(ob):
    K, anchors = ob.analysis_window()
    if K < 0: return []
    out = []
    for i, p in enumerate(anchors[:-1]):
        h = ob.a[p]
        if h < 2 or ob.xs[p] < 13 or K < p+h-1 or p not in ob.run_of: continue
        s = ob.run_of[p]
        _,_,e_s,_ = ob.anchor(s)
        if e_s >= len(ob.xs) or s+1 >= len(ob.runs): continue
        try: Q_s = ob.clearance(s)
        except IndexError: continue
        if Q_s <= 0: continue
        _, ks = ob.c_p(p, h)
        if ks >= len(ob.xs)-1 or ks not in ob.run_of: continue
        t = ob.run_of[ks]
        try: Q_t = ob.clearance(t)
        except IndexError: continue
        nx = anchors[i+1]
        r_t, D_t, e_t, _ = ob.anchor(t)
        h_t = (Q_t + 4)//5 if Q_t > 0 else 1
        z_t = e_t - h_t
        out.append(dict(p=p, h=h, ks=ks, D=ob.a[ks], nx=nx, hn=ob.a[nx],
                        internal=(nx <= z_t), J=D_t - h_t, cascade=(nx == ks)))
    return out

per_step = tel = 0
tot_int = tot_ext = 0
worst = None
seeds = battery() + list(range(3001, 40000, 2))
for seed in seeds:
    ob = Orbit(orbit(seed))
    st = chain(ob)
    if not st: continue
    for s in st:
        # per-step law, exact integer/rational power form:
        #   m(p')^24 * 2^{h_i} <= m(p_i)^24 * 2^{31} * 2^{39(D_i - h_{i+1})}
        #                          * (1+1/x_{p'})^24
        mp, mn = mant(ob, s["p"]), mant(ob, s["nx"])
        d = s["D"] - s["hn"]
        lhs = Fraction(mn**24 * 2**s["h"])
        rhs = Fraction(mp**24 * 2**31) * Fraction(2)**(39*d) * bfr(ob, s["nx"])
        assert lhs <= rhs, (seed, s["p"], "per-step drop law")
        per_step += 1
        if d > 0:
            if s["internal"]: tot_int += d
            else: tot_ext += d
    # telescoped display over the whole chain
    N = len(st)
    H0_hi = 24 * mant(ob, st[0]["p"]).numerator.bit_length()
    cfl = sum(Fraction(36) / ob.xs[s["nx"]] for s in st)
    left = 39 * sum(s["D"] - s["hn"] for s in st)
    right = sum(s["h"] for s in st) - 31*N - H0_hi - cfl
    assert left > right, (seed, float(left), float(right))
    tel += 1
    slack = left - right
    if worst is None or slack < worst[0]:
        worst = (slack, seed, N, float(left), float(right))

print("N5 DROP-DEMAND CHECK PASS")
print(f"per-step drop law verified on {per_step} steps; telescoped display on "
      f"{tel} windows; seeds scanned={len(seeds)}")
print(f"total positive drop, INTERNAL (paid at delta_13) = {tot_int}; "
      f"EXTERNAL (unpaid internally) = {tot_ext}; "
      f"external share = {tot_ext/(tot_int+tot_ext):.4f}")
print(f"tightest telescoped instance: slack={float(worst[0]):.2f} "
      f"seed={worst[1]} chain_len={worst[2]} lhs={worst[3]:.2f} rhs={worst[4]:.2f}")
