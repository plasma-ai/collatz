#!/usr/bin/env python3
"""Evidence for L347 (automatic-certificate uniform kills).

What this checks
----------------
A. Family and block form (_proof.md sec 1): the valid chain set F of
   the offsets {1, 3, ..., 79} at depth 25 is re-derived from raw
   orbits — |F| = 2587 (5174 obligations), m_stab = 25, cmax = 35,
   m1(3) = 38, m1(4) = 39; every obligation word decomposes EXACTLY
   as u (0,0)^t v with (u, v) m-independent across every checked
   exponent (all window points of both kills plus spot checks; quick
   mode a subset), t(m+1) = t(m) + 1, and t(m1) = N on the tightest
   words; the splitting identity T^l(2^m + delta) =
   3^{a_l} 2^{m-l} + T^l(delta) verified on raw orbit values.
B. The solver-free 3-state kill (THEOREM K3): exhaustive enumeration
   of all 3^12 x 2^3 = 4,251,528 complete 3-state machines against
   family obligations + reachable-state padding-stability +
   diagonal-death — ZERO survivors at every window exponent in
   [38, 44) (quick: m = 38 only); ZERO survivors under the relaxed
   diagonal-death closure (letter 3 only). Falsifiability controls:
   the pinned nine-obligation core at m = 33 leaves EXACTLY 40
   survivors (the instrument finds machines when they exist; the
   residue subtlety is real), and the SAME nine obligations at
   m = 64 leave zero (residue-specificity shown both ways).
C. The side-condition collapse (LEMMA C): register identity
   2^k T^k(n) = 3^a n + c_w verified against raw orbits on random
   words and lifts (including negative representatives); BACKWARD —
   divisibility events of the margin equation enumerated over
   near-convergent scale grids (including k' = 0 diagonals and a
   wider-margin run) each satisfy BOTH class congruences, the parity
   words, the X-formula, and the exact return identity, with
   negative-Y events present (integer scope); FORWARD — genuine
   chain pairs generated from raw orbits solve the margin equation
   exactly (no escape from the parametrization); MUTATION — a
   corrupted register recursion (c -> 3c + 2^(i+1)) breaks the
   forward identity on every pair with an odd step and produces
   collapse violations on backward events.
D. Pumping mechanics (THEOREM P bookkeeping): for random complete
   machines at N = 3 and N = 4, the runs of every family obligation
   word at m1 and at m1 + lcm(1..N) end in the SAME state (hence
   identical verdicts); every word grows by exactly Lambda letters;
   sampled 0-run walks repeat within N + 1 steps with period
   dividing Lambda.
E. Two-state control: all 256 x 4 complete 2-state machines, zero
   survivors at m = 38.
F. Pinned assets (K4 provenance — NOT a re-verification): the pinned
   window records agree with the re-derived constants (N = 3:
   m1 = 38, Lambda = 6, six UNSAT verdicts; N = 4: m1 = 39,
   Lambda = 12, twelve UNSAT verdicts) and every recorded core tag
   is a valid family tag. Re-running the twelve N = 4 window
   verdicts requires a SAT solver and is NOT done here — see the
   claim page's scope note.

Exact integer arithmetic in every verdict-bearing path; numpy carries
only machine tables and states. Deterministic (fixed seeds).
Exit 0 iff all checks pass.

Runtime: see the claim page (measured; the 4.25M-machine enumeration
at six exponents dominates full mode).
"""

from __future__ import annotations

import json
import sys
import time
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parent))

import numpy as np
from util.certificate_kills import (
    T_iter,
    all_tables,
    closure_masks,
    cmax_of,
    collapse_check,
    family,
    lcm_upto,
    margin_rhs,
    obligation_words,
    orbit,
    parity_word_of,
    register,
    run_word_states,
    s_class,
    survivors,
)

from tools import Checker, evidence_parser

ASSETS = Path(__file__).resolve().parent / 'assets'
DELTA = list(range(1, 80, 2))
DEPTH = 25


def parse_tag(s: Any) -> Any:
    """Compute parse tag."""
    kind, delta, i, j = s.strip("()' ").replace("'", '').split(', ')
    return (kind, int(delta), int(i), int(j))


def leg_family(checker: Checker, quick: bool, F: Any, m_stab: Any) -> Any:
    """Compute leg family."""
    obl_counts = None
    checker.check('|F| = 2587 chain pairs', len(F) == 2587)
    checker.check('m_stab = 25', m_stab == 25)
    cmax = cmax_of(F)
    checker.check('cmax = 35', cmax == 35)
    checker.check(
        'm1(3) = 38, m1(4) = 39',
        max(m_stab, 3 + cmax) == 38 and max(m_stab, 4 + cmax) == 39,
    )
    # splitting identity on raw orbits at one exponent
    m = 60
    ok = True
    for delta in DELTA:
        big, small = orbit(2**m + delta, DEPTH), orbit(delta, DEPTH)
        a = 0
        for ell_idx in range(DEPTH + 1):
            if ell_idx:
                a += small[ell_idx - 1] & 1
            if ell_idx <= m - 1:
                ok &= big[ell_idx] == 3**a * 2 ** (m - ell_idx) + small[ell_idx]
                ok &= (big[ell_idx] & 1) == (small[ell_idx] & 1)
    checker.check('splitting identity exact on all offsets (m = 60)', ok)
    # block form across exponents
    ms = [38, 39, 100] if quick else [*list(range(38, 51)), 100, 150]
    metas = {}
    blocks_ok = True
    for m in ms:
        obl, meta = obligation_words(F, m, check_blocks=True)
        for _sign, word, tg in obl:
            u, t_val, v = meta[tg]
            if t_val < 1 or word != u + (0,) * t_val + v:
                blocks_ok = False
        if obl_counts is None:
            obl_counts = len(obl)
        metas[m] = meta
    checker.check(
        '5174 obligations at every checked exponent with exact block form',
        obl_counts == 5174 and blocks_ok,
    )
    tags = list(metas[ms[0]])
    uv_const = all(
        metas[m][tg][0] == metas[ms[0]][tg][0]
        and metas[m][tg][2] == metas[ms[0]][tg][2]
        for tg in tags
        for m in ms
    )
    checker.check(f'(u, v) m-independent across m in {ms}', uv_const)
    t_linear = all(
        metas[m][tg][1] - metas[ms[0]][tg][1] == m - ms[0] for tg in tags for m in ms
    )
    checker.check('t(m) = m - c across checked exponents', t_linear)
    checker.check(
        't(m1) = N on the tightest words',
        min(metas[38][tg][1] for tg in tags) == 3
        and min(t + 1 for t in (metas[38][tg][1] for tg in tags)) == 4,
    )
    return metas


def leg_kill3(checker: Checker, quick: bool, F: Any) -> None:
    """Compute leg kill3."""
    Tab = all_tables(3)
    checker.check(
        'enumeration covers 3^12 x 2^3 = 4,251,528 machines',
        Tab.shape[0] * 8 == 4251528,
    )
    reach = closure_masks(Tab, 3, (0, 1, 2, 3))
    dreach = closure_masks(Tab, 3, (0, 3))
    dreach_relaxed = closure_masks(Tab, 3, (3,))
    points = [38] if quick else list(range(38, 44))
    for m in points:
        obl, _ = obligation_words(F, m)
        n_std = survivors(Tab, 3, reach, dreach, obl)
        checker.check(f'K3 m={m:d}: zero survivors (full diagonal-death)', n_std == 0)
        n_rel = survivors(Tab, 3, reach, dreach_relaxed, obl)
        checker.check(
            f'K3 m={m:d}: zero survivors (letter-3-only diagonal closure)', n_rel == 0
        )
    # falsifiability: the pinned nine-obligation core
    mus_tags = [
        parse_tag(t) for t in json.loads((ASSETS / 'mus_N3.json').read_text())[0]['mus']
    ]
    checker.check('pinned core has nine obligations', len(mus_tags) == 9)
    Fset = {('P', *f) for f in F} | {('N', *f) for f in F}
    checker.check('core tags are valid family tags', all(t in Fset for t in mus_tags))

    def mus_obligations(m: Any) -> Any:
        obl, _ = obligation_words(F, m, check_blocks=False)
        by = {tg: (sign, w) for sign, w, tg in obl}
        return [(by[tg][0], by[tg][1], tg) for tg in mus_tags]

    n33 = survivors(Tab, 3, reach, dreach, mus_obligations(33))
    checker.check(
        'core at m = 33: exactly 40 survivors '
        '(instrument finds machines when they exist)',
        n33 == 40,
    )
    n64 = survivors(Tab, 3, reach, dreach, mus_obligations(64))
    checker.check(
        'core at m = 64: zero survivors (residue-specificity both ways)', n64 == 0
    )


def leg_collapse(checker: Checker, quick: bool) -> None:
    """Compute leg collapse."""
    rng = np.random.default_rng(347)
    # register identity vs raw orbits, including negative lifts
    n_words = 40 if quick else 200
    ok = True
    for _ in range(n_words):
        k = int(rng.integers(1, 23))
        w = tuple(int(b) for b in rng.integers(0, 2, k))
        a, cw = register(w)
        ok &= 0 <= cw < 3**a * 2**k
        sw = s_class(w)
        for t in (-3, 0, 2):
            n = sw + t * 2**k
            ok &= parity_word_of(n, k) == w
            ok &= 2**k * T_iter(n, k) == 3**a * n + cw
    checker.check(
        f'register identity exact on {n_words:d} random words (incl. negative lifts)',
        ok,
    )

    # BACKWARD: divisibility events on near-convergent scale grids
    def words_of(k: Any, a: Any) -> Any:
        out = []

        def rec(bits: Any, ones: Any) -> None:
            if len(bits) == k:
                if ones == a:
                    out.append(tuple(bits))
                return
            if ones < a:
                rec([*bits, 1], ones + 1)
            if (k - len(bits) - 1) >= (a - ones) - 1 and True:
                rec([*bits, 0], ones)

        rec([], 0)
        return [w for w in out if sum(w) == a]

    grids = [  # (k, a, kp, ap, margin_bound)
        ((2, 1), (0, 0), 8),  # q = 1, diagonal
        ((5, 3), (0, 0), 32),  # q = 5, diagonal
        ((5, 3), (3, 2), 32),  # q = 13
        ((8, 5), (0, 0), 32),  # q = 13, diagonal
        ((10, 6), (9, 6), 128),  # q = |2^19 - 3^12| = 7153, wide margins
    ]
    if quick:
        grids = grids[:3]
    stats = {'events': 0, 'negY': 0, 'diag': 0, 'bad': 0}
    for (k, a), (kp, ap), mb in grids:
        ws = words_of(k, a)
        wps = words_of(kp, ap) if kp else [()]
        cap = 200 if quick else 800
        got = 0
        for w in ws:
            for wp in wps:
                for da in range(-(mb - 1), mb, max(1, mb // 8)):
                    for db in range(-(mb - 1), mb, max(1, mb // 8)):
                        if (da, db) == (0, 0):
                            continue
                        r = collapse_check(w, wp, da, db)
                        if r is None:
                            continue
                        stats['events'] += 1
                        got += 1
                        if r['Y'] < 0:
                            stats['negY'] += 1
                        if kp == 0:
                            stats['diag'] += 1
                        if not r['ok']:
                            stats['bad'] += 1
                        if got >= cap:
                            break
                    if got >= cap:
                        break
                if got >= cap:
                    break
            if got >= cap:
                break
    checker.check(
        'backward: {:d} divisibility events, every collapse property holds'.format(
            stats['events']
        ),
        stats['events'] >= (300 if quick else 1500) and stats['bad'] == 0,
    )
    checker.check(
        'backward: negative-Y events present ({:d}) — integer scope'.format(
            stats['negY']
        ),
        stats['negY'] > 0,
    )
    checker.check(
        "backward: diagonal k'=0 events present ({:d})".format(stats['diag']),
        stats['diag'] > 0,
    )

    # FORWARD: genuine chain pairs solve (star) exactly
    n_fwd = 400 if quick else 4000
    ok, checked = True, 0
    for _ in range(n_fwd):
        Y = int(rng.integers(3, 2**40))
        k = int(rng.integers(1, 23))
        w = parity_word_of(Y, k)
        a, cw = register(w)
        X = T_iter(Y, k)
        da = int(rng.integers(-31, 32))
        Z = X + da
        if Z < 1:
            continue
        kp = int(rng.integers(0, 19))
        wp = parity_word_of(Z, kp)
        ap, cwp = register(wp)
        W = T_iter(Z, kp)
        db = W - Y
        K, A = k + kp, a + ap
        lhs = Y * (2**K - 3**A)
        ok &= lhs == margin_rhs(k, a, cw, kp, ap, cwp, da, db)
        checked += 1
    checker.check(
        f'forward: {checked:d} genuine chain pairs solve the margin equation exactly',
        ok and checked > 0,
    )

    # MUTATION: corrupted register recursion breaks the calculus
    def register_bad(bits: Any) -> Any:
        a, c = 0, 0
        for i, b in enumerate(bits):
            if b:
                a += 1
                c = 3 * c + (1 << (i + 1))
        return a, c

    n_mut, broke = 200, 0
    for _ in range(n_mut):
        Y = int(rng.integers(3, 2**30))
        k = int(rng.integers(2, 15))
        w = parity_word_of(Y, k)
        a, cw_bad = register_bad(w)
        if a == 0:
            continue
        X = T_iter(Y, k)
        lhs = Y * (2**k - 3**a)
        if lhs != margin_rhs(k, a, cw_bad, 0, 0, 0, 0, X - Y):
            broke += 1
        else:
            broke = -(10**9)  # a pair with odd steps must fail
    checker.check(
        'mutation: corrupted register recursion breaks the '
        'forward identity on every odd-step pair',
        broke > 0,
    )
    bad_events = 0
    for da in range(-7, 8):
        for db in range(-7, 8):
            if (da, db) == (0, 0):
                continue
            w = (1, 0)
            r = collapse_check(w, (), da, db, cw_override=2 * register(w)[1])
            if r is not None and not r['ok']:
                bad_events += 1
    checker.check(
        f'mutation: corrupted-register backward events violate the collapse ({bad_events:d} violations)',
        bad_events > 0,
    )


def leg_pumping(checker: Checker, quick: bool, F: Any) -> None:
    """Compute leg pumping."""
    rng = np.random.default_rng(1347)
    for N in (3, 4):
        m1 = 35 + N
        Lam = lcm_upto(N)
        obl_lo, _ = obligation_words(F, m1)
        obl_hi, _ = obligation_words(F, m1 + Lam)
        checker.check(
            f'N={N:d}: every word grows by exactly Lambda={Lam:d} letters',
            all(
                len(wh) == len(wl) + Lam
                for (_, wl, _), (_, wh, _) in zip(obl_lo, obl_hi)
            ),
        )
        nmach = 200 if quick else 5000
        Tl = rng.integers(0, N, size=(nmach, 4 * N), dtype=np.uint8)
        agree = True
        for (s1, wl, t1), (s2, wh, t2) in zip(obl_lo, obl_hi):
            if t1 != t2 or s1 != s2:
                raise AssertionError(
                    f'obligation alignment mismatch: {(s1, t1)} vs {(s2, t2)}'
                )
            e_lo = run_word_states(Tl, np.zeros(nmach, dtype=np.uint8), wl)
            e_hi = run_word_states(Tl, np.zeros(nmach, dtype=np.uint8), wh)
            if not np.array_equal(e_lo, e_hi):
                agree = False
                break
        checker.check(
            f'N={N:d}: {nmach:d} random machines end in the SAME state on every obligation at m1 vs m1+Lambda',
            agree,
        )
        # 0-run walk bookkeeping on sampled machines
        ok = True
        for _ in range(200):
            trans = rng.integers(0, N, size=4 * N)
            q = int(rng.integers(0, N))
            seen, s = {}, q
            t = 0
            while s not in seen:
                seen[s] = t
                s = int(trans[4 * s + 0])
                t += 1
            rho, pi = seen[s], t - seen[s]
            ok &= t <= N and rho <= N - 1 and pi <= N and Lam % pi == 0
        checker.check(
            f'N={N:d}: sampled 0-run walks repeat within N+1 steps, period | Lambda', ok
        )


def leg_control2(checker: Checker, F: Any) -> None:
    """Compute leg control2."""
    Tab = all_tables(2)
    reach = closure_masks(Tab, 2, (0, 1, 2, 3))
    dreach = closure_masks(Tab, 2, (0, 3))
    obl, _ = obligation_words(F, 38)
    n = survivors(Tab, 2, reach, dreach, obl)
    checker.check('two-state control: zero survivors at m = 38', n == 0)


def leg_assets(checker: Checker, F: Any) -> None:
    """Compute leg assets."""
    Fset = {('P', *f) for f in F} | {('N', *f) for f in F}
    j3 = json.loads((ASSETS / 'window_full_N3.json').read_text())
    j4 = json.loads((ASSETS / 'window_full_N4.json').read_text())
    checker.check(
        'pinned N=3 record matches re-derived m1/Lambda and is 6/6 UNSAT',
        j3['N'] == 3
        and j3['m1'] == 38
        and j3['Lambda'] == 6
        and sorted(map(int, j3['verdicts'])) == list(range(38, 44))
        and all(v == 'UNSAT' for v in j3['verdicts'].values()),
    )
    checker.check(
        'pinned N=4 record matches re-derived m1/Lambda and is 12/12 UNSAT',
        j4['N'] == 4
        and j4['m1'] == 39
        and j4['Lambda'] == 12
        and sorted(map(int, j4['verdicts'])) == list(range(39, 51))
        and all(v == 'UNSAT' for v in j4['verdicts'].values()),
    )
    core_tags = [parse_tag(t) for m in j4['cores'] for t in j4['cores'][m]]
    core_tags += [parse_tag(t) for m in j3['cores'] for t in j3['cores'][m]]
    checker.check(
        f'every recorded core tag is a valid family tag ({len(core_tags):d} tags)',
        all(t in Fset for t in core_tags),
    )


def main() -> Any:
    """Run the evidence verification suite."""
    arguments = evidence_parser(
        'Verify L347: family/block form, the solver-free 3-state '
        'uniform kill, the side-condition collapse, pumping '
        'mechanics, controls, and pinned-asset consistency.'
    ).parse_args()
    quick = arguments.quick
    checker = Checker()
    t0 = time.time()
    F, m_stab = family(DELTA, DEPTH)

    for name, fn in (
        ('A family/block form', lambda: leg_family(checker, quick, F, m_stab)),
        ('B solver-free 3-state kill', lambda: leg_kill3(checker, quick, F)),
        ('C side-condition collapse', lambda: leg_collapse(checker, quick)),
        ('D pumping mechanics', lambda: leg_pumping(checker, quick, F)),
        ('E two-state control', lambda: leg_control2(checker, F)),
        ('F pinned assets', lambda: leg_assets(checker, F)),
    ):
        t1 = time.time()
        fn()
        print(f'[leg {name}: {time.time() - t1:.1f} s]', flush=True)
    print('[total: %.1f s]' % (time.time() - t0), flush=True)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
