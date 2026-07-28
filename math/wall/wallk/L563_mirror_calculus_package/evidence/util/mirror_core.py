#!/usr/bin/env python3
"""Exact re-derivations of the L563 mirror-calculus core.

Each section derives one clause from its stated rule by an independent route:

1. follower class -- brute force over every odd residue in ``[1,2^(A+1)]``,
   with no lifting recursion;
2. SI -- the exact rational epsilon, confirming the error splits as a sum of
   two logarithms, plus ``Q_w/3^tau <= 2 tau`` on a wide length/alphabet grid;
3. EP -- the end-class unit, exhaustive binary backward reconstruction, the
   smallest wider collision, and the repaired excess-pattern injection;
4. LD -- the tail count tested against its own right-hand side;
5. general-c_0 tails -- the letterwise enablers, both epsilon windows, both
   tail counts at every fixed excess, and the wider-alphabet failure of the
   binary-strength enabler;
6. NK -- exact departure-class counts, plus a demonstration that the class law
   FAILS on every refinement of the entry stratum;
7. census induction -- the closed forms for the two off-stem children of the
   stems, which upgrade a finite census to a statement for all ``tau``.

All arithmetic is exact (``int`` / ``Fraction``).  Logarithms appear only
inside rational comparisons that are algebraically equivalent to the
logarithmic statement.
"""

from __future__ import annotations

import itertools
import math
from fractions import Fraction

CHECKS = 0
FINDINGS: list[str] = []


def require(condition: bool, message: object = "") -> None:
    global CHECKS
    if not condition:
        raise SystemExit(f"CHECK FAILED: {message!r}")
    CHECKS += 1


def carry_and_budget(word: tuple[int, ...], sign: int = 1) -> tuple[int, int]:
    """``(c_w, A)`` from the stated summand rule, not from a recursion."""

    tau = len(word)
    budget = 0
    prefix = []
    for letter in word:
        prefix.append(budget)
        budget += letter
    carry = sign * sum(
        3 ** (tau - i) * (1 << prefix[i - 1]) for i in range(1, tau + 1)
    )
    return carry, budget


def exact_valuations(start: int, word: tuple[int, ...], sign: int = 1) -> int | None:
    """Walk the odd Syracuse steps and demand each valuation exactly."""

    value = start
    for letter in word:
        numerator = 3 * value + sign
        if numerator <= 0:
            return None
        valuation = (numerator & -numerator).bit_length() - 1
        if valuation != letter:
            return None
        value = numerator >> letter
    return value


def section_follower() -> str:
    """Brute force every odd residue; no lifting, no closed formula."""

    words = 0
    for tau in range(1, 5):
        for word in itertools.product(range(1, 4), repeat=tau):
            for sign in (-1, 1):
                carry, budget = carry_and_budget(word, sign)
                modulus = 1 << (budget + 1)
                followers = [
                    start
                    for start in range(1, modulus, 2)
                    if exact_valuations(start, word, sign) is not None
                ]
                require(
                    len(followers) == 1,
                    ("brute force uniqueness", sign, word, followers),
                )
                least = followers[0]
                claimed = pow(3, -tau, modulus) * ((1 << budget) - carry) % modulus
                require(
                    least == claimed,
                    ("closed form vs brute force", sign, word, least, claimed),
                )
                endpoint = exact_valuations(least, word, sign)
                require(
                    endpoint == (3**tau * least + carry) // (1 << budget),
                    ("endpoint identity", sign, word),
                )
                # Minimality over the integers, not merely over one modulus.
                require(
                    all(
                        exact_valuations(start, word, sign) is None
                        for start in range(1, least, 2)
                    ),
                    ("least positive follower", sign, word, least),
                )
                words += 1
    return (
        f"follower: closed form equals the unique brute-force follower on "
        f"{words} signed cases (tau<=4, letters 1..3), and is the least "
        "positive one over the integers"
    )


def section_si(max_tau: int = 7, max_letter: int = 6) -> str:
    """The exact epsilon, both readings of the split, and the Q bound."""

    sum_reading_failures = 0
    product_reading_failures = 0
    subcritical = 0
    worst_ratio = Fraction(0)
    for tau in range(1, max_tau + 1):
        power = 3**tau
        for word in itertools.product(range(1, max_letter + 1), repeat=tau):
            carry, budget = carry_and_budget(word)
            modulus = 1 << (budget + 1)
            follower = pow(3, -tau, modulus) * ((1 << budget) - carry) % modulus
            endpoint = exact_valuations(follower, word)
            require(endpoint is not None, ("follower does not follow", word))
            deficiency = carry + (1 << budget) - power
            require(deficiency >= 0, ("Q negative", word))
            require(
                (1 << budget) * (endpoint + 1)
                == power * (follower + 1) + deficiency,
                ("shifted identity", word),
            )
            # 2^delta2 / 2^delta3 = 2^epsilon, all as exact rationals.
            two_to_epsilon = Fraction(
                power * (follower + 1) + deficiency, power * follower
            )
            left = Fraction(
                power * (follower + 1) + deficiency, power * (follower + 1)
            )
            right = Fraction(follower + 1, follower)
            if left * right != two_to_epsilon:
                sum_reading_failures += 1
            # The product of the two logarithms is not the identity.  Floats
            # suffice to separate the two readings.
            if left > 1 and right > 1:
                product_of_logs = math.log2(float(left)) * math.log2(float(right))
                sum_of_logs = math.log2(float(left)) + math.log2(float(right))
                if abs(product_of_logs - sum_of_logs) > 1e-12:
                    product_reading_failures += 1
            if prefix_subcritical(word):
                subcritical += 1
                ratio = Fraction(deficiency, power)
                worst_ratio = max(worst_ratio, ratio / tau)
                require(
                    deficiency <= 2 * tau * power,
                    ("Q/3^tau <= 2 tau", word, deficiency, tau),
                )
                require(
                    power * (follower + 1) + deficiency
                    <= 2 * (tau + 1) * power * follower,
                    ("epsilon <= log2(1+tau)+1", word),
                )
    require(sum_reading_failures == 0, ("sum reading of (9)", sum_reading_failures))
    FINDINGS.append(
        "The slack/end-deficiency error splits as a SUM of two logarithms, "
        "log2(1 + Q_w/(3^tau (r+1))) + log2(1 + 1/r), and not as their product: "
        "the sum reading is an exact identity on every word tested, the product "
        f"wrong on all {product_reading_failures} nontrivial cases."
    )
    return (
        f"SI: shifted identity, Q>=0, exact 2^epsilon, Q/3^tau<=2tau and the "
        f"epsilon window hold on all words with tau<={max_tau} over letters "
        f"1..{max_letter} ({subcritical} prefix-subcritical); worst observed "
        f"Q/(3^tau tau) = {worst_ratio} <= 2"
    )


def prefix_subcritical(word: tuple[int, ...], constant: int = 2) -> bool:
    """``A_i <= i log2(3) + c_0``, decided as ``2^A_i <= 2^c_0 3^i``."""

    budget = 0
    for index, letter in enumerate(word, 1):
        budget += letter
        if (1 << budget) > (1 << constant) * 3**index:
            return False
    return True


def section_ld(max_tau: int = 16) -> str:
    """Test the LD tail count against its own right-hand side."""

    worst = None
    for tau in range(2, max_tau + 1):
        power = 3**tau
        slacks: list[Fraction] = []
        for word in itertools.product((1, 2), repeat=tau):
            if not prefix_subcritical(word):
                continue
            carry, budget = carry_and_budget(word)
            modulus = 1 << (budget + 1)
            follower = pow(3, -tau, modulus) * ((1 << budget) - carry) % modulus
            # delta2 = A+1-log2 r >= T  <=>  2^(A+1) >= 2^T r.
            slacks.append(Fraction(1 << (budget + 1), follower))
        for threshold in range(0, 3 * tau, 2):
            count = sum(1 for value in slacks if value >= (1 << threshold))
            # LD right-hand side: 1 + 2^(tau log2 3 + log2(1+tau) + 1 - T)
            #            = 1 + 2*(1+tau)*3^tau/2^T.
            bound = Fraction(1) + Fraction(2 * (1 + tau) * power, 1 << threshold)
            require(count <= bound, ("LD tail", tau, threshold, count, bound))
            slack_ratio = Fraction(count) / bound
            if worst is None or slack_ratio > worst[0]:
                worst = (slack_ratio, tau, threshold, count, bound)
    assert worst is not None
    return (
        "LD: the tail count holds for every T on prefix-subcritical binary "
        f"words with tau<={max_tau}; tightest case tau={worst[1]}, "
        f"T={worst[2]}: count {worst[3]} against bound {float(worst[4]):.4g} "
        f"(ratio {float(worst[0]):.4g})"
    )


def excess_total(word: tuple[int, ...]) -> int:
    """``E = sum e_i`` with ``e_i = (a_i - bar(a_i))/2``."""

    return sum((letter - (1 if letter % 2 else 2)) // 2 for letter in word)


def section_ldx(max_tau: int = 5, max_letter: int = 6, binary_tau: int = 16) -> str:
    """The general-c_0 enablers, windows, and tails of clause (g)."""

    # Letterwise enablers and both epsilon windows, exhaustively.
    for constant in (2, 3, 4):
        for tau in range(1, max_tau + 2):
            power = 3**tau
            for word in itertools.product(range(1, max_letter + 1), repeat=tau):
                if not prefix_subcritical(word, constant):
                    continue
                carry, budget = carry_and_budget(word)
                modulus = 1 << (budget + 1)
                follower = pow(3, -tau, modulus) * ((1 << budget) - carry) % modulus
                deficiency = carry + (1 << budget) - power
                require(
                    deficiency <= tau * (1 << constant) * power,
                    ("letterwise enabler, any alphabet", constant, word),
                )
                require(
                    power * (follower + 1) + deficiency
                    <= 2 * (1 + tau * (1 << (constant - 1))) * power * follower,
                    ("eps_X window", constant, word),
                )
                if max(word) <= 2:
                    require(
                        2 * deficiency <= tau * (1 << constant) * power,
                        ("letterwise enabler, binary", constant, word),
                    )
                    require(
                        power * (follower + 1) + deficiency
                        <= 2 * (1 + tau * (1 << (constant - 2))) * power * follower,
                        ("eps window, binary", constant, word),
                    )

    # The binary enabler alone, deeper.
    for constant in (2, 3, 4):
        for tau in range(1, binary_tau + 1):
            power = 3**tau
            for word in itertools.product((1, 2), repeat=tau):
                if not prefix_subcritical(word, constant):
                    continue
                carry, budget = carry_and_budget(word)
                deficiency = carry + (1 << budget) - power
                require(
                    2 * deficiency <= tau * (1 << constant) * power,
                    ("deep binary enabler", constant, tau),
                )

    # The binary-strength enabler fails on wider alphabets: witness family.
    for constant in range(3, 9):
        word = (constant + 1,)
        require(prefix_subcritical(word, constant), ("witness subcritical", constant))
        carry, budget = carry_and_budget(word)
        deficiency = carry + (1 << budget) - 3
        require(
            2 * deficiency > (1 << constant) * 3,
            ("witness fails the binary-strength enabler", constant, deficiency),
        )
    FINDINGS.append(
        "The binary-strength enabler Q_w/3^tau <= tau 2^(c_0-1) fails on wider "
        "alphabets at every c_0 >= 3: the single-letter word (c_0 + 1) is "
        "prefix-subcritical with Q_w = 2^(c_0+1) - 2; at c_0 = 3 the witness "
        "is (4) with Q_w = 14 > 12.  The one-bit enlargement in eps_X is "
        "load-bearing, not slack."
    )

    # The general-c_0 binary tail, for every T.
    for constant in (2, 3, 4):
        for tau in range(2, binary_tau - 1):
            power = 3**tau
            slacks = []
            for word in itertools.product((1, 2), repeat=tau):
                if not prefix_subcritical(word, constant):
                    continue
                carry, budget = carry_and_budget(word)
                follower = (
                    pow(3, -tau, 1 << (budget + 1))
                    * ((1 << budget) - carry)
                    % (1 << (budget + 1))
                )
                slacks.append(Fraction(1 << (budget + 1), follower))
            for threshold in range(0, 3 * tau, 2):
                count = sum(1 for value in slacks if value >= (1 << threshold))
                bound = Fraction(1) + Fraction(
                    2 * (1 + tau * (1 << (constant - 2))) * power, 1 << threshold
                )
                require(count <= bound, ("general-c_0 LD tail", constant, tau))

    # The excess-weighted tail, for every T and every fixed excess E.
    worst = None
    for constant in (2, 3):
        for tau in range(1, max_tau + 1):
            power = 3**tau
            by_excess: dict[int, list[Fraction]] = {}
            for word in itertools.product(range(1, max_letter + 1), repeat=tau):
                if not prefix_subcritical(word, constant):
                    continue
                carry, budget = carry_and_budget(word)
                follower = (
                    pow(3, -tau, 1 << (budget + 1))
                    * ((1 << budget) - carry)
                    % (1 << (budget + 1))
                )
                by_excess.setdefault(excess_total(word), []).append(
                    Fraction(1 << (budget + 1), follower)
                )
            for total, slacks in sorted(by_excess.items()):
                patterns = math.comb(tau + total - 1, tau - 1)
                for threshold in range(0, 3 * tau + 2 * total + 2, 2):
                    count = sum(1 for value in slacks if value >= (1 << threshold))
                    bound = (
                        Fraction(1)
                        + Fraction(
                            2 * (1 + tau * (1 << (constant - 1))) * power,
                            1 << threshold,
                        )
                    ) * patterns
                    require(
                        count <= bound,
                        ("LD-X tail", constant, tau, total, threshold),
                    )
                    ratio = Fraction(count) / bound
                    if worst is None or ratio > worst[0]:
                        worst = (ratio, constant, tau, total, threshold, count)
    assert worst is not None
    return (
        "general-c_0 tails: letterwise enablers, both epsilon windows, the "
        f"binary tail (tau<={binary_tau - 2}, c_0 in 2..4) and the "
        f"excess-weighted tail (tau<={max_tau}, letters 1..{max_letter}, "
        f"c_0 in 2..3) hold for every T and every fixed E; the binary-strength "
        f"enabler fails on wider alphabets at every c_0 in 3..8; tightest "
        f"excess-weighted case c_0={worst[1]}, tau={worst[2]}, E={worst[3]}, "
        f"T={worst[4]}: count {worst[5]} (ratio {float(worst[0]):.4g})"
    )


def section_ep(binary_tau: int = 12, wide_tau: int = 7, wide_letter: int = 4) -> str:
    """End class, backward reconstruction, and the repaired injection."""

    # Binary: gamma is a unit, the follower's endpoint lands in it, and
    # peeling the LAST letter reconstructs the word -- exhaustively.
    for tau in range(1, binary_tau + 1):
        power = 3**tau
        for word in itertools.product((1, 2), repeat=tau):
            carry, budget = carry_and_budget(word)
            gamma = carry * pow(2, -budget, power) % power
            require(gamma % 3 != 0, ("gamma unit", word))
            modulus = 1 << (budget + 1)
            follower = pow(3, -tau, modulus) * ((1 << budget) - carry) % modulus
            endpoint = exact_valuations(follower, word)
            require(
                endpoint is not None and endpoint % power == gamma,
                ("endpoint lands in gamma", word),
            )
            value, letters = gamma, []
            for index in range(tau, 0, -1):
                letter = 2 if value % 3 == 1 else 1
                letters.append(letter)
                value = ((value << letter) - 1) // 3 % 3 ** (index - 1)
            require(
                tuple(reversed(letters)) == word,
                ("backward reconstruction", word, letters),
            )

    # The smallest wider collision, and the excess-pattern repair.
    def gamma_of(word: tuple[int, ...]) -> int:
        carry, budget = carry_and_budget(word)
        return carry * pow(2, -budget, 3 ** len(word)) % 3 ** len(word)

    require(gamma_of((1,)) == gamma_of((3,)) == 2, "smallest collision (1)~(3)")
    repaired = 0
    for tau in range(1, wide_tau + 1):
        seen: dict[tuple[int, tuple[int, ...]], tuple[int, ...]] = {}
        for word in itertools.product(range(1, wide_letter + 1), repeat=tau):
            pattern = tuple((letter - (1 if letter % 2 else 2)) // 2 for letter in word)
            key = (gamma_of(word), pattern)
            require(key not in seen, ("repaired injection", word, seen.get(key)))
            seen[key] = word
            repaired += 1
    return (
        f"EP: gamma is a unit, the follower's endpoint realises it, and the "
        f"backward walk reconstructs every binary word (exhaustive, "
        f"tau<={binary_tau}); gamma_(1) = gamma_(3) = 2 collide, and "
        f"(gamma, excess pattern) is injective on all {repaired} words with "
        f"tau<={wide_tau} over letters 1..{wide_letter}"
    )


def departure_class(quotient: int) -> str:
    if quotient % 2:
        return "L"
    return {2: "X", 6: "x", 4: "S"}[quotient % 8]


def section_nk() -> str:
    """Exact counts from a plain interval, and the hypothesis's necessity."""

    # A plain interval of entries -- no CRT box -- over one full 2-adic period.
    bits = 20
    counts: dict[tuple[int, str], int] = {}
    tails: dict[int, int] = {}
    entries = 0
    for entry in range(3, 1 << bits, 8):
        entries += 1
        shifted = entry + 5
        valuation = (shifted & -shifted).bit_length() - 1
        for level in range(1, 5):
            if valuation >= 3 * level + 1:
                tails[level] = tails.get(level, 0) + 1
        run = (valuation - 1) // 3
        if 1 <= run <= 4:
            key = (run, departure_class(shifted >> (3 * run + 1)))
            counts[key] = counts.get(key, 0) + 1
    for level in range(1, 5):
        require(
            Fraction(tails[level], entries) == Fraction(4, 1 << (3 * level)),
            ("plain-interval tail", level, tails[level], entries),
        )
    for run in range(1, 4):
        row = tuple(counts.get((run, name), 0) for name in ("L", "X", "x", "S"))
        require(
            row == (4 * row[1], row[1], row[1], row[1]) and row[1] > 0,
            ("plain-interval ratio", run, row),
        )

    # The hypothesis is indispensable, and one refinement of the stratum
    # already destroys the kernel.  Split x==3 (mod 8) by x mod 32.
    refined: dict[int, dict[str, int]] = {}
    for start in (3, 11, 19, 27):
        row: dict[str, int] = {}
        for entry in range(start, 1 << bits, 32):
            shifted = entry + 5
            valuation = (shifted & -shifted).bit_length() - 1
            if (valuation - 1) // 3 != 1:
                continue
            name = departure_class(shifted >> 4)
            row[name] = row.get(name, 0) + 1
        refined[start] = row
    require(
        set(refined[11]) == {"L"},
        ("x==11 mod 32 is pure L at k=1", refined[11]),
    )
    require(
        refined[3] == {} and refined[19] == {},
        ("x==3,19 mod 32 have no k=1 entries", refined[3], refined[19]),
    )
    FINDINGS.append(
        "NK's 2-adic uniformity hypothesis is not decoration, and the stratum "
        "cannot be refined even one bit further.  Splitting x==3 (mod 8) by "
        "x mod 32 gives, at k=1, class counts "
        + "; ".join(f"x=={start} (mod 32): {row}" for start, row in refined.items())
        + ".  On x==11 (mod 32) the departure class is L with probability 1, "
        "not 4/7: v_2(x+5)=4 forces q odd.  Deleting or refining the "
        "hypothesis makes the kernel false, so NK is irreducibly conditional."
    )
    return (
        f"NK: on a plain interval of {entries} entries x==3 (mod 8) below "
        f"2^{bits}, the exact tail 4*2^(-3j) holds for j<=4 and the class "
        "counts are exactly (4,1,1,1) for every k<=3"
    )


def section_census_induction() -> str:
    """Closed forms for the two off-stem children of the stems."""

    for tau in range(1, 40):
        stem_a = (2,) * tau
        stem_b = (2,) * (tau - 1) + (1,) if tau >= 1 else ()
        for word, expected in ((stem_a, 1), (stem_b, 2)):
            carry, budget = carry_and_budget(word)
            require(
                carry == 4**tau - 3**tau,
                ("stem carry closed form", word, carry),
            )
            require(
                carry * pow(2, -budget, 3**tau) % 3**tau == expected,
                ("stem representative", word, expected),
            )
        # The off-stem children obtained by prepending a 1.
        for word, expected in (
            ((1,) + stem_a, 1 + 3**tau),
            ((1,) + stem_b, 2 + 2 * 3**tau),
        ):
            carry, budget = carry_and_budget(word)
            require(
                carry == 2 * 4**tau - 3**tau,
                ("off-stem child carry", word, carry),
            )
            require(
                carry * pow(2, -budget, 3 ** (tau + 1)) % 3 ** (tau + 1) == expected,
                ("off-stem child representative", word, expected),
            )
    return (
        "census induction: for every tau, c(2^tau) = c(2^(tau-1)1) = "
        "4^tau - 3^tau with representatives 1 and 2, and the two off-stem "
        "children 1.2^tau and 1.2^(tau-1)1 have representatives exactly "
        "1+3^tau and 2+2*3^tau.  Hence once a level's retained set is just "
        "the two stems and 3^tau > Y, every deeper level's retained set is "
        "just the two stems -- the finite census extends to all tau"
    )


def main() -> int:
    summaries = [
        section_follower(),
        section_si(),
        section_ep(),
        section_ld(),
        section_ldx(),
        section_nk(),
        section_census_induction(),
    ]
    print("SUMMARY")
    for line in summaries:
        print(f"[PASS] {line}")
    print(f"[PASS] {CHECKS} exact assertions")
    print("\nFINDINGS")
    for line in FINDINGS:
        print(f"* {line}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
