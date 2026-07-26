#!/usr/bin/env python3
"""lp1 E5 build leg -- exact machinery for the welded basin-avoidance LP.

Provides (and self-checks when run as a script):
  * certified rational enclosures: L = log2(3) two-sided (integer power
    comparisons, convergent pair), ln(2) > 69/100 (via the e <
    2719201/10^6 partial-sum certificate, wallb_d1_5's form), hence
    eps_plus >= log2(1 + 1/(3V)) as an exact rational;
  * ghost-anchor floors amin(K, c) on basin-avoiding climb starts
    (maximal-run classes: a == -c + 2^{K+1} mod 2^{K+2});
  * exact crash classes t_class(K, D, c) mod 2^D for the block
    parameter t (block: a = 2^{K+1} t - c, crash value n = 2 3^K t - c,
    depth D = 1 + v2(3^{K+1} t - c), image m = (3^{K+1} t - c)/2^{D-1});
  * cell table (K <= KCAP, D <= DCAP, s in {0,1,2,3+}) with exact
    member counts N(K, D, s) (AP-in-interval, R7's input) and liveness;
  * edge liveness (s_src -> (K', D', s')) by exact AP/interval
    intersection in image space (variant B's masks);
  * empirical validation: every renewal block sampled from REAL orbits
    that satisfies a mask's hypotheses must be admitted by it (any
    violation = transcription bug, fail loud).

Exact big-int / Fraction arithmetic decides everything; the ONLY
float use is math.log2 as the continued-fraction HUNTER inside
enclose_log2_3, whose output is certified afterward by exact integer
power comparisons (a lying float fails the certificates loudly).
Exit 0 iff all checks pass.  Emits lp5_tables.json (cells, edges,
enclosures) for the assemble/solve legs.
"""

import json
import sys
from fractions import Fraction

KCAP, DCAP = 34, 42          # pre-registered resolved-cell caps
STRATA = (0, 1, 2, 3)        # 3 denotes the aggregate 3+ stratum
WINDOWS = (16, 64, 256)      # pre-registered window sizes

checks = 0
def ck(label, cond):
    global checks
    checks += 1
    if not cond:
        raise AssertionError(f"FAIL: {label}")
    print(f"PASS  {label}")

def v2(x):
    d = 0
    while x % 2 == 0:
        x //= 2
        d += 1
    return d

def T(n, c):
    x = 3 * n + c
    return x >> v2(x)

def climb_run(n, c):
    """Length of the maximal climb run (v=1 steps) starting at odd n."""
    K = 0
    while v2(3 * n + c) == 1:
        n = (3 * n + c) >> 1
        K += 1
    return K

def renewal_blocks(n, c, count, step_cap=10**6):
    """First `count` renewal blocks of the orbit of odd n:
    (a, K, ncrash, D, image) per block; fail-loud on the step cap."""
    out, x, steps = [], n, 0
    while len(out) < count:
        a = x
        K = 0
        while v2(3 * x + c) == 1:
            x = (3 * x + c) >> 1
            K += 1
            steps += 1
            if steps > step_cap:
                raise RuntimeError("step cap exhausted (fail-loud)")
        D = v2(3 * x + c)
        ncr = x
        x = (3 * x + c) >> D
        steps += 1
        out.append((a, K, ncr, D, x))
        if steps > step_cap:
            raise RuntimeError("step cap exhausted (fail-loud)")
    return out

# ------------- certified enclosures (exact, printed loud) -------------

def enclose_log2_3(max_den=5 * 10**5):
    """Certified rational enclosure L_lo < log2 3 < L_hi from a pair of
    CONSECUTIVE continued-fraction convergents (hunted by float --
    consecutive convergents straddle the value with gap 1/(q q') --
    then each side CERTIFIED by one exact integer power comparison;
    a lying float fails the certificates loudly)."""
    import math
    x = math.log2(3)
    # CF convergents of x by the standard recurrence
    cf, y = [], x
    for _ in range(40):
        a = int(y)
        cf.append(a)
        fr = y - a
        if fr < 1e-12:
            break
        y = 1 / fr
    h0, h1, k0, k1 = 1, cf[0], 0, 1
    conv = [Fraction(h1, k1)]
    for a in cf[1:]:
        h2, k2 = a * h1 + h0, a * k1 + k0
        if k2 > max_den:
            break
        h0, h1, k0, k1 = h1, h2, k1, k2
        conv.append(Fraction(h1, k1))
    lo = hi = None
    for f in conv[-2:]:                 # consecutive pair, both certified
        p, q = f.numerator, f.denominator
        if 2**p < 3**q:
            lo = f
        else:
            hi = f
    assert lo is not None and hi is not None, "convergent pair failed"
    assert 2**lo.numerator < 3**lo.denominator, "L_lo certificate failed"
    assert 2**hi.numerator > 3**hi.denominator, "L_hi certificate failed"
    return lo, hi

def certify_e_upper():
    """e < 2719201/10^6 by partial sums of sum 1/k! plus tail bound
    (tail after k=K is < 2/ (K+1)!) -- exact Fractions (wallb_d1_5's
    certificate form, re-derived here)."""
    s = Fraction(0)
    fact = 1
    for k in range(0, 13):
        if k > 0:
            fact *= k
        s += Fraction(1, fact)
    tail = Fraction(2, fact * 13)      # sum_{k>=13} 1/k! < 2/13!
    e_hi = s + tail
    assert e_hi < Fraction(2719201, 10**6), "e upper enclosure failed"
    return Fraction(2719201, 10**6)

def certify_ln2_lower():
    """ln 2 > 69/100, certified by e^69 < 2^100 with the exact rational
    e-upper bound: (2719201/10^6)^69 < 2^100 as one integer compare."""
    e_hi = certify_e_upper()
    lhs = e_hi.numerator ** 69
    rhs = 2**100 * (e_hi.denominator ** 69)
    assert lhs < rhs, "ln2 > 69/100 certificate failed"
    return Fraction(69, 100)

def eps_plus(V):
    """Certified rational >= log2(1 + 1/(3V)):
    log2(1+u) = ln(1+u)/ln2 <= u/ln2 <= u * 100/69."""
    return Fraction(1, 3 * V) * Fraction(100, 69)

# --------------- ghost anchors and crash classes (exact) ---------------

def amin(K, c, V):
    """Least basin-avoiding climb start with maximal climb run K.
    Maximal-run class: a == -c + 2^{K+1} mod 2^{K+2}.
    c=+1: also a > V (Lemma A trivial part, every value > V).
    c=-1: also a >= 5 (odd 1, 3 reach 1 elementarily)."""
    M = 1 << (K + 2)
    r = (-c + (1 << (K + 1))) % M
    if c == +1:
        base = V + 1
        a = base + ((r - base) % M)
        return a
    a = r if r >= 5 else r + M
    return a

def t_class(K, D, c):
    """Residue class of t mod 2^D with depth exactly D:
    v2(3^{K+1} t - c) = D - 1.  (t odd is implied.)"""
    assert D >= 2
    inv = pow(3, -(K + 1), 1 << D)
    u_exact = (c * inv) % (1 << (D - 1))       # v2 >= D-1 class mod 2^{D-1}
    u_deep = (c * inv) % (1 << D)              # v2 >= D  class mod 2^D
    cand = u_exact if u_exact != u_deep else u_exact + (1 << (D - 1))
    return cand % (1 << D)

def ap_count(residue, modulus, lo, hi):
    """#{x == residue mod modulus : lo <= x < hi} exactly (hi may be
    None for +infinity: returns None to mean infinite-if-nonempty)."""
    if hi is None:
        return None
    if hi <= lo:
        return 0
    first = lo + ((residue - lo) % modulus)
    if first >= hi:
        return 0
    return (hi - 1 - first) // modulus + 1

def ceil_div(a, b):
    return -((-a) // b)

def t_interval(K, D, s, c, V):
    """Exact integer t-range for stratum s: image m = (3^{K+1} t - c)
    / 2^{D-1} in [V 2^s, V 2^{s+1})  (s = 3: [8V, inf))."""
    P3 = 3 ** (K + 1)
    lo = ceil_div((V << (D - 1 + s)) + c, P3)
    hi = None if s == 3 else ceil_div((V << (D + s)) + c, P3)
    return lo, hi

def tmin(K, c, V):
    a = amin(K, c, V)
    return (a + c) >> (K + 1)

def cell_count(K, D, s, c, V):
    """Exact N(K,D,s): admissible t (distinct crash values) in the cell.
    None = infinite (3+ stratum with a live class member)."""
    lo, hi = t_interval(K, D, s, c, V)
    lo = max(lo, tmin(K, c, V))
    r, M = t_class(K, D, c), 1 << D
    if hi is None:
        # infinite window: nonempty iff some member >= lo (always)
        return None
    return ap_count(r, M, lo, hi)

def block_of_t(K, t, c):
    """Exact block data from the parameter t: (a, n, D, m)."""
    a = (t << (K + 1)) - c
    n = 2 * (3 ** K) * t - c
    x = 3 * n + c
    D = v2(x)
    m = x >> D
    return a, n, D, m

# --------------------- edge liveness (variant B) ---------------------

def ghost_depth_class(K, D, c):
    """Class of m (climb start) mod 2^{K+D+1} with maximal climb run
    exactly K then crash depth exactly D:
    m = 2^{K+1} t' - c with t' == t_class(K,D,c) mod 2^D."""
    tc = t_class(K, D, c)
    M = 1 << (K + D + 1)
    return (((tc << (K + 1)) - c) % M), M

def image_interval(K, D, sprime, c, V):
    """Exact integer m-range such that the NEXT image
    m' = (3^{K+1}(m + c) - 2^{K+1} c) / 2^{K+D} lands in stratum s'."""
    P3 = 3 ** (K + 1)
    lo_num = (V << (K + D + sprime)) + (c << (K + 1))
    lo = ceil_div(lo_num, P3) - c
    if sprime == 3:
        return lo, None
    hi_num = (V << (K + D + sprime + 1)) + (c << (K + 1))
    hi = ceil_div(hi_num, P3) - c
    return lo, hi

def edge_live(s_src, K, D, sprime, c, V):
    """Exact liveness of the aggregated edge (stratum s_src) ->
    cell (K, D, s'): exists m with
      m in W_{s_src} = [V 2^s, V 2^{s+1})  (3+: [8V, inf)),
      m == ghost_depth_class(K,D) mod 2^{K+D+1},
      m >= amin(K)  (ghost floor),
      next image in stratum s'.
    (The kappa_D mod-3 refinement of the source image class is
    deliberately DROPPED -- sound relaxation, named next-row family
    (n2b).)"""
    w_lo = V << s_src
    w_hi = None if s_src == 3 else V << (s_src + 1)
    i_lo, i_hi = image_interval(K, D, sprime, c, V)
    lo = max(w_lo, i_lo, amin(K, c, V))
    his = [h for h in (w_hi, i_hi) if h is not None]
    hi = min(his) if his else None
    r, M = ghost_depth_class(K, D, c)
    if hi is None:
        return True                    # unbounded window: class hits it
    n = ap_count(r, M, lo, hi)
    assert n is not None
    return n > 0

# ----------------------------- tables -----------------------------

def build_tables(c, V):
    cells = {}
    for K in range(KCAP + 1):
        for D in range(2, DCAP + 1):
            for s in STRATA:
                N = cell_count(K, D, s, c, V)
                if N is None or N > 0:
                    cells[(K, D, s)] = N   # None = infinite
    edges = set()
    for s_src in STRATA:
        for (K, D, s) in cells:
            if edge_live(s_src, K, D, s, c, V):
                edges.add((s_src, K, D, s))
    return cells, edges

def serialize(path, data):
    def enc(o):
        if isinstance(o, Fraction):
            return {"F": [str(o.numerator), str(o.denominator)]}
        raise TypeError(o)
    with open(path, "w") as fh:
        json.dump(data, fh, default=enc)

# ------------------------------ main ------------------------------

def main():
    V = 2**32
    print("== certified enclosures ==")
    L_lo, L_hi = enclose_log2_3()
    print(f"log2(3) in ({L_lo}, {L_hi}); width = {float(L_hi - L_lo):.3e}"
          f"  [certified by 2^p vs 3^q integer compares,"
          f" q up to {L_lo.denominator}]")
    ck("enclosure width < 1e-10", L_hi - L_lo < Fraction(1, 10**10))
    ln2_lo = certify_ln2_lower()
    print(f"ln2 > {ln2_lo}  [via e < 2719201/10^6, exact series+tail]")
    ck("ln2 lower certified", True)
    epsP = eps_plus(V)
    print(f"eps_plus(2^32) = {epsP} ~ {float(epsP):.3e}")
    ck("eps_plus positive and tiny", 0 < epsP < Fraction(1, 10**9))

    print("== ghost anchors ==")
    ck("aminP(0) = V+1 (class 1 mod 4 above V)",
       amin(0, +1, V) == V + 1 and (V + 1) % 4 == 1)
    ck("aminP(33) = 2^34 - 1 > V", amin(33, +1, V) == 2**34 - 1)
    ck("aminM(1) = 5 (twin tight)", amin(1, -1, 3) == 5)
    ck("aminM(0) = 7", amin(0, -1, 3) == 7)
    ck("aminM(4) = 2^5 + 1", amin(4, -1, 3) == 33)
    # maximal-run class check on real values, both signs
    ok = True
    for c in (+1, -1):
        for a in range(5, 2**14, 2):
            K = climb_run(a, c)
            M = 1 << (K + 2)
            ok &= (a % M) == ((-c + (1 << (K + 1))) % M)
    ck("maximal-run class a == -c + 2^{K+1} mod 2^{K+2} (a < 2^14, both signs)", ok)

    print("== crash classes ==")
    ok = True
    for c in (+1, -1):
        for K in range(0, 7):
            for D in range(2, 9):
                r, M = t_class(K, D, c), 1 << D
                for t in range(1, 1 << 12, 2):
                    a, n, DD, m = block_of_t(K, t, c)
                    ok &= (DD == D) == (t % M == r)
                    if DD == D:
                        ok &= climb_run(a, c) == K and m % 2 == 1
    ck("t_class exactness (K<=6, D<=8, t<2^12, both signs)", ok)

    print("== cell tables ==")
    cellsP, edgesP = build_tables(+1, V)
    cellsM, edgesM = build_tables(-1, 3)
    print(f"c=+1 V=2^32: live cells {len(cellsP)}, live edge classes {len(edgesP)}")
    print(f"c=-1 V=3:    live cells {len(cellsM)}, live edge classes {len(edgesM)}")
    ck("twin cell (1,2,0) live at c=-1 with N = 1",
       cellsM.get((1, 2, 0)) == 1)
    ck("twin self-loop edge (0 -> (1,2,0)) live at c=-1",
       (0, 1, 2, 0) in edgesM)
    ck("c=+1 spiral cell (1,2,0) live", (1, 2, 0) in cellsP)
    ck("c=+1 spiral self-loop edge (0 -> (1,2,0)) live",
       (0, 1, 2, 0) in edgesP)
    # spot-check N(1,2,0) at c=+1 against a brute count on the same
    # clamped window (stratum interval AND the ghost floor tmin)
    lo, hi = t_interval(1, 2, 0, +1, V)
    assert hi is not None
    lo = max(lo, tmin(1, +1, V))
    r, M = t_class(1, 2, +1), 4
    brute = sum(1 for t in range(lo, hi) if t % M == r)
    ck("N(1,2,0) c=+1 equals brute AP count", cellsP[(1, 2, 0)] == brute)

    print("== empirical validation on real orbits ==")
    # c=+1: random 60-80 bit starts; every renewal block whose climb
    # start exceeds V and whose image is >= V must land in a live cell
    # with t in the counted class-interval; consecutive such blocks
    # must use live edges.
    import random
    random.seed(20260713)
    blocks_checked = edge_checked = 0
    ok_cell = ok_edge = True
    for trial in range(400):
        n0 = random.getrandbits(random.randint(60, 80)) | 1
        blocks = renewal_blocks(n0, +1, 40)
        prev = None
        for (a, K, ncr, D, m) in blocks:
            if a <= V or m < V:
                prev = None
                continue
            t = (a + 1) >> (K + 1)
            s = min((m // V).bit_length() - 1, 3)
            key = (min(K, KCAP), min(D, DCAP), s)
            if K <= KCAP and D <= DCAP:
                live = key in cellsP
                if live:
                    lo, hi = t_interval(K, D, s, +1, V)
                    lo = max(lo, tmin(K, +1, V))
                    inwin = t >= lo and (hi is None or t < hi)
                    incls = t % (1 << D) == t_class(K, D, +1)
                    ok_cell &= inwin and incls
                else:
                    ok_cell = False
                blocks_checked += 1
                if prev is not None:
                    ok_edge &= (prev, K, D, s) in edgesP
                    edge_checked += 1
                prev = s
            else:
                prev = None
    print(f"c=+1 blocks checked {blocks_checked}, edges checked {edge_checked}")
    ck("c=+1 sampled blocks all in live counted cells (>=10^4)",
       ok_cell and blocks_checked >= 10**4)
    ck("c=+1 sampled consecutive blocks all on live edges", ok_edge)

    # c=-1: the twin and the 17-cycle blocks must be admitted
    ok = True
    for start in (5, 17):
        blocks = renewal_blocks(start, -1, 24)
        prev = None
        for (a, K, ncr, D, m) in blocks:
            t = (a - 1) >> (K + 1)
            s = min((m // 3).bit_length() - 1, 3)
            key = (K, D, s)
            ok &= key in cellsM
            if key in cellsM:
                lo, hi = t_interval(K, D, s, -1, 3)
                lo = max(lo, tmin(K, -1, 3))
                ok &= t >= lo and (hi is None or t < hi)
                ok &= t % (1 << D) == t_class(K, D, -1)
                if prev is not None:
                    ok &= (prev, K, D, s) in edgesM
                prev = s
    ck("c=-1 twin + 17-cycle blocks all in live cells/edges", ok)

    # all-ones anchor equality: n = 2^{K+1} - 1 climbs exactly K at c=+1
    ok = all(climb_run(2**(K + 1) - 1, +1) == K for K in range(1, 41))
    ck("all-ones 2^{K+1}-1 climbs exactly K (K <= 40), attains anchor class", ok)

    # wedge + R2 window shapes on sampled min-anchored windows (c=+1)
    ok_w = ok_r2 = True
    win_checked = 0
    for trial in range(60):
        n0 = random.getrandbits(70) | 1
        blocks = renewal_blocks(n0, +1, 80)
        starts = [b[0] for b in blocks]
        for w in (4, 8, 16):
            for i in range(len(blocks) - w):
                if starts[i] > V and all(starts[i] <= starts[j]
                                         for j in range(i, i + w + 1)):
                    p = sum(b[1] + 1 for b in blocks[i:i + w])
                    e = sum(b[1] + b[3] for b in blocks[i:i + w])
                    ok_w &= 4 * e <= 7 * p - 1
                    # R2: e <= p L + p eps  <=  p L_hi + p eps
                    ok_r2 &= Fraction(e) <= p * (L_hi + epsP)
                    win_checked += 1
    print(f"min-anchored windows checked: {win_checked}")
    ck("wedge 4e <= 7p-1 on all sampled min-anchored windows", ok_w and win_checked > 50)
    ck("R2 e <= p(L+eps) on all sampled min-anchored windows", ok_r2)

    print("== serialize ==")
    out = {
        "V": V, "KCAP": KCAP, "DCAP": DCAP, "WINDOWS": list(WINDOWS),
        "L_lo": [str(L_lo.numerator), str(L_lo.denominator)],
        "L_hi": [str(L_hi.numerator), str(L_hi.denominator)],
        "eps_plus": [str(epsP.numerator), str(epsP.denominator)],
        "cells_p": [[k, d, s, str(n) if n is not None else "inf"]
                    for (k, d, s), n in sorted(cellsP.items())],
        "cells_m": [[k, d, s, str(n) if n is not None else "inf"]
                    for (k, d, s), n in sorted(cellsM.items())],
        "edges_p": sorted(list(edgesP)),
        "edges_m": sorted(list(edgesM)),
    }
    serialize("lp5_tables.json", out)
    print(f"lp5_tables.json written "
          f"({len(cellsP)}+{len(cellsM)} cells, {len(edgesP)}+{len(edgesM)} edges)")

    print(f"\nALL {checks} CHECKS PASS (exit 0)")

if __name__ == "__main__":
    sys.exit(main())
