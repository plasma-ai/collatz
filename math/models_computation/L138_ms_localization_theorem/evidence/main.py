"""Machine evidence for L138 (MS localization theorem).

The theorem is prose over all n; this evidence exercises every
structural fact its proof stands on, on exact finite instances:

1. SEGMENT STRUCTURE (the (1)=>(2) spine): from every encoding a^n,
   2 <= n <= NMAX, the D run to the next pure-a state reaches
   exactly S1(T(n), 0), applies exactly one strict row (T5/T7) and
   only as its final step, and takes n steps (n even) / n+1 steps
   (n odd); the state stepper is cross-validated against the
   word-level 2-tag simulator along full runs for n <= NCROSS.
2. NEXTPURE TOTALITY (the construction's domain): on the state grid
   with parameters <= BOUND, every steppable state's forward run
   reaches a pure-a state before any halt, and no step produces
   "c" or the empty word.
3. THE CONSTRUCTION: with phi = exact T-step count to 1 and
   Phi(s) = (phi(nextpure(s)), 0 if s pure else 1) ordered
   lexicographically, every step along every run from the grid and
   from encodings n <= NCONS satisfies the MS row conditions (weak
   rows non-increase, strict rows strictly decrease), with the
   incremental nextpure bookkeeping cross-checked at every pure-a
   arrival.
4. D' COROLLARY: the D' word cycle E(5) -> E(7) -> E(10) -> E(5)
   (20 tag steps) is re-verified; each of its three segments is
   word/state cross-checked and ends with its unique strict-row
   application — so any MS(D') boundary psi would need
   psi(4) > psi(6) > psi(9) > psi(4).
5. MUTATION FALSIFIABILITY: (i) the D segment check run with the
   D'-incremented stepper is caught (the T4/T6 increment swap is
   the sign the corollary sees); (ii) the construction check run
   with a non-decreasing boundary map (phi constant) is caught at
   a pure source.

Run: python3 main.py [--quick]. Exit 0 iff every check passes.
Measured runtime: full about 8 s, quick about 0.5 s.
Exact integer/string arithmetic; stdlib plus tools only.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / 'util'))

from tools import Checker, evidence_parser

from tag import (D_PRODUCTIONS, DP_PRODUCTIONS, STRICT, d_step, dp_step,
                 is_pure, run_to_pure, state_grid, t_cousin, t_shortcut,
                 word_of, word_step)


def check_segments(nmax, ncross, stepper=d_step, t_map=t_shortcut):
    """Leg 1 predicate: True iff the segment inventory holds for
    every 2 <= n <= nmax under the given stepper/boundary map."""
    for n in range(2, nmax + 1):
        state = ('S1', n, 0)
        nxt = stepper(state)
        if nxt is None:
            return False
        row0, state1 = nxt
        m, rows = run_to_pure(state1, stepper)
        rows = [row0] + rows
        want_steps = n if n % 2 == 0 else n + 1
        if (m != t_map(n) or sum(r in STRICT for r in rows) != 1
                or rows[-1] not in STRICT or len(rows) != want_steps):
            return False
    for n in range(2, ncross + 1):
        state, word = ('S1', n, 0), 'a' * n
        while True:
            if word_of(state, 'bc', 'c') != word:
                return False
            nxt = d_step(state)
            if nxt is None:
                break
            _, state = nxt
            word = word_step(word, D_PRODUCTIONS)
    return True


def check_nextpure(bound):
    """Leg 2 predicate: nextpure totality on the grid; no step
    yields "c" or the empty word."""
    for state in state_grid(bound):
        nxt = d_step(state)
        if nxt is None:
            continue
        _, state2 = nxt
        if state2 == ('S3', 0, 0) or word_of(state2, 'bc', 'c') == '':
            return False
        if not is_pure(state2):
            run_to_pure(state2, d_step)  # raises on a pre-pure halt
    return True


def check_construction(bound, nmax, phi=None):
    """Leg 3: walk every run from the grid and from encodings
    n <= nmax checking the construction's row conditions; returns
    (ok, steps_checked). phi defaults to the exact T-step count."""
    if phi is None:
        phi_cache = {1: 0}

        def step_count(n):
            seen = []
            while n not in phi_cache:
                seen.append(n)
                n = t_shortcut(n)
            base = phi_cache[n]
            for k, v in enumerate(reversed(seen)):
                phi_cache[v] = base + k + 1
            return phi_cache[seen[0]] if seen else base

        phi = step_count

    def certificate(np_val, pure):
        return (phi(np_val), 0 if pure else 1)

    checked = 0
    done = set()
    starts = list(state_grid(bound)) + [('S1', n, 0)
                                        for n in range(2, nmax + 1)]
    for state in starts:
        np_val = state[1] if is_pure(state) else run_to_pure(state, d_step)[0]
        if is_pure(state):
            if state[1] in done:
                continue
            done.add(state[1])
        while True:
            nxt = d_step(state)
            if nxt is None:
                break
            row, state2 = nxt
            # nextpure bookkeeping mirrors the proof's case analysis
            if is_pure(state):
                if is_pure(state2) or row in STRICT:
                    return False, checked
                np2 = t_shortcut(np_val)
            elif is_pure(state2):
                if row not in STRICT or state2[1] != np_val:
                    return False, checked
                np2 = state2[1]
            else:
                if row in STRICT:
                    return False, checked
                np2 = np_val
            a = certificate(np_val, is_pure(state))
            b = certificate(np2, is_pure(state2))
            if (a <= b) if row in STRICT else (a < b):
                return False, checked
            checked += 1
            state, np_val = state2, np2
            if is_pure(state):
                if state[1] in done:
                    break
                done.add(state[1])
    return True, checked


def check_dprime_cycle():
    """Leg 4 predicate: the E(5) -> E(7) -> E(10) -> E(5) cycle and
    its per-segment strict-row structure, word/state cross-checked."""
    word = 'a' * 4  # E(5)
    for _ in range(20):
        word = word_step(word, DP_PRODUCTIONS)
    if word != 'a' * 4:
        return False
    idx, chain = 4, []
    for _ in range(3):
        state, word = ('S1', idx, 0), 'a' * idx
        rows = []
        while True:
            if word_of(state, 'cb', 'b') != word:
                return False
            nxt = dp_step(state)
            if nxt is None:
                return False
            row, state = nxt
            rows.append(row)
            word = word_step(word, DP_PRODUCTIONS)
            if is_pure(state):
                break
        m = state[1]
        if word_of(state, 'cb', 'b') != word:
            return False
        if m != t_cousin(idx + 1) - 1:  # E(n) = a^(n-1)
            return False
        if sum(r in STRICT for r in rows) != 1 or rows[-1] not in STRICT:
            return False
        chain.append((idx, m))
        idx = m
    return [c[0] for c in chain] == [4, 6, 9] and chain[-1][1] == 4


def main():
    arguments = evidence_parser(
        'Verify the structural facts of L138 (MS localization): the '
        'segment inventory, nextpure totality, the construction case '
        'analysis, the D-prime E(5) cycle, and mutation probes.'
    ).parse_args()
    nmax, ncross, bound = (400, 60, 25) if arguments.quick else (4000, 300, 60)
    ncons = min(nmax, 1500)
    checker = Checker()

    checker.check(
        f'segment inventory: target T(n), one strict row (final), step '
        f'counts, word/state agreement (n <= {nmax}, cross <= {ncross})',
        check_segments(nmax, ncross))
    checker.check(
        f'nextpure totality on the state grid (parameters <= {bound}); '
        f'no step yields "c" or the empty word',
        check_nextpure(bound))
    ok, steps = check_construction(bound, ncons)
    checker.check(
        f'construction case analysis: weak rows non-increase, strict rows '
        f'strictly decrease ({steps} steps from grid + encodings '
        f'n <= {ncons})',
        ok and steps > 0)
    checker.check(
        'D-prime corollary: E(5) -> E(7) -> E(10) -> E(5) in 20 word '
        'steps; each segment ends with its unique strict row',
        check_dprime_cycle())
    checker.check(
        'mutation probe: the D segment inventory fails under the '
        'D-prime-incremented stepper (the sign the corollary sees)',
        not check_segments(min(nmax, 100), 0, stepper=dp_step))
    ok_flat, _ = check_construction(min(bound, 10), min(ncons, 100),
                                    phi=lambda _n: 0)
    checker.check(
        'mutation probe: a non-decreasing boundary map (phi constant) '
        'is caught at a pure source',
        not ok_flat)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
