#!/usr/bin/env python3
"""Independent exact audit of frozen Lot E (FLOOR).

The author's census legs enumerate parity prefixes/seed residues in both
directions and its critical-word legs adjust logarithmic floors locally.  This
leg instead:

* constructs the critical schedule by an exact integer floor-logarithm;
* counts the two conductor sheets analytically from quotient/remainder weights
  after generating only the multiplicative subgroup;
* builds inverse cylinders word-first from affine coefficients and verifies the
  two-lift induction;
* checks Bernstein identities and denominator claims with ``Fraction``; and
* audits the frozen prose and the AST of its checker separately.

The last comparison exposes the package defect: exact facts about the natural
partial sums and finite 2-adic cylinders do not prove the filed universal
method-class exclusions.  The author's exit-determining checks establish only
the antecedent arithmetic; the closure sentences occur as NOTE/prose.
"""

from __future__ import annotations

import argparse
import ast
from fractions import Fraction
import subprocess
import sys


PIN = "cfc37e3c8924eb6e78bffca9d633a8fa09be3c10"
LEAD = (
    "math/spine_potential/L527_g1_tower_kill/leads/"
    "tail_fed_floor_instrument"
)
PAGE = f"{LEAD}/_index.md"
NEW_WORK = f"{LEAD}/evidence/new_work.py"
MAIN = f"{LEAD}/evidence/main.py"


def git_text(revision: str, path: str) -> str:
    return subprocess.run(
        ["git", "show", f"{revision}:{path}"],
        check=True,
        text=True,
        stdout=subprocess.PIPE,
    ).stdout


def fail(message: str) -> None:
    raise AssertionError(message)


def egcd(a: int, b: int) -> tuple[int, int, int]:
    if b == 0:
        return a, 1, 0
    g, x, y = egcd(b, a % b)
    return g, y, x - (a // b) * y


def inverse(a: int, modulus: int) -> int:
    g, x, _ = egcd(a % modulus, modulus)
    if g != 1:
        fail(f"{a} is not a unit modulo {modulus}")
    return x % modulus


def floor_log2_fraction(numerator: int, denominator: int) -> int:
    """Return floor(log_2(numerator/denominator)) by integer comparisons."""

    if numerator <= 0 or denominator <= 0:
        fail("floor_log2_fraction requires positive arguments")
    k = numerator.bit_length() - denominator.bit_length()

    def power_le(exponent: int) -> bool:
        if exponent >= 0:
            return (denominator << exponent) <= numerator
        return denominator <= (numerator << -exponent)

    while not power_le(k):
        k -= 1
    while power_le(k + 1):
        k += 1
    return k


def critical_schedule(c: int, blocks: int) -> tuple[list[int], list[int], list[int]]:
    d = [20 + i for i in range(blocks + 1)]
    D = [0]
    for i in range(blocks):
        D.append(D[-1] + d[i])
    G = [
        floor_log2_fraction(
            3 ** D[i],
            (1 << D[i]) * (i + 2) ** c,
        )
        + c
        for i in range(blocks + 1)
    ]
    g = [G[i + 1] - G[i] for i in range(blocks)]
    return d, D, G


def check_critical_pair() -> None:
    blocks = 180
    totals = 0
    for c in (1, 2):
        d, D, G = critical_schedule(c, blocks)
        if G[0] != 0:
            fail(f"critical c={c}: G_0 is {G[0]}")
        previous_score = None
        for i in range(blocks):
            gap = G[i + 1] - G[i]
            if not 1 <= gap <= d[i]:
                fail(f"critical c={c}: bad gap at i={i}: {gap}")

            # ((i+2)/2)^c <= R_i < 2*((i+2)/2)^c, with
            # R_i = 3^D / 2^(D+G), by cross multiplication only.
            left = (3 ** D[i]) * (1 << c)
            base = (1 << (D[i] + G[i])) * (i + 2) ** c
            if not base <= left < 2 * base:
                fail(f"critical c={c}: R bracket failed at i={i}")

            score = 3 * d[i] - 2 * (D[i] + G[i])
            if previous_score is not None:
                expected_drop = 3 - 2 * (d[i - 1] + (G[i] - G[i - 1]))
                if score - previous_score != expected_drop or expected_drop >= 0:
                    fail(f"critical c={c}: score descent failed at i={i}")
            previous_score = score

            clearance = 3 * d[i + 1] - 2 * gap
            if clearance < d[i] + 3:
                fail(f"critical c={c}: clearance bound failed at i={i}")
            totals += 1

        # The exact bracket gives the infinite comparison without extrapolating
        # this finite run: block mass is between 1/R_i and 3/R_i.
        # c=1: R_i < i+2, so mass > 1/(i+2) (harmonic).
        # c=2: R_i >= (i+2)^2/4, so mass <= 12/(i+2)^2.
        i = blocks - 1
        R = Fraction(3 ** D[i], 1 << (D[i] + G[i]))
        if c == 1 and not Fraction(1, 1) / R > Fraction(1, i + 2):
            fail("c=1 harmonic lower comparison failed")
        if c == 2 and not 3 / R <= Fraction(12, (i + 2) ** 2):
            fail("c=2 p-series upper comparison failed")

    print(
        f"PASS critical schedules: {totals} exact cells, score descent and "
        "clearance; the floor bracket gives harmonic c=1 versus p-series c=2"
    )


def subgroup(base: int, modulus: int) -> set[int]:
    out: set[int] = set()
    value = 1
    while value not in out:
        out.add(value)
        value = value * base % modulus
    if value != 1:
        fail("subgroup walk entered a nonidentity cycle")
    return out


def weighted_sheet_count(A: int, modulus: int, sheet: set[int]) -> tuple[int, int, int]:
    q, remainder = divmod(1 << A, modulus)
    count = sum(q + (1 if residue < remainder else 0) for residue in sheet)
    return count, q, remainder


def check_censuses() -> None:
    # This uses no prefix enumeration: bijectivity makes [0,2^A) the complete
    # numerator range, so each residue class has its quotient/remainder weight.
    sheet13 = set(range(1, 13))
    count13, q13, rem13 = weighted_sheet_count(8, 13, sheet13)
    if (q13, rem13, len(sheet13), count13) != (19, 9, 12, 236):
        fail(f"(8,5) analytic census mismatch: {(q13, rem13, len(sheet13), count13)}")

    modulus = abs((1 << 19) - 3 ** 12)
    if modulus != 7153:
        fail(f"unexpected (19,12) conductor {modulus}")
    powers = subgroup(2, modulus)
    if len(powers) != 1705:
        fail(f"ord_7153(2) is {len(powers)}, expected 1705")
    base = inverse(13, modulus)
    sheet7153 = {
        sign * base * value % modulus
        for sign in (1, -1)
        for value in powers
    }
    count7153, q7153, rem7153 = weighted_sheet_count(19, modulus, sheet7153)
    if (q7153, rem7153, len(sheet7153), count7153) != (
        73,
        2119,
        3410,
        249944,
    ):
        fail(
            "(19,12) analytic census mismatch: "
            f"{(q7153, rem7153, len(sheet7153), count7153)}"
        )
    if {-x % modulus for x in sheet7153} != sheet7153:
        fail("twin negation did not preserve the signed sheet")
    print(
        "PASS analytic quotient/remainder censuses: "
        "(8,5)=236 and (19,12)=249944; signed sheet size 3410"
    )


def affine_coefficients(mask: int, length: int) -> tuple[int, int]:
    """Return (O,C) for a word, word-first, from 2^N T^N(x)=3^O x+C."""

    O = C = 0
    for N in range(length):
        bit = (mask >> N) & 1
        if bit:
            C = 3 * C + (1 << N)
            O += 1
    return O, C


def word_residue(mask: int, length: int) -> int:
    O, C = affine_coefficients(mask, length)
    modulus = 1 << length
    return (-C * inverse(pow(3, O, modulus), modulus)) % modulus


def check_word_first_cylinders() -> None:
    total = 0
    for length in range(1, 13):
        residues = []
        for mask in range(1 << length):
            O, C = affine_coefficients(mask, length)
            residue = word_residue(mask, length)
            if (pow(3, O) * residue + C) % (1 << length):
                fail(f"word residue not integral at A={length}, mask={mask}")
            residues.append(residue)

            if length < 12:
                children = {
                    word_residue(mask, length + 1),
                    word_residue(mask | (1 << length), length + 1),
                }
                if children != {residue, residue + (1 << length)}:
                    fail(f"two-lift induction failed at A={length}, mask={mask}")
            total += 1
        if sorted(residues) != list(range(1 << length)):
            fail(f"word-first cylinder bijection failed at A={length}")
    print(
        f"PASS word-first inverse cylinders: {total} words through A=12; "
        "each parent has exactly its two opposite-parity lifts"
    )


def check_interface_and_denominators() -> None:
    # Check the finite affine/regrouping identity independently on every word
    # of length eight.  The proof is the recurrence used in
    # affine_coefficients, not an orbit simulation.
    interface_cells = 0
    for mask in range(1 << 8):
        O, C = affine_coefficients(mask, 8)
        positions = [i for i in range(8) if (mask >> i) & 1]
        bernstein = sum(
            (Fraction(1 << e, 3 ** (p + 1)) for p, e in enumerate(positions)),
            Fraction(0),
        )
        if bernstein != (Fraction(C, 3 ** O) if O else 0):
            fail(f"Bernstein/cylinder regrouping failed for mask {mask}")
        interface_cells += 1

    exponent_lists = [
        list(range(1, 52, 2)),
        [3 * j + delta for j in range(24) for delta in (0, 1)],
        [j * j + 2 * j for j in range(20)],
    ]
    denominator_cells = 0
    for exponents in exponent_lists:
        for p in range(len(exponents) - 1):
            numerator = sum(
                (1 << exponents[j]) * 3 ** (p - j)
                for j in range(p + 1)
            )
            if numerator % 3 != (1 << exponents[p]) % 3:
                fail("last-term denominator congruence failed")
            reduced = Fraction(numerator, 3 ** (p + 1))
            if reduced.denominator != 3 ** (p + 1):
                fail("partial denominator was not exact")
            next_term = Fraction(1 << exponents[p + 1], 3 ** (p + 2))
            if next_term * 3 ** (p + 1) < Fraction(1 << (p + 1), 3):
                fail("universal tail lower bound failed")
            denominator_cells += 1

    # Exact control against the inference from natural approximants to a
    # property of the limit.  The periodic word 110 has
    # B_R=(1/3+2/9)/(1-8/9)=5.  Its natural partial sums nevertheless obey
    # exactly the filed poor-approximation lower bound.  Thus (VII)'s arithmetic
    # does not, by itself, characterize the Diophantine quality of the limit.
    period_exponents = [3 * j + delta for j in range(40) for delta in (0, 1)]
    rational_limit = Fraction(5)
    worst_product = Fraction(0)
    partial = Fraction(0)
    for p, exponent in enumerate(period_exponents):
        partial += Fraction(1 << exponent, 3 ** (p + 1))
        tail = rational_limit - partial
        if tail <= 0:
            fail("period-110 tail lost positivity")
        product = tail * 3 ** (p + 1)
        if product < Fraction(1 << (p + 1), 3):
            fail("period-110 poor-natural-approximant bound failed")
        worst_product = max(worst_product, product)
    if rational_limit.denominator != 1:
        fail("period-110 control is not rational")

    print(
        f"PASS interface regrouping on {interface_cells} words and exact "
        f"denominator/tail arithmetic on {denominator_cells} partial sums"
    )
    print(
        "PASS logical control: period-110 has rational real limit 5 while its "
        "natural partial sums still satisfy tail*q >= 2^(p+1)/3"
    )


def check_liouville_bernstein_word() -> None:
    """Give an exact word whose real Bernstein value is Liouville.

    Use blocks 110 except at block indices M_j, where the block is 101.  Both
    blocks contain two ones, so a special block changes the real series by
    (2/9)(8/9)^M.  Let M_1=1 and
    M_{j+1}=100(j+1)M_j.  Continuing with 110 after the j-th special block
    gives the rational

        r_j = 5 + (2/9) sum_{i<=j} (8/9)^M_i.

    Its reduced denominator is exactly q_j=Q_j=9^(M_j+1): over that
    denominator only the newest special-block numerator is nonzero modulo 3.
    The remaining
    special blocks give error below 2(8/9)^M_{j+1}.  The elementary
    inequalities 2(8/9)^6<1 and 9<2^4 prove this is below Q_j^(-j), hence
    below q_j^(-j), at every stage.  This is a symbolic all-j proof; the first
    two stages are additionally checked by direct Fraction arithmetic.
    """

    M = 1
    partial_special = Fraction(0)
    direct_rows = []
    for j in range(1, 4):
        partial_special += Fraction(2 * (8 ** M), 9 ** (M + 1))
        approximant = Fraction(5) + partial_special
        q = approximant.denominator
        Q = 9 ** (M + 1)
        if q != Q:
            fail(f"Liouville approximant denominator is {q}, expected {Q}")

        next_M = 100 * (j + 1) * M
        # Since 2*(8/9)^6 < 1 and 9 < 2^4,
        # 2*(8/9)^next_M * 9^(j(M+1))
        # < 2^(1-floor(next_M/6)+4j(M+1)).
        exponent = 1 - next_M // 6 + 4 * j * (M + 1)
        coarse_bound = 1 - 16 * (j + 1) * M + 4 * j * (M + 1)
        if exponent > coarse_bound or coarse_bound >= 0:
            fail(
                "symbolic Liouville exponent failed: "
                f"j={j}, M={M}, exponent={exponent}, coarse={coarse_bound}"
            )

        # Direct exact checks are deliberately bounded before next_M becomes
        # 24,000,000 bits of exponent data.  The all-j inequality above is the
        # proof for later stages.
        if j <= 2:
            tail_bound = 2 * Fraction(8, 9) ** next_M
            if not tail_bound < Fraction(1, Q ** j):
                fail(f"direct Liouville bound failed at j={j}")
            direct_rows.append((j, M, next_M, q))
        M = next_M

    if not (2 * 8 ** 6 < 9 ** 6 and 9 < 2 ** 4):
        fail("base integer inequalities for the Liouville construction failed")
    print(
        "PASS Liouville Bernstein-word construction: blocks 110 with sparse "
        "101 blocks have rational periodic-tail approximants r_j satisfying "
        "|B-r_j|<q_j^(-j) for every j; direct exact rows "
        + ", ".join(
            f"j={j},M={m},next={n},q_bits={q.bit_length()}"
            for j, m, n, q in direct_rows
        )
    )


def literal_check_names(source: str) -> set[str]:
    tree = ast.parse(source)
    names: set[str] = set()
    for node in ast.walk(tree):
        if (
            isinstance(node, ast.Call)
            and isinstance(node.func, ast.Name)
            and node.func.id == "check"
            and node.args
            and isinstance(node.args[0], ast.Constant)
            and isinstance(node.args[0].value, str)
        ):
            names.add(node.args[0].value)
    return names


def check_consequence_coverage(page: str, new_work: str, main_source: str) -> None:
    prose_signatures = (
        "Therefore no irrationality-measure, Liouville, or Thue–Siegel–Roth-style",
        "The real place supplies convergence and **zero** Diophantine quality.",
        "close the approximation-quality route at both",
        "no comparison of the two limits can draw an inequality from their",
        "**This closes the FLOOR branch",
    )
    missing = [signature for signature in prose_signatures if signature not in page]
    if missing:
        fail(f"frozen consequence signatures changed: {missing}")

    check_names = literal_check_names(new_work)
    required_arithmetic = {
        "N3_denominator_exact",
        "N3_quality_gap",
        "N3_liouville_margin",
        "N5_two_adic_is_a_bijection",
        "N5_two_adic_carries_no_inequality",
    }
    if not required_arithmetic <= check_names:
        fail(f"expected arithmetic checks missing: {required_arithmetic - check_names}")
    if (
        "for A in (8, 12):" not in new_work
        or "for n in range(1, 400):" not in new_work
        or "NOTE N5_pinch_is_empty_at_both_places" not in new_work
    ):
        fail("frozen finite-scope/NOTE signatures changed")
    if "new_work.py" not in main_source or "N5_two_adic_carries_no_inequality" not in main_source:
        fail("aggregator signature changed")

    # None of these universal method-class propositions has a formal predicate
    # or exit-determining check.  A finite cylinder bijection also cannot
    # quantify over every comparison/argument.  This is a source-coverage
    # finding, not an attempt to decide an informal method class by computation.
    forbidden_fragments = ("irrationality", "roth", "comparison", "method_class")
    method_named_checks = sorted(
        name
        for name in check_names
        if any(fragment in name.lower() for fragment in forbidden_fragments)
    )
    if method_named_checks:
        fail(f"unexpected formal method-class checks appeared: {method_named_checks}")
    print(
        "EXPECTED FINDING: the exact N3/N5 antecedents are checked, but the "
        "universal no-method/no-comparison/FLOOR-closure consequences have no "
        "formal predicate; the pinch conclusion is emitted only as prose/NOTE"
    )


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--pin", default=PIN)
    args = parser.parse_args()
    page = git_text(args.pin, PAGE)
    new_work = git_text(args.pin, NEW_WORK)
    main_source = git_text(args.pin, MAIN)

    check_critical_pair()
    check_censuses()
    check_word_first_cylinders()
    check_interface_and_denominators()
    check_liouville_bernstein_word()
    check_consequence_coverage(page, new_work, main_source)
    print("LOT_E_RESULT=refuted-as-stated")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (AssertionError, ArithmeticError, subprocess.CalledProcessError, ValueError) as error:
        print(f"FAIL: {error}")
        sys.exit(1)
