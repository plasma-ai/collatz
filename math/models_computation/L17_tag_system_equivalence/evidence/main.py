#!/usr/bin/env python3
"""Evidence for L17 (tag system equivalence).

What this checks
----------------
1. Inventory (i)/(ii): for every n in range, build the claimed
   word-by-word inventory (asserting the two phase descriptions agree
   at overlapping step indices) and compare EVERY step of the actual
   run of D from a^n against it; check no premature halt, no
   intermediate pure-a word, endpoint a^(T(n)), exact step count
   seg(n). Ranges: n = 2..120 (quick), n = 2..600 (full).
2. Endpoint drift hunt: endpoint a^(T(n)) in exactly seg(n) steps with
   no premature halt, via the deque runner alone, beyond the
   inventory zone. Ranges: n = 2..1500 (quick), n = 2..5000 (full).
3. Composition (iii): the run of D from a^n against the exact T-orbit
   -- halting word exactly "a", visited pure-a words exactly the
   checkpoints a^(n_j) in orbit order, total steps exactly the sum of
   seg over the orbit before 1. Ranges: n = 1..200 (quick),
   n = 1..1500 plus {1161, 2463, 6171, 10000, 10001} (full).
4. Charter bridge (iv), interleaving form: the C-orbit of n is exactly
   the T-orbit with 3v+1 inserted after each odd v, every inserted
   value even and never 1 -- hence 1 lies in the T-orbit iff it lies
   in the C-orbit. Checked on full orbits to 1 (bounded fuel; the
   range is far inside the verified convergence zone, and exhaustion
   would be a FAIL here). The bare iff alone would be vacuously true
   on any convergent range; the decomposition is what carries content.
   Ranges: n = 1..2000 (quick), n = 1..20000 (full).
5. Stepper cross-check: the string stepper and the deque runner agree
   step-by-step on every word over {a,b,c} of length <= 7 for 200
   steps (length <= 5, 60 steps in quick mode).
6. Mutation falsifiability: each of four mutated systems -- mirrored
   productions P(a) = cb, weakened tripling P(c) = aa, lazy P(b) = b,
   and a 3-tag deletion variant -- MUST break the inventory/endpoint
   check for some n <= 40, proving the harness detects a false
   simulation claim.

Exact string/integer arithmetic only; deterministic. Built on the
shared ``tools`` harness (Checker transcript, standard --quick flag)
with T = collatz_t and C = collatz_c from tools.core.maps; the tag
machinery is claim-local in util/tag.py.

Runtime: ~0.7 s (--quick), ~16 s (default = full).
"""

import sys
from collections import deque
from itertools import product
from pathlib import Path

from tools import Checker, collatz_c, collatz_t, evidence_parser

sys.path.insert(0, str(Path(__file__).resolve().parent / 'util'))

from tag import (D_PRODUCTIONS, claimed_inventory, is_pure_a, run_deque, seg,
                 step_string)

def t_orbit_to_1(n, fuel=10**5):
    """Exact T-orbit n = n_0, ..., n_r = 1 (r minimal); None on exhaustion."""
    orbit = [n]
    while orbit[-1] != 1 and len(orbit) <= fuel:
        orbit.append(collatz_t(orbit[-1]))
    return orbit if orbit[-1] == 1 else None


def check_inventory(n, productions=D_PRODUCTIONS):
    """Clause (i)/(ii) word-by-word for one n; returns None or a defect."""
    claimed = claimed_inventory(n)
    word = 'a' * n
    for k, expected in enumerate(claimed):
        if word != expected:
            return ('word mismatch', n, k)
        if k < len(claimed) - 1:
            if len(word) < 2:
                return ('premature halt', n, k)
            if 0 < k and is_pure_a(word):
                return ('intermediate pure-a', n, k)
            word = step_string(word, productions)
    if word != 'a' * collatz_t(n):
        return ('bad endpoint', n)
    if len(claimed) - 1 != seg(n):
        return ('bad step count', n)
    return None


def check_endpoint(n, productions=D_PRODUCTIONS):
    """Endpoint + step count via the deque runner.

    A premature halt would surface as steps < seg(n): run_deque stops
    stepping at any word of length < 2.
    """
    final, steps, _ = run_deque('a' * n, seg(n), productions)
    return final == 'a' * collatz_t(n) and steps == seg(n)


def check_composition(n):
    """Clause (iii) for one n; returns None or a defect.

    Simulates D from a^n on a deque, maintaining the count of non-'a'
    symbols so pure-a detection is O(1) per step; the checkpoints are
    observed, never assumed, and compared against the exact T-orbit.
    """
    orbit = t_orbit_to_1(n)
    if orbit is None:
        return ('fuel exhausted', n)
    expected_steps = sum(seg(v) for v in orbit[:-1])
    config = deque('a' * n)
    non_a = 0
    checkpoints = []
    steps = 0
    while True:
        if non_a == 0 and len(config) > 0:
            checkpoints.append(len(config))
        if len(config) < 2:
            break
        if steps > expected_steps:
            return ('overran expected steps', n)
        head = config.popleft()
        second = config.popleft()
        non_a -= (head != 'a') + (second != 'a')
        production = D_PRODUCTIONS[head]
        config.extend(production)
        non_a += sum(symbol != 'a' for symbol in production)
        steps += 1
    if ''.join(config) != 'a':
        return ('halt word not "a"', n)
    if checkpoints != orbit:
        return ('checkpoints differ from T-orbit', n)
    if steps != expected_steps:
        return ('step count mismatch', n, steps, expected_steps)
    return None


def check_bridge(n):
    """Clause (iv), interleaving form, on full orbits to 1."""
    t_orbit = t_orbit_to_1(n)
    if t_orbit is None:
        return False
    interleaved = []
    for v in t_orbit[:-1]:
        interleaved.append(v)
        if v % 2 == 1:
            inserted = 3 * v + 1
            if inserted % 2 != 0 or inserted == 1:
                return False
            interleaved.append(inserted)
    interleaved.append(1)
    c_orbit = [n]
    while c_orbit[-1] != 1:
        if len(c_orbit) > 3 * len(interleaved):
            return False
        c_orbit.append(collatz_c(c_orbit[-1]))
    return c_orbit == interleaved


def mutation_detected(productions, deletion=2, n_max=40):
    """True iff some n <= n_max breaks the mutated system's inventory.

    The mutated run is compared against the D inventory of the claim;
    a correct harness must catch every mutation below.
    """
    for n in range(2, n_max + 1):
        claimed = claimed_inventory(n)
        word = 'a' * n
        for k, expected in enumerate(claimed):
            if word != expected:
                return True
            if k < len(claimed) - 1:
                if len(word) < deletion:
                    return True
                word = word[deletion:] + productions[word[0]]
    return False


def main():
    arguments = evidence_parser('Verify L17: De Mol tag system D computes '
                                'the shortcut map T segment-exactly and '
                                'halts from a^n iff the orbit reaches '
                                '1.').parse_args()
    quick = arguments.quick
    checker = Checker()

    n_inventory = 120 if quick else 600
    bad = next((defect for n in range(2, n_inventory + 1)
                if (defect := check_inventory(n)) is not None), None)
    checker.check(f'(i)/(ii) inventory word-by-word, n = 2..{n_inventory} '
                  f'(defect: {bad})', bad is None)

    n_endpoint = 1500 if quick else 5000
    checker.check(f'endpoint a^(T(n)) in seg(n) steps, n = 2..{n_endpoint}',
                  all(check_endpoint(n) for n in range(2, n_endpoint + 1)))

    n_comp = 200 if quick else 1500
    extras = [] if quick else [1161, 2463, 6171, 10000, 10001]
    bad = next((defect for n in list(range(1, n_comp + 1)) + extras
                if (defect := check_composition(n)) is not None), None)
    checker.check(f'(iii) composition vs exact T-orbit, n = 1..{n_comp} '
                  f'plus {extras} (defect: {bad})', bad is None)

    n_bridge = 2000 if quick else 20000
    checker.check(f'(iv) charter bridge interleaving, n = 1..{n_bridge}',
                  all(check_bridge(n) for n in range(1, n_bridge + 1)))

    length, steps = (5, 60) if quick else (7, 200)
    corpus = [''.join(letters) for size in range(length + 1)
              for letters in product('abc', repeat=size)]
    def agree(word):
        via_string, remaining = word, steps
        while remaining > 0 and len(via_string) >= 2:
            via_string = step_string(via_string)
            remaining -= 1
        via_deque, _, _ = run_deque(word, steps)
        return via_string == via_deque
    checker.check(f'stepper cross-check, all words length <= {length}, '
                  f'{steps} steps', all(agree(word) for word in corpus))

    mutations = {
        'mirrored P(a) = cb': ({'a': 'cb', 'b': 'a', 'c': 'aaa'}, 2),
        'weakened P(c) = aa': ({'a': 'bc', 'b': 'a', 'c': 'aa'}, 2),
        'lazy P(b) = b': ({'a': 'bc', 'b': 'b', 'c': 'aaa'}, 2),
        '3-tag deletion': (dict(D_PRODUCTIONS), 3),
    }
    for label, (productions, deletion) in mutations.items():
        checker.check(f'mutation detected: {label}',
                      mutation_detected(productions, deletion))

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
