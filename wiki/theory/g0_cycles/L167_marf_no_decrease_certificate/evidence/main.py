#!/usr/bin/env python3
"""Evidence for L167 (MARF no-decrease certificate kill).

What this checks
----------------
1. Enclosure: 2^84 < 3^53 and 3^306 < 2^485 hold as integer
   comparisons, certifying 84/53 < log2(3) < 485/306 (written L3);
   L3 - 1 > 0 is certified from the enclosure.
2. Climb covariance (Lemma level): for odd x with t = nu2(x+1) >= 2,
   T(x) is odd and nu2(T(x)+1) = t - 1; for even x,
   nu2(T(x)) = nu2(x) - 1; the twin mirror: for odd x with
   nu2(x-1) = t >= 2, nu2(T'(x)-1) = t - 1; and the K = 1 coupling
   identity nu2(3x+1) = nu2(T(x)) + 1 at odd x. All on deterministic
   sample sets including 2-adically deep members.
3. Family realization, honest map, U_PRIMARY, full grid
   K in {2,3,4,6,8,10,12} x m in {0,2,4}: from live orbit members
   (several t and w per cell, starts up to ~2^200 by default, ~2^80
   with --quick), the four families realize exactly the claimed
   increment data -- CLIMB: parity word 1^K, o = K, D_{x+1} = -K,
   every other observable and both gamma endpoints constant with
   Delta gamma = 0; DESC: word 0^K, D_x = -K; JUMP_X1: every
   coordinate constant in t except D_{x+1}, which jumps by exactly
   +1 per unit t (realized direction e_{x+1}); JUMP_X: realized
   direction e_x. Family starts grow without bound in w with the
   increment data unchanged (the uniformly-in-n0 leg).
4. Farkas kill, same grid (21 cells): the combination with weights
   (1, L3-1, K, K(L3-1)) on (CLIMB base, DESC base, JUMP_X1
   direction, JUMP_X direction) cancels every coordinate -- alpha,
   all five beta, all 2^m gamma columns -- exactly in Q[L3], and
   leaves right-hand side -L3, certified negative. 21/21 kill.
5. K = 1 cells: with U = {x, x+1} the JUMP_X direction realizes pure
   e_x and the standard 4-family certificate kills (m in {0,2,4});
   with U = U_PRIMARY the realized JUMP_X direction is the COUPLED
   e_x - e_{3x+1} (verified from live members, the coupling
   identity's window-length-1 alignment), and the 5-family compound
   -- adding the EVEN3X1 family, whose realized direction is
   e_{3x+1} -- kills with weights (1, L3-1, 1, L3-1, L3-1), rhs -L3
   (m in {0,2,4}). 6/6 kill.
6. Twin (3n-1) mirrors: grid cells (K, m) = (8, 2), (12, 4) with the
   mirrored families (climb potential nu2(x-1)) kill with the same
   weights; at K = 1/U_PRIMARY the twin JUMP_X direction is
   certified UNCOUPLED (pure e_x: the twin's shifted reading is
   nu2(3x-1), not an observable of U_PRIMARY), so the standard
   4-family certificate kills at m in {0,2,4}. 5/5 kill.
   Total: 32/32 certificates re-derived and verified.
7. Congruence-only subclass (alpha = 0) dies pointwise: the
   sub-combination 1*(CLIMB base) + K*(JUMP_X1 direction) leaves
   every beta and gamma coordinate zero, rhs = -1 < 0, and an alpha
   coefficient K(L3-1) certified positive -- so with alpha pinned to
   0 the combination reads 0 <= -1 (CLIMB forces B1 >= 1/K against
   the jump's B1 <= 0). Checked on the full grid.
8. Lexicographic-stack leg (the mechanized part of the robustness
   annex): the mod-2^m projection digraph of both maps is strongly
   connected for m in {0, 2, 4}.
9. Scale-tuned observable exclusion (the corrected genericity
   scoping): for u = x + 2^K, on JUMP_X1 windows the start read
   nu2(u(x_0)) equals K + t -- the read is t-deep on the ENTIRE
   family, so D_u is not constant in t and the pinned-reads premise
   fails for every legal jump target; such window-length-tuned forms
   are excluded from the genericity argument (per-form family
   augmentation required, see _proof.md).
10. Mutation falsifiability: corrupting the CLIMB vector's D_{x+1}
    by +1, replacing the JUMP_X1 weight K by K+1, dropping the
    JUMP_X row, or flipping the sign of a base right-hand side each
    make the certificate checker report failure.

Exact arithmetic only: Python big ints, fractions.Fraction, and
polynomials in L3 with Fraction coefficients (evidence/util/marf.py);
every sign decision is certified by interval evaluation over the
integer-power enclosure. No floats on any claim-bearing path.
Deterministic (fixed sample sets). Exit 0 iff all checks pass.

Runtime: well under a second; the default sweeps members with starts
~2^200 and the longer t range, and --quick narrows the sweep to starts
~2^80, reduced coverage (the whole grid is endpoint arithmetic on big
ints). --full is accepted and runs the default. Single-threaded.
"""

import os
import sys

from tools import Checker, evidence_parser

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from util.marf import (  # noqa: E402  (path shim above)
    Qt, U_PRIMARY, U_XX1, base_row, climb_start, combination_kills,
    desc_start, direction_row, enclosure_witnesses_hold, even3x1_start,
    farkas_combination, increment_vector, jump_x1_start, jump_x_start,
    nu2, t_honest, t_twin, window,
)

GRID_K = (2, 3, 4, 6, 8, 10, 12)
GRID_M = (0, 2, 4)
TWIN_CELLS = ((8, 2), (12, 4))
L3M1 = Qt.of(-1, 1)          # L3 - 1
JUMP_X1_FORM = (1, 1)        # the honest climb potential x+1
TWIN_JUMP_FORM = (1, -1)     # the twin climb potential x-1
X_FORM = (1, 0)
SHIFT_FORM = (3, 1)          # 3x+1, the K = 1 coupling observable


def family_vectors(k, m, forms, twin, t_samples, w_samples):
    """Realize all four families over the sample set; assert internal
    consistency; return (climb_vec, desc_vec, jump_x1_dir, jump_x_dir,
    ok) where ok collects every constancy/direction claim."""
    step = t_twin if twin else t_honest
    jform = TWIN_JUMP_FORM if twin else JUMP_X1_FORM
    ok = True

    def realize(start_fn):
        return {(t, w): increment_vector(start_fn(t, w), k, step, m, forms)
                for t in t_samples for w in w_samples}

    # CLIMB: one constant vector, word 1^K, o = K, D_jform = -K,
    # everything else zero, gamma endpoints equal.
    cl = realize(lambda t, w: climb_start(t, w, twin))
    vecs = set()
    for v in cl.values():
        vecs.add((v['o'], tuple(sorted(v['d'].items())), v['h']))
        ok &= v['o'] == k and v['h'][0] == v['h'][1]
        ok &= v['d'][jform] == -k
        ok &= all(dv == 0 for u, dv in v['d'].items() if u != jform)
    ok &= len(vecs) == 1
    climb_vec = next(iter(cl.values()))

    # DESC: word 0^K, o = 0, D_x = -K, rest zero, gamma 0 -> 0.
    de = realize(lambda t, w: desc_start(t, w))
    vecs = set()
    for v in de.values():
        vecs.add((v['o'], tuple(sorted(v['d'].items())), v['h']))
        ok &= v['o'] == 0 and v['h'][0] == v['h'][1]
        ok &= v['d'][X_FORM] == -k
        ok &= all(dv == 0 for u, dv in v['d'].items() if u != X_FORM)
    ok &= len(vecs) == 1
    desc_vec = next(iter(de.values()))

    # JUMP_X1: base + (t - t0)*e_jform; extract the realized direction
    # from consecutive-t differences and check every other coordinate
    # (o, other forms, gamma pair) is constant.
    j1 = realize(lambda t, w: jump_x1_start(k, t, w, twin))
    ts = sorted(t_samples)
    for w in w_samples:
        for ta, tb in zip(ts, ts[1:]):
            va, vb = j1[(ta, w)], j1[(tb, w)]
            ok &= vb['o'] == va['o'] and vb['h'] == va['h']
            for u in forms:
                want = (tb - ta) if u == jform else 0
                ok &= vb['d'][u] - va['d'][u] == want
    jump_x1_dir = {jform: 1}

    # JUMP_X: realized direction from consecutive-t differences.
    jx = realize(lambda t, w: jump_x_start(k, t, w, twin))
    dirs = set()
    for w in w_samples:
        for ta, tb in zip(ts, ts[1:]):
            va, vb = jx[(ta, w)], jx[(tb, w)]
            ok &= vb['o'] == va['o'] and vb['h'] == va['h']
            d = tuple(sorted((u, (vb['d'][u] - va['d'][u]) // (tb - ta))
                             for u in forms
                             if vb['d'][u] != va['d'][u]))
            dirs.add(d)
    ok &= len(dirs) == 1
    jump_x_dir = dict(next(iter(dirs)))

    # Unbounded members: the biggest sampled start of each family
    # exceeds 2^t_max (family members sit above every fixed n0).
    t_top, w_top = max(t_samples), max(w_samples)
    ok &= climb_start(t_top, w_top, twin) > (1 << t_top)

    return climb_vec, desc_vec, jump_x1_dir, jump_x_dir, ok


def standard_kill(k, m, forms, twin, t_samples, w_samples):
    """Realize families and run the 4-row Farkas combination."""
    cl, de, d1, dx, ok = family_vectors(
        k, m, forms, twin, t_samples, w_samples)
    rows = [base_row(cl, k), base_row(de, k),
            direction_row(d1), direction_row(dx)]
    weights = [Qt.of(1), L3M1, Qt.of(k), Qt.of(k) * L3M1]
    return rows, weights, ok, dx


def main():
    parser = evidence_parser(
        'L167 MARF no-decrease kill: exact Farkas certificates '
        're-derived from live orbit members on the full template grid.')
    parser.add_argument(
        '--full', action='store_true',
        help='the default full sweep (accepted for recorded commands)')
    args = parser.parse_args()
    chk = Checker()

    if not args.quick:
        w_samples = (0, 1, 6, (1 << 60) + 9, (1 << 200) + 5)
        t_extra = 8
    else:
        w_samples = (0, 1, 6, (1 << 60) + 9)
        t_extra = 4

    # -- 1. enclosure --------------------------------------------------
    chk.check('integer-power witnesses certify 84/53 < L3 < 485/306',
              enclosure_witnesses_hold())
    chk.check('L3 - 1 certified positive', L3M1.sign() == 1)

    # -- 2. covariance lemmas ------------------------------------------
    deep = [(1 << t) * (2 * w + 1) - 1
            for t in (2, 3, 7, 20, 64) for w in (0, 3, 1 << 40)]
    chk.check('climb covariance: nu2(T(x)+1) = nu2(x+1) - 1 on deep x',
              all(x % 2 == 1 and t_honest(x) % 2 == 1 and
                  nu2(t_honest(x) + 1) == nu2(x + 1) - 1
                  for x in deep))
    chk.check('even step: nu2(T(x)) = nu2(x) - 1',
              all(nu2(t_honest(2 * x)) == nu2(2 * x) - 1
                  for x in (1, 2, 6, 40, 1 << 50)))
    twin_deep = [(1 << t) * (2 * w + 1) + 1
                 for t in (2, 3, 7, 20, 64) for w in (0, 3, 1 << 40)]
    chk.check('twin mirror: nu2(T\'(x)-1) = nu2(x-1) - 1 on deep x',
              all(x % 2 == 1 and
                  nu2(t_twin(x) - 1) == nu2(x - 1) - 1
                  for x in twin_deep))
    chk.check('K=1 coupling: nu2(3x+1) = nu2(T(x)) + 1 at odd x',
              all(nu2(3 * x + 1) == nu2(t_honest(x)) + 1
                  for x in (1, 3, 5, 27, 445, (1 << 60) - 1)))

    # -- 3/4. honest grid: families + Farkas kill ----------------------
    grid_ok = True
    kill_count = 0
    for k in GRID_K:
        for m in GRID_M:
            t0 = k + m + 6
            t_samples = (t0, t0 + 1, t0 + 3, t0 + t_extra)
            rows, weights, ok, dx = standard_kill(
                k, m, U_PRIMARY, False, t_samples, w_samples)
            grid_ok &= ok and dx == {X_FORM: 1}
            if combination_kills(rows, weights):
                kill_count += 1
    chk.check('grid families realize the claimed increment data '
              '(21 cells, honest map, U_PRIMARY)', grid_ok)
    chk.check('Farkas kill fires on all 21 grid cells',
              kill_count == 21)

    # -- 5. K = 1 cells -------------------------------------------------
    k1_ok = True
    k1_kills = 0
    for m in GRID_M:
        t0 = 1 + m + 6
        t_samples = (t0, t0 + 1, t0 + 3, t0 + t_extra)
        rows, weights, ok, dx = standard_kill(
            1, m, U_XX1, False, t_samples, w_samples)
        k1_ok &= ok and dx == {X_FORM: 1}
        k1_kills += combination_kills(rows, weights)
    chk.check('K=1, U={x,x+1}: JUMP_X direction is pure e_x and the '
              'standard certificate kills (3 cells)',
              k1_ok and k1_kills == 3)

    compound_ok = True
    compound_kills = 0
    coupled_seen = True
    for m in GRID_M:
        t0 = 1 + m + 6
        t_samples = (t0, t0 + 1, t0 + 3, t0 + t_extra)
        cl, de, d1, dx, ok = family_vectors(
            1, m, U_PRIMARY, False, t_samples, w_samples)
        coupled_seen &= dx == {X_FORM: 1, SHIFT_FORM: -1}
        # EVEN3X1: realized direction e_{3x+1} from live members.
        e3 = {(t, w): increment_vector(even3x1_start(t, w), 1, t_honest,
                                       m, U_PRIMARY)
              for t in t_samples for w in (0, 1, 6)}
        ts = sorted(t_samples)
        e3_dir_ok = True
        for w in (0, 1, 6):
            for ta, tb in zip(ts, ts[1:]):
                va, vb = e3[(ta, w)], e3[(tb, w)]
                e3_dir_ok &= vb['o'] == va['o'] and vb['h'] == va['h']
                for u in U_PRIMARY:
                    want = (tb - ta) if u == SHIFT_FORM else 0
                    e3_dir_ok &= vb['d'][u] - va['d'][u] == want
        compound_ok &= ok and e3_dir_ok
        rows = [base_row(cl, 1), base_row(de, 1), direction_row(d1),
                direction_row(dx), direction_row({SHIFT_FORM: 1})]
        weights = [Qt.of(1), L3M1, Qt.of(1), L3M1, L3M1]
        compound_kills += combination_kills(rows, weights)
    chk.check('K=1, U_PRIMARY: realized JUMP_X direction is the '
              'coupled e_x - e_{3x+1}', coupled_seen)
    chk.check('K=1 compound (EVEN3X1 fifth family, weights '
              '(1, L3-1, 1, L3-1, L3-1)) kills at m in {0,2,4}',
              compound_ok and compound_kills == 3)

    # -- 6. twin mirrors ------------------------------------------------
    twin_ok = True
    twin_kills = 0
    for k, m in TWIN_CELLS:
        t0 = k + m + 6
        t_samples = (t0, t0 + 1, t0 + 3, t0 + t_extra)
        rows, weights, ok, dx = standard_kill(
            k, m, U_PRIMARY, True, t_samples, w_samples)
        twin_ok &= ok and dx == {X_FORM: 1}
        twin_kills += combination_kills(rows, weights)
    chk.check('twin grid cells (8,2), (12,4): mirrored families kill',
              twin_ok and twin_kills == 2)

    twin_k1_ok = True
    twin_k1_kills = 0
    for m in GRID_M:
        t0 = 1 + m + 6
        t_samples = (t0, t0 + 1, t0 + 3, t0 + t_extra)
        rows, weights, ok, dx = standard_kill(
            1, m, U_PRIMARY, True, t_samples, w_samples)
        twin_k1_ok &= ok and dx == {X_FORM: 1}
        twin_k1_kills += combination_kills(rows, weights)
    chk.check('twin K=1, U_PRIMARY: direction certified UNCOUPLED '
              '(pure e_x) and the standard certificate kills '
              '(3 cells)', twin_k1_ok and twin_k1_kills == 3)
    chk.check('kill total 32/32 re-derived certificates',
              kill_count + k1_kills + compound_kills + twin_kills +
              twin_k1_kills == 32)

    # -- 7. congruence-only subclass -----------------------------------
    cong_ok = True
    for k in GRID_K:
        t0 = k + 6
        t_samples = (t0, t0 + 1, t0 + 3)
        cl, de, d1, dx, ok = family_vectors(
            k, 0, U_PRIMARY, False, t_samples, (0, 1, 6))
        alpha, beta, gamma, rhs = farkas_combination(
            [base_row(cl, k), direction_row(d1)], [Qt.of(1), Qt.of(k)])
        cong_ok &= ok
        cong_ok &= all(b.is_zero() for b in beta.values())
        cong_ok &= all(g.is_zero() for g in gamma.values())
        cong_ok &= rhs.sign() < 0 and alpha.sign() > 0
    chk.check('congruence-only subclass (alpha = 0) dies: CLIMB + '
              'jump alone force 0 <= -1 once alpha is pinned',
              cong_ok)

    # -- 8. mod-2^m projection digraph strongly connected ---------------
    scc_ok = True
    for m in GRID_M:
        mod = 1 << m
        for step in (t_honest, t_twin):
            edges = {h: set() for h in range(mod)}
            span = mod << 2
            for r in range(span):
                x = r + span * 3  # keep members positive and generic
                edges[x % mod].add(step(x) % mod)
            # forward reachability from 0, and backward.
            def reach(adj):
                seen = {0}
                front = [0]
                while front:
                    nxt = [b for a in front for b in adj[a]
                           if b not in seen]
                    seen.update(nxt)
                    front = nxt
                return seen
            back = {h: set() for h in range(mod)}
            for a, bs in edges.items():
                for b in bs:
                    back[b].add(a)
            scc_ok &= len(reach(edges)) == mod
            scc_ok &= len(reach(back)) == mod
    chk.check('mod-2^m projection digraph strongly connected, both '
              'maps, m in {0,2,4}', scc_ok)

    # -- 9. scale-tuned exclusion ----------------------------------------
    tuned_bad = True
    for k in (2, 4, 8):
        reads = []
        for t in (k + 10, k + 11, k + 14):
            x0 = jump_x1_start(k, t, 1, False)
            reads.append(nu2(x0 + (1 << k)) - (k + t))
        tuned_bad &= all(r == 0 for r in reads)
    chk.check('scale-tuned u = x + 2^K reads t-deep at every JUMP_X1 '
              'start (nu2(u(x_0)) = K + t): the pinned-reads premise '
              'fails family-wide', tuned_bad)

    # -- 10. mutation falsifiability -------------------------------------
    k, m = 4, 2
    t0 = k + m + 6
    t_samples = (t0, t0 + 1, t0 + 3)
    cl, de, d1, dx, ok = family_vectors(
        k, m, U_PRIMARY, False, t_samples, (0, 1, 6))
    rows = [base_row(cl, k), base_row(de, k),
            direction_row(d1), direction_row(dx)]
    weights = [Qt.of(1), L3M1, Qt.of(k), Qt.of(k) * L3M1]
    chk.check('mutation baseline: the (4,2) certificate kills',
              ok and combination_kills(rows, weights))
    bad_cl = dict(cl)
    bad_cl['d'] = dict(cl['d'])
    bad_cl['d'][JUMP_X1_FORM] += 1
    chk.check('mutation: corrupted CLIMB D_{x+1} breaks cancellation',
              not combination_kills(
                  [base_row(bad_cl, k)] + rows[1:], weights))
    chk.check('mutation: wrong JUMP_X1 weight breaks cancellation',
              not combination_kills(
                  rows, [Qt.of(1), L3M1, Qt.of(k + 1), Qt.of(k) * L3M1]))
    chk.check('mutation: dropping the JUMP_X row breaks the kill',
              not combination_kills(rows[:3], weights[:3]))
    flipped = base_row(cl, k)
    flipped.rhs = Qt.of(1)
    chk.check('mutation: flipped base right-hand side breaks the kill',
              not combination_kills(
                  [flipped] + rows[1:], weights))

    # parity-word sanity for the mutation cell (window shape check)
    xs = window(climb_start(t0, 1, False), k, t_honest)
    chk.check('CLIMB parity word is 1^K at the mutation cell',
              all(x % 2 == 1 for x in xs[:-1]))

    sys.exit(chk.finish())


if __name__ == '__main__':
    main()
