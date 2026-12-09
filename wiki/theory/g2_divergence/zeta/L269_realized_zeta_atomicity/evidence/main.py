#!/usr/bin/env python3
"""Evidence for L269 (realized-zeta atomicity with determinant packaging).

What this checks
----------------
1. Rotation stability (Lemma 1 consequence): chi(W) == chi(sigma W)
   for EVERY word with r <= 5, E <= 12, all c in {-1, +1, +5}.
2. Power stability (Lemma 2): the exact identity
   R(V^m) d(V) = R(V) d(V^m) for every word with r <= 4, E <= 10 and
   m <= 3, plus chi(V^m) == chi(V) and x(V^m) == x(V) (exact
   Fractions) whenever realized; and a corruption probe (the
   identity must fail with R(V^m) shifted -- the check has teeth).
3. Fresh reduced-depth census (criterion of L268, re-implemented):
   the derived atom set equals the pinned primitive necklaces
   truncated to depth, per c.
4. Census bookkeeping at EVERY cell to depth: the ray word count
   N_words(r, E) = SUM of r0 over ray atoms (Lemma 3); the log-zeta
   coefficient identity r [u^r z^E] log zeta == N_words (exact
   Fractions); the CORRECTED Mobius display r prim(r, E) =
   SUM_{m | gcd} mu(m) N_words(r/m, E/m); and the mutation check
   that the spurious variant (extra factor r/m) FAILS on the real
   census -- first failing cell asserted to be (2, 2) at c = -1.
5. Determinant packaging on the freshly derived atoms: det(I - B_c)
   by the cycle-decomposition route == by Newton's identities from
   traces (exact Fractions) == PROD (1 - u^{r0} z^{E0});
   [u^n z^E] tr(B_c^n) == fresh census N_words(n, E) for every
   n <= depth (traces computed by direct edge-walking, independent
   of the cycle shortcut); exp(-SUM tr(B_c^n)/n) == det(I - B_c)
   coefficientwise to u-degree depth.
6. Full mode only: the same determinant packaging on the PINNED atom
   sets at the certified depths 26/26/8 -- both det routes equal the
   part-(b) product displays; the trace leg matches the atom-power
   expansion (a combinatorial identity check on pinned data, labeled
   as such).
7. Cycle-half tie (part (c) base): x((2)^m) == 1 exactly for all
   m <= 26 at c = +1 -- powers of the trivial atom realize only the
   trivial cycle.

Exact integer/rational arithmetic only; deterministic. Exit 0 iff
all pass. Runtime: ~0.15 s (--quick), ~0.5 s (full; dominated by
the c = +1 r <= 10 enumeration and the depth-26 pinned exp-log).
"""

from __future__ import annotations

import sys
from fractions import Fraction
from itertools import combinations
from math import gcd
from typing import Any

from tools import Checker, evidence_parser

# Certified full-depth census pins (recorded constants; certified at
# r <= 26 twins / r <= 8 control -- context for part (b), never
# re-proved here; the fresh census below is reduced-depth).
PIN_ATOMS = {
    -1: ((1,), (1, 2), (1, 1, 1, 2, 1, 1, 4)),
    +1: ((2,),),
    +5: ((2,), (3,), (1, 1, 3), (1, 2, 2)),
}
PIN_DEPTH = {-1: 26, +1: 26, +5: 8}


# ------------------------------------------------------- word calculus


def R_of(word: Any) -> Any:
    """R(W) = SUM_{i=0}^{r-1} 3^{r-1-i} 2^{A_i} with A_0 = 0."""
    r = len(word)
    total, A = 0, 0
    for i in range(r):
        total += 3 ** (r - 1 - i) * 2**A
        A += word[i]
    return total


def d_of(word: Any) -> Any:
    """d(W) = 2^E - 3^r."""
    return 2 ** sum(word) - 3 ** len(word)


def chi(word: Any, c: Any) -> Any:
    """The L268(a) criterion: sector sign + divisibility."""
    d, R = d_of(word), R_of(word)
    return (d > 0) == (c > 0) and (c * R) % d == 0


def x_of(word: Any, c: Any) -> Any:
    """Realizing value x(W) = c R(W)/d(W) as an exact Fraction."""
    return Fraction(c * R_of(word), d_of(word))


def canon(word: Any) -> Any:
    """Necklace representative: lexicographically least rotation."""
    return min(tuple(word[i:] + word[:i]) for i in range(len(word)))


def is_primitive(word: Any) -> Any:
    """Return whether is primitive holds."""
    r = len(word)
    return not any(r % p == 0 and word == word[:p] * (r // p) for p in range(1, r))


def sector_window(c: Any, r: Any) -> Any:
    """Exact integer E-window for realized words at (c, r)."""
    if c < 0:
        E = r
        while 3**r > 2 ** (E + 1):
            E += 1
        return range(r, E + 1)  # r <= E, 2^E < 3^r
    E_min = 1
    while 2**E_min <= 3**r:
        E_min += 1
    E_cap = {1: 2 * r, 5: 3 * r}[c]
    return range(E_min, E_cap + 1)


def enumerate_realized(c: Any, depth: Any) -> Any:
    """All realized words with r <= depth, freshly from the criterion: per cell (r, E), walk the C(E-1, r-1) words as partial-sum combinations, test R mod |d| incrementally."""
    hits = set()
    for r in range(1, depth + 1):
        pow3 = [3**k for k in range(r)]
        for E in sector_window(c, r):
            dd = abs(2**E - 3**r)
            base = pow3[r - 1] % dd  # the A_0 = 0 term
            M = [[(pow3[r - 2 - i] << a) % dd for a in range(E)] for i in range(r - 1)]
            c_mod = abs(c) % dd
            for As in combinations(range(1, E), r - 1):
                acc = base
                for i, a in enumerate(As):
                    acc += M[i][a]
                if (c_mod * acc) % dd == 0:
                    word = tuple(b - a for a, b in zip((0, *As), (*As, E)))
                    hits.add(word)
    return hits


def all_words(r_max: Any, e_max: Any) -> Any:
    """Compute all words."""
    for r in range(1, r_max + 1):
        for E in range(r, e_max + 1):
            for As in combinations(range(1, E), r - 1):
                yield tuple(b - a for a, b in zip((0, *As), (*As, E)))


def mobius(n: Any) -> Any:
    """Compute mobius."""
    m, out = n, 1
    p = 2
    while p * p <= m:
        if m % p == 0:
            m //= p
            if m % p == 0:
                return 0
            out = -out
        p += 1
    return -out if m > 1 else out


# ------------------- polynomials in Q[u, z] as {(du, dz): coeff} -----

ONE = {(0, 0): 1}


def padd(a: Any, b: Any) -> Any:
    """Compute padd."""
    r = dict(a)
    for k, v in b.items():
        r[k] = r.get(k, 0) + v
        if r[k] == 0:
            del r[k]
    return r


def pmul(a: Any, b: Any, umax: Any = None) -> Any:
    """Compute pmul."""
    r = {}
    for (i1, j1), v1 in a.items():
        for (i2, j2), v2 in b.items():
            if umax is not None and i1 + i2 > umax:
                continue
            k = (i1 + i2, j1 + j2)
            r[k] = r.get(k, 0) + v1 * v2
            if r[k] == 0:
                del r[k]
    return r


def pscale(a: Any, s: Any) -> Any:
    """Compute pscale."""
    return {k: s * v for k, v in a.items() if s * v != 0}


def ptrunc(a: Any, umax: Any) -> Any:
    """Compute ptrunc."""
    return {k: v for k, v in a.items() if k[0] <= umax and v != 0}


def atom_product(atoms: Any) -> Any:
    """PROD over atoms (1 - u^{r0} z^{E0}) -- the truncated zeta^{-1} of part (b)/(d)."""
    det = ONE
    for w0 in atoms:
        det = pmul(det, padd(ONE, {(len(w0), sum(w0)): -1}))
    return det


# ------------------------------------ the automaton B_c of part (d) --


def build_automaton(atoms: Any) -> Any:
    """States = (atom, position); one edge per state to its cyclic successor with weight u z^{letter}.

    Returns the successor list [(target, (du, dz)), ...].
    """
    edges = []
    for w0 in atoms:
        base, r0 = len(edges), len(w0)
        for i in range(r0):
            edges.append((base + (i + 1) % r0, (1, w0[i])))
    return edges


def traces_by_walking(edges: Any, depth: Any) -> Any:
    """Tr(B^n) for n = 1..depth by DIRECT edge-walking from every state (no use of the cycle structure): closed length-n walks with their weight monomials."""
    n_states = len(edges)
    traces = {}
    for n in range(1, depth + 1):
        tr = {}
        for s0 in range(n_states):
            s, du, dz = s0, 0, 0
            for _ in range(n):
                t, (eu, ez) = edges[s]
                du, dz, s = du + eu, dz + ez, t
            if s == s0:
                tr[(du, dz)] = tr.get((du, dz), 0) + 1
        traces[n] = tr
    return traces


def det_cycle_route(edges: Any) -> Any:
    """Det(I - B) = PROD over the automaton's cycles of (1 - cycle weight); verifies B is a disjoint union of cycles."""
    n_states = len(edges)
    if not (sorted(t for t, _ in edges) == list(range(n_states))):
        raise AssertionError(
            'check failed: sorted(t for t, _ in edges) == list(range(n_states))'
        )
    det, seen = ONE, [False] * n_states
    for s0 in range(n_states):
        if seen[s0]:
            continue
        s, du, dz = s0, 0, 0
        while not seen[s]:
            seen[s] = True
            t, (eu, ez) = edges[s]
            du, dz, s = du + eu, dz + ez, t
        if not (s == s0):
            raise AssertionError('walk left its cycle')
        det = pmul(det, padd(ONE, {(du, dz): -1}))
    return det


def det_newton_route(edges: Any) -> Any:
    """Det(I - B) = SUM_k (-1)^k e_k with the elementary symmetric functions built from power sums p_i = tr(B^i) by Newton's identities (exact Fractions) -- independent of the cycle structure."""
    n_states = len(edges)
    p = {
        n: {k: Fraction(v) for k, v in tr.items()}
        for n, tr in traces_by_walking(edges, n_states).items()
    }
    e = [{(0, 0): Fraction(1)}]
    for k in range(1, n_states + 1):
        acc = {}
        for i in range(1, k + 1):
            acc = padd(acc, pscale(pmul(e[k - i], p[i]), Fraction((-1) ** (i - 1))))
        e.append(pscale(acc, Fraction(1, k)))
    det = {}
    for k in range(n_states + 1):
        det = padd(det, pscale(e[k], Fraction((-1) ** k)))
    out = {}
    for key, v in det.items():
        if not (v.denominator == 1):
            raise AssertionError((key, v))
        if v != 0:
            out[key] = int(v)
    return out


def check_det_packaging(
    ck: Any, label: Any, atoms: Any, depth: Any, n_words: Any
) -> None:
    """Part (d) on one atom set: both det routes == atom product; trace leg == word counts when supplied; exp-log identity."""
    edges = build_automaton(atoms)
    det_cyc = det_cycle_route(edges)
    det_newton = det_newton_route(edges)
    product = atom_product(atoms)
    ck.check(
        f'{label}: det(I - B) cycle route == Newton/trace route', det_cyc == det_newton
    )
    ck.check(
        f'{label}: det(I - B) == PROD (1 - u^r0 z^E0) (truncated zeta^{{-1}})',
        det_cyc == product,
    )
    traces = traces_by_walking(edges, depth)
    ok_tr = True
    for n in range(1, depth + 1):
        got = {(n, k[1]): v for k, v in traces[n].items()}
        ok_tr &= all(du == n for du, _ in traces[n])
        want = {(n, E): v for (r, E), v in n_words.items() if r == n}
        ok_tr &= got == want
    ck.check(f'{label}: [u^n z^E] tr(B^n) == N_words(n, E), all n <= {depth}', ok_tr)
    S = {}
    for n in range(1, depth + 1):
        S = padd(S, {k: Fraction(v, n) for k, v in traces[n].items()})
    exp_s, term, neg_s = dict(ONE), dict(ONE), pscale(S, -1)
    for it in range(1, depth + 1):
        term = pscale(pmul(term, neg_s, umax=depth), Fraction(1, it))
        exp_s = padd(exp_s, term)
    ck.check(
        f'{label}: exp(-SUM tr(B^n)/n) == det(I - B) to u-degree {depth}',
        ptrunc(exp_s, depth) == ptrunc(det_cyc, depth),
    )


# --------------------------------------------------------------- main


def main() -> Any:
    """Run the evidence verification suite."""
    args = evidence_parser(
        'Verify L269: realized-zeta atomicity, '
        'census bookkeeping, and the determinant '
        'packaging.'
    ).parse_args()
    ck = Checker()
    depths = {-1: 8, +1: 8, +5: 6} if args.quick else {-1: 12, +1: 10, +5: 8}

    # 1. rotation stability of chi on all small words
    ok_rot, n_rot = True, 0
    for word in all_words(5, 12):
        sig = word[1:] + word[:1]
        for c in (-1, +1, +5):
            ok_rot &= chi(word, c) == chi(sig, c)
        n_rot += 1
    ck.check(
        f'chi rotation-stable on all {n_rot} words r <= 5, E <= 12, every c', ok_rot
    )

    # 2. power stability: the Lemma 2 identity + realization + probe
    ok_id, ok_chi, ok_x, ok_probe = True, True, True, True
    for word in all_words(4, 10):
        for m in (2, 3):
            wm = word * m
            lhs, rhs = R_of(wm) * d_of(word), R_of(word) * d_of(wm)
            ok_id &= lhs == rhs
            ok_probe &= (R_of(wm) + 2) * d_of(word) != rhs
            for c in (-1, +1, +5):
                ok_chi &= chi(wm, c) == chi(word, c)
                if chi(word, c):
                    ok_x &= x_of(wm, c) == x_of(word, c)
    ck.check('R(V^m) d(V) == R(V) d(V^m) on all words r <= 4, E <= 10, m <= 3', ok_id)
    ck.check('corrupted-R probe fails everywhere', ok_probe)
    ck.check('chi(V^m) == chi(V) on the same range', ok_chi)
    ck.check('x(V^m) == x(V) exactly whenever realized', ok_x)

    # 3 + 4. fresh census, atoms, and the bookkeeping identities
    for c in (-1, +1, +5):
        depth = depths[c]
        hits = enumerate_realized(c, depth)
        atoms = sorted({canon(w) for w in hits if is_primitive(w)})
        pinned = sorted(a for a in PIN_ATOMS[c] if len(a) <= depth)
        ck.check(
            f'c = {c:+d}, r <= {depth}: fresh atoms == pinned '
            f'atoms to depth ({len(pinned)} atoms)',
            atoms == pinned,
        )

        n_words, prim = {}, {}
        for w in hits:
            n_words[(len(w), sum(w))] = n_words.get((len(w), sum(w)), 0) + 1
        for a in atoms:
            prim[(len(a), sum(a))] = prim.get((len(a), sum(a)), 0) + 1

        # Lemma 3: N_words(r, E) == SUM of r0 over ray atoms, and the
        # log-zeta coefficient identity (exact Fractions), every cell
        ok_ray, ok_log = True, True
        cells = [(r, E) for r in range(1, depth + 1) for E in sector_window(c, r)]
        for r, E in cells:
            ray = sum(
                len(a)
                for a in atoms
                if r % len(a) == 0 and E % sum(a) == 0 and r * sum(a) == E * len(a)
            )
            ok_ray &= n_words.get((r, E), 0) == ray
            logc = sum(
                Fraction(1, m)
                for a in atoms
                for m in [r // len(a)]
                if r % len(a) == 0 and (len(a) * m, sum(a) * m) == (r, E)
            )
            ok_log &= r * logc == n_words.get((r, E), 0)
        ck.check(
            f'c = {c:+d}: N_words == ray atom sum at every cell ({len(cells)} cells)',
            ok_ray,
        )
        ck.check(f'c = {c:+d}: r [u^r z^E] log zeta == N_words at every cell', ok_log)

        # corrected Mobius display at every cell; spurious variant
        # must FAIL on the real census (mutation check)
        ok_mob, bad_cells = True, []
        for r, E in cells:
            good = sum(
                mobius(m) * n_words.get((r // m, E // m), 0)
                for m in range(1, gcd(r, E) + 1)
                if gcd(r, E) % m == 0
            )
            bad = sum(
                mobius(m) * (r // m) * n_words.get((r // m, E // m), 0)
                for m in range(1, gcd(r, E) + 1)
                if gcd(r, E) % m == 0
            )
            ok_mob &= r * prim.get((r, E), 0) == good
            if r * prim.get((r, E), 0) != bad:
                bad_cells.append((r, E))
        ck.check(f'c = {c:+d}: corrected Mobius display holds at every cell', ok_mob)
        ck.check(
            f'c = {c:+d}: spurious (r/m)-factor variant fails on the census',
            len(bad_cells) > 0,
        )
        if c == -1:
            ck.check(
                'c = -1: first spurious-variant failure is the cell (2, 2)',
                min(bad_cells) == (2, 2),
            )

        # 5. determinant packaging on the fresh atoms
        check_det_packaging(
            ck, f'c = {c:+d} fresh (depth {depth})', atoms, depth, n_words
        )

        # 6. full mode: packaging on the pinned atom sets at the
        # certified depths (trace leg == atom-power expansion -- a
        # combinatorial identity check on pinned data)
        if not args.quick:
            pd = PIN_DEPTH[c]
            pin_words = {}
            for a in PIN_ATOMS[c]:
                m = 1
                while m * len(a) <= pd:
                    key = (m * len(a), m * sum(a))
                    pin_words[key] = pin_words.get(key, 0) + len(a)
                    m += 1
            check_det_packaging(
                ck, f'c = {c:+d} pinned (depth {pd})', PIN_ATOMS[c], pd, pin_words
            )

    # 7. cycle-half tie: powers of (2) realize only the trivial cycle
    ck.check(
        'c = +1: x((2)^m) == 1 exactly for all m <= 26',
        all(x_of((2,) * m, +1) == 1 for m in range(1, 27)),
    )

    return ck.finish()


if __name__ == '__main__':
    sys.exit(main())
