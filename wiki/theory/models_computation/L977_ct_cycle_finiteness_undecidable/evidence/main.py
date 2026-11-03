#!/usr/bin/env python3
"""Compiler checks for L977: counter machines as words in class transpositions.

Nothing here proves undecidability: the reductions on _proof.md do, from
Kari-Ollinger's Theorems 3 and 6. This program compiles small complete
injective counter machines with the proof's formulas and checks the facts the
proof uses, exactly where they are statements about whole residue classes and
on declared finite sets where they compare the word with counter steps.
Checks, in order:

1. Mode P, primes 2 and 3, on four two-counter machines (the identity, a
   non-surjective ray, a machine whose cycles are finite with the unbounded
   lengths 2(c1 + c2 + 1), and one with infinite cycles): every branch has
   canonical classes; the source classes from each state are pairwise
   disjoint with total density one, so they partition Z; the target classes
   into each state are pairwise disjoint; the classes of the letters of A
   are pairwise disjoint; every modulus is {2,3}-smooth; for counters 0..8
   and labels -35, -7, -1, 1, 5, 35 the word moves each encoded configuration
   to its successor on the positive copy and back on the negative copy; the
   bounded-token cycles have exactly the stated lengths; the word and its
   reverse invert each other on a window; the zero-payload codes map among
   themselves; the ray's predecessor-less negative-copy points switch to the
   positive copy; and a machine with unused codes fixes them.
2. Mode O, primes 3 and 5 on the same machines and 3, 5 and 7 on a
   three-counter machine padded with ray states: the same whole-class checks
   with {2,3,5,7}-smooth moduli; no code is unused; decoding inverts
   encoding on a window; and on that window the word agrees with independent
   forward steps on the positive copy and with predecessor steps, or the
   switch to the positive copy, on the negative copy.
3. The one-counter example of _proof.md: the compiled word agrees on a
   window with tau_{0(2),3(6)} followed by tau_{0(2),1(2)} and with the
   piecewise formula 3n + 2 on 0(2), n/3 on 3(6), n - 1 on 1(6) and 5(6).

The bounce machine moves a token between the counters in one step, changing
two counters at once; the compiler's a and b are then products over the
changed counters, a generalization the proof does not need.

Input domain: the machines above, counters 0..8 (mode P) and 0..3 (mode O),
the listed labels, and the integer windows [-500, 500] (mode P),
[-180, 180] (mode O) and [-600, 600] (the example). Arithmetic model: exact
Python integers; there is no floating point and no randomness. Dependencies:
the standard library and the shared ``tools`` package (``Checker``,
``evidence_parser``). Full command, from the repository root:

    uv run --no-sync python wiki/theory/models_computation/L977_ct_cycle_finiteness_undecidable/evidence/main.py

Expected runtime: under a second. Limitations: the window checks reach no
statement about all integers, and none of the machines is a Kari-Ollinger
instance.
"""

from __future__ import annotations

import sys
from fractions import Fraction
from itertools import product
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "util"))

import ct_compiler as ct
from tools import Checker, evidence_parser

#: the labels of the mode P transition checks, prime to 6
PLAIN_LABELS = (-35, -7, -1, 1, 5, 35)
#: the labels of the mode O transition checks, odd and prime to 105
ODD_LABELS = (-13, -1, 1, 13)


def smooth(m: int, primes: tuple[int, ...]) -> bool:
    """Return whether m has no prime factor outside ``primes``."""
    for p in primes:
        while m % p == 0:
            m //= p
    return m == 1


def check_structure(
    checker: Checker,
    name: str,
    states: int,
    primes: tuple[int, ...],
    rules: list[ct.Rule],
    *,
    odd: bool,
    modulus: int,
    allowed: tuple[int, ...],
) -> list[tuple[int, int, int, int]]:
    """Check the whole-class facts of a compiled machine and return its word."""
    branch_list = ct.branches(primes, rules, odd=odd)
    checker.check(
        f"{name}: every branch has canonical classes",
        all(
            0 <= b.residue < b.modulus and 0 <= b.target_residue < b.target_modulus
            for b in branch_list
        ),
    )
    for state in range(states):
        sources = [(b.residue, b.modulus) for b in branch_list if b.source == state]
        checker.check(
            f"{name}: the source classes from state {state} partition Z",
            ct.pairwise_disjoint(sources)
            and sum((Fraction(1, m) for _, m in sources), Fraction(0)) == 1,
        )
        targets = [(b.target_residue, b.target_modulus) for b in branch_list if b.target == state]
        checker.check(
            f"{name}: the target classes into state {state} are pairwise disjoint",
            ct.pairwise_disjoint(targets),
        )
    a_letters, b_letters = ct.word(states, branch_list, modulus)
    classes = [(r1, m1) for r1, m1, _, _ in a_letters] + [(r2, m2) for _, _, r2, m2 in a_letters]
    checker.check(
        f"{name}: the classes of the letters of A are pairwise disjoint",
        ct.pairwise_disjoint(classes),
    )
    moduli = sorted({m for letter in a_letters + b_letters for m in (letter[1], letter[3])})
    primes_label = "{" + ",".join(map(str, allowed)) + "}"
    checker.check(
        f"{name}: every modulus is {primes_label}-smooth",
        all(smooth(m, allowed) for m in moduli),
        str(moduli),
    )
    return a_letters + b_letters


def cycle_return(letters: list[tuple[int, int, int, int]], x: int, cap: int) -> int | None:
    """Return the least t <= cap with g^t(x) = x, or None."""
    z = x
    for t in range(1, cap + 1):
        z = ct.apply(letters, z)
        if z == x:
            return t
    return None


def check_plain(checker: Checker) -> None:
    """Section 1: mode P with the primes 2 and 3."""
    print("1. mode P, primes 2 and 3")
    primes = (2, 3)
    for name, states, rules in ct.examples():
        modulus = ct.least_power_of_two(2 * states)
        letters = check_structure(
            checker, name, states, primes, rules, odd=False, modulus=modulus, allowed=(2, 3)
        )
        moves = []
        for state in range(states):
            for counters in product(range(9), repeat=2):
                successor = ct.step(rules, state, counters)
                for unit in PLAIN_LABELS:
                    x = ct.encode(modulus, primes, state, counters, 0, unit, odd=False)
                    y = ct.encode(modulus, primes, *successor, 0, unit, odd=False)
                    moves.append(ct.apply(letters, x) == y and ct.apply(letters, y + 1) == x + 1)
        checker.check(
            f"{name}: the word steps every encoded configuration forward on the positive"
            " copy and back on the negative copy",
            all(moves),
            f"{len(moves)} configurations",
        )
        if name == "unbounded finite cycles":
            lengths = []
            for state in range(states):
                for counters in product(range(9), repeat=2):
                    period = 2 * (sum(counters) + 1)
                    for unit in PLAIN_LABELS:
                        x = ct.encode(modulus, primes, state, counters, 0, unit, odd=False)
                        lengths.append(cycle_return(letters, x, period) == period)
            checker.check(
                f"{name}: each encoded configuration returns first after 2(c1 + c2 + 1) steps",
                all(lengths),
                f"{len(lengths)} configurations",
            )
        if name == "non-surjective ray":
            switches = [
                ct.apply(letters, ct.encode(modulus, primes, 0, (0, n), 1, 1, odd=False))
                == ct.encode(modulus, primes, 0, (0, n), 0, 1, odd=False)
                for n in range(9)
            ]
            checker.check(
                f"{name}: a negative-copy point without predecessor switches to the positive copy",
                all(switches),
            )
        window = range(-500, 501)
        checker.check(
            f"{name}: the word and its reverse invert each other on [-500, 500]",
            all(ct.apply(list(reversed(letters)), ct.apply(letters, x)) == x for x in window),
        )
        checker.check(
            f"{name}: the zero-payload codes map among themselves",
            all(0 <= ct.apply(letters, x) < 2 * states for x in range(2 * states)),
        )
    # three states need modulus 8, which leaves the codes 6 and 7 unused
    rules = [ct.Rule(s, s, g, (0, 0)) for s in range(3) for g in product((False, True), repeat=2)]
    modulus = ct.least_power_of_two(6)
    letters = check_structure(
        checker, "three-state identity", 3, primes, rules, odd=False, modulus=modulus, allowed=(2, 3)
    )
    checker.check(
        "three-state identity: every integer with an unused code is fixed",
        all(
            ct.apply(letters, code + modulus * payload) == code + modulus * payload
            for payload in range(-30, 31)
            for code in range(6, modulus)
        ),
    )


def check_odd_machine(
    checker: Checker, name: str, states: int, primes: tuple[int, ...], rules: list[ct.Rule]
) -> None:
    """Section 2 for one machine: mode O with the given odd primes."""
    modulus = 2 * states
    letters = check_structure(
        checker, name, states, primes, rules, odd=True, modulus=modulus, allowed=(2, 3, 5, 7)
    )
    window = range(-180, 181)
    decoded = [ct.decode(n, modulus, primes) for n in window]
    checker.check(
        f"{name}: no code is unused and decoding inverts encoding on [-180, 180]",
        all(
            state < states and ct.encode(modulus, primes, state, counters, copy, unit, odd=True) == n
            for n, (state, copy, counters, unit) in zip(window, decoded)
        ),
    )
    agree = []
    for n, (state, copy, counters, unit) in zip(window, decoded):
        if copy == 0:
            target = ct.step(rules, state, counters)
            expected = ct.encode(modulus, primes, *target, 0, unit, odd=True)
        else:
            source = ct.predecessor(rules, state, counters)
            if source is None:
                expected = ct.encode(modulus, primes, state, counters, 0, unit, odd=True)
            else:
                expected = ct.encode(modulus, primes, *source, 1, unit, odd=True)
        agree.append(ct.apply(letters, n) == expected)
    checker.check(
        f"{name}: the word agrees with forward and predecessor steps on [-180, 180]",
        all(agree),
    )
    moves = []
    for state in range(states):
        for counters in product(range(4), repeat=len(primes)):
            successor = ct.step(rules, state, counters)
            for unit in ODD_LABELS:
                x = ct.encode(modulus, primes, state, counters, 0, unit, odd=True)
                y = ct.encode(modulus, primes, *successor, 0, unit, odd=True)
                moves.append(ct.apply(letters, x) == y and ct.apply(letters, y + 1) == x + 1)
    checker.check(
        f"{name}: the word steps encoded configurations with counters 0..3 both ways",
        all(moves),
        f"{len(moves)} configurations",
    )


def check_odd(checker: Checker) -> None:
    """Section 2: mode O, the odd payload 2x + 1."""
    print("2. mode O, primes 3 and 5, and 3, 5 and 7")
    for name, states, rules in ct.examples():
        check_odd_machine(checker, name, states, (3, 5), rules)
    # the first counter always increases, so this machine has no periodic point
    rules = [
        ct.Rule(state, (state + int(guard[2])) % 3, guard, (1, 0, 0))
        for state in range(3)
        for guard in product((False, True), repeat=3)
    ]
    states, padded = ct.pad_with_rays(3, 3, rules)
    check_odd_machine(checker, "three counters padded with a ray state", states, (3, 5, 7), padded)


def check_example(checker: Checker) -> None:
    """Section 3: the one-counter example of _proof.md."""
    print("3. the one-counter example")
    rules = [ct.Rule(0, 0, (False,), (1,)), ct.Rule(0, 0, (True,), (1,))]
    letters = check_structure(
        checker, "one counter", 1, (3,), rules, odd=True, modulus=2, allowed=(2, 3)
    )
    window = range(-600, 601)
    two_letters = [(0, 2, 3, 6), (0, 2, 1, 2)]

    def formula(n: int) -> int:
        if n % 2 == 0:
            return 3 * n + 2
        if n % 6 == 3:
            return n // 3
        return n - 1

    checker.check(
        "one counter: the compiled word is tau_{0(2),3(6)} then tau_{0(2),1(2)} on [-600, 600]",
        all(ct.apply(letters, n) == ct.apply(two_letters, n) for n in window),
    )
    checker.check(
        "one counter: g(n) is 3n + 2 on 0(2), n/3 on 3(6) and n - 1 on 1(6), 5(6)",
        all(ct.apply(letters, n) == formula(n) for n in window),
    )


def main() -> int:
    """Run every section and return the process exit code."""
    evidence_parser(__doc__.splitlines()[0], quick=False).parse_args()
    checker = Checker()
    check_plain(checker)
    check_odd(checker)
    check_example(checker)
    return checker.finish()


if __name__ == "__main__":
    sys.exit(main())
