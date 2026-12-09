"""Machine evidence for L203 (the s3 confrontation).

Checks every finite ingredient of the five-branch case map in exact
arithmetic (integers and Fractions; no floats). Sign decisions on
limit expressions a + b*L_q route through the certified enclosure
ladder p/s < L_q < (p+1)/s re-proved from big-int powers at every
run; window corrections enter only through the one-sided rational
bounds of Lemmas E1/E2 (L201 _proof.md page), always on the adverse side.

  S1. Enclosure selftest (84/53 < L3 < 485/306 re-proved; L_q > 1).
  S2. Lemma V: start-value profiles pinned member-by-member on the
      (q, K, m) grid — block-form depth slots read exactly t (CLIMB
      pot-form / DESC x-form) resp. K, K - 1 (jump starts), and every
      rest-form valuation plus the mod-2^m class is CONSTANT across
      deep members (t in three scales, w in four offsets). Since
      R(x_0) = alpha*log2 x_0 + sum beta_u nu2(u(x_0)) + gamma, the
      pinned profile IS the displayed value formula
      R(x_0) = alpha*log2 x_0 + B*t + c with c a pinned constant.
      Full: 1296 profiles (q in {3, 5, 9}); quick: q = 3 (432).
  S3. The collapse-dichotomy battery: 10 instances dispatched
      EXACTLY as the case map — five non-collapsed instances produce
      their named explicit window with Delta R > 0 (CLIMB / DESC /
      JUMP_X1 / JUMP_X, certified with exact member witnesses); the
      collapsed instances verify (alpha, B0, B1) = (0, 0, 0) with
      E_C = E_D = 0 exactly, base-family windows exactly zero, then
      dispatch to the base-family value test (constant above level =
      one-member violation), the pure-gamma cycle kill (telescoping
      exactly 0 around a realized cycle, one above-level edge), the
      vacuous verdict (no residue above level), or the D4 routing.
  S4. Pure-gamma digraphs: the K-window transition on Z/2^m built by
      COMPLETE 2^(m+K) enumeration with determinism asserted at two
      lifts of every start class; strong connectivity plus a realized
      cycle through every residue on the committed grid (K in
      {2, 4, 8} x m in {0, 2, 4}, q = 3; quick: K in {2, 4}).
  S5. Requirement-OFF above-level re-kill at alpha > 0: for two
      parameter instances, deep members of all four families are
      certified above the level r_0 = 10 by the adverse one-sided
      bound alpha*log2(x_0) >= alpha*(bit_length - 1) plus the exact
      non-log start value, and the CLIMB re-kill margin E_C - |alpha|*2y_C is certified
      positive — the L202 kill re-fires inside the region.

The family constructors and the Q[L_q] limit-expression layer below
are a fresh trimmed re-derivation of the door-3 exact core, vendored
per the evidence self-containment ruling. The window/increment
evaluator underlying them is the one cross-checked against the L167
canonical evaluator by the L201 evidence's mechanical gate (leg G7);
that gate carries the load for the whole d3 lane and is not
duplicated here.

Runtime: --quick ~0.1 s; full ~0.1 s. Exit 0 = all checks pass.
"""

from __future__ import annotations

import sys
from collections import deque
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


# E_C/E_D as direct evaluations (alpha, B0, B1 are ql pairs with the
# L_q coordinate zero throughout this suite's instances):
# E_C = alpha*K*(L_q - 1) - K*B1, E_D = -K*(alpha + B0).


def ec(K: Any, al: Any, B1: Any) -> Any:
    """Compute ec."""
    if not (al[1] == 0 and B1[1] == 0):
        raise AssertionError('check failed: al[1] == 0 and B1[1] == 0')
    return (Fraction(-K) * al[0] - K * B1[0], Fraction(K) * al[0])


def ed(K: Any, al: Any, B0: Any) -> Any:
    """Compute ed."""
    if not (al[1] == 0 and B0[1] == 0):
        raise AssertionError('check failed: al[1] == 0 and B0[1] == 0')
    return (Fraction(-K) * (al[0] + B0[0]), Fraction(0))


# Family member constructors.


def climb_member_odd(t: Any, j: Any, q: Any = 3) -> Any:
    """CLIMB member with EXACT potential depth: u_pot(x_0) = 2^t v, v odd, so nu2(u_pot(x_0)) = t exactly — the depth Lemma V reads.

    At q = 3 this is x_0 = 2^t (2j + 1) - 1, the anchor's canonical form.
    """
    d = q - 2
    v = pow(2, -t, d) if d > 1 else 1
    if v % 2 == 0:
        v += d  # d odd, so parity flips
    v += 2 * d * j
    x0, rem = divmod((1 << t) * v - 1, d)
    if not (rem == 0 and x0 & 1):
        raise AssertionError('check failed: rem == 0 and x0 & 1')
    if not (nu2(d * x0 + 1) == t):
        raise AssertionError('check failed: nu2(d * x0 + 1) == t')
    return x0


def desc_member(t: Any, w: Any) -> Any:
    """Compute desc member."""
    return (1 << t) * (2 * w + 1)


def jumpx1_member(t: Any, w: Any, K: Any, q: Any = 3) -> Any:
    """Compute jumpx1 member."""
    return (1 << K) * climb_member_odd(t, w, q)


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


def corr_y(x0: Any, q: Any, K: Any) -> Any:
    """Compute corr y."""
    return Fraction(cK_allones(K, q), (q**K) * x0)


# ----------------------------------------------- s3 instruments (fresh)


def start_profile(x0: Any, U: Any, m: Any) -> Any:
    """(nu2(u(x0)) per form, class mod 2^m) — the start-value data."""
    prof = []
    for c, a in U:
        v = c * x0 + a
        if not (v != 0):
            raise AssertionError('check failed: v != 0')
        prof.append(nu2(v))
    return tuple(prof), x0 & ((1 << m) - 1)


def tq_digraph(K: Any, m: Any, q: Any = 3) -> Any:
    """Realized K-window transition digraph on Z/2^m by complete enumeration of the 2^(m+K) start classes; edge determinism is asserted at two lifts of every class.

    Every edge is realized by the full residue class mod 2^(m+K) of its generating start — hence by members above every n0.
    """
    adj = {h: set() for h in range(1 << m)}
    wit = {}
    mod = 1 << (m + K)
    mask = (1 << m) - 1
    for cls in range(mod):
        x1 = cls + (mod << 40)
        x2 = cls + (mod << 41)
        xs1, xs2 = windowq(x1, K, q), windowq(x2, K, q)
        w1 = tuple(x & 1 for x in xs1[:-1])
        w2 = tuple(x & 1 for x in xs2[:-1])
        if not (w1 == w2):  # word determinism
            raise AssertionError('check failed: w1 == w2')
        h1a, h1b = xs1[K] & mask, xs2[K] & mask
        if not (h1a == h1b):  # endpoint determinism
            raise AssertionError('check failed: h1a == h1b')
        adj[cls & mask].add(h1a)
        wit.setdefault((cls & mask, h1a), cls)
    return adj, wit


def cycle_through(adj: Any, h: Any) -> Any:
    """A realized cycle through h (BFS back to h), or None."""
    prev = {}
    dq = deque(sorted(adj[h]))
    for s in sorted(adj[h]):
        prev.setdefault(s, h)
    while dq:
        u = dq.popleft()
        if u == h:
            break
        for v in sorted(adj[u]):
            if v not in prev:
                prev[v] = u
                dq.append(v)
    if h not in prev:
        return None
    path = [h]
    u = h
    while True:
        u = prev[u]
        path.append(u)
        if u == h:
            break
    return list(reversed(path))  # h, ..., h


# ------------------------------------------------------------- checks


def s1_enclosure(ch: Any) -> None:
    """Compute s1 enclosure."""
    lo53, _ = lq_enclosure(3, 53)
    _, hi306 = lq_enclosure(3, 306)
    ok = lo53 >= Fraction(84, 53) and hi306 <= Fraction(485, 306)
    ok &= (1 << 84) < 3**53 and 3**306 < (1 << 485)
    for q in (3, 5, 9):
        ok &= ql_sign(ql(-1, 1), q) > 0  # L_q > 1
    ch.check(
        'S1 enclosure ladder selftest (84/53 < L3 < 485/306 '
        're-proved; L_q > 1 at q in {3, 5, 9})',
        ok,
    )


def s2_lemma_v(ch: Any, quick: bool) -> None:
    """Compute s2 lemma v."""
    qs = (3,) if quick else (3, 5, 9)
    tested, ok, detail = 0, True, None
    for q in qs:
        U = U_for(q)
        xi = U.index((1, 0))
        pi = U.index((q - 2, 1)) if q != 3 else U.index((1, 1))
        for K in (2, 4, 8):
            for m in (0, 2, 4):
                for fam in ('CLIMB', 'DESC', 'JX1', 'JX'):
                    pinned = None
                    for t in (K + m + 8, 60, 186):
                        for j in (0, 1, 5, 1 << 20):
                            if fam == 'CLIMB':
                                x0 = climb_member_odd(t, j, q)
                                depth = {pi: t, xi: 0}
                            elif fam == 'DESC':
                                x0 = desc_member(t, j)
                                depth = {xi: t, pi: 0}
                            elif fam == 'JX1':
                                x0 = jumpx1_member(t, j, K, q)
                                depth = {xi: K, pi: 0}
                            else:
                                x0 = jumpx_member(t, j + 1, K, q)
                                depth = {xi: K - 1}
                            prof, h0 = start_profile(x0, U, m)
                            for slot, want in depth.items():
                                if prof[slot] != want:
                                    ok = False
                                    detail = (
                                        f'depth q={q} K={K} m={m} {fam} t={t} j={j}'
                                    )
                            rest = (
                                *tuple(
                                    prof[i] for i in range(len(U)) if i not in depth
                                ),
                                h0,
                            )
                            if pinned is None:
                                pinned = rest
                            if rest != pinned:
                                ok = False
                                detail = f'pin q={q} K={K} m={m} {fam} t={t} j={j}'
                            tested += 1
    ch.check(
        f'S2 Lemma V: {tested} start profiles pinned on the '
        f'(q, K, m) grid (q in {qs}; depth slots exact, rest '
        'valuations and mod-2^m class constant across deep '
        'members) — the displayed value formulas member-by-member',
        ok,
        detail=detail,
    )


REST3 = [(1, -1), (1, 3), (3, 1)]


def s3_dichotomy(ch: Any) -> None:
    """Compute s3 dichotomy."""
    q, K, m = 3, 8, 2
    U = U_for(q)
    xi, pi = U.index((1, 0)), U.index((1, 1))
    ri = [U.index(u) for u in REST3]
    Z, F = ql(0), Fraction
    # (label, alpha, B0, B1, rest betas, gamma table, r0, expected)
    B = [
        ('N1 alpha=1', ql(1), Z, Z, (0, 0, 0), (0, 0, 0, 0), F(0), 'CLIMB'),
        ('N2 alpha=-1', ql(-1), Z, Z, (0, 0, 0), (0, 0, 0, 0), F(0), 'DESC'),
        ('N3 B1=1', ql(1), Z, ql(1), (0, 0, 0), (0, 0, 0, 0), F(0), 'JUMP_X1'),
        ('N4 B0=1', ql(1), ql(1), Z, (0, 0, 0), (0, 0, 0, 0), F(0), 'JUMP_X'),
        ('N5 a=-2,B0=-1', ql(-2), ql(-1), Z, (0, 0, 0), (0, 0, 0, 0), F(0), 'DESC'),
        (
            'C1 rest,c_C>r0',
            Z,
            Z,
            Z,
            (F(1, 2), F(-1, 3), F(2)),
            (0, 0, 0, 0),
            F(0),
            'CLIMB-VALUE',
        ),
        ('C2 gamma0>r0', Z, Z, Z, (F(-1), 0, 0), (F(3), 0, 0, 0), F(2), 'DESC-VALUE'),
        ('C3 pure-gamma cycle', Z, Z, Z, (0, 0, 0), (0, F(2), 0, 0), F(1), 'CYCLE'),
        (
            'C4 pure-gamma vacuous',
            Z,
            Z,
            Z,
            (0, 0, 0),
            (0, F(1, 2), 0, F(1, 4)),
            F(1),
            'VACUOUS',
        ),
        (
            'C5 rest,both<=r0',
            Z,
            Z,
            Z,
            (F(-2), F(1), 0),
            (0, 0, 0, 0),
            F(0),
            'ROUTED-D4',
        ),
    ]
    adj, wit = tq_digraph(K, m, q)
    ok_all, details = True, []
    for label, al, B0, B1, rest, gam, r0, want in B:
        EC, ED = ec(K, al, B1), ed(K, al, B0)
        got = None
        # non-collapsed horn: the named explicit window, proof order
        if ql_sign(ED, q) > 0:
            x0 = desc_member(K + m + 8, 0)
            v = wvec(x0, K, U, m, q)
            if not (v['h0'] == v['h1'] == 0):  # Delta gamma = 0
                raise AssertionError('check failed: v["h0"] == v["h1"] == 0')
            got = 'DESC'  # Delta R = E_D > 0 exact
        elif ql_sign(B1, q) > 0:
            for t in (60, 120, 186, 400):
                x0 = jumpx1_member(t, 3, K, q)
                v = wvec(x0, K, U, m, q)
                tot = ql_scale(-K, al)
                tot = ql_add(tot, ql_scale(v['D'][xi], B0))
                tot = ql_add(tot, ql_scale(v['D'][pi], B1))
                for i, b in zip(ri, rest):
                    tot = ql_add(tot, ql_scale(v['D'][i], ql(b)))
                tot = ql_add(tot, ql(gam[v['h1']] - gam[v['h0']]))
                if ql_sign(tot, q) > 0:
                    got = 'JUMP_X1'
                    break
        elif ql_sign(B0, q) > 0:
            for t in (60, 120, 186, 400):
                x0 = jumpx_member(t, 1, K, q)
                v = wvec(x0, K, U, m, q)
                if not (al[1] == 0):
                    raise AssertionError('check failed: al[1] == 0')
                tot = ql(-K * al[0], al[0])
                tot = ql_add(tot, ql_scale(v['D'][xi], B0))
                for i, b in zip(ri, rest):
                    tot = ql_add(tot, ql_scale(v['D'][i], ql(b)))
                tot = ql_add(tot, ql(gam[v['h1']] - gam[v['h0']]))
                yJ = Fraction(1 << (K - 1), q * x0)
                tot = ql_add(tot, ql(-abs(al[0]) * 2 * yJ))
                if ql_sign(tot, q) > 0:
                    got = 'JUMP_X'
                    break
        elif ql_sign(EC, q) > 0:
            for t in (K + m + 8, 90, 186):
                x0 = climb_member_odd(t, 0, q)
                yC = corr_y(x0, q, K)
                margin = ql_add(EC, ql(-abs(al[0]) * 2 * yC, -abs(al[1]) * 2 * yC))
                if ql_sign(margin, q) > 0:
                    got = 'CLIMB'
                    break
        else:
            # collapse horn: exact zeros (the (b1) assertion)
            if not (al == ql(0) and ql(0) == B0 and ql(0) == B1):
                raise AssertionError(
                    'check failed: al == ql(0) and B0 == ql(0) and B1 == ql(0)'
                )
            if not (ql(0) == EC and ql(0) == ED):
                raise AssertionError('check failed: EC == ql(0) and ED == ql(0)')
            # base-family value constants (exact rationals: alpha = 0)
            cD = cC = None
            for t in (K + m + 8, 60, 186):
                for j in (0, 1, 5):
                    xD = desc_member(t, j)
                    pD, hD = start_profile(xD, U, m)
                    vD = sum(b * pD[i] for i, b in zip(ri, rest)) + gam[hD]
                    xC = climb_member_odd(t, j, q)
                    pC, hC = start_profile(xC, U, m)
                    vC = sum(b * pC[i] for i, b in zip(ri, rest)) + gam[hC]
                    cD = vD if cD is None else cD
                    cC = vC if cC is None else cC
                    if not (vD == cD and vC == cC):  # value constancy
                        raise AssertionError('check failed: vD == cD and vC == cC')
            if cD > r0:
                x0 = desc_member(K + m + 8, 0)
                v = wvec(x0, K, U, m, q)
                dr = (
                    sum(b * v['D'][i] for i, b in zip(ri, rest))
                    + gam[v['h1']]
                    - gam[v['h0']]
                )
                if not (dr == 0):  # Delta R = 0 exactly
                    raise AssertionError('check failed: dr == 0')
                got = 'DESC-VALUE'  # 0 > -delta_r(cD) demanded
            elif cC > r0:
                x0 = climb_member_odd(K + m + 8, 0, q)
                v = wvec(x0, K, U, m, q)
                dr = (
                    sum(b * v['D'][i] for i, b in zip(ri, rest))
                    + gam[v['h1']]
                    - gam[v['h0']]
                )
                if not (dr == 0):  # alpha = 0: no correction
                    raise AssertionError('check failed: dr == 0')
                got = 'CLIMB-VALUE'
            elif all(b == 0 for b in rest):
                above = [h for h in range(1 << m) if gam[h] > r0]
                if not above:
                    got = 'VACUOUS'
                else:
                    h = above[0]
                    cyc = cycle_through(adj, h)
                    if cyc is not None and cyc[0] == cyc[-1] == h:
                        # telescoping around the cycle is exactly 0;
                        # the h-edge demands <= -delta_r(gam[h]) < 0
                        tele = sum(
                            gam[cyc[k + 1]] - gam[cyc[k]] for k in range(len(cyc) - 1)
                        )
                        if not (tele == 0):
                            raise AssertionError('check failed: tele == 0')
                        if not (
                            all(
                                (cyc[k], cyc[k + 1]) in wit for k in range(len(cyc) - 1)
                            )
                        ):
                            raise AssertionError(
                                'check failed: all((cyc[k], cyc[k + 1]) in wit for k in range(len(cyc) - 1))'
                            )
                        got = 'CYCLE'
            else:
                got = 'ROUTED-D4'
        ok_all &= got == want
        if got != want:
            details.append(f'{label}: got {got}, want {want}')
    ch.check(
        f'S3 collapse-dichotomy battery: {len(B)} instances '
        'dispatched exactly as the case map (named windows for '
        'the non-collapsed horn; exact zeros + value test / '
        'cycle kill / vacuous / D4 routing for the collapsed)',
        ok_all,
        detail='; '.join(details) if details else None,
    )


def s4_digraphs(ch: Any, quick: bool) -> None:
    """Compute s4 digraphs."""
    ks = (2, 4) if quick else (2, 4, 8)
    built, ok, detail = 0, True, None
    for K in ks:
        for m in (0, 2, 4):
            adj, _ = tq_digraph(K, m, 3)
            n = 1 << m
            for h in range(n):
                seen, stack = {h}, [h]
                while stack:
                    u = stack.pop()
                    for vtx in adj[u]:
                        if vtx not in seen:
                            seen.add(vtx)
                            stack.append(vtx)
                if len(seen) != n:
                    ok, detail = False, f'K={K} m={m}: not strongly conn.'
                if cycle_through(adj, h) is None:
                    ok, detail = False, f'K={K} m={m}: no cycle via {h}'
            built += 1
    ch.check(
        f'S4 pure-gamma digraphs: {built} complete 2^(m+K) '
        'enumerations (determinism at two lifts per class), all '
        'strongly connected with a realized cycle through every '
        'residue (committed grid only — fence G2)',
        ok,
        detail=detail,
    )


def s5_above_level(ch: Any) -> None:
    """Compute s5 above level."""
    q, K = 3, 8
    r0 = Fraction(10)
    ok, detail, members_above = True, None, 0
    for al, B0, B1 in (
        (ql(1), ql(0), ql(0)),
        (ql(1), ql(Fraction(-1, 2)), ql(Fraction(-1, 3))),
    ):
        EC = ec(K, al, B1)
        if not (ql_sign(EC, q) > 0):  # alpha > 0, B1 <= 0
            raise AssertionError('check failed: ql_sign(EC, q) > 0')
        t = 186
        a, b0, b1 = al[0], B0[0], B1[0]
        members = (
            (climb_member_odd(t, 0, q), b1 * t),  # B1 * nu2(x+1)
            (desc_member(t, 0), b0 * t),  # B0 * nu2(x)
            (jumpx1_member(t, 0, K, q), b0 * K),
            (jumpx_member(t, 1, K, q), b0 * (K - 1)),
        )
        for x0, nonlog in members:
            lower = a * (x0.bit_length() - 1) + nonlog
            if not lower > r0:
                ok, detail = False, f'member {x0.bit_length()}b at level'
            members_above += 1
        # the violating window: far CLIMB, E_C > 0 dominates the
        # adverse correction — the L202 kill re-fires in the region
        xC = members[0][0]
        yC = corr_y(xC, q, K)
        margin = ql_add(EC, ql(-abs(a) * 2 * yC))
        if not ql_sign(margin, q) > 0:
            ok, detail = False, 're-kill margin not positive'
    ch.check(
        f'S5 requirement-OFF re-kill at alpha > 0: 2 instances, '
        f'{members_above} members certified above level r0 = 10 '
        'by the adverse bit-length bound; CLIMB re-kill margins '
        'E_C - |alpha|*2y_C positive (routing verdict for the '
        'rest — fence G3)',
        ok,
        detail=detail,
    )


def main() -> Any:
    """Run the evidence verification suite."""
    args = evidence_parser(description='L203 s3 confrontation').parse_args()
    ch = Checker()
    quick = args.quick
    s1_enclosure(ch)
    s2_lemma_v(ch, quick)
    s3_dichotomy(ch)
    s4_digraphs(ch, quick)
    s5_above_level(ch)
    return ch.finish()


if __name__ == '__main__':
    sys.exit(main())
