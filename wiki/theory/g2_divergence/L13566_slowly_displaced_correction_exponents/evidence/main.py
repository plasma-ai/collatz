#!/usr/bin/env python3
"""Exact checks of the lemmas of L13566, and the walks of its proof built with exact integers.

The clauses are statements about infinite walks, so no run decides them. The
run checks the lemmas on two payments for every odd residue, builds the
walks of the proof from 2 as far as a set number of payments, checks at each
batch what the proof says of it, and prints the share of payments reached.
That share falls slowly: the lengths of the batches are at most the square
root of the number of payments made. All arithmetic is exact.

Checks:

1. Section 1: v_2(3^(2^r) - 1) = r + 2 for 1 <= r <= 16; and for
   L = 2^k with 2 <= k <= 8 and the blocks of L consecutive exponents
   starting at 0 and at 777, the powers 3^a modulo 4L are the residues
   1 and 3 modulo 8, each once, and each residue of a power modulo 2L is
   taken twice.
2. Lemmas 2.1 and 2.2, for L = 16, 32, 64 (and 128 without --quick), both
   rules, the blocks starting at 0 and at 777, and every odd residue x
   modulo 4L: exactly L/2 exponents b are in a pair, each in one; no a is
   in more than two pairs; at most one pair has a = b; and for the integer
   x + 4L each pair gives an odd state and then a multiple of L.
3. Clause (a), g(j) = floor(sqrt(j + 1)), and with --quick off also
   g(j) = 4 times the bit length of j: the scaled walk from 2 through
   5000 payments (1300 with --quick). Each batch uses each exponent of
   its block once, |pi(j) - j| <= g(j) at every payment, every trial
   gives an odd state and then a multiple of L, and the batch has at
   least L k / 16 free steps.
4. Clause (b), g(j) = floor(sqrt(j + 1)): the unscaled walk from 2
   through 5000 payments (1300 with --quick), every two payments of a
   batch a trial. 0 <= d_j <= g(j), and each batch has at least L k / 2
   free steps.
5. Clause (c), on single batches of kind (S) with L = 128, 256, 512 (128
   and 256 with --quick), entered at the payment L^2 - 1 of the native
   walk from 2, where the state is 3^(L^2) for the scaled rule and 3 for
   the unscaled one: the number of trials is the largest tau with
   32 tau sqrt(k) <= L; the scaled batch uses each exponent of its block
   once and moves at most 4 tau of them; the unscaled batch has at most
   2 tau exponents that are not 0; each has at least tau k free steps.
6. Section 6: along the unscaled walk of check 4, W = 3^j x follows the
   scaled rule with the exponents j + d_j.

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13566_slowly_displaced_correction_exponents/evidence/main.py

Runtime: about 3 seconds.
"""

from __future__ import annotations

import sys
from collections import Counter
from collections.abc import Callable
from math import isqrt

from tools import Checker, evidence_parser


def root_bound(j: int) -> int:
    """Return floor(sqrt(j + 1))."""
    return isqrt(j + 1)


def bit_bound(j: int) -> int:
    """Return four times the bit length of j."""
    return 4 * j.bit_length()


def pairs_for(x: int, lam: int, start: int, size: int) -> list[tuple[int, int]]:
    """Return every pair (a, b) of the block for the odd state x."""
    modulus = 4 * size
    table: dict[int, list[int]] = {}
    for a in range(start, start + size):
        table.setdefault(pow(3, a, modulus), []).append(a)
    out = []
    for b in range(start, start + size):
        target = (-lam * x - 2 * pow(3, b, modulus)) * pow(lam, -1, modulus) % modulus
        out.extend((a, b) for a in table.get(target, []))
    return out


class Walk:
    """A walk by one of the two rules, with its payments and free steps counted."""

    def __init__(self, lam: int, state: int = 2, paid: int = 0) -> None:
        """Start at the given state with the given number of payments made."""
        self.lam = lam
        self.state = state
        self.paid = paid
        self.free = 0
        self.exponents: dict[int, int] = {}
        self.sound = True

    def to_odd(self) -> None:
        """Make the free steps to the next odd state."""
        while self.state % 2 == 0:
            self.state = 3 * self.state // 2
            self.free += 1

    def pay(self, exponent: int) -> None:
        """Make the payment with the given exponent from an odd state."""
        total = self.state + 3**exponent
        self.sound = self.sound and self.state % 2 == 1 and total % 2 == 0
        self.state = self.lam * total // 2
        self.exponents[self.paid] = exponent
        self.paid += 1

    def trial(self, start: int, size: int, used: set[int]) -> None:
        """Make the two payments of the pair with the least b that avoids the used exponents."""
        choices = [(b, a) for a, b in pairs_for(self.state, self.lam, start, size) if a != b and not {a, b} & used]
        self.sound = self.sound and bool(choices)
        b, a = min(choices)
        self.pay(a)
        self.sound = self.sound and self.state % 2 == 1
        self.pay(b)
        self.sound = self.sound and self.state % size == 0
        used.update((a, b))
        self.to_odd()

    def batch(self, kind: str, size: int, trials: int) -> int:
        """Run one batch of the given kind and return its number of free steps."""
        first = self.paid
        before = self.free
        start = first if self.lam == 3 else 0
        used: set[int] = set()
        for _ in range(trials):
            self.trial(start, size, set() if kind == 'Q' else used)
        if kind == 'P':
            for exponent in range(start, start + size):
                if exponent not in used:
                    self.pay(exponent)
                    self.to_odd()
        if kind == 'S':
            spare = sorted(set(range(first, first + 2 * trials)) - used)
            while self.paid < first + size:
                if self.lam == 1:
                    self.pay(0)
                elif self.paid in used:
                    self.pay(spare.pop(0))
                else:
                    self.pay(self.paid)
                self.to_odd()
        return self.free - before


def build(lam: int, kind: str, bound: Callable[[int], int], limit: int) -> tuple[Walk, bool]:
    """Build the walk of section 4 from 2 through at least limit payments, checking each batch."""
    walk = Walk(lam)
    good = True
    walk.to_odd()
    while walk.paid < 255 or bound(walk.paid) < 16:
        walk.pay(walk.paid if lam == 3 else 0)
        walk.to_odd()
    while walk.paid < limit:
        first = walk.paid
        size = 16
        while 2 * size <= min(bound(first), isqrt(first + 1)):
            size *= 2
        log = size.bit_length() - 1
        if kind == 'P':
            free = walk.batch('P', size, size // 16)
            used = sorted(walk.exponents[j] for j in range(first, first + size))
            good = good and used == list(range(first, first + size)) and 16 * free >= size * log
        else:
            free = walk.batch('Q', size, size // 2)
            good = good and 2 * free >= size * log
        good = good and walk.paid == first + size
    for j, exponent in walk.exponents.items():
        if lam == 3:
            good = good and abs(exponent - j) <= bound(j)
        else:
            good = good and 0 <= exponent <= bound(j)
    return walk, good and walk.sound


def check_powers(checker: Checker) -> None:
    """Check section 1."""
    good = True
    for r in range(1, 17):
        value = 3 ** (2**r) - 1
        good = good and (value & -value).bit_length() - 1 == r + 2
    for log in range(2, 9):
        size = 2**log
        for start in (0, 777):
            full = Counter(pow(3, a, 4 * size) for a in range(start, start + size))
            half = Counter(pow(3, a, 2 * size) for a in range(start, start + size))
            residues = {v for v in range(4 * size) if v % 8 in (1, 3)}
            good = good and set(full) == residues and set(full.values()) == {1}
            good = good and set(half.values()) == {2}
    checker.check(
        'section 1: v_2(3^(2^r) - 1) = r + 2 for r <= 16; for 2 <= k <= 8 the powers of 3 over a block of 2^k'
        ' exponents are the residues 1, 3 modulo 8, once each modulo 2^(k+2) and twice each modulo 2^(k+1)',
        good,
    )


def check_pairs(checker: Checker, sizes: tuple[int, ...]) -> None:
    """Check Lemmas 2.1 and 2.2 for every odd residue."""
    good = True
    count = 0
    for size in sizes:
        for lam in (1, 3):
            for start in (0, 777):
                for residue in range(1, 4 * size, 2):
                    pairs = pairs_for(residue, lam, start, size)
                    count += 1
                    good = good and len(pairs) == size // 2
                    good = good and len({b for _, b in pairs}) == size // 2
                    good = good and max(Counter(a for a, _ in pairs).values()) <= 2
                    good = good and sum(1 for a, b in pairs if a == b) <= 1
                    x = residue + 4 * size
                    for a, b in pairs:
                        middle = lam * (x + 3**a)
                        last = lam * (middle // 2 + 3**b)
                        good = good and middle % 4 == 2 and last % (2 * size) == 0
    print(f'  odd residues, rules and blocks checked: {count}')
    checker.check(
        f'Lemmas 2.1 and 2.2 for L in {sizes}, both rules, blocks from 0 and 777, every odd x modulo 4L: L/2'
        ' exponents b in a pair, each in one; no a in more than two; at most one pair with a = b; each pair'
        ' gives an odd state and then a multiple of L',
        good,
    )


def check_walks(checker: Checker, limit: int, quick: bool) -> None:
    """Check clauses (a) and (b) on the walks from 2, and section 6."""
    bounds = (('floor(sqrt(j + 1))', root_bound),) if quick else (
        ('floor(sqrt(j + 1))', root_bound),
        ('4 bit_length(j)', bit_bound),
    )
    for name, bound in bounds:
        walk, good = build(3, 'P', bound, limit)
        moved = sum(1 for j, exponent in walk.exponents.items() if exponent != j)
        print(
            f'  scaled walk, g = {name}: {walk.paid} payments, {walk.free} free steps,'
            f' share of payments {walk.paid / (walk.paid + walk.free):.4f}, {moved} exponents moved'
        )
        checker.check(
            f'clause (a), g(j) = {name}, through {limit} payments: each batch uses its block once,'
            ' |pi(j) - j| <= g(j), every trial is sound, and each batch has at least L k / 16 free steps',
            good,
        )
    walk, good = build(1, 'Q', root_bound, limit)
    print(
        f'  unscaled walk, g = floor(sqrt(j + 1)): {walk.paid} payments, {walk.free} free steps,'
        f' share of payments {walk.paid / (walk.paid + walk.free):.4f}'
    )
    checker.check(
        f'clause (b), g(j) = floor(sqrt(j + 1)), through {limit} payments: 0 <= d_j <= g(j), every trial is'
        ' sound, and each batch has at least L k / 2 free steps',
        good,
    )
    scaled = 2
    state = 2
    good = True
    for j in range(min(walk.paid, 600)):
        while state % 2 == 0:
            state, scaled = 3 * state // 2, 3 * scaled // 2
        good = good and scaled == 3**j * state
        state = (state + 3 ** walk.exponents[j]) // 2
        scaled = 3 * (scaled + 3 ** (j + walk.exponents[j])) // 2
    checker.check(
        'section 6: along the first 600 payments of that walk, W = 3^j x follows the scaled rule with the'
        ' exponents j + d_j',
        good,
    )


def check_sparse(checker: Checker, sizes: tuple[int, ...]) -> None:
    """Check single batches of kind (S)."""
    good = True
    for size in sizes:
        log = size.bit_length() - 1
        trials = 0
        while (32 * (trials + 1)) ** 2 * log <= size**2:
            trials += 1
        first = size**2 - 1
        scaled = Walk(3, 3 ** (first + 1), first)
        free = scaled.batch('S', size, trials)
        used = [scaled.exponents[j] for j in range(first, first + size)]
        moved = sum(1 for j, exponent in zip(range(first, first + size), used, strict=True) if exponent != j)
        good = good and scaled.sound and sorted(used) == list(range(first, first + size))
        good = good and moved <= 4 * trials and free >= trials * log and trials >= 1
        plain = Walk(1, 3, first)
        free_plain = plain.batch('S', size, trials)
        nonzero = sum(1 for j in range(first, first + size) if plain.exponents[j])
        good = good and plain.sound and nonzero <= 2 * trials and free_plain >= trials * log
        good = good and max(plain.exponents.values()) < size
        print(
            f'  batch of kind (S), L = {size}: {trials} trials; scaled: {moved} exponents moved, {free} free'
            f' steps; unscaled: {nonzero} exponents not 0, {free_plain} free steps'
        )
    checker.check(
        f'clause (c), single batches with L in {sizes}: the scaled batch uses its block once and moves at most'
        ' 4 tau exponents, the unscaled batch has at most 2 tau exponents that are not 0, and each has at'
        ' least tau k free steps',
        good,
    )


def main() -> int:
    """Run every check and return the exit status."""
    args = evidence_parser(__doc__.split('\n')[0]).parse_args()
    checker = Checker()
    check_powers(checker)
    check_pairs(checker, (16, 32, 64) if args.quick else (16, 32, 64, 128))
    check_walks(checker, 1300 if args.quick else 5000, args.quick)
    check_sparse(checker, (128, 256) if args.quick else (128, 256, 512))
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
