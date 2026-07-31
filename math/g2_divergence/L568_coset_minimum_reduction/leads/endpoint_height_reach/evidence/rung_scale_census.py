"""Rung-scale read law: mandatory dyadic visits + exhaustive residue census.

Stdlib only, exact integers, no float, no
logarithm call; every dyadic-scale decision is an integer power comparison.
Every printed claim is exit-determining: nonzero exit on any failure.

  W1  Window continuity of the T-map (the mandatory-visit lemma's engine):
      T(n) <= 2n for every n >= 1 with equality only at n = 1 (up-steps
      cannot jump over a dyadic window), and down-steps are exact halvings
      (they cannot either).  Exhaustive to 2*10^6, plus crossing-landing
      checks on whole trajectories.
  W2  Mandatory visits on real trajectories: every dyadic window between a
      trajectory's minimum and its peak is visited, for a battery of seeds
      including the attack's 1445-bit witness N (windows l = 0..1443).
  W3  The rung-scale read law at (19,12), v = 6, EXHAUSTIVE over all 2^19
      residues: for every height-19 point m = 2^19 + R the whole keyhole
      read set is determined by R alone -- reads live at endpoints
      h in [v, A], and on every window untouched by the carry disturbance
      G(R) the read condition coincides with the completion-dip condition
      (the windowed-minimum event of the point's own base).  Census of the
      coset split, the reading fraction, forced-band vs boundary reads.
  W4  The same law on a documented deterministic stride at (27,17)
      (R = 1023 s + 7, s < 2^17), same checks, plus the merged/split sheet
      status computed rather than assumed.
  W5  End-to-end on the witness: N's trajectory visits scale 19 and scale
      27; every such visit's read set computed twice (raw tape reader vs
      the residue formula) and the two agree; counts recorded.

Conventions (zone_ii_statement / orbit_selection_functional, at their
recorded tier-0 standing): D = |2^A - 3^K|, P = ord_D(2), plus-hover anchor
a = D_p^{-1} mod D, twin anchor -a; base of a seed nu is b = [-[D
[nu]_{2^A}]_{2^A}]_D; a v-zero-run closer of a coset is an odd state y with
2^v y < D; the tape of nu is its binary digits; a read at endpoint h
(well-formed only for h >= v) needs tape block 0^v 1 on [h-v, h] AND the
completion state B_h of the point's own base v-bad.
"""

import sys
from array import array
from math import gcd

CHECKS = []
FAILED = []


def check(name, got, want):
    ok = got == want
    CHECKS.append(name)
    if not ok:
        FAILED.append(name)
    print(f"[{'ok ' if ok else 'FAIL'}] {name}: got={got!r} want={want!r}")


def record(name, value):
    print(f"[--- ] {name}: {value!r}")


def T(n):
    return n // 2 if n % 2 == 0 else (3 * n + 1) // 2


def trajectory(n, cap=10 ** 7):
    out = [n]
    while n != 1 and len(out) <= cap:
        n = T(n)
        out.append(n)
    return out


def order_mod2(D):
    x, n = 2 % D, 1
    while x != 1:
        x = (2 * x) % D
        n += 1
    return n


# ------------------------------------------------- W1: window continuity
def w1():
    print("== W1 window continuity of T ==")
    viol = sum(1 for n in range(1, 2 * 10 ** 6 + 1) if T(n) > 2 * n)
    eq = [n for n in range(1, 2 * 10 ** 6 + 1) if T(n) == 2 * n]
    check("W1 T(n) <= 2n exhaustively to 2*10^6, equality only at n=1",
          (viol, eq), (0, [1]))
    check("W1 even steps are exact halvings (structural)",
          all(T(2 * n) == n for n in range(1, 10 ** 4)), True)
    # crossing-landing on whole trajectories: an up-crossing of 2^l lands in
    # [2^l, 2^{l+1}); a down-crossing of 2^{l+1} lands in [2^l, 2^{l+1}).
    seeds = [27, 703, 26623, 2 ** 30 + 1, 3 ** 40]
    bad_up = bad_down = 0
    for s in seeds:
        tr = trajectory(s)
        for x, y in zip(tr, tr[1:]):
            if y > x:                       # up-step
                lo = x.bit_length()         # x < 2^lo <= possible crossing
                if y >= (1 << lo) and y.bit_length() != lo + 1:
                    bad_up += 1
            elif y < x:                     # down-step: exact halving
                if y.bit_length() != x.bit_length() - 1:
                    bad_down += 1
    check("W1 every up-crossing lands inside the crossed window "
          f"({len(seeds)} trajectories)", bad_up, 0)
    check("W1 every down-step drops exactly one window", bad_down, 0)


# ------------------------------------------------- W2: mandatory visits
def w2():
    print("== W2 mandatory dyadic visits on real trajectories ==")
    for s in (27, 703, 26623, 2 ** 30 + 1):
        tr = trajectory(s)
        peak, mn = max(tr), min(tr)
        want = set(range(mn.bit_length() - 1, peak.bit_length() - 1))
        got = {x.bit_length() - 1 for x in tr}
        check(f"W2 seed {s}: every window between min and peak visited",
              want <= got, True)
    N = 32984 + 2 ** 732 + 2 ** 926 + 2 ** 1444
    tr = trajectory(N)
    check("W2 witness N: trajectory length (T-steps to 1)", len(tr) - 1, 6646)
    heights = {x.bit_length() - 1 for x in tr}
    check("W2 witness N: every dyadic window l = 0..1443 visited",
          set(range(0, 1444)) <= heights, True)
    check("W2 witness N: peak window", max(heights), 1444)
    return tr


# ----------------------------------------------------------- rung machinery
def rung_tables(A, K, Dp, v):
    D = abs(2 ** A - 3 ** K)
    P = order_mod2(D)
    a = pow(Dp, -1, D)
    St = array("q", [0] * P)
    x = a
    for j in range(P):
        St[j] = x
        x = (2 * x) % D
    # tau_of[b] = j for plus (b = a 2^j), P + j for twin (b = -a 2^j), else -1
    tau_of = array("q", [-1] * D)
    for j in range(P):
        tau_of[St[j]] = j
    merged = tau_of[(D - a) % D] >= 0
    if not merged:
        for j in range(P):
            tau_of[D - St[j]] = P + j
    bad = bytearray(P)
    badT = bytearray(P)
    for j in range(P):
        s = St[j]
        if s % 2 == 1 and (s << v) < D:
            bad[j] = 1
        sT = D - s
        if sT % 2 == 1 and (sT << v) < D:
            badT[j] = 1
    return D, P, a, St, tau_of, merged, bad, badT


def reads_of_residue(R, A, v, D, P, tau_of, bad, badT):
    """Read set of the height-A point m = 2^A + R, or None if the base is
    outside the plus/twin hover cosets (or a non-unit)."""
    X = (D * R) % (1 << A)
    b = (D - X % D) % D
    if b == 0 or gcd(b, D) != 1:
        return "nonunit", None, None, None
    code = tau_of[b]
    if code < 0:
        return "other", None, None, None
    sheet = "plus" if code < P else "twin"
    tau = code % P
    flags = bad if sheet == "plus" else badT
    reads, dips = [], []
    for h in range(v, A + 1):
        if not flags[(tau - h) % P]:
            continue
        dips.append(h)
        if h < A:
            ok = (R >> h) & 1 == 1 and (R >> (h - v)) % (1 << v) == 0
        else:
            ok = (R >> (A - v)) == 0 if v <= A else False
        if ok:
            reads.append(h)
    return sheet, tau, reads, dips


def clean_equiv_violations(R, A, v, P, St, tau, reads, dips):
    """On windows [h-v, h] untouched by the carry disturbance G(R), the read
    condition must equal the dip condition.  Returns violation count."""
    m_bits = [(R >> j) & 1 for j in range(A)] + [1]
    G = [j for j in range(A + 1)
         if m_bits[j] != (St[(tau - j) % P] & 1)]
    Gset = set(G)
    viol = 0
    for h in range(v, A + 1):
        if any(j in Gset for j in range(h - v, h + 1)):
            continue
        if (h in reads) != (h in dips):
            viol += 1
    return viol


# ------------------------------------------- W3: exhaustive census (19,12)
def w3():
    print("== W3 exhaustive rung-scale census at (19,12), v=6 ==")
    A, K, Dp, v = 19, 12, 13, 6
    D, P, a, St, tau_of, merged, bad, badT = rung_tables(A, K, Dp, v)
    check("W3 (D, P, a)", (D, P, a), (7153, 1705, 2201))
    check("W3 sheets split (-1 not in <2>)", merged, False)
    check("W3 D factors 23 * 311", D, 23 * 311)
    # independent count of plus-coset residues: sum of carry classes
    plus_expect = sum((2 ** A - 1 + St[j]) // D for j in range(P))
    twin_expect = sum((2 ** A - 1 + (D - St[j])) // D for j in range(P))
    counts = {"plus": 0, "twin": 0, "other": 0, "nonunit": 0}
    reading = {"plus": 0, "twin": 0}
    hist = {}
    forced_only = boundary = both = 0
    equiv_viol = 0
    b2201 = 0
    pin_R = None
    for R in range(1 << A):
        sheet, tau, reads, dips = reads_of_residue(
            R, A, v, D, P, tau_of, bad, badT)
        counts[sheet] += 1
        if reads is None:
            continue
        if sheet == "plus" and ((D * R) % (1 << A)) % D == D - 2201:
            b2201 += 1
        if reads:
            reading[sheet] += 1
            nb = len(reads)
            hist[nb] = hist.get(nb, 0) + 1
            hasf = any(h < A for h in reads)
            hasb = any(h == A for h in reads)
            if hasf and hasb:
                both += 1
            elif hasf:
                forced_only += 1
            else:
                boundary += 1
        if reads != dips:
            equiv_viol += clean_equiv_violations(
                R, A, v, P, St, tau, reads, dips)
        if R == 32984:
            pin_R = reads
    check("W3 coset partition covers all residues",
          sum(counts.values()), 1 << A)
    check("W3 census counts", counts,
          {"plus": 124962, "twin": 124982, "other": 249936,
           "nonunit": 24408})
    check("W3 plus count equals the carry-class sum", counts["plus"],
          plus_expect)
    check("W3 twin count equals the carry-class sum", counts["twin"],
          twin_expect)
    check("W3 exactly 73 residues carry the base 2201", b2201, 73)
    check("W3 R = 32984 reads exactly {h=15}", pin_R, [15])
    check("W3 clean-window read<=>dip equivalence violations", equiv_viol, 0)
    check("W3 reading points (>=1 read)", reading,
          {"plus": 7955, "twin": 6636})
    check("W3 read-multiplicity histogram",
          dict(sorted(hist.items())), {1: 14588, 2: 3})
    check("W3 forced-band only / boundary(h=A) only / both",
          (forced_only, boundary, both), (12627, 1962, 2))
    return counts, reading


# --------------------------------------------- W4: strided census (27,17)
def w4():
    print("== W4 strided rung-scale census at (27,17), v=6 ==")
    A, K, Dp, v = 27, 17, 7153, 6
    D, P, _a, St, tau_of, merged, bad, badT = rung_tables(A, K, Dp, v)
    check("W4 (D, P)", (D, P), (5077565, 1001140))
    check("W4 D factors 5 * 71 * 14303", D, 5 * 71 * 14303)
    check("W4 sheets split at this conductor too", merged, False)
    ncl = sum(bad)
    check("W4 v=6 closers in the plus hover coset", ncl, 7826)
    counts = {"plus": 0, "twin": 0, "other": 0, "nonunit": 0}
    reading = {"plus": 0, "twin": 0}
    equiv_viol = 0
    samples = 1 << 17
    for s in range(samples):
        R = 1023 * s + 7
        sheet, tau, reads, dips = reads_of_residue(
            R, A, v, D, P, tau_of, bad, badT)
        counts[sheet] += 1
        if reads is None:
            continue
        if reads:
            reading[sheet] += 1
        if reads != dips:
            equiv_viol += clean_equiv_violations(
                R, A, v, P, St, tau, reads, dips)
    check("W4 stride covers the claimed sample count",
          sum(counts.values()), samples)
    check("W4 clean-window read<=>dip equivalence violations", equiv_viol, 0)
    check("W4 census counts (of 131072 sampled residues)", counts,
          {"plus": 25661, "twin": 25973, "other": 51740,
           "nonunit": 27698})
    check("W4 reading points (>=1 read)", reading,
          {"plus": 3310, "twin": 3410})
    return counts, reading


# ------------------------------------------------- W5: witness end-to-end
def raw_reads(m, A, v, D, P, tau_of, bad, badT):
    """Read set from the raw tape of m (no residue reduction)."""
    X = (D * (m % (1 << A))) % (1 << A)
    b = (D - X % D) % D
    if b == 0 or gcd(b, D) != 1:
        return None
    code = tau_of[b]
    if code < 0:
        return None
    sheet = "plus" if code < P else "twin"
    tau = code % P
    flags = bad if sheet == "plus" else badT
    out = []
    for h in range(v, A + 1):
        if not flags[(tau - h) % P]:
            continue
        if (m >> h) & 1 == 1 and (m >> (h - v)) % (1 << v) == 0:
            out.append(h)
    return out


def w5(tr):
    print("== W5 witness N end-to-end at both rungs ==")
    for (A, K, Dp, v) in [(19, 12, 13, 6), (27, 17, 7153, 6)]:
        D, P, _a, St, tau_of, _merged, bad, badT = rung_tables(A, K, Dp, v)
        pts = [x for x in tr if x.bit_length() == A + 1]
        check(f"W5 ({A},{K}) the trajectory visits scale {A} "
              f"(mandatory-visit corollary)", len(pts) >= 1, True)
        check(f"W5 ({A},{K}) number of scale-{A} visits", len(pts),
              {19: 1, 27: 9}[A])
        agree = True
        n_reading = 0
        first_reads = None
        for m in pts:
            rr = raw_reads(m, A, v, D, P, tau_of, bad, badT)
            sheet, _tau, fr, _ = reads_of_residue(
                m % (1 << A), A, v, D, P, tau_of, bad, badT)
            if rr != (fr if fr is not None else None):
                agree = False
            if rr:
                n_reading += 1
            if first_reads is None:
                first_reads = (m % (1 << A), sheet, rr)
        check(f"W5 ({A},{K}) raw reader == residue formula on every visit",
              agree, True)
        check(f"W5 ({A},{K}) visits reading >=1 closer", n_reading, 1)
        record(f"W5 ({A},{K}) first visit (residue, sheet, reads)",
               first_reads)


def main():
    w1()
    tr = w2()
    w3()
    w4()
    w5(tr)
    status = "PASS" if not FAILED else "FAIL"
    print(f"\nRUNG-SCALE CENSUS: {status} checks={len(CHECKS)} "
          f"failed={FAILED if FAILED else 'none'}")
    return 1 if FAILED else 0


if __name__ == "__main__":
    sys.exit(main())
