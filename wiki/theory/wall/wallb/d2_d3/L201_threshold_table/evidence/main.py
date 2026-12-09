"""Machine evidence for L201 (door-3 anchor-family threshold table).

Checks every load-bearing numeric of the claim in exact arithmetic
(integers and Fractions; no floats). Sign decisions on limit
expressions a + b*L_q (L_q = log2 q) route through a certified
enclosure ladder p/s < L_q < (p+1)/s re-proved from the big-int
computation of q^s at every run (strict since q^s is odd) —
fail-loud, never guessed. Member-level inequalities in the window
correction eps(x) = log2(1 + y) use the one-sided rational bounds
y/(1+y) < log2(1+y) < 2y (Lemmas E1/E2 on the _proof.md page), always
on the adverse side of the decision being certified.

  G1. Enclosure selftest: the shared ladder re-proves
      84/53 < L3 < 485/306 (from 2^84 < 3^53 and 3^306 < 2^485)
      and signs a battery of limit expressions correctly.
  G2. Anchor (CLIMB) family structure: word 1^K, potential ladder
      descending by exactly 1 per step, D_pot = -K with all
      bystander reads 0, gamma endpoints equal, exact endpoint
      identity 2^K x_K = q^K x_0 + c_K with c_K = (q^K - 2^K)/(q-2),
      increment vector constant in (t, w) — over all 432 G2 grid
      entries, whose largest member is 2^247 + 2^186 - 1
      (bit-length 248, below 2^248).
  G3. The cancellation identity
      E_C + (L_q - 1) E_D + K*B1 + K(L_q - 1) B0 == 0 identically
      in (alpha, B0, B1), per-coordinate exact in Q[L_q], plus
      L_q - 1 > 0, at q in {3, 5, 9} and K across the grid.
  G4. Theorem (i), the threshold grid: for every (K, c, p) cell,
      an explicit witness depth t with c/t^p >= 2*y_C(x_0)
      (Lemma E1 adverse side, |alpha| = 1) — the anchor family
      CONTRADICTS; witnesses <= 33 with the maximum at
      (c, p) = (1/100, 5); persistence re-verified at t + 60 and
      at a member exceeding 2^180 (w = 2^61).
  G5. Theorem (i), witness-depth arithmetic: at sampled cells,
      t* = max(4p^2, ceil(2*log2(8/c)), K + m + 6) satisfies both
      power bounds 2^{t/2} >= t^p and 2^{t/2} >= 8/c, and is
      itself a witness.
  G6. Theorem (ii), the survival exhibit: delta_C(x) =
      |alpha|*y_C/(1 + y_C) reproduces its defining identity
      exactly at every grid member and satisfies the strict
      sandwich 0 < delta_C < |alpha|*2*y_C (so delta_C <
      |alpha|*eps_C by Lemma E2: positivity, vanishing, and the
      Theta(1/x) scale in one comparison).
  G7. Mechanical gate: the window/increment evaluator is
      cross-checked at runtime against the canonical evaluator in
      L167's landed evidence (util/marf.py, imported from
      wiki/theory/g0_cycles/L167_marf_no_decrease_certificate/evidence/ —
      custody preserved, cite-never-copy) on overlapping windows
      spanning all four families plus consecutive odd starts.

The family constructors and the Q[L_q] limit-expression layer below
are a fresh trimmed re-derivation of the door-3 exact core, vendored
per the evidence self-containment ruling.

Runtime: --quick ~0.5 s (q = 3 structure, 12 grid cells, gate on
reduced spans); full ~3 s (q in {3, 5, 9}, all 100 cells, full
spans). Exit 0 = all checks pass.
"""

from __future__ import annotations

import os
import sys
from fractions import Fraction
from typing import Any

from tools import Checker, evidence_parser

# ------------------------------------------------------ core (vendored)

POW_BIT_CAP = 5_000_000


def nu2(n: Any) -> Any:
    """Compute nu2."""
    if not (n != 0):
        raise AssertionError('check failed: n != 0')
    n = abs(n)
    return (n & -n).bit_length() - 1


def stepq(x: Any, q: Any = 3) -> Any:
    """Compute stepq."""
    return (q * x + 1) >> 1 if x & 1 else x >> 1


def windowq(x0: Any, K: Any, q: Any = 3) -> Any:
    """Compute windowq."""
    xs = [x0]
    for _ in range(K):
        xs.append(stepq(xs[-1], q))
    return xs


def U_for(q: Any) -> Any:
    """Compute U for."""
    if q == 3:
        return [(1, 0), (1, 1), (1, -1), (1, 3), (3, 1)]
    return [(1, 0), (q - 2, 1), (1, -1), (1, 3), (q, 1)]


def wvec(x0: Any, K: Any, U: Any, m: Any, q: Any = 3) -> Any:
    """Exact increment data: parity word, per-form valuation increments, endpoint classes mod 2^m, exact endpoints."""
    xs = windowq(x0, K, q)
    D = []
    for c, a in U:
        v0, v1 = c * x0 + a, c * xs[K] + a
        if not (v0 != 0 and v1 != 0):
            raise AssertionError('check failed: v0 != 0 and v1 != 0')
        D.append(nu2(v1) - nu2(v0))
    mask = (1 << m) - 1
    word = tuple(x & 1 for x in xs[:-1])
    return {
        'word': word,
        'o': sum(word),
        'D': tuple(D),
        'h0': x0 & mask,
        'h1': xs[K] & mask,
        'x0': x0,
        'xK': xs[K],
    }


# Q[L_q] layer: values a + b*L_q as Fraction pairs; certified signs.

_ENCL = {}


def lq_enclosure(q: Any, s: Any) -> Any:
    """Compute lq enclosure."""
    key = (q, s)
    if key not in _ENCL:
        if not (s * q.bit_length() + 8 <= POW_BIT_CAP):
            raise AssertionError('check failed: s * q.bit_length() + 8 <= POW_BIT_CAP')
        qs = q**s
        p = qs.bit_length() - 1
        if not ((1 << p) < qs < (1 << (p + 1))):  # strict: q^s odd
            raise AssertionError('check failed: (1 << p) < qs < (1 << (p + 1))')
        _ENCL[key] = p
    p = _ENCL[key]
    return Fraction(p, s), Fraction(p + 1, s)


def ql_sign(a: Any, b: Any, q: Any) -> Any:
    """Exact sign of a + b*L_q via the enclosure ladder; fail-loud."""
    a, b = Fraction(a), Fraction(b)
    if b == 0:
        return (a > 0) - (a < 0)
    for s in (64, 1 << 12, 1 << 16, 1 << 20):
        lo, hi = lq_enclosure(q, s)
        val_lo = a + b * (lo if b > 0 else hi)
        val_hi = a + b * (hi if b > 0 else lo)
        if val_lo > 0:
            return 1
        if val_hi < 0:
            return -1
    raise OverflowError(f'ql_sign ladder exhausted: a={a} b={b} q={q}')


# Linear forms in (alpha, B0, B1) over Q[L_q]: dict of QL pairs.


def lf(
    alpha: Any = (0, 0), B0: Any = (0, 0), B1: Any = (0, 0), const: Any = (0, 0)
) -> Any:
    """Compute lf."""
    return {
        'alpha': tuple(map(Fraction, alpha)),
        'B0': tuple(map(Fraction, B0)),
        'B1': tuple(map(Fraction, B1)),
        'const': tuple(map(Fraction, const)),
    }


def lf_add(u: Any, v: Any) -> Any:
    """Compute lf add."""
    return {k: (u[k][0] + v[k][0], u[k][1] + v[k][1]) for k in u}


def lf_scale_ql(w: Any, u: Any) -> Any:
    """Compute lf scale ql."""
    a, b = map(Fraction, w)
    out = {}
    for k, (ca, cb) in u.items():
        if not (b == 0 or cb == 0):
            raise AssertionError('L_q^2 term — outside representation')
        out[k] = (a * ca, a * cb + b * ca)
    return out


def lf_is_zero(u: Any) -> Any:
    """Compute lf is zero."""
    return all(ca == 0 and cb == 0 for (ca, cb) in u.values())


def E_C_form(K: Any) -> Any:
    """Compute E C form."""
    # E_C = alpha*K*(L_q - 1) - K*B1
    return lf(alpha=(-K, K), B1=(-K, 0))


def E_D_form(K: Any) -> Any:
    """Compute E D form."""
    # E_D = -K*alpha - K*B0
    return lf(alpha=(-K, 0), B0=(-K, 0))


# Family member constructors.


def climb_member(t: Any, w: Any, q: Any = 3) -> Any:
    """Compute climb member."""
    inv = pow(q - 2, -1, 1 << t)
    x0 = (-inv) % (1 << t) + ((1 << t) * w)
    if not (((q - 2) * x0 + 1) % (1 << t) == 0 and x0 & 1):
        raise AssertionError(
            'check failed: ((q - 2) * x0 + 1) % (1 << t) == 0 and x0 & 1'
        )
    return x0


def desc_member(t: Any, w: Any) -> Any:
    """Compute desc member."""
    return (1 << t) * (2 * w + 1)


def jumpx1_member(t: Any, w: Any, K: Any, q: Any = 3) -> Any:
    """Compute jumpx1 member."""
    return (1 << K) * climb_member(t, w, q)


def jumpx_member(t: Any, j: Any, K: Any, q: Any = 3) -> Any:
    """Compute jumpx member."""
    vq = pow(2, -(t + 1), q)
    v = next(r for r in range(2 * q) if r % 2 == 1 and r % q == vq % q)
    v += 2 * q * j
    z, rem = divmod((1 << (t + 1)) * v - 1, q)
    if not (rem == 0 and z & 1):
        raise AssertionError('check failed: rem == 0 and z & 1')
    return (1 << (K - 1)) * z


def cK_allones(K: Any, q: Any = 3) -> Any:
    """Compute cK allones."""
    c, rem = divmod(q**K - 2**K, q - 2)
    if not (rem == 0):
        raise AssertionError('check failed: rem == 0')
    return c


# Correction bounds (Lemmas E1/E2, adverse sides) and schedules.


def corr_y(x0: Any, q: Any, K: Any) -> Any:
    """Compute corr y."""
    return Fraction(cK_allones(K, q), (q**K) * x0)


def tscale(x: Any) -> Any:
    """Compute tscale."""
    return x.bit_length() - 1


def sched_poly(c: Any, p: Any) -> Any:
    """Compute sched poly."""
    cf = Fraction(c)
    return lambda x: cf / tscale(x) ** p


def sched_corr(alpha_abs: Any, K: Any, q: Any = 3) -> Any:
    """Compute sched corr."""
    aa = Fraction(alpha_abs)

    def d(x: Any) -> Any:
        y = corr_y(x, q, K)
        return aa * y / (1 + y)

    return d


# ------------------------------------------------------------- checks

GRID_K = (2, 4, 8, 12)
GRID_C = (Fraction(1), Fraction(1, 2), Fraction(4), Fraction(1, 100), Fraction(100))
GRID_P = (0, 1, 2, 3, 5)


def g1_enclosure(ch: Any) -> None:
    """Compute g1 enclosure."""
    lo53, hi53 = lq_enclosure(3, 53)
    ok = lo53 >= Fraction(84, 53) and hi53 <= Fraction(85, 53)
    lo306, hi306 = lq_enclosure(3, 306)
    ok &= hi306 <= Fraction(485, 306) and lo306 >= Fraction(484, 306)
    ok &= (1 << 84) < 3**53 and 3**306 < (1 << 485)
    ok &= ql_sign(-1, 1, 3) > 0  # L3 > 1
    ok &= ql_sign(Fraction(85, 53), -1, 3) > 0  # L3 < 85/53
    ok &= ql_sign(2, -1, 3) > 0  # L3 < 2
    for q in (5, 9):
        ok &= ql_sign(-1, 1, q) > 0  # L_q > 1
    ch.check('G1 enclosure ladder selftest (84/53 < L3 < 485/306 re-proved)', ok)


def g2_anchor(ch: Any, quick: bool) -> None:
    """Compute g2 anchor."""
    qs = (3,) if quick else (3, 5, 9)
    tested = 0
    ok = True
    for q in qs:
        U = U_for(q)
        pot_i = U.index((q - 2, 1) if q != 3 else (1, 1))
        for K in GRID_K:
            for m in (0, 2, 4):
                base = None
                for t in (K + m + 6, 40, 186) if quick else (K + m + 6, 40, 90, 186):
                    for w in (0, 1, 1 << 61):
                        x0 = climb_member(t, w, q)
                        v = wvec(x0, K, U, m, q)
                        ok &= v['word'] == (1,) * K
                        xs = windowq(x0, K, q)
                        lad = [nu2((q - 2) * x + 1) for x in xs]
                        ok &= all(lad[i + 1] == lad[i] - 1 for i in range(K))
                        ok &= v['D'][pot_i] == -K
                        ok &= all(v['D'][i] == 0 for i in range(len(U)) if i != pot_i)
                        ok &= v['h0'] == v['h1']
                        ok &= (q**K) * x0 + cK_allones(K, q) == v['xK'] * (1 << K)
                        sig = (v['word'], v['D'], v['h0'], v['h1'])
                        base = base or sig
                        ok &= sig == base
                        tested += 1
    ch.check(
        'G2 anchor family structure (word, ladder, endpoint '
        f'identity, vector constant in (t, w)) [{tested} members, '
        f'q in {qs}]',
        ok,
    )


def g3_identity(ch: Any) -> None:
    """Compute g3 identity."""
    ok = True
    for q in (3, 5, 9):
        ok &= ql_sign(-1, 1, q) > 0
        for K in (2, 3, 4, 6, 8, 10, 12):
            comb = lf_add(E_C_form(K), lf_scale_ql((-1, 1), E_D_form(K)))
            comb = lf_add(comb, lf(B1=(K, 0)))
            comb = lf_add(comb, lf_scale_ql((-1, 1), lf(B0=(K, 0))))
            ok &= lf_is_zero(comb)
    ch.check(
        'G3 cancellation identity E_C + (L_q-1)E_D + K*B1 + '
        'K(L_q-1)B0 == 0 (per-coordinate, q in {3,5,9})',
        ok,
    )


def g4_threshold_grid(ch: Any, quick: bool) -> None:
    """Compute g4 threshold grid."""
    q, alpha_abs = 3, Fraction(1)
    ks = (2, 8) if quick else GRID_K
    cs = (Fraction(1), Fraction(1, 100)) if quick else GRID_C
    ps = (0, 1, 5) if quick else GRID_P
    ok = True
    cells = 0
    wit_max, wit_argmax = -1, None
    for K in ks:
        for c in cs:
            for p in ps:
                dl = sched_poly(c, p)
                wit = None
                for t in range(K + 6, 4000):
                    x0 = climb_member(t, 0, q)
                    if dl(x0) >= alpha_abs * 2 * corr_y(x0, q, K):
                        wit = t
                        break
                ok &= wit is not None
                if wit is not None:
                    if wit > wit_max:
                        wit_max, wit_argmax = wit, (str(c), p)
                    for t2, w2 in ((wit + 60, 0), (max(wit, 186), 1 << 61)):
                        x2 = climb_member(t2, w2, q)
                        ok &= dl(x2) >= alpha_abs * 2 * corr_y(x2, q, K)
                        ok &= x2 > 1 << 180 or w2 == 0
                cells += 1
    ok &= wit_max <= 33
    if not quick:
        ok &= wit_argmax == ('1/100', 5)
    ch.check(
        f'G4 threshold grid: {cells} cells all CONTRADICTS, '
        f'witnesses <= 33 (max {wit_max} at {wit_argmax}), '
        'persistence at t + 60 and past 2^180',
        ok,
    )


def g5_witness_formula(ch: Any) -> None:
    """Compute g5 witness formula."""
    q, m = 3, 0
    ok = True
    for K, c, p in (
        (2, Fraction(1), 1),
        (4, Fraction(1, 100), 5),
        (8, Fraction(4), 2),
        (12, Fraction(1, 2), 3),
    ):
        # t* = max(4p^2, ceil(2 log2(8/c)), K + m + 6); |alpha| = 1
        lg = 0
        while (1 << lg) < 8 / c:
            lg += 1
        tstar = max(4 * p * p, 2 * lg, K + m + 6)
        ok &= (1 << tstar) >= (tstar ** (2 * p))  # 2^{t/2} >= t^p
        ok &= Fraction(1 << tstar, 1) >= (8 / c) ** 2  # 2^{t/2} >= 8/c
        x0 = climb_member(tstar, 0, q)
        ok &= sched_poly(c, p)(x0) >= 2 * corr_y(x0, q, K)
    ch.check(
        'G5 witness-depth arithmetic: t* = max(4p^2, '
        '2*log2(8/c), K+m+6) is a witness (sampled cells)',
        ok,
    )


def g6_survival(ch: Any, quick: bool) -> None:
    """Compute g6 survival."""
    q, alpha_abs = 3, Fraction(1)
    ok = True
    members = 0
    for K in (2, 8) if quick else GRID_K:
        dC = sched_corr(alpha_abs, K, q)
        for t in (K + 6, 40, 186) if quick else (K + 6, 40, 90, 186):
            for w in (0, 1, 1 << 20, 1 << 61):
                x0 = climb_member(t, w, q)
                y = corr_y(x0, q, K)
                ok &= dC(x0) == alpha_abs * y / (1 + y)  # defining id
                ok &= 0 < dC(x0) < alpha_abs * 2 * y  # E1 sandwich
                members += 1
    ch.check(
        'G6 survival exhibit delta_C = |alpha|*y/(1+y): exact '
        f'identity + strict sandwich at {members} grid members '
        '(delta_C < |alpha|*eps_C by Lemma E2)',
        ok,
    )


def g7_gate(ch: Any, quick: bool) -> None:
    """Cross-check wvec against the canonical evaluator in L167's landed evidence (runtime import; custody preserved)."""
    here = os.path.dirname(os.path.abspath(__file__))
    l167 = os.path.normpath(
        os.path.join(
            here,
            '..',
            '..',
            '..',
            '..',
            '..',
            'g0_cycles',
            'L167_marf_no_decrease_certificate',
            'evidence',
        )
    )
    sys.path.insert(0, l167)
    try:
        from util.marf import (
            U_PRIMARY as U167,
            increment_vector,
            t_honest,
        )
    except Exception as e:  # pragma: no cover — fail loud, never skip
        ch.check(
            'G7 mechanical gate (L167 canonical evaluator)',
            False,
            detail=f'runtime import failed: {e}',
        )
        return
    U = list(U167)
    m, K = 4, 4
    starts = [
        climb_member(20, 1),
        desc_member(20, 3),
        jumpx1_member(20, 1, K),
        jumpx_member(20, 1, K),
    ]
    starts += list(range(101, 131, 2))
    if not quick:
        starts += [
            climb_member(90, 5),
            desc_member(90, 7),
            jumpx1_member(90, 2, K),
            jumpx_member(90, 2, K),
        ]
        starts += list(range(10**6 + 1, 10**6 + 61, 2))
    agree = 0
    ok = True
    for x0 in starts:
        mine = wvec(x0, K, U, m, 3)
        theirs = increment_vector(x0, K, t_honest, m, U)
        ok &= mine['o'] == theirs['o']
        ok &= list(mine['D']) == [theirs['d'][u] for u in U]
        ok &= (mine['h0'], mine['h1']) == theirs['h']
        ok &= mine['xK'] == theirs['xk']
        agree += 4
    ch.check(
        'G7 mechanical gate: window data agrees with the L167 '
        f'canonical evaluator on {len(starts)} windows '
        f'({agree} field equalities; runtime import, '
        'cite-never-copy custody)',
        ok,
    )


def main() -> Any:
    """Run the evidence verification suite."""
    args = evidence_parser(
        description='L201 door-3 anchor-family threshold table'
    ).parse_args()
    ch = Checker()
    quick = args.quick
    g1_enclosure(ch)
    g2_anchor(ch, quick)
    g3_identity(ch)
    g4_threshold_grid(ch, quick)
    g5_witness_formula(ch)
    g6_survival(ch, quick)
    g7_gate(ch, quick)
    return ch.finish()


if __name__ == '__main__':
    sys.exit(main())
