#!/usr/bin/env python3
"""Evidence for L205 (Terras certificate family).

Map: shortcut T_{q,c}(n) = n/2 (n even), (q n + c)/2 (n odd);
committed instance (q, c) = (3, +1), twin (3, -1). Exact integer and
Fraction arithmetic in every verdict path; no floats, no logarithms
evaluated anywhere (log2 comparisons are integer power comparisons).

What this checks:

1. Word machinery (vendored re-derivation of the window calculus;
   see note below): the word<->class bijection at sampled K for all
   six (q, c) in {3, 5, 9} x {+-1}, the window identity
   x_K 2^K = q^o x_0 + c_w on members ~2^180, and sign(c_w) = c.
2. The certificate family rebuilt from scratch at K = 1..12,
   (3, +1): every class decided by the squared big-integer
   inequality (3^o x + c_w)^2 <= 2^K 3^{o*} x^2 at its binding
   member >= n0_3(K) = 2^(2K+6) -- NO admitted class needs a raise
   of n0 -- the exceptional count matches the binomial budget
   formula exactly, every class satisfies the window-constant bound
   |c_w| <= q^o 2^(K-o) (the forcing slack's input), and every
   admitted class satisfies T^K(x) < x at the binding member (the
   constructive Terras ingredient).
3. Twin identity (SIGMA leg): certificates rebuilt at (3, -1) have
   IDENTICAL exceptional word sets (H is o-defined), and every
   admitted twin class passes both the limit decision
   3^{2o} <= 2^K 3^{o*} and the finite check at its binding member.
4. Budget tables to K = 64 for q in {3, 5, 9}: o*_q(K) certified by
   the two-sided integer witness, delta sign (3^{o*} < 2^K), and
   the pinned exact values -- eps_3(12) = 397/2048, eps_3(64) =
   302210786238405829/2^64, the wobble eps_3(2) = 1/4 < eps_3(3) =
   1/2, eps_5(12) = 1255/2048, eps_5(48) =
   118759443140415/140737488355328, eps_9(12) = 3797/4096. Table
   written to output/terras_budgets.md (full runs only; courtesy
   snapshot, zero evidentiary weight).
5. Bar exhibit at members ~2^186: the anchor family
   2^t (2w + 1) - 1 carries word 1^K (one class mod 2^K, share
   2^-K), o = K > o*_3(K); general-q anchors at q in {5, 9} on the
   class -(q - 2)^{-1} mod 2^K; both jump words 0^K and 0^(K-1)1
   admitted for K >= 2 with exact decrease; the K = 1 note
   (o*_3(1) = 0, word (1) heavy); and the (C1)-refutation signs
   K(L_3 - 1) > 0 > -delta_3(K) by integer power comparison.
6. Forcing: the p*_3(8) display bracket
   [615915520/77288201481, 615956480/77288111369] certified against
   rational enclosures of log2 3 obtained by integer power
   comparison at convergent scales (p* is monotone decreasing in
   log2 3); and the telescoped endpoint inequality replayed exactly
   (squared form, no logarithms) on an explicit 40-block orbit
   segment at K = 6.
7. K1 leg: the walk minorants (5^13 > 2^30 => descent implies
   30 o - 13 j <= -1; 9^12 > 2^38 => 19 o - 6 j <= -1) checked as
   implications over an exhaustive (o, j) window; both
   supermartingale certificates as cleared-denominator big-integer
   inequalities (u = 983/1000: 983^30 + 1000^30 <=
   2 * 1000^17 * 983^13; u = 459/500: 459^19 + 500^19 <=
   2 * 500^13 * 459^6); the certified caps (1 + u^18)/2 < 87/100
   and (1 + u^14)/2 < 2/3; the exact descent DP with pinned values
   D_12 = 193/256, D_24 = 6601963/8388608 at q = 5 and
   D_12 = 1935/2048 at q = 3, monotone, all under the caps; and the
   q = 3 control -- no admissible u on the exhaustive grid i/2000.
   DP table written to output/k1_q5.md (full runs only).
8. Certificates emitted to output/certs/terras_q3_c1_K{1..12}.json
   (full mode; regenerated artifacts, zero evidentiary weight).

Vendored re-derivation note: the parity-word/window calculus
(word_of, orbit, window_affine, class_of_word) is re-derived here
from its definitions, self-contained; it follows the shared word
calculus of the wallb evidence corpus and is verified in-file
(check 1) before anything consumes it.

Runtime: --quick ~1 s; full (default) ~4 s.
"""

from __future__ import annotations

import json
import os
import sys
from fractions import Fraction
from typing import Any

from tools import Checker, evidence_parser

# ----------------------------------------------------------------------
# Vendored word calculus (re-derived; verified in-file before use).
# ----------------------------------------------------------------------


def step(x: Any, q: Any = 3, c: Any = 1) -> Any:
    """Compute step."""
    return x // 2 if x % 2 == 0 else (q * x + c) // 2


def word_of(x: Any, k: Any, q: Any = 3, c: Any = 1) -> Any:
    """Compute word of."""
    w = []
    for _ in range(k):
        w.append(x % 2)
        x = step(x, q, c)
    return tuple(w)


def orbit(x: Any, k: Any, q: Any = 3, c: Any = 1) -> Any:
    """Compute orbit."""
    xs = [x]
    for _ in range(k):
        x = step(x, q, c)
        xs.append(x)
    return xs


def window_affine(w: Any, q: Any = 3, c: Any = 1) -> Any:
    """(o, c_w) with x_k 2^k = q^o x_0 + c_w on the word's class."""
    o, cw = 0, 0
    for i, letter in enumerate(w):
        if letter == 1:
            o, cw = o + 1, q * cw + c * 2**i
    return o, cw


def bijection_ok(k: Any, q: Any, c: Any) -> Any:
    """Compute bijection ok."""
    seen = set()
    base = 2 ** (k + 6) * 2**k
    for a in range(2**k):
        w = word_of(a + base, k, q, c)
        if w in seen:
            return False
        seen.add(w)
    return len(seen) == 2**k


def window_identity_ok(samples: Any, k: Any, q: Any, c: Any) -> Any:
    """Compute window identity ok."""
    for x0 in samples:
        xs = orbit(x0, k, q, c)
        w = word_of(x0, k, q, c)
        o, cw = window_affine(w, q, c)
        if xs[k] * 2**k != q**o * x0 + cw:
            return False
        if not (cw >= 0 if c == 1 else cw <= 0):
            return False
    return True


# ----------------------------------------------------------------------
# The certificate family.
# ----------------------------------------------------------------------


def o_star(q: Any, K: Any) -> Any:
    """Compute o star."""
    o = 0
    while o + 1 <= K and q ** (o + 1) < 2**K:
        o += 1
    if not (q**o < 2**K and (o == K or q ** (o + 1) >= 2**K)):
        raise AssertionError(
            'check failed: q ** o < 2 ** K and (o == K or q ** (o + 1) >= 2 ** K)'
        )
    return o


def binom(n: Any, k: Any) -> Any:
    """Compute binom."""
    if k < 0 or k > n:
        return 0
    r = 1
    for i in range(k):
        r = r * (n - i) // (i + 1)
    return r


def eps_budget(q: Any, K: Any) -> Any:
    """Compute eps budget."""
    os_ = o_star(q, K)
    return Fraction(sum(binom(K, j) for j in range(os_ + 1, K + 1)), 2**K)


def class_decision(K: Any, a: Any, q: Any, c: Any, n0: Any) -> Any:
    """Exact per-class verdict at window K for the class a mod 2^K, decided at the first member > n0 (the binding member: ratio decreasing in x at c = +1; limit decision covers c = -1)."""
    x = a + 2**K * ((n0 - a) // 2**K + 1)
    w = word_of(x, K, q, c)
    o, cw = window_affine(w, q, c)
    if abs(cw) > q**o * 2 ** (K - o):
        return None  # window-constant bound (the forcing slack input)
    os_ = o_star(q, K)
    lhs = (q**o * x + cw) ** 2
    rhs = 2**K * q**os_ * x**2
    exceptional = o > os_
    if not exceptional:
        if c == -1 and q ** (2 * o) > 2**K * q**os_:
            return None  # limit decision fails: REFUSED
        if lhs > rhs:
            return None  # finite check fails: REFUSED
        # constructive Terras ingredient: genuine below-start descent.
        if not q**o * x + cw < 2**K * x:
            return None
    return {
        'class': a,
        'word': ''.join(map(str, w)),
        'o': o,
        'c_w': cw,
        'verdict': 'EXCEPTIONAL' if exceptional else 'VALID-DECREASE',
        'check_x': x,
        'lhs': lhs,
        'rhs': rhs,
    }


def build_certificate(K: Any, q: Any, c: Any) -> Any:
    """Full per-class certificate at n0 = 2^(2K+6); returns None if any admitted class is refused (i.e.

    n0 would need a raise -- the row claims it never does).
    """
    n0 = 2 ** (2 * K + 6)
    rows = []
    for a in range(2**K):
        r = class_decision(K, a, q, c, n0)
        if r is None:
            return None
        rows.append(r)
    n_exc = sum(1 for r in rows if r['verdict'] == 'EXCEPTIONAL')
    if Fraction(n_exc, 2**K) != eps_budget(q, K):
        return None
    return {
        'q': q,
        'c': c,
        'K': K,
        'o_star': o_star(q, K),
        'n0': n0,
        'delta_sym': f'(K - o_star*log2({q}))/2',
        'eps_num': n_exc,
        'eps_den': 2**K,
        'classes': rows,
    }


def twin_identity_ok(K: Any) -> Any:
    """SIGMA leg arithmetic: identical exceptional word sets both signs, twin admitted classes pass the limit decision."""
    plus = build_certificate(K, 3, 1)
    minus = build_certificate(K, 3, -1)
    if plus is None or minus is None:
        return False
    e1 = {r['word'] for r in plus['classes'] if r['verdict'] == 'EXCEPTIONAL'}
    e2 = {r['word'] for r in minus['classes'] if r['verdict'] == 'EXCEPTIONAL'}
    return e1 == e2 and len(e1) == plus['eps_num']


# ----------------------------------------------------------------------
# Bar exhibit.
# ----------------------------------------------------------------------


def anchor_exhibit_ok(K: Any, q: Any) -> Any:
    """Anchor family in the heavy class 1^K at members ~2^186; at q = 3 the class is 2^K - 1; general q: -(q-2)^{-1} mod 2^K."""
    ones = tuple([1] * K)
    os_ = o_star(q, K)
    if not os_ < K:  # 1^K is heavy: o = K > o*
        return False
    inv = pow(q - 2, -1, 2**K)
    anchor_cls = (-inv) % 2**K
    if q == 3 and anchor_cls != 2**K - 1:
        return False
    maxbits = 0
    for t in (K + 6, 96, 186):
        for w in (0, 5, 2**40 + 3):
            if q == 3:
                x0 = 2**t * (2 * w + 1) - 1
            else:
                x0 = anchor_cls + 2**K * (2 ** (t + 40) + w)
            if word_of(x0, K, q, 1) != ones:
                return False
            if x0 % 2**K != anchor_cls:
                return False
            maxbits = max(maxbits, x0.bit_length())
    # (C1) refutation signs: K(L_q - 1) > 0 (q^K > 2^K) and
    # delta > 0 (q^{o*} < 2^K), by integer power comparison.
    return maxbits > 180 and q**K > 2**K and q**os_ < 2**K


def jump_words_ok(K: Any) -> Any:
    """Both jump words admitted for K >= 2 with exact decrease at a large member of their classes; K = 1 note checked separately."""
    if not (K >= 2):
        raise AssertionError('check failed: K >= 2')
    os_ = o_star(3, K)
    if os_ < 1:
        return False
    for t in (K + 6, 186):
        u0 = 2**K * (2**t * (2 * 3 + 1) - 1)  # JUMP_X1
        r_t = 1 if t % 2 == 1 else 5
        z = (2 ** (t + 1) * (6 * 3 + r_t) - 1) // 3
        if 3 * z + 1 != 2 ** (t + 1) * (6 * 3 + r_t):
            return False
        v0 = 2 ** (K - 1) * z  # JUMP_X
        for x0, w_exp in ((u0, tuple([0] * K)), (v0, (*tuple([0] * (K - 1)), 1))):
            w = word_of(x0, K)
            if w != w_exp:
                return False
            o, cw = window_affine(w)
            if o > os_:
                return False
            x = x0 + 2 ** (2 * K + 8) * 2**K  # large class member
            if (3**o * x + cw) ** 2 > 2**K * 3**os_ * x**2:
                return False
    return True


def k1_word_note_ok() -> Any:
    """o*_3(1) = 0 and the word (1) is heavy at K = 1."""
    return o_star(3, 1) == 0 and window_affine((1,))[0] > 0


# ----------------------------------------------------------------------
# Forcing.
# ----------------------------------------------------------------------


def log2_3_enclosure() -> Any:
    """Rational lo < log2 3 < hi by integer power comparison at convergent scales: 3^b vs 2^a decides which side a/b sits on."""
    lo, hi = Fraction(1), Fraction(2)
    for a, b in ((1054, 665), (24727, 15601), (50508, 31867)):
        if 3**b > 2**a:
            lo = max(lo, Fraction(a, b))
        else:
            hi = min(hi, Fraction(a, b))
    if not (lo < hi):
        raise AssertionError('check failed: lo < hi')
    return lo, hi


P8_LO = Fraction(615915520, 77288201481)
P8_HI = Fraction(615956480, 77288111369)


def p_star_8_bracket_ok() -> Any:
    """P*_3(8) = delta/(K(L_3 - 1) + s_K + delta) with K = 8, o* = 5, s_8 = 2^-20 reduces to (8 - 5t)/(11t - 8 + 2^-19) at t = log2 3 -- strictly decreasing in t on the relevant range, so the enclosure of t converts to an enclosure of p*."""
    if o_star(3, 8) != 5:
        return False

    def p_of(t: Any) -> Any:
        return (8 - 5 * t) / (11 * t - 8 + Fraction(1, 2**19))

    tlo, thi = log2_3_enclosure()
    p_lo, p_hi = p_of(thi), p_of(tlo)  # decreasing in t
    return 0 < p_lo <= p_hi and P8_LO < P8_HI and p_lo >= P8_LO and p_hi <= P8_HI


def forcing_instance_ok(q: Any = 3) -> Any:
    """The forcing engine replayed exactly on an explicit orbit segment: per-block squared bounds (admitted: the class decision; exceptional: (q^o s + c_w)^2 <= 4 q^{2K} s^2 from c_w <= q^K, s >= 1) telescoped into one exact big-integer endpoint inequality over the maximal prefix of block starts >= n0."""
    K = 6
    os_ = o_star(q, K)
    n0 = 2 ** (2 * K + 6)
    x0 = 2**90 + 2**41 + 9
    xs = orbit(x0, K * 40, q, 1)
    good = bad = 0
    for j in range(40):
        s = xs[j * K]
        if s < n0:
            break  # the "attained a value < n0" branch
        w = word_of(s, K, q, 1)
        o, cw = window_affine(w, q, 1)
        if o > os_:
            bad += 1
            if cw > q**K or s < 1:
                return False
            if (q**o * s + cw) ** 2 > 4 * q ** (2 * K) * s**2:
                return False
        else:
            good += 1
            if (q**o * s + cw) ** 2 > 2**K * q**os_ * s**2:
                return False
    N = good + bad
    if N < 5:
        return False  # segment too short to exercise the telescoping
    lhs = xs[K * N] ** 2 * 2 ** (K * good) * 2 ** (2 * K * bad)
    rhs = x0**2 * q ** (os_ * good) * (4 * q ** (2 * K)) ** bad
    return lhs <= rhs


# ----------------------------------------------------------------------
# K1 leg.
# ----------------------------------------------------------------------


def walk_minorant_ok(q: Any, up: Any, down: Any, jmax: Any = 60) -> Any:
    """With A = up + down and B = down, the integer witness q^B > 2^A makes W_j = A o_j - B j a walk with steps +up (odd letter) / -down (even letter) such that q^o < 2^j forces W <= -1: q^{Bo} < 2^{Bj} and 2^{Ao} < q^{Bo}, so Ao < Bj.

    Checked as the witness plus the exhaustive implication window. (q = 5: A, B = 30, 13 from 5^13 > 2^30; q = 9: A, B = 19, 6 from 9^6 > 2^19, the halved form of 9^12 > 2^38.)
    """
    A, B = up + down, down
    if q**B <= 2**A:
        return False
    for j in range(1, jmax + 1):
        for o in range(j + 1):
            if q**o < 2**j:
                if A * o - B * j > -1:
                    return False
    return True


def certify_u(up: Any, down: Any, u_num: Any, u_den: Any) -> Any:
    """(u^up + u^-down)/2 <= 1 cleared of denominators: u_num^(up+down) + u_den^(up+down) <= 2 u_den^up u_num^down."""
    return u_num ** (up + down) + u_den ** (up + down) <= 2 * u_den**up * u_num**down


def q5_cap_ok() -> Any:
    """U = 983/1000 admissible; cap (1 + u^18)/2 < 87/100."""
    return certify_u(17, 13, 983, 1000) and 100 * 983**18 < 74 * 1000**18


def q9_cap_ok() -> Any:
    """U = 459/500 admissible; cap (1 + u^14)/2 < 2/3."""
    return certify_u(13, 6, 459, 500) and 3 * 459**14 < 500**14


def q3_control_ok() -> Any:
    """No admissible u = i/2000 for the q = 3 walk (steps +1/-2): i^3 + 2000^3 <= 2 * 2000 * i^2 fails for every i in 1..1999."""
    return all(i**3 + 2000**3 > 2 * 2000 * i**2 for i in range(1, 2000))


def descent_density_table(q: Any, kmax: Any) -> Any:
    """Exact D_k = P(exists j <= k : q^{o_j} < 2^j) by DP over (o, dipped) prefix states; parity prefixes are exactly uniform mod 2^j, so D_k is the exact natural density of the descend-within-k set."""
    states = {(0, False): 1}
    out = []
    for j in range(1, kmax + 1):
        nxt = {}
        for (o, dipped), cnt in states.items():
            for letter in (0, 1):
                o2 = o + letter
                d2 = dipped or q**o2 < 2**j
                key = (o2, d2)
                nxt[key] = nxt.get(key, 0) + cnt
        states = nxt
        dk = Fraction(sum(cn for (_o, d), cn in states.items() if d), 2**j)
        if out and dk < out[-1][1]:
            return None  # must be monotone increasing
        out.append((j, dk))
    return out


def dp_pins_ok(tab5: Any, tab3: Any) -> Any:
    """Compute dp pins ok."""
    d5 = dict(tab5)
    d3 = dict(tab3)
    cap5 = (1 + Fraction(983, 1000) ** 18) / 2
    if not all(dk <= cap5 for _k, dk in tab5):
        return False
    ok = d5[12] == Fraction(193, 256) and d3[12] == Fraction(1935, 2048)
    if 24 in d5:
        ok = ok and d5[24] == Fraction(6601963, 8388608)
    return ok


# ----------------------------------------------------------------------
# Budgets + artifacts.
# ----------------------------------------------------------------------

BUDGET_KS = [*list(range(1, 13)), 16, 20, 24, 32, 48, 64]


def budget_pins_ok() -> Any:
    """Compute budget pins ok."""
    pins = (
        (3, 12, Fraction(397, 2048)),
        (3, 64, Fraction(302210786238405829, 2**64)),
        (5, 12, Fraction(1255, 2048)),
        (5, 48, Fraction(118759443140415, 140737488355328)),
        (9, 12, Fraction(3797, 4096)),
    )
    if not all(eps_budget(q, K) == v for q, K, v in pins):
        return False
    # ceiling wobble: eps_3 -> 0 non-monotonically.
    if not eps_budget(3, 2) == Fraction(1, 4) < eps_budget(3, 3) == Fraction(1, 2):
        return False
    # delta sign witness at every tabulated K: 3^{o*} < 2^K.
    for K in BUDGET_KS:
        for q in (3, 5, 9):
            if q ** o_star(q, K) >= 2**K:
                return False
    return True


def emit_budgets(path: Any) -> Any:
    """Compute emit budgets."""
    lines = [
        '# L205 Terras-certificate budget tables (recomputed artifact)',
        '',
        'eps_q(K) = 2^-K sum_{j > o*_q(K)} C(K, j), exact;',
        'o*_q(K) = max{o <= K : q^o < 2^K}. Twin (3, -1) budgets are',
        'word-set identical to (3, +1) (asserted in the suite).',
        '',
        '| K | o*_3 | eps_3(K) | o*_5 | eps_5(K) | o*_9 | eps_9(K) |',
        '|---|------|----------|------|----------|------|----------|',
    ]
    for K in BUDGET_KS:
        cells = [str(K)]
        for q in (3, 5, 9):
            cells += [str(o_star(q, K)), str(eps_budget(q, K))]
        lines.append('| ' + ' | '.join(cells) + ' |')
    lines += [
        '',
        'eps_3(K) -> 0 non-monotonically (ceiling wobble in o*);',
        'eps_5(K), eps_9(K) -> 1 (admitted threshold 1/L_q < 1/2).',
        'Limits are prose-level; every tabulated value is exact.',
    ]
    with open(path, 'w') as f:
        f.write('\n'.join(lines) + '\n')
    return True


def emit_k1(tab5: Any, tab3: Any, path: Any) -> Any:
    """Compute emit k1."""
    lines = [
        '# L205 K1 leg: descent-density arithmetic (recomputed artifact)',
        '',
        'Exact D_k = density of {n : orbit goes below n within k steps}.',
        '',
        '| k | D_k at q=5 (exact) | D_k at q=3 (exact) |',
        '|---|--------------------|--------------------|',
    ]
    for (k, d5), (_, d3) in zip(tab5, tab3):
        lines.append(f'| {k} | {d5} | {d3} |')
    lines += [
        '',
        'q=5 uniform cap (every k): (1 + (983/1000)^18)/2 < 87/100;',
        'q=9: (1 + (459/500)^14)/2 < 2/3; q=3 control: no admissible',
        'u on the grid i/2000. Infinite-time never-descend form NOT',
        'claimed (open door on the claim page).',
    ]
    with open(path, 'w') as f:
        f.write('\n'.join(lines) + '\n')
    return True


# ----------------------------------------------------------------------


def main() -> Any:
    """Run the evidence verification suite."""
    arguments = evidence_parser(
        'Verify L205 (Terras certificate family): per-class '
        'certificates rebuilt at K <= 12 with no n0 raise, twin '
        'word-set identity, exact budget tables to K = 64, the bar '
        'exhibit at ~2^186, forcing constants and telescoping, both '
        'supermartingale caps, the descent DP, and the q = 3 control.'
    ).parse_args()
    checker = Checker()
    quick = arguments.quick

    # 1. vendored calculus.
    ks_bij = (1, 4, 8) if quick else (1, 4, 8, 12)
    samples = [2**40 + 7, 2**180 + 11]
    for q in (3, 5, 9):
        for c in (1, -1):
            checker.check(
                f'word<->class bijection + window identity + '
                f'sign(c_w) = c (q={q}, c={c:+d})',
                all(bijection_ok(k, q, c) for k in ks_bij)
                and all(window_identity_ok(samples, k, q, c) for k in ks_bij),
            )

    # 2. certificates, no n0 raise, budget match, descent.
    cert_ks = range(1, 9) if quick else range(1, 13)
    certs = {}
    for K in cert_ks:
        certs[K] = build_certificate(K, 3, 1)
        checker.check(
            f'certificate K={K}: all admitted classes pass at '
            f'n0 = 2^{2 * K + 6}, eps matches the binomial formula, '
            f'admitted classes descend',
            certs[K] is not None,
        )

    # 3. twin identity (SIGMA leg arithmetic).
    for K in (2, 6) if quick else (2, 6, 10):
        checker.check(
            f'twin word-set identity + twin validity at K={K}',
            twin_identity_ok(K),
        )

    # 4. budgets.
    checker.check(
        'budget pins exact (eps_3(12), eps_3(64), eps_5(12), '
        'eps_5(48), eps_9(12); wobble; delta sign witnesses)',
        budget_pins_ok(),
    )

    # 5. bar exhibit.
    for K in (2, 8) if quick else (2, 4, 8, 12):
        checker.check(
            f'anchor family in heavy class 1^K at ~2^186 + (C1) '
            f'refutation signs (q=3, K={K})',
            anchor_exhibit_ok(K, 3),
        )
        checker.check(
            f'jump words 0^K, 0^(K-1)1 admitted with exact decrease (K={K})',
            jump_words_ok(K),
        )
    for q in (5, 9):
        checker.check(
            f'general-q anchor class -(q-2)^(-1) mod 2^K heavy (q={q}, K=8)',
            anchor_exhibit_ok(8, q),
        )
    checker.check('K = 1 note: o*_3(1) = 0, word (1) heavy', k1_word_note_ok())

    # 6. forcing.
    checker.check(
        'p*_3(8) display bracket certified against log2 3 '
        'enclosures (monotone conversion)',
        p_star_8_bracket_ok(),
    )
    checker.check(
        'forcing telescoped endpoint inequality on an explicit '
        '40-block orbit segment (K=6)',
        forcing_instance_ok(),
    )

    # 7. K1 leg.
    checker.check(
        'q=5 walk minorant: 5^13 > 2^30 and the exhaustive '
        'implication window (descent => W <= -1)',
        walk_minorant_ok(5, 17, 13),
    )
    checker.check(
        'q=9 walk minorant: 9^6 > 2^19 (halved 9^12 > 2^38, which '
        'also holds) and the exhaustive implication window',
        walk_minorant_ok(9, 13, 6) and 9**12 > 2**38,
    )
    checker.check(
        'q=5 supermartingale certificate u = 983/1000 + cap < 87/100',
        q5_cap_ok(),
    )
    checker.check(
        'q=9 supermartingale certificate u = 459/500 + cap < 2/3',
        q9_cap_ok(),
    )
    checker.check(
        'q=3 control: no admissible u on the exhaustive grid i/2000',
        q3_control_ok(),
    )
    kmax = 12 if quick else 24
    tab5 = descent_density_table(5, kmax)
    tab3 = descent_density_table(3, kmax)
    checker.check(
        f'descent DP exact + monotone + pinned values under the cap (k <= {kmax})',
        tab5 is not None and tab3 is not None and dp_pins_ok(tab5, tab3),
    )

    # 8. artifacts (full mode only: a --quick run computes k <= 12
    # DP tables and would truncate the committed full-chart files).
    out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'output')
    if not quick:
        os.makedirs(out_dir, exist_ok=True)
        checker.check(
            'budget + DP tables emitted to output/',
            emit_budgets(os.path.join(out_dir, 'terras_budgets.md'))
            and emit_k1(tab5, tab3, os.path.join(out_dir, 'k1_q5.md')),
        )
        certs_dir = os.path.join(out_dir, 'certs')
        os.makedirs(certs_dir, exist_ok=True)
        for K, cert in certs.items():
            with open(os.path.join(certs_dir, f'terras_q3_c1_K{K}.json'), 'w') as f:
                json.dump(cert, f, indent=1, sort_keys=True)
        checker.check(
            'per-class certificates emitted to output/certs/',
            all(certs[K] is not None for K in certs),
        )

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
