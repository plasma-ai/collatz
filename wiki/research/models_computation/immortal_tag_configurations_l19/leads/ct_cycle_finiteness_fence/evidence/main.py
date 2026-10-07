#!/usr/bin/env python3
"""Finite-window probe for the ct_cycle_finiteness_fence lead.

Nothing here is a proof. The lead's doubling lemma, its encoding of counter
machines into residue-class-wise affine permutations and its filler lemma are
provisional premises; this program checks their finite shadows on declared
integer windows, in exact integer arithmetic, and exits nonzero when any
shadow fails. Checks, in order:

1. Doubling lemma on Collatz's 1932 permutation alpha (2n/3, (4n-1)/3,
   (4n+1)/3 on the classes modulo 3): the three pieces are canonical class
   bijections; the word nu * tau_{1(6),0(4)} * tau_{3(6),2(8)} * tau_{5(6),6(8)}
   satisfies T(2n) = 2 alpha(n) and T(2n+1) = 2 alpha^{-1}(n) + 1 on the
   window, is injective there, fixes N_0 setwise, and carries the orbit of 8
   under alpha to the orbit of 16 under T; a planted fault twin (two image
   classes swapped) breaks the identity.
2. The toy complete reversible two-counter machine of util/toy_machine.py
   compiled to g: g and its written inverse invert each other on the window,
   g preserves sign, every pour-block orbit closes with length 2(x+y)+2,
   no stream-block orbit closes within the cap, directly encoded
   configurations (A, x, y) with x + y <= 8 lie on cycles of length 2(x+y)+2,
   and the doubling word for g
   (one class transposition per class modulo 5184, plus nu) agrees with the
   formula side at one point of every residue class modulo 2 * 5184 = 10368
   (nu(n) lies in the support of exactly one factor; and since nu maps that
   window onto itself and the domain classes of the factors are the odd
   classes modulo 10368, every one of the 5184 factors is exercised through
   its domain class, a property of the window that the coverage check
   records rather than tests on its own), partitions the even integers, has
   every modulus {2,3}-smooth, with the image moduli carrying the slope
   factors the lead page records, and, iterated as the word itself from the
   doubled pour configurations 2n and 2n+1, closes with the pour cycle
   lengths.
3. Two products of two class transpositions: h = tau_{0(2),1(2)} *
   tau_{1(2),2(6)} has the piecewise form 3n+2 on 0(2), n/3 on 3(6), n-1 on
   1(6) and 5(6), satisfies h(n) + 1 = 3(n + 1) on even n, and closes no
   orbit in the window (the filler lemma's shadow); s = tau_{0(2),1(6)} *
   tau_{1(4),2(6)} closes every orbit in the window with many distinct
   lengths (only finite cycles, unbounded length, as the window sees it).
4. A three-factor product recalled from Kohl 2008 (J. Symbolic Comput. 43,
   545-581; recalled as its Example 6.7, a wild element with cycles of every
   length 1 mod 3; the paper is not held and the transcription is unverified):
   every orbit in the window closes and every such length up to a declared
   cap occurs.

Input domain: integer windows symmetric about 0; the full run uses half-width
3000, with the word agreement on [-5184, 5184), one point of every residue
class modulo 10368; ``--quick`` uses half-width 300 with the word agreement
on half-width 150 and the factor coverage of the word not checked.
Arithmetic model: exact Python integers throughout; there is no floating
point and no randomness. Dependencies: the standard library and the shared
``tools`` package (``Checker``, ``evidence_parser``). Full command, from the
repository root:

    uv run --no-sync python wiki/research/models_computation/immortal_tag_configurations_l19/leads/ct_cycle_finiteness_fence/evidence/main.py

Expected runtime: under ten seconds for the full run. Limitations: a window
check reaches no statement about all integers; the toy machine is not a
Kari-Ollinger instance and its orbit structure is known by construction; the
"no finite cycle in the window" checks are bounded searches, so they cannot
distinguish an infinite orbit from a long one.
"""

from __future__ import annotations

import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "util"))

import rcwa
import toy_machine
from tools import Checker, evidence_parser


def alpha(n: int) -> int:
    """Collatz's 1932 permutation."""
    if n % 3 == 0:
        return 2 * n // 3
    if n % 3 == 1:
        return (4 * n - 1) // 3
    return (4 * n + 1) // 3


def alpha_inverse(n: int) -> int:
    """The inverse of alpha, Conway's amusical permutation."""
    if n % 2 == 0:
        return 3 * n // 2
    if n % 4 == 1:
        return (3 * n + 1) // 4
    return (3 * n - 1) // 4


def orbit(f, n: int, length: int) -> list[int]:
    """Return the first ``length`` iterates of n under f, n included."""
    out = [n]
    for _ in range(length - 1):
        out.append(f(out[-1]))
    return out


def check_alpha(checker: Checker, half: int) -> None:
    """Section 1: the doubling lemma on alpha."""
    print("1. doubling lemma on alpha")
    window = range(-half, half)
    checker.check(
        "alpha and its written inverse invert each other on the window",
        all(alpha(alpha_inverse(n)) == n and alpha_inverse(alpha(n)) == n for n in window),
    )
    table = rcwa.pieces(alpha, 3)
    checker.check(
        "the three pieces of alpha are 0(3)->0(2), 1(3)->1(4), 2(3)->3(4)",
        table == [(0, 3, 0, 2), (1, 3, 1, 4), (2, 3, 3, 4)],
        str(table),
    )
    word = rcwa.doubling_word(table)
    checker.check(
        "the doubling word is nu, tau_{1(6),0(4)}, tau_{3(6),2(8)}, tau_{5(6),6(8)}",
        word == [(0, 2, 1, 2), (1, 6, 0, 4), (3, 6, 2, 8), (5, 6, 6, 8)],
        str(word),
    )
    t_word = rcwa.word(word)
    t_formula = rcwa.doubled(alpha, alpha_inverse)
    checker.check(
        "word and formula agree: T(2n) = 2 alpha(n), T(2n+1) = 2 alpha^-1(n) + 1",
        all(t_word(n) == t_formula(n) for n in window),
    )
    images = [t_word(n) for n in window]
    checker.check("T is injective on the window", len(set(images)) == len(images))
    checker.check(
        "T fixes N_0 setwise on the window",
        all((n >= 0) == (t_word(n) >= 0) for n in window),
    )
    checker.check(
        "T preserves parity on the window",
        all(n % 2 == t_word(n) % 2 for n in window),
    )
    doubled_orbit = orbit(t_word, 16, 40)
    checker.check(
        "the orbit of 16 under T is twice the orbit of 8 under alpha (40 terms)",
        doubled_orbit == [2 * v for v in orbit(alpha, 8, 40)],
    )
    checker.check(
        "the orbit of 8 under alpha runs 8, 11, 15, 10, 13, 17, 23, 31 as Kohl prints it",
        orbit(alpha, 8, 8) == [8, 11, 15, 10, 13, 17, 23, 31],
    )
    # planted fault: swapping the two image classes of modulus 8 keeps a valid
    # element of CT(Z) but must break the doubling identity
    fault = rcwa.word([(0, 2, 1, 2), (1, 6, 0, 4), (3, 6, 6, 8), (5, 6, 2, 8)])
    checker.check(
        "fault twin with swapped image classes breaks the identity",
        any(fault(n) != t_formula(n) for n in window),
    )


def check_toy_machine(checker: Checker, half: int, word_half: int) -> None:
    """Section 2: the encoding probe and its doubling word."""
    print("2. toy machine encoding and doubling word")
    g, g_inv = toy_machine.step, toy_machine.step_inverse
    window = range(-half, half)
    checker.check(
        "g and its written inverse invert each other on the window",
        all(g(g_inv(n)) == n and g_inv(g(n)) == n for n in window),
    )
    checker.check(
        "g fixes N_0 setwise on the window",
        all((n >= 0) == (g(n) >= 0) for n in window),
    )
    checker.check(
        "g preserves the state block (pour or stream) on the window",
        all((n % 4 < 2) == (g(n) % 4 < 2) for n in window),
    )
    pour = [n for n in window if n % toy_machine.STRIDE in (toy_machine.POUR_A, toy_machine.POUR_B)]
    pour_lengths = [rcwa.cycle_length(g, n, cap=50_000) for n in pour]
    checker.check(
        "every pour-block orbit in the window closes",
        all(length is not None for length in pour_lengths),
    )
    predicted = []
    for n, length in zip(pour, pour_lengths):
        q, x, y = toy_machine.decode(n)
        predicted.append(length == 2 * (x + y) + 2)
    checker.check("every pour-block cycle has length 2(x+y)+2", all(predicted))
    # the window holds only x + y <= 2; encode larger configurations directly
    # through the carrier 16^x 81^y (congruent to 1 modulo 5, junk-free)
    grown = []
    for x in range(9):
        for y in range(9 - x):
            n = toy_machine.POUR_A + toy_machine.STRIDE * ((16**x * 81**y - 1) // 5)
            grown.append(
                toy_machine.decode(n) == (toy_machine.POUR_A, x, y)
                and rcwa.cycle_length(g, n, cap=50) == 2 * (x + y) + 2
            )
    checker.check(
        "encoded (A, x, y) with x + y <= 8 decode correctly and lie on cycles of length 2(x+y)+2",
        all(grown),
    )
    stream = [n for n in window if n % toy_machine.STRIDE in (toy_machine.UP, toy_machine.DOWN)]
    checker.check(
        "no stream-block orbit in the window closes within 200 steps",
        all(rcwa.cycle_length(g, n, cap=200) is None for n in stream),
    )
    # the doubling word, one class transposition per class modulo 5184
    table = rcwa.pieces(g, toy_machine.MODULUS)
    word = rcwa.doubling_word(table)
    checker.check(
        "the doubling word has 5185 class transpositions",
        len(word) == 1 + toy_machine.MODULUS,
        str(len(word)),
    )
    checker.check(
        "the image classes of the pieces have total density 1/2 (they tile the even integers)",
        sum(Fraction(1, 2 * n) for (_, _, _, n) in table) == Fraction(1, 2),
    )
    even_cover = all(
        sum(1 for (_, _, s, n) in table if (e - 2 * s) % (2 * n) == 0) == 1
        for e in range(-2 * word_half, 2 * word_half, 2)
    )
    checker.check("every even integer in the window lies in exactly one image class", even_cover)
    moduli = sorted({m for (_, m, _, _) in word} | {n for (_, _, _, n) in word})
    checker.check(
        "every modulus in the word is {2,3}-smooth",
        all(rcwa.smooth(m, (2, 3)) for m in moduli),
        str(moduli),
    )
    checker.check(
        "the image moduli are 2 m times the slopes 1/16, 16/81, 1, 81/16, 16 (m = 5184)",
        {n for (_, _, _, n) in word[1:]}
        == {2 * toy_machine.MODULUS * f for f in (Fraction(1, 16), Fraction(16, 81), 1, Fraction(81, 16), 16)},
        str(sorted({n for (_, _, _, n) in word[1:]})),
    )
    t_word = rcwa.word(word)
    t_formula = rcwa.doubled(g, g_inv)
    word_window = range(-word_half, word_half)
    checker.check(
        "the 5185-letter word agrees with 2n -> 2 g(n), 2n+1 -> 2 g^-1(n) + 1 on the word window",
        all(t_word(n) == t_formula(n) for n in word_window),
    )
    # the factor of b_g that moves nu(n): the domain classes all have modulus
    # 2 m, the image classes are keyed by their own modulus
    domain = {r1: i for i, (r1, _, _, _) in enumerate(word[1:], start=1)}
    image: dict[int, dict[int, int]] = {}
    for i, (_, _, r2, m2) in enumerate(word[1:], start=1):
        image.setdefault(m2, {})[r2] = i
    two_m = 2 * toy_machine.MODULUS
    moved = []
    for n in word_window:
        v = n + 1 if n % 2 == 0 else n - 1
        hits = [domain[v % two_m]] if v % two_m in domain else []
        hits += [classes[v % m2] for m2, classes in image.items() if v % m2 in classes]
        moved.append(hits)
    checker.check(
        "nu(n) lies in the support of exactly one factor of b_g for every n in the word window",
        all(len(hits) == 1 for hits in moved),
    )
    if word_half >= toy_machine.MODULUS:
        exercised = {hits[0] for hits in moved if len(hits) == 1}
        checker.check(
            "every factor of b_g is exercised through its domain class (a property of the nu-invariant window)",
            exercised == set(range(1, len(word))),
            f"{len(exercised)} of {len(word) - 1} factors exercised",
        )
    else:
        print("  (quick mode: factor coverage of the word not checked)")
    # iterate the word itself, not the formula side, from doubled pour
    # configurations; the window holds x + y <= 2, so the cycles have length
    # at most 6, and the grown configurations reach length 18
    sampled = list(zip(pour, pour_lengths))[::20]
    checker.check(
        "the word, iterated from 2n and 2n+1 for sampled pour configurations, keeps the pour cycle lengths",
        all(
            rcwa.cycle_length(t_word, 2 * n, cap=100) == length
            and rcwa.cycle_length(t_word, 2 * n + 1, cap=100) == length
            for n, length in sampled
        ),
    )
    grown_word = []
    for x in range(9):
        for y in range(9 - x):
            n = toy_machine.POUR_A + toy_machine.STRIDE * ((16**x * 81**y - 1) // 5)
            grown_word.append(rcwa.cycle_length(t_word, 2 * n, cap=50) == 2 * (x + y) + 2)
    checker.check(
        "the word, iterated from 2n for the encoded (A, x, y) with x + y <= 8, has cycles of length 2(x+y)+2",
        all(grown_word),
    )


def check_two_factor_products(checker: Checker, half: int, distinct_floor: int) -> None:
    """Section 3: the filler and the finite-cycles-only product."""
    print("3. products of two class transpositions")
    window = range(-half, half)
    h = rcwa.word([(0, 2, 1, 2), (1, 2, 2, 6)])

    def h_formula(n: int) -> int:
        if n % 2 == 0:
            return 3 * n + 2
        if n % 6 == 3:
            return n // 3
        return n - 1

    checker.check(
        "h = tau_{0(2),1(2)} * tau_{1(2),2(6)} is 3n+2 on 0(2), n/3 on 3(6), n-1 on 1(6) and 5(6)",
        all(h(n) == h_formula(n) for n in window),
    )
    checker.check(
        "h(n) + 1 = 3 (n + 1) on every even n in the window",
        all(h(n) + 1 == 3 * (n + 1) for n in window if n % 2 == 0),
    )
    checker.check(
        "every odd n in the window reaches an even value within 12 steps of h",
        all(any(v % 2 == 0 for v in orbit(h, n, 13)) for n in window if n % 2 == 1),
    )
    checker.check(
        "h closes no orbit in the window (cap 500, bound 10^12)",
        all(rcwa.cycle_length(h, n, cap=500, bound=10**12) is None for n in window),
    )
    s = rcwa.word([(0, 2, 1, 6), (1, 4, 2, 6)])
    lengths = [rcwa.cycle_length(s, n, cap=100_000) for n in window]
    checker.check(
        "s = tau_{0(2),1(6)} * tau_{1(4),2(6)} closes every orbit in the window",
        all(length is not None for length in lengths),
    )
    distinct = {length for length in lengths if length is not None}
    checker.check(
        f"s shows at least {distinct_floor} distinct cycle lengths in the window",
        len(distinct) >= distinct_floor,
        str(sorted(distinct)),
    )
    checker.check(
        "s has a cycle of length at least 20 in the window",
        max(distinct, default=0) >= 20,
        str(max(distinct, default=0)),
    )


def check_kohl_example(checker: Checker, half: int, length_cap: int) -> None:
    """Section 4: the three-factor example recalled from Kohl 2008 (not held)."""
    print("4. three-factor wild example")
    window = range(-half, half)
    e = rcwa.word([(2, 4, 3, 4), (4, 6, 8, 12), (3, 4, 4, 6)])
    lengths = [rcwa.cycle_length(e, n, cap=100_000) for n in window]
    checker.check(
        "the example closes every orbit in the window",
        all(length is not None for length in lengths),
    )
    seen = {length for length in lengths if length is not None}
    checker.check(
        f"every length l = 1 (mod 3) with l <= {length_cap} occurs as a cycle length in the window",
        all(length in seen for length in range(1, length_cap + 1, 3)),
        str(sorted(seen)),
    )


def main() -> int:
    """Run every section and return the process exit code."""
    args = evidence_parser(__doc__.splitlines()[0]).parse_args()
    half = 300 if args.quick else 3000
    # the full word window is one point per residue class modulo 2 m
    word_half = 150 if args.quick else toy_machine.MODULUS
    if args.quick:
        print("quick mode: half-width 300 (word agreement 150); the full run is the check")
    checker = Checker()
    check_alpha(checker, half)
    check_toy_machine(checker, half, word_half)
    check_two_factor_products(checker, half, distinct_floor=15 if args.quick else 20)
    check_kohl_example(checker, half, length_cap=22 if args.quick else 31)
    return checker.finish()


if __name__ == "__main__":
    sys.exit(main())
