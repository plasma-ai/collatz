"""Machine evidence for L202 (D3-UK, the schedule-uniform kill).

Checks the four-step proof's load-bearing arithmetic in exact
arithmetic (integers and Fractions; no floats). Sign decisions on
limit expressions a + b*L_q (L_q = log2 q) route through a certified
enclosure ladder p/s < L_q < (p+1)/s re-proved from the big-int
computation of q^s at every run — fail-loud, never guessed. Window
corrections eps = log2(1 + y) enter only through the one-sided
rational bounds y/(1+y) < log2(1+y) < 2y (Lemmas E1/E2 on the L201
_proof.md page), always on the adverse side of the decision certified.

  H1. Enclosure selftest: the ladder re-proves 84/53 < L3 < 485/306
      (from 2^84 < 3^53 and 3^306 < 2^485) and L_q > 1 at
      q in {3, 5, 9}.
  H2. The cancellation identity E_C + (L_q - 1) E_D + K*B1 +
      K(L_q - 1) B0 == 0 identically in (alpha, B0, B1),
      per-coordinate exact in Q[L_q], q in {3, 5, 9}, K across the
      grid — the margin-transfer engine of proof step (3).
  H3. The D3-UK battery: 8 parameter-sign instances x 12 schedules
      (a fixed constant, a c/t^p grid, c*2^{-t} decays, and the
      L201 survival exhibit delta_C) — every instance is killed via
      the proof's NAMED case with an exact member certificate:
      DESC when E_D >= 0 (zero correction, strict one-member
      violation), the JUMP_X1 direction when B1 > 0 (exact word
      0^K response, D_pot >= t diverges), the JUMP_X direction
      when B0 > 0 (correction absorbed on the adverse side), and
      the far-CLIMB case otherwise (identity forces E_C > 0; the
      member margin E_C - |alpha|*2y_C is certified positive).
      Direction and DESC kills use only delta > 0 — schedule-blind.
  H4. q-sweep: the anchor witnesses exist at q in {5, 9} with the
      climb gain K(L_q - 1) (persistence at t + 60) — the
      mechanism, not a general-q theorem (fence F5).

The family constructors and the Q[L_q] limit-expression layer below
are a fresh trimmed re-derivation of the door-3 exact core, vendored
per the evidence self-containment ruling. The window/increment
evaluator underlying them is the one cross-checked against the L167
canonical evaluator by the L201 evidence's mechanical gate (leg G7);
that gate carries the load for the whole d3 lane and is not
duplicated here.

Runtime: --quick ~0.1 s (q = 3 battery on 6 schedules, identity at
3 K's); full ~0.1 s (all 12 schedules, full K grid, q-sweep with
persistence). Exit 0 = all checks pass.
"""

from __future__ import annotations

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
    """Compute wvec."""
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


def ql(a: Any, b: Any = 0) -> Any:
    """Compute ql."""
    return (Fraction(a), Fraction(b))


def ql_add(u: Any, v: Any) -> Any:
    """Compute ql add."""
    return (u[0] + v[0], u[1] + v[1])


def ql_scale(c: Any, u: Any) -> Any:
    """Compute ql scale."""
    c = Fraction(c)
    return (c * u[0], c * u[1])


def ql_mul(u: Any, v: Any) -> Any:
    """Compute ql mul."""
    if not (u[1] == 0 or v[1] == 0):
        raise AssertionError('L_q^2 term — outside representation')
    return (u[0] * v[0], u[0] * v[1] + u[1] * v[0])


def ql_sign(u: Any, q: Any) -> Any:
    """Exact sign of a + b*L_q via the enclosure ladder; fail-loud."""
    a, b = u
    if b == 0:
        return (a > 0) - (a < 0)
    if a == 0:
        return (b > 0) - (b < 0)
    for s in (64, 1 << 12, 1 << 16, 1 << 20):
        lo, hi = lq_enclosure(q, s)
        val_lo = a + b * (lo if b > 0 else hi)
        val_hi = a + b * (hi if b > 0 else lo)
        if val_lo > 0:
            return 1
        if val_hi < 0:
            return -1
    raise OverflowError(f'ql_sign ladder exhausted: a={a} b={b} q={q}')


# Linear forms in (alpha, B0, B1) over Q[L_q] and their evaluation.


def lf(
    alpha: Any = (0, 0), B0: Any = (0, 0), B1: Any = (0, 0), const: Any = (0, 0)
) -> Any:
    """Compute lf."""
    return {'alpha': ql(*alpha), 'B0': ql(*B0), 'B1': ql(*B1), 'const': ql(*const)}


def lf_add(u: Any, v: Any) -> Any:
    """Compute lf add."""
    return {k: ql_add(u[k], v[k]) for k in u}


def lf_scale_ql(w: Any, u: Any) -> Any:
    """Compute lf scale ql."""
    return {k: ql_mul(ql(*w), u[k]) for k in u}


def lf_is_zero(u: Any) -> Any:
    """Compute lf is zero."""
    return all(c == (0, 0) for c in u.values())


def lf_eval(form: Any, al: Any, B0: Any, B1: Any) -> Any:
    """Compute lf eval."""
    out = form['const']
    for key, val in (('alpha', al), ('B0', B0), ('B1', B1)):
        out = ql_add(out, ql_mul(form[key], val))
    return out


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
    d = lambda x: cf / tscale(x) ** p
    d.label = f'c/t^p (c={c}, p={p})'
    return d


def sched_exp(c: Any) -> Any:
    """Compute sched exp."""
    cf = Fraction(c)
    d = lambda x: cf / (1 << tscale(x))
    d.label = f'c*2^-t (c={c})'
    return d


def sched_fixed(c: Any) -> Any:
    """Compute sched fixed."""
    cf = Fraction(c)
    d = lambda x: cf
    d.label = f'fixed {c}'
    return d


def sched_corr(alpha_abs: Any, K: Any, q: Any = 3) -> Any:
    """Compute sched corr."""
    aa = Fraction(alpha_abs)

    def d(x: Any) -> Any:
        y = corr_y(x, q, K)
        return aa * y / (1 + y)

    d.label = 'delta_C (survival exhibit)'
    return d


# ------------------------------------------------------------- checks


def h1_enclosure(ch: Any) -> None:
    """Compute h1 enclosure."""
    lo53, _ = lq_enclosure(3, 53)
    _, hi306 = lq_enclosure(3, 306)
    ok = lo53 >= Fraction(84, 53) and hi306 <= Fraction(485, 306)
    ok &= (1 << 84) < 3**53 and 3**306 < (1 << 485)
    for q in (3, 5, 9):
        ok &= ql_sign(ql(-1, 1), q) > 0  # L_q > 1
    ok &= ql_sign(ql(Fraction(4, 7), -1), 3) < 0  # L3 - 1 > 4/7
    ch.check(
        'H1 enclosure ladder selftest (84/53 < L3 < 485/306 '
        're-proved; L_q > 1; L3 - 1 > 4/7)',
        ok,
    )


def h2_identity(ch: Any) -> None:
    """Compute h2 identity."""
    ok = True
    for _q in (3, 5, 9):
        for K in (2, 3, 4, 6, 8, 10, 12):
            comb = lf_add(E_C_form(K), lf_scale_ql((-1, 1), E_D_form(K)))
            comb = lf_add(comb, lf(B1=(K, 0)))
            comb = lf_add(comb, lf_scale_ql((-1, 1), lf(B0=(K, 0))))
            ok &= lf_is_zero(comb)
    ch.check(
        'H2 cancellation identity E_C + (L_q-1)E_D + K*B1 + '
        'K(L_q-1)B0 == 0 (per-coordinate, q in {3,5,9}) — the '
        'margin-transfer engine of step (3)',
        ok,
    )


def _schedules(K: Any, quick: bool) -> Any:
    scheds = [sched_fixed(1)]
    grid = (
        ((1, 0), (1, 1), (1, 2))
        if quick
        else (
            (1, 0),
            (1, 1),
            (1, 2),
            (1, 5),
            (Fraction(1, 100), 1),
            (Fraction(1, 100), 3),
            (100, 1),
            (Fraction(1, 2), 2),
        )
    )
    scheds += [sched_poly(c, p) for (c, p) in grid]
    scheds += [sched_exp(1)] if quick else [sched_exp(1), sched_exp(100)]
    scheds += [sched_corr(1, K, 3)]
    return scheds


def h3_battery(ch: Any, quick: bool) -> None:
    """Compute h3 battery."""
    q, K, m = 3, 8, 0
    U = U_for(q)
    xi, pot_i = U.index((1, 0)), U.index((1, 1))
    L1m = (Fraction(-1), Fraction(1))  # L3 - 1
    INSTANCES = [
        ('alpha=1', ql(1), ql(0), ql(0)),
        ('alpha=-1', ql(-1), ql(0), ql(0)),
        ('zero (pure gamma)', ql(0), ql(0), ql(0)),
        ('alpha=-1,B0=-1', ql(-1), ql(-1), ql(0)),
        ('B0=1', ql(1), ql(1), ql(0)),
        ('B1=1', ql(1), ql(0), ql(1)),
        ('boundary alpha=-1,B1=-(L3-1)', ql(-1), ql(0), ql_scale(-1, L1m)),
        ('alpha=-1,B0=1/2,B1=-(L3-1)', ql(-1), ql(Fraction(1, 2)), ql_scale(-1, L1m)),
    ]
    scheds = _schedules(K, quick)
    ok_all, details, kills = True, [], 0
    for dl in scheds:
        for label, al, B0, B1 in INSTANCES:
            EC = lf_eval(E_C_form(K), al, B0, B1)
            ED = lf_eval(E_D_form(K), al, B0, B1)
            killed = None
            # named case DESC: E_D >= 0 vs the strict -delta < 0
            # (zero correction, m = 0: the response IS E_D exactly)
            if ql_sign(ED, q) >= 0:
                x0 = desc_member(K + 8, 0)
                if not (dl(x0) > 0):
                    raise AssertionError('check failed: dl(x0) > 0')
                killed = 'DESC'
            # named case JUMP_X1 (B1 > 0): word 0^K, zero log
            # correction; exact response -K*alpha + D_x*B0 + D_pot*B1
            # with D_pot >= t — divergence needs only delta > 0
            if killed is None and ql_sign(B1, q) > 0:
                for t in (60, 120, 186, 400):
                    x0 = jumpx1_member(t, 3, K, q)
                    v = wvec(x0, K, U, m, q)
                    if not (v['D'][pot_i] >= t):
                        raise AssertionError('check failed: v["D"][pot_i] >= t')
                    tot = ql_scale(-K, al)
                    tot = ql_add(tot, ql_scale(v['D'][xi], B0))
                    tot = ql_add(tot, ql_scale(v['D'][pot_i], B1))
                    if ql_sign(tot, q) > 0:
                        killed = f'JUMP_X1 t={t}'
                        break
            # named case JUMP_X (B0 > 0): one odd step, log part
            # alpha*(L_q - K) + alpha*eps_J; eps_J absorbed adversely
            # by Lemma E1 (|alpha*eps_J| < |alpha|*2y_J)
            if killed is None and ql_sign(B0, q) > 0:
                for t in (60, 120, 186, 400):
                    x0 = jumpx_member(t, 1, K, q)
                    v = wvec(x0, K, U, m, q)
                    if not (al[1] == 0):
                        raise AssertionError('check failed: al[1] == 0')
                    tot = ql(-K * al[0], al[0])
                    tot = ql_add(tot, ql_scale(v['D'][xi], B0))
                    yJ = Fraction(1 << (K - 1), q * x0)
                    tot = ql_add(tot, ql(-abs(al[0]) * 2 * yJ))
                    if ql_sign(tot, q) > 0:
                        killed = f'JUMP_X t={t}'
                        break
            # named case far CLIMB: E_D < 0 and B0, B1 <= 0, so the
            # identity forces E_C > 0; member margin E_C - |alpha|*2y_C
            if killed is None:
                if not (ql_sign(ED, q) < 0):
                    raise AssertionError('check failed: ql_sign(ED, q) < 0')
                if not (ql_sign(B0, q) <= 0 and ql_sign(B1, q) <= 0):
                    raise AssertionError(
                        'check failed: ql_sign(B0, q) <= 0 and ql_sign(B1, q) <= 0'
                    )
                if ql_sign(EC, q) > 0:
                    for t in (K + 6, 90, 186):
                        x0 = climb_member(t, 0, q)
                        yC = corr_y(x0, q, K)
                        adv = ql(-abs(al[0]) * 2 * yC, -abs(al[1]) * 2 * yC)
                        if ql_sign(ql_add(EC, adv), q) > 0:
                            killed = f'CLIMB t={t}'
                            break
            ok_all &= killed is not None
            kills += killed is not None
            if killed is None:
                details.append(f'NOT KILLED: {label} under {dl.label}')
    ch.check(
        f'H3 D3-UK battery: {len(INSTANCES)} instances x '
        f'{len(scheds)} schedules = {kills} kills, every one via '
        "the proof's named case with an exact member certificate",
        ok_all,
        detail='; '.join(details) if details else None,
    )


def h4_qsweep(ch: Any, quick: bool) -> None:
    """Compute h4 qsweep."""
    ok = True
    for q in (5, 9):
        K = 4
        cells = ((Fraction(1), 1),) if quick else ((Fraction(1), 1), (Fraction(1), 3))
        for c, p in cells:
            dl = sched_poly(c, p)
            wit = None
            for t in range(K + 6, 4000):
                x0 = climb_member(t, 0, q)
                if dl(x0) >= 2 * corr_y(x0, q, K):
                    wit = t
                    break
            ok &= wit is not None
            if wit is not None:
                x2 = climb_member(wit + 60, 0, q)
                ok &= dl(x2) >= 2 * corr_y(x2, q, K)
        ok &= ql_sign(ql(-1, 1), q) > 0  # gain K(L_q - 1) > 0
    ch.check(
        'H4 q-sweep: anchor witnesses at q in {5, 9} with '
        'persistence at t + 60; climb gain K(L_q - 1) positive '
        '(mechanism only — fence F5)',
        ok,
    )


def main() -> Any:
    """Run the evidence verification suite."""
    args = evidence_parser(description='L202 D3-UK schedule-uniform kill').parse_args()
    ch = Checker()
    quick = args.quick
    h1_enclosure(ch)
    h2_identity(ch)
    h3_battery(ch, quick)
    h4_qsweep(ch, quick)
    return ch.finish()


if __name__ == '__main__':
    sys.exit(main())
