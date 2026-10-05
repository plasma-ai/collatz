#!/usr/bin/env python3
"""Evidence for L41 (trajectory forcing kill).

Illustrative, not proof-bearing (the claim's proof is prose): this
script re-verifies the two segment facts the proof consumes, then
exhibits, on concrete samples of the killed classes, exactly the
violation the theorem forces.

What this checks
----------------
1. Segment facts (L17 (i)/(ii) instances): for odd n, a^n reaches
   a^((3n+1)/2) in n+1 steps with no premature halt and no
   intermediate pure-a word; for 2^k, a^(2^k) reaches a^(2^(k-1)) in
   2^k steps. Mutation control: the weakened production P(c) = aa
   breaks the odd-segment endpoint on every tested n.
2. (C1)/(C2)/(C3) shapes: 4 dedicated affine samples
   (M_a = [[1, w], [0, 1]], i.e. t(n) = n*w -- the additive and
   iterated-affine trajectory shape) plus a deterministic sample of
   standard-form natural matrix interpretations (dims 1..3, entries
   in [0, 3], M[1,1] >= 1): each trajectory is nondecreasing on the
   window, and on an odd segment a step FAILING strict decrease is
   located and asserted (the (I)-forced violation, concrete).
3. Arctic (max-plus) samples with a single-rate linear-periodic tail
   (period p, integer per-period increment d0 -- no division): the
   (C4) dichotomy holds: d0 = 0 => periodic tail, d0 > 0 =>
   nondecreasing tail. Samples with residue-dependent rates
   (reducible matrices -- Lemma N's general regime) are counted and
   skipped here; check 4 covers them.
4. Lemma-N form and kill: (a) on every non-degenerate arctic sample
   INCLUDING the reducible regime and the pinned dim-3 sharpness
   witness (rates 1 on evens, 0 on odds -- asserted exactly), some
   p <= 60 gives per-residue-constant increments t(n + p) - t(n) on
   the tail, all >= 0; (b) per sample, a concrete violated decrease
   constraint is located (odd n with t(n) <= t(T(n)) or even n with
   t(n) <= t(n/2)); (c) chain-family arithmetic for the rate
   propagation: n_(i+1) = T(n_i) for n_i = 3^i 2^(K+1-i) m - 1, all
   n_i odd, and the AP-image identity {2 3^K m - 1 mod P} =
   {x = -1 mod gcd(2 3^K, P)}; (d) -1 in <2> mod 3^B by direct
   enumeration.

Exact integer arithmetic only; deterministic (samples come from
random.Random(SEED) with SEED pinned below). Built on the shared
``tools`` harness (Checker transcript, standard --quick flag); the
tag and semiring machinery is claim-local in util/tag.py.

Runtime: ~0.1 s (--quick), ~0.4 s (default = full).
"""

import math
import random
import sys
from pathlib import Path

from tools import Checker, evidence_parser

sys.path.insert(0, str(Path(__file__).resolve().parent / 'util'))

from tag import (D_PRODUCTIONS, NEG_INF, arctic_trajectory, collatz_t,
                 detect_residue_rates, mat_vec, segment_words, word_value)

SEED = 20260723

WITNESS = (  # the dim-3 reducible sharpness witness pinned on _proof.md
    [0, NEG_INF, 0],
    [[NEG_INF, 2, NEG_INF], [0, NEG_INF, NEG_INF], [NEG_INF, NEG_INF, 0]],
    [0, NEG_INF, 0],
)


def check_segments(checker, odd_max, pow_max):
    ok = True
    for n in range(3, odd_max + 1, 2):
        words = segment_words(n)
        ok = (ok and words is not None and len(words) - 1 == n + 1
              and words[-1] == 'a' * ((3 * n + 1) // 2)
              and all(len(word) >= 2 for word in words[:-1])
              and all(set(word) != {'a'} for word in words[1:-1]))
    checker.check(f'odd segments: a^n -> a^((3n+1)/2) in n+1 steps, no '
                  f'premature halt, no intermediate pure-a (odd n <= '
                  f'{odd_max})', ok)
    ok = True
    for k in range(1, pow_max + 1):
        words = segment_words(2**k)
        ok = (ok and words is not None and len(words) - 1 == 2**k
              and words[-1] == 'a' * 2**(k - 1))
    checker.check(f'2^k chain: a^(2^k) -> a^(2^(k-1)) in 2^k steps '
                  f'(k <= {pow_max})', ok)
    weakened = {'a': 'bc', 'b': 'a', 'c': 'aa'}
    broken = all(
        (lambda words: words is None
         or words[-1] != 'a' * ((3 * n + 1) // 2))(
            segment_words(n, weakened, fuel=10**4))
        for n in range(3, min(odd_max, 41) + 1, 2))
    checker.check('mutation detected: weakened P(c) = aa breaks the '
                  'odd-segment endpoint on every tested n', broken)


def sample_standard_matrices(rng, dim):
    """One standard-form interpretation: M[1,1] >= 1 for every letter."""
    mats = {}
    for letter in D_PRODUCTIONS:
        matrix = [[rng.randint(0, 3) for _ in range(dim)]
                  for _ in range(dim)]
        matrix[0][0] = max(1, matrix[0][0])
        mats[letter] = matrix
    return mats, [rng.randint(0, 3) for _ in range(dim)]


def check_matrix_samples(checker, n_samples, traj_max, seg_n):
    rng = random.Random(SEED)
    words = segment_words(seg_n)  # odd segment used to locate violations
    monotone = violated = 0
    for index in range(n_samples + 4):
        if index < 4:  # dedicated C1/C2-shaped samples, w = 0..3
            matrix = [[1, index], [0, 1]]
            mats, vector = {letter: matrix for letter in D_PRODUCTIONS}, [0, 1]
        else:
            mats, vector = sample_standard_matrices(rng, 1 + index % 3)
        # theorem-predicted: the encoding trajectory is nondecreasing
        value, current = vector[0], list(vector)
        rising = True
        for _ in range(traj_max):
            current = mat_vec(mats['a'], current)
            rising = rising and current[0] >= value
            value = current[0]
        monotone += rising
        # theorem-forced: some step of the odd segment fails strict
        # decrease (else mu(a^n) > mu(a^T(n)) >= mu(a^n), absurd)
        values = [word_value(mats, vector, word) for word in words]
        violated += any(values[i + 1] >= values[i]
                        for i in range(len(values) - 1))
    checker.check(f'(C1)-(C3) shapes: 4 affine + {n_samples} standard-form '
                  f'matrix samples all nondecreasing to n = {traj_max}',
                  monotone == n_samples + 4)
    checker.check(f'(C1)-(C3) shapes: odd-segment (n = {seg_n}) '
                  'strict-decrease failure located in every sample',
                  violated == n_samples + 4)


def sample_arctic(rng, dim):
    matrix = [[NEG_INF if rng.randrange(4) == 0 else rng.randint(0, 3)
               for _ in range(dim)] for _ in range(dim)]
    u = [rng.randint(0, 3) for _ in range(dim)]
    v = [rng.randint(0, 3) for _ in range(dim)]
    return u, matrix, v


def check_arctic_dichotomy(checker, n_samples, traj_max, tail_from):
    rng = random.Random(SEED + 1)
    checked = multirate = failures = 0
    for index in range(n_samples):
        u, matrix, v = sample_arctic(rng, 1 + index % 3)
        trajectory = arctic_trajectory(u, matrix, v, traj_max)
        if any(t is NEG_INF for t in trajectory[tail_from:]):
            continue  # degenerate on the tail; not a measure into N
        # locate an eventual (p, d0) with t(n + p) - t(n) = d0; the
        # dichotomy needs only the sign of d0, so no division happens
        found = None
        for p in range(1, 37):
            deltas = {trajectory[n + p] - trajectory[n]
                      for n in range(tail_from, traj_max - p)}
            if len(deltas) == 1:
                found = (p, deltas.pop())
                break
        if found is None:
            multirate += 1  # reducible: residue-dependent rates
            continue
        p, d0 = found
        tail = trajectory[tail_from:]
        if d0 < 0:
            failures += 1
        elif d0 == 0:
            failures += not all(tail[i] == tail[i % p]
                                for i in range(len(tail)))
        else:
            failures += not all(tail[i + 1] >= tail[i]
                                for i in range(len(tail) - 1))
        checked += 1
    checker.check(f'(C4) dichotomy on {checked}/{n_samples} single-rate '
                  f'arctic samples: increment 0 => periodic tail, positive '
                  f'=> nondecreasing tail ({multirate} reducible skipped '
                  'here, covered by the Lemma-N leg)',
                  failures == 0 and checked >= n_samples // 2)


def check_lemma_n_and_kill(checker, n_samples, traj_max, tail_from):
    rng = random.Random(SEED + 1)  # same stream shape as the dichotomy leg
    detected = failures = 0
    witness_ok = False
    for index in range(n_samples + 1):
        if index == n_samples:  # pinned witness last
            u, matrix, v = WITNESS
        else:
            u, matrix, v = sample_arctic(rng, 1 + index % 3)
        trajectory = arctic_trajectory(u, matrix, v, traj_max)
        if any(t is NEG_INF for t in trajectory[1:]):
            continue  # not a measure into N (mu must be total)
        found = detect_residue_rates(trajectory, tail_from)
        if found is None:
            failures += 1
            continue
        p, increments = found
        failures += not all(delta >= 0 for delta in increments.values())
        if index == n_samples:
            witness_ok = (p == 2
                          and sorted(increments.items()) == [(0, 2), (1, 0)])
        # a concrete violated decrease constraint inside the window
        failures += not any(trajectory[n] <= trajectory[collatz_t(n)]
                            for n in range(2, traj_max // 2))
        detected += 1
    checker.check(f'Lemma-N per-residue form detected with rates >= 0 and '
                  f'a decrease violation located on {detected} arctic '
                  'samples (reducible regime included)',
                  failures == 0 and detected >= n_samples // 2)
    checker.check('pinned dim-3 witness: per-residue form p = 2 with '
                  'rate 1 on evens, 0 on odds (single-rate forms falsified)',
                  witness_ok)


def check_chain_arithmetic(checker, k_max):
    ok = True
    for big_k in range(1, k_max + 1):
        for m in list(range(1, 40)) + [997, 12345]:
            ns = [3**i * 2**(big_k + 1 - i) * m - 1
                  for i in range(big_k + 1)]
            ok = (ok and all(n % 2 == 1 for n in ns)
                  and all(collatz_t(ns[i]) == ns[i + 1]
                          for i in range(big_k)))
        for p in (2, 6, 9, 12, 45):
            modulus = 2**(big_k + 2) * p
            g = math.gcd(2 * 3**big_k, modulus)
            got = {(2 * 3**big_k * m - 1) % modulus
                   for m in range(modulus)}
            ok = ok and got == {x for x in range(modulus) if x % g == g - 1}
    checker.check(f'chain families: n_i = 3^i 2^(K+1-i) m - 1 are odd '
                  f'T-chains, AP-image identity mod 2^(K+2) p (K <= '
                  f'{k_max})', ok)


def check_two_generates_minus_one(checker, b_max):
    ok = True
    for exponent in range(1, b_max + 1):
        modulus = 3**exponent
        powers, x = set(), 1
        for _ in range(2 * modulus):
            x = (x * 2) % modulus
            powers.add(x)
        ok = ok and (modulus - 1) in powers
    checker.check(f'-1 in <2> mod 3^B for B <= {b_max} (direct '
                  'enumeration)', ok)


def main():
    arguments = evidence_parser('Verify L41: segment facts, the forced '
                                'violations on (C1)-(C3) samples, the (C4) '
                                'dichotomy, the Lemma-N per-residue form '
                                'with the pinned witness, and the '
                                'rate-propagation arithmetic.').parse_args()
    quick = arguments.quick
    checker = Checker()

    if quick:
        check_segments(checker, odd_max=101, pow_max=8)
        check_matrix_samples(checker, n_samples=40, traj_max=32, seg_n=9)
        check_arctic_dichotomy(checker, n_samples=20, traj_max=160,
                               tail_from=100)
        check_lemma_n_and_kill(checker, n_samples=20, traj_max=160,
                               tail_from=100)
        check_chain_arithmetic(checker, k_max=5)
        check_two_generates_minus_one(checker, b_max=4)
    else:
        check_segments(checker, odd_max=401, pow_max=12)
        check_matrix_samples(checker, n_samples=200, traj_max=64, seg_n=9)
        check_arctic_dichotomy(checker, n_samples=60, traj_max=240,
                               tail_from=150)
        check_lemma_n_and_kill(checker, n_samples=60, traj_max=240,
                               tail_from=150)
        check_chain_arithmetic(checker, k_max=8)
        check_two_generates_minus_one(checker, b_max=6)

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
