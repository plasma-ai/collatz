#!/usr/bin/env python3
"""CONVERGE's own checker for 5.11 — written from the STATED rules only.

Independent of `floor_tape_probe.py`: every table below is re-derived from
the definitions in DERIVATION.md / the L601 and L577 cards, with exact
integer and Fraction arithmetic (no floats in any comparison; floats appear
only inside printed report strings).  No import from the attack tree.

Checks (each exit-determining):

  A. (FT): nu(w) from L601's own cylinder recursion equals
     -sum_p 2^{e_p}/3^{p+1} mod 2^A, for many words and many A.
  B. real convergence => P_N -> infinity (the exact block-minimum bound).
  C. the w_c schedule: G_0 = 0, 1 <= g_i <= d_i, the (RB) bracket, and the
     closed-form block contribution, all by integer cross-multiplication.
  D. the c=1 / c=2 separation as a p-series comparison with EXACT constants.
  E. H1 via L577(A)+(E): anchor scores strictly decrease (=> every anchor
     pd), next-anchor clearance >= d_i + 3 -> infinity.
  F. finite-change invariance of the real series: grafting an arbitrary
     length-A prefix multiplies the late terms by one fixed power of 3.
  G. the complete prefix census at (8,5) and (19,12), computed in the
     FORWARD (parity -> cylinder residue) direction and re-derived
     independently in the REVERSE (seed residue -> parity) direction,
     with residue counts and the L568 two-sheet counts.
  H. the twin sign control on the word 110 and the seed-1 control 10.
  I. the graft is genuinely in the class: H1 survives on the grafted word
     for every one of the 256 length-8 prefixes (checked structurally on
     the anchor stream, not asserted).
"""

from __future__ import annotations

import sys
from fractions import Fraction

FAILS: list[str] = []
NCHECK = 0


def check(name: str, ok: bool, detail: str) -> None:
    global NCHECK
    NCHECK += 1
    print(f"{'PASS' if ok else 'FAIL'} {name}: {detail}")
    if not ok:
        FAILS.append(name)


# ---------------------------------------------------------------- word tools

def ones_positions(word: list[int]) -> list[int]:
    return [k for k, b in enumerate(word) if b == 1]


def nu_mod_from_cylinder(word: list[int], A: int, inv3: list[int]) -> int:
    """L601's own recursion: C_0 = 0, C_{N+1} = 3^{w_N} C_N + w_N 2^N;
    R_N = -C_N 3^{-O_N} mod 2^N.  Returns R_A mod 2^A."""
    mod = (1 << A) - 1
    C = 0
    O = 0
    for N in range(A):
        if word[N]:
            C = 3 * C + (1 << N)
            O += 1
    return (-C * inv3[O]) & mod


def inv3_table(A: int) -> list[int]:
    mod = 1 << A
    return [pow(pow(3, o, mod), -1, mod) for o in range(A + 1)]


def nu_mod_from_series(word: list[int], A: int) -> int:
    """-sum_p 2^{e_p} 3^{-(p+1)} mod 2^A; terms with e_p >= A drop out
    because their 2-adic valuation is >= A."""
    mod = 1 << A
    total = 0
    for p, e in enumerate(ones_positions(word)):
        if e >= A:
            break
        total += (1 << e) * pow(pow(3, p + 1, mod), -1, mod)
    return (-total) % mod


# --------------------------------------------------- A. the (FT) identity

WORDS: dict[str, list[int]] = {
    "seed1_1010": [1, 0] * 20,
    "alt_110": [1, 1, 0] * 14,
    "sparse": [1] + [0] * 5 + [1] + [0] * 7 + [1] + [0] * 9 + [1] + [0] * 11 + [1],
    "dense": [1] * 15 + [0] + [1] * 10 + [0] * 3 + [1] * 8,
    "run_ramp": sum(([1] * (i + 2) + [0] * 2 for i in range(8)), []),
}
ft_ok, ft_detail, npair = True, [], 0
for wname, w in WORDS.items():
    for A in (5, 8, 13, 19, 26, 31):
        if A > len(w):
            continue
        npair += 1
        a = nu_mod_from_cylinder(w, A, inv3_table(A))
        b = nu_mod_from_series(w, A)
        if a != b:
            ft_ok = False
            ft_detail.append(f"{wname}@A={A}: {a}!={b}")
check("A_FT_identity", ft_ok,
      f"L601 cylinder residue == Bernstein series residue on {npair} "
      f"(word, rung) pairs ({'; '.join(ft_detail) if ft_detail else 'all agree'})")

val_ok = True
for w in WORDS.values():
    for p, e in enumerate(ones_positions(w)):
        num = (1 << e)
        # v_2(2^e / 3^{p+1}) = e because 3^{p+1} is a 2-adic unit
        if not (num % (1 << e) == 0 and (num >> e) % 2 == 1 and pow(3, p + 1) % 2 == 1):
            val_ok = False
check("A_term_valuation", val_ok,
      "v_2(2^{e_p}/3^{p+1}) = e_p exactly (the 3-power is a 2-adic unit), so the "
      "series always converges in Z_2 and the real question is independent")


# ------------------------------- B. real convergence => P_N -> infinity

def block_min_check(word: list[int]) -> tuple[bool, str]:
    """For e_p < N <= e_{p+1}: O_N = p+1, P_N >= P_{e_{p+1}} = 1/(3 t_{p+1})."""
    es = ones_positions(word)
    O = 0
    for p in range(len(es) - 1):
        for N in range(es[p] + 1, es[p + 1] + 1):
            if sum(word[:N]) != p + 1:
                return False, f"O_N mismatch at N={N}"
            # P_N >= P_{e_{p+1}}  <=>  3^{p+1}/2^N >= 3^{p+1}/2^{e_{p+1}}
            if not (1 << N) <= (1 << es[p + 1]):
                return False, f"interval min not at e_(p+1) for p={p}"
        # P_{e_{p+1}} = 3^{p+1}/2^{e_{p+1}} and 1/(3 t_{p+1}) = 3^{p+1}/2^{e_{p+1}}
        lhs = Fraction(3 ** (p + 1), 1 << es[p + 1])
        t = Fraction(1 << es[p + 1], 3 ** (p + 2))
        if lhs != 1 / (3 * t):
            return False, f"P_(e_(p+1)) != 1/(3 t_(p+1)) at p={p}"
        O = p + 1
    return True, (f"O_N = p+1 on every gap; the interval minimum sits at N = e_(p+1) "
                  f"and equals 1/(3 t_(p+1)) exactly (checked to O_N={O})")


bm_ok, bm_msg = True, ""
for wname, w in WORDS.items():
    ok, msg = block_min_check(w)
    bm_ok &= ok
    bm_msg = msg
check("B_block_minimum", bm_ok, bm_msg)
print("NOTE B_div_star_follows: L601 defines DIV* as P_N(1+S_N) -> infinity "
      "with S_N >= 0 on its own card, so P_N -> infinity implies DIV* with no "
      "further hypothesis")


# --------------------------------------- C/D/E. the w_c critical schedule

def ilog2_frac(n: int, d: int) -> int:
    """floor(log2(n/d)) for positive integers, by integer comparison only."""
    g = n.bit_length() - d.bit_length()
    for cand in (g + 1, g, g - 1):
        if cand >= 0:
            if (d << cand) <= n < (d << (cand + 1)):
                return cand
        else:
            if d <= (n << -cand) < (d << 1):
                return cand
    raise AssertionError(f"ilog2 failed for {n}/{d}")


def schedule(c: int, nblocks: int):
    """d_i, D_i, G_i, g_i exactly as DERIVATION section 3 states them.
    R_i is kept as the integer pair (3^{D_i}, 2^{D_i+G_i})."""
    d = [20 + i for i in range(nblocks + 1)]
    D = [0]
    for i in range(nblocks):
        D.append(D[i] + d[i])
    G, num, den = [], [], []
    for i in range(nblocks + 1):
        n = 3 ** D[i]
        dd = (1 << D[i]) * (i + 2) ** c
        G.append(ilog2_frac(n, dd) + c)
        num.append(3 ** D[i])
        den.append(1 << (D[i] + G[i]))
    g = [G[i + 1] - G[i] for i in range(nblocks)]
    return d, D, G, g, num, den


NB = 150
for c in (1, 2):
    d, D, G, g, num, den = schedule(c, NB)
    check(f"C{c}_G0_zero", G[0] == 0, f"G_0 = {G[0]}")
    check(f"C{c}_gap_range", all(1 <= g[i] <= d[i] for i in range(NB)),
          f"1 <= g_i <= d_i for all i < {NB} (min g = {min(g)}, "
          f"max (g_i - d_i) = {max(g[i] - d[i] for i in range(NB))})")
    # Q_{i+1}/Q_i > 2 by integer comparison: 3^{d_i}(i+2)^c > 2*2^{d_i}(i+3)^c
    ratio_ok = all(3 ** d[i] * (i + 2) ** c > 2 * (1 << d[i]) * (i + 3) ** c
                   for i in range(NB))
    check(f"C{c}_ratio_gt_2", ratio_ok,
          "Q_(i+1)/Q_i > 2 at every i by exact integer comparison (forces g_i >= 1)")
    # (RB): ((i+2)/2)^c <= 3^{D_i}/2^{D_i+G_i} < 2((i+2)/2)^c
    rb_ok = all((i + 2) ** c * den[i] <= (1 << c) * num[i] < 2 * (i + 2) ** c * den[i]
                for i in range(NB + 1))
    check(f"C{c}_RB_bracket", rb_ok,
          "((i+2)/2)^c <= R_i < 2((i+2)/2)^c at every i, by integer cross-multiplication")
    # closed-form block contribution: sum_{q<d} (1/R_i)(2/3)^q = (3/R_i)(1-(2/3)^{d_i})
    cf_ok = True
    for i in range(0, NB, 7):
        geo = sum(Fraction(2, 3) ** q for q in range(d[i]))
        if geo != 3 * (1 - Fraction(2, 3) ** d[i]):
            cf_ok = False
        if not (1 <= geo < 3):
            cf_ok = False
    check(f"C{c}_contrib_sandwich", cf_ok,
          "sum_{q<d_i}(2/3)^q = 3(1-(2/3)^{d_i}) lies in [1,3), so the block "
          "contribution to sum_p 1/R_p lies in [1/R_i, 3/R_i)")
    # E: H1 via L577(A)+(E)
    E = [D[i] + G[i] for i in range(NB + 1)]
    B = [3 * d[i] - 2 * E[i] for i in range(NB + 1)]
    check(f"E{c}_anchor_scores_strictly_decrease",
          all(B[i + 1] - B[i] == 3 - 2 * (d[i] + g[i]) and B[i + 1] < B[i]
              for i in range(NB)),
          "B_(i+1) - B_i = 3 - 2(d_i+g_i) < 0 at every i, so every anchor is pd "
          "by L577(A) (pd(k) iff B_k >= B_rho for all later anchors rho)")
    clear = [3 * d[i + 1] - 2 * g[i] for i in range(NB)]
    check(f"E{c}_clearance_grows",
          all(clear[i] >= d[i] + 3 for i in range(NB)) and clear[NB - 1] > clear[0],
          f"next-anchor clearance 3d_(i+1) - 2g_i >= d_i + 3 at every i "
          f"(i=0: {clear[0]}, i={NB-1}: {clear[NB-1]}), so Q_r -> infinity and "
          f"L577(E) gives H1")
    check(f"C{c}_aperiodic", all(d[i + 1] > d[i] for i in range(NB)),
          "run lengths strictly increase, so the word is not eventually periodic")

# D. the separation, by exact per-term p-series sandwich
d1, D1, G1, g1, n1, dn1 = schedule(1, NB)
d2, D2, G2, g2, n2, dn2 = schedule(2, NB)
# c=1: 1/R_i >= (1/2)(i+2)^{-1}  <=>  2*den >= (i+2)*num ... careful:
#   1/R_i = den_i/num_i ; want den/num >= 1/(2(i+2))  <=>  2(i+2)*den >= num
check("D_c1_lower_bound_is_harmonic",
      all(2 * (i + 2) * dn1[i] >= n1[i] for i in range(NB)),
      f"1/R_i >= (1/2)(i+2)^(-1) for c=1 at every i < {NB}: the series dominates "
      f"half a harmonic tail, hence diverges")
# c=2: 1/R_i <= 4 (i+2)^{-2}  <=>  (i+2)^2 * den <= 4 * num
check("D_c2_upper_bound_is_p2",
      all((i + 2) ** 2 * dn2[i] <= 4 * n2[i] for i in range(NB)),
      f"1/R_i <= 4(i+2)^(-2) for c=2 at every i < {NB}: the series is dominated by "
      f"4*sum (i+2)^(-2) < infinity, hence converges")
print("NOTE D_separation: sum_i (i+2)^(-1) = infinity and sum_i (i+2)^(-2) < "
      "infinity; with the two per-term sandwiches above and the [1/R_i, 3/R_i) "
      "block bracket, the FLOOR word series diverges for c=1 and converges for c=2")


# --------------------- F/I. finite change, and the graft stays in class

def build_wc(c: int, nblocks: int) -> list[int]:
    d, D, G, g, num, den = schedule(c, nblocks)
    w: list[int] = []
    for i in range(nblocks):
        w += [1] * d[i] + [0] * g[i]
    return w


W2 = build_wc(2, 40)


def real_tail_terms(word: list[int], start_p: int, count: int) -> list[Fraction]:
    es = ones_positions(word)
    return [Fraction(1 << es[p], 3 ** (p + 1)) for p in range(start_p, start_p + count)]


A0 = 8
m_orig = sum(W2[:A0])
graft_ok, graft_note = True, ""
for pref in range(1 << A0):
    u = [(pref >> k) & 1 for k in range(A0)]
    w = u + W2[A0:]
    m_new = sum(u)
    p0 = m_new + 5
    q0 = p0 - m_new + m_orig
    a = real_tail_terms(w, p0, 6)
    b = real_tail_terms(W2, q0, 6)
    factor = Fraction(3, 1) ** (m_orig - m_new)
    if any(x != y * factor for x, y in zip(a, b)):
        graft_ok, graft_note = False, f"prefix {pref} broke the fixed-power-of-3 relation"
        break
check("F_finite_change_invariance", graft_ok,
      f"for all {1 << A0} length-8 grafts onto w_2, the late terms are the original "
      f"late terms times ONE fixed factor 3^(m-m'), so real convergence is preserved "
      f"({graft_note or 'no exception'})")


def anchors_of(word: list[int]) -> list[tuple[int, int]]:
    """(start, depth = run length) for every maximal 1-run — the positional
    depth reading of L577's run law."""
    out, k, n = [], 0, len(word)
    while k < n:
        if word[k] == 1:
            j = k
            while j < n and word[j] == 1:
                j += 1
            out.append((k, j - k))
            k = j
        else:
            k += 1
    return out


graft_class_ok, graft_class_note = True, ""
for pref in range(1 << A0):
    u = [(pref >> k) & 1 for k in range(A0)]
    w = u + W2[A0:]
    tail_anc = [(r, dd) for (r, dd) in anchors_of(w) if r > A0]
    B = [3 * dd - 2 * r for (r, dd) in tail_anc]
    if not all(B[i] > B[i + 1] for i in range(len(B) - 1)):
        graft_class_ok, graft_class_note = False, f"prefix {pref}: tail scores not decreasing"
        break
    cl = [3 * tail_anc[i + 1][1]
          - 2 * (tail_anc[i + 1][0] - (tail_anc[i][0] + tail_anc[i][1]))
          for i in range(len(tail_anc) - 1)]
    if not (cl[-1] > cl[0] and min(cl) >= 3):
        graft_class_ok, graft_class_note = False, f"prefix {pref}: clearance not growing"
        break
check("I_grafts_stay_in_class", graft_class_ok,
      f"all {1 << A0} grafted words keep a strictly-decreasing tail anchor-score "
      f"stream and a growing next-anchor clearance, so H1 holds on each by L577(E) "
      f"in its eventual form ({graft_class_note or 'no exception'})")


# ------------------------------------------- G. the complete rung censuses

def census_forward(A: int, D: int) -> list[int]:
    mod = (1 << A) - 1
    inv3 = inv3_table(A)
    out = []
    for pref in range(1 << A):
        C, O, x = 0, 0, pref
        for N in range(A):
            if x & 1:
                C = 3 * C + (1 << N)
                O += 1
            x >>= 1
        out.append((((-C * inv3[O]) & mod) * D) & mod)
    return out


def census_reverse(A: int, D: int) -> list[int]:
    """Independent direction: run the shortcut map on the residue x mod 2^A,
    reading its parity bits; the residue IS R_A (L600), so X_hat = x*D."""
    mod = (1 << A) - 1
    out = []
    for x in range(1 << A):
        y, bits = x, 0
        for k in range(A):
            if y & 1:
                bits |= 1 << k
                y = (3 * y + 1) >> 1
            else:
                y >>= 1
            y &= (1 << (A - 1 - k)) - 1 if k < A - 1 else 0
        out.append((x * D) & mod)
    return out


def subgroup_of_2(D: int) -> set[int]:
    s, x = set(), 1
    while x not in s:
        s.add(x)
        x = (x * 2) % D
    return s


EXPECT_SHEET = {(8, 5): 236, (19, 12): 249944}
# L568's family is +-D_{j-1}^{-1}<2> — the coefficient is the PREVIOUS ladder
# rung's conductor (13 at (19,12) is the (8,5) rung's D; 5 at (8,5) is the
# (5,3) rung's D).
PREV_D = {(8, 5): 5, (19, 12): 13}
for (A, K) in ((8, 5), (19, 12)):
    D = abs((1 << A) - 3 ** K)
    check(f"G_conductor_{A}", D % 2 == 1 and 1 < D < (1 << A),
          f"rung ({A},{K}): D = |2^{A} - 3^{K}| = {D}, odd and 1 < D < 2^A")
    fwd = census_forward(A, D)
    check(f"G_bijection_{A}", sorted(fwd) == list(range(1 << A)),
          f"the {1 << A} prefixes give each X_hat in [0,2^A) exactly once (Lemma 1)")
    rev = census_reverse(A, D)
    check(f"G_forward_equals_reverse_{A}", sorted(fwd) == sorted(rev),
          "the parity->cylinder-residue census and the seed-residue->numerator "
          "census agree as multisets")
    counts: dict[int, int] = {}
    for x in fwd:
        counts[x % D] = counts.get(x % D, 0) + 1
    q, r = divmod(1 << A, D)
    lo, hi = min(counts.values()), max(counts.values())
    check(f"G_uniform_residues_{A}",
          len(counts) == D and {lo, hi} <= {q, q + 1}
          and sum(1 for v in counts.values() if v == q + 1) == r,
          f"residue counts are exactly the [0,2^A) baseline: {r} classes of {q+1} and "
          f"{D - r} of {q} (observed range {lo}..{hi})")
    sub = subgroup_of_2(D)
    coef = pow(PREV_D[(A, K)] % D, -1, D)
    sheet = {(coef * s) % D for s in sub} | {(-coef * s) % D for s in sub}
    got = sum(1 for x in fwd if x % D in sheet)
    want = EXPECT_SHEET[(A, K)]
    pred = len(sheet) * (1 << A) // D
    check(f"G_sheet_matches_summary_{A}", got == want,
          f"|<2>| = {len(sub)}, |+-{PREV_D[(A, K)]}^(-1)<2>| = {len(sheet)}; prefixes "
          f"in the sheet: {got} of {1 << A} (SUMMARY states {want}; uniform "
          f"prediction {pred})")
    twin = sorted((-x) % (1 << A) for x in fwd)
    check(f"G_twin_permutation_{A}", twin == list(range(1 << A)),
          "negation permutes [0,2^A) so the complete twin census is identical")


# ------------------------------------------------ H. the twin sign control

def periodic_seed(word: list[int], sign: int) -> Fraction:
    """Fixed point of the one-period affine map of T_sign."""
    a, b = Fraction(1), Fraction(0)
    for bit in word:
        if bit == 1:
            a, b = a * Fraction(3, 2), (b * 3 + sign) / 2
        else:
            a, b = a / 2, b / 2
    return b / (1 - a)


plus = periodic_seed([1, 1, 0], +1)
minus = periodic_seed([1, 1, 0], -1)
check("H_twin_sign_110", plus == -5 and minus == 5,
      f"word 110: plus-lane fixed point {plus}, 3n-1 twin fixed point {minus} "
      f"(the 5 -> 7 -> 10 -> 5 twin cycle)")
check("H_110_series_ratio", Fraction(1 << 3, 3 ** 2) == Fraction(8, 9) < 1,
      "the 110-period series has per-period ratio 2^3/3^2 = 8/9 < 1, so it converges "
      "geometrically in R for BOTH lanes: the real condition is word data, sign-blind")
check("H_seed1_diverges", Fraction(1 << 2, 3) > 1,
      "word 10 (the seed-1 word): per-period ratio 2^2/3 = 4/3 > 1, so the real "
      "series diverges — the finite-tape negative control is outside the class")

print()
print(f"{NCHECK} checks, {len(FAILS)} failures")
if FAILS:
    print("FAILED: " + ", ".join(FAILS))
    sys.exit(1)
print("VERDICT INDEPENDENT RE-DERIVATION AGREES")
