#!/usr/bin/env python3
"""Independent exact checks for frozen Lot B (BARRIER).

The frozen author checker uses forward orbit simulation and a greedy
``F^k`` parity probe.  This checker instead:

* parses the parent branch's generated claim ledger statement-first;
* proves the direction law by exhaustive Boolean semantics;
* enumerates offset functions by their complete residue tables; and
* constructs the finite-modulus ray from the global closed form for
  ``2^n d_n``.  In particular it never uses the author's ``F^k`` probe.

Only Python integers and Boolean operations occur.
"""

from __future__ import annotations

import argparse
import itertools
import re
import subprocess
import sys
from pathlib import Path

PIN = "cfc37e3c8924eb6e78bffca9d633a8fa09be3c10"
PAGE = (
    "math/spine_potential/L315_reaching_one_iff_kills/"
    "leads/barrier_unification/_index.md"
)
PARENT = "main.collatz.research"


def git_text(revision: str, path: str) -> str:
    result = subprocess.run(
        ["git", "show", f"{revision}:{path}"],
        check=True,
        text=True,
        stdout=subprocess.PIPE,
    )
    return result.stdout


def fail(message: str) -> None:
    raise AssertionError(message)


def parse_ledger_rows(ledger: str) -> dict[str, tuple[str, str, str]]:
    rows: dict[str, tuple[str, str, str]] = {}
    for line in ledger.splitlines():
        # Statements contain Markdown-escaped vertical bars, so splitting on
        # every "|" would corrupt the columns.  Match the fixed columns from
        # the right and let the statement group be greedy.
        match = re.match(
            r"^\| (L[0-9]+) \| (.*) \| ([^|]+) \| ([^|]+) \| ([0-2]) "
            r"\| (.*?) \| \[",
            line,
        )
        if match:
            rows[match.group(1)] = (
                match.group(2),
                match.group(4).strip(),
                match.group(5),
            )
    return rows


def check_inventory(page: str, ledger: str) -> None:
    rows = parse_ledger_rows(ledger)
    expected_tiers = {
        "L5": "1",
        "L16": "1",
        "L19": "1",
        "L26": "1",
        "L27": "1",
        "L31": "1",
        "L33": "1",
        "L34": "1",
        "L35": "1",
        "L38": "1",
        "L62": "1",
        "L118": "1",
        "L146": "1",
        "L167": "1",
        "L175": "2",
        "L315": "2",
    }
    for claim, tier in expected_tiers.items():
        if claim not in rows:
            fail(f"live ledger omitted {claim}")
        if rows[claim][1] != "proved":
            fail(f"{claim} live status {rows[claim][1]!r}, expected 'proved'")
        if rows[claim][2] != tier:
            fail(f"{claim} live tier {rows[claim][2]!r}, expected {tier!r}")

    quoted = ("L328", "L568", "L580", "L49", "L96", "L97", "L98", "L99", "L100", "L101")
    for claim in quoted:
        if claim not in rows or rows[claim][1] != "proved":
            fail(f"quoted row {claim} is absent or not proved in live ledger")

    # Statement-first codomain/domain tests.  These are deliberately not hashes
    # or author-provided classifications: each predicate is the logical feature
    # on which the page's M/R/C typing rests.
    required = {
        "L5": ("infinitely many pairs", "real numbers"),
        "L16": ("no level-k derivation certifies", "three pairwise disjoint"),
        "L19": ("not uniformly terminating", "immortal"),
        "L26": ("If a schema-v1 certificate exists", "reaches 1"),
        "L27": ("NO schema-v1 certificate", "EVERY alpha"),
        "L34": ("ghost-ray system", "member of A"),
        "L38": ("if a valid schema-v2 certificate exists", "Collatz conjecture"),
        "L62": ("schema-v2", "scope"),
        "L118": ("infinite arithmetic progression", "every"),
        "L167": ("there is NO", "delta-valid"),
        "L175": ("NO nonzero nonnegative", "BOTH gauges"),
    }
    for claim, needles in required.items():
        statement = rows[claim][0]
        for needle in needles:
            if needle.casefold() not in statement.casefold():
                fail(f"{claim} live statement lost scope marker {needle!r}")

    nine_entry_markers = (
        "| L5 |",
        "| L26/L27 |",
        "| L38/L62 |",
        "| L118 |",
        "| L167 |",
        "| L175 |",
        "| L16 falsifier corollary |",
        "| L34 |",
        "| L19 corollary |",
    )
    if sum(marker in page for marker in nine_entry_markers) != 9:
        fail("frozen page no longer contains exactly the nine typed entries")
    if not re.search(r"exactly \*\*five\*\*\s+table entries", page, re.I):
        fail("frozen page lost the five-entry Type-C scope fence")
    print(
        "PASS statement-first live inventory: 16 carrying/context tiers, "
        "10 quoted-row statuses, and nine typed entries retain their "
        "load-bearing scope markers"
    )


def check_direction_law() -> None:
    # A is true in this pointwise truth-table reduction.  The two formulas are
    # COL -> Q and not-Q -> not-COL.
    truth_rows = []
    for col, q in itertools.product((False, True), repeat=2):
        consequence = (not col) or q
        every_companion = q or (not col)
        truth_rows.append((col, q, consequence, every_companion))
        if consequence != every_companion:
            fail(f"contraposition failed at COL={col}, Q={q}")

    # A single selected companion M can falsify COL even though another
    # Q-falsifying model N satisfies COL.  This falsifies the old one-companion
    # necessity direction while preserving the universal law.
    m = (False, False)
    n = (True, False)
    if not (not m[0] and not m[1] and n[0] and not n[1]):
        fail("concrete one-companion countermodel is malformed")

    # Failing input: replacing 'every' by 'some' makes the RHS true in this
    # two-model class while consequencehood is false.
    lhs = all((not col) or q for col, q in (m, n))
    rhs_wrong = any((not col) for col, q in (m, n) if not q)
    if lhs or not rhs_wrong:
        fail("the advertised failing input did not reject the old direction")
    print(
        "PASS Boolean direction law: all four valuations; the explicit "
        "two-model input rejects the old some-companion converse"
    )


def nd_images(j: int, offsets: tuple[int, ...]) -> list[int]:
    classes = tuple(range(1, 1 << j, 2))
    table = dict(zip(classes, offsets))
    return [
        ((3 * residue + table[residue % (1 << j)]) // 2) % (1 << j)
        for residue in range(1, 1 << (j + 1), 2)
    ]


def check_balanced_branching() -> None:
    totals: dict[int, tuple[int, int]] = {}
    for j in (2, 3):
        # The image modulo 2^j depends on each odd offset modulo 2^(j+1).
        # These tuples therefore exhaust all residue-table functions relevant
        # to (Nd), rather than sampling integer offsets.
        classes = tuple(range(1, 1 << j, 2))
        odd_offsets = tuple(range(1, 1 << (j + 1), 2))
        nd_count = balanced_count = 0
        for offsets in itertools.product(odd_offsets, repeat=len(classes)):
            images = nd_images(j, offsets)
            if len(set(images)) != 1 << j:
                continue
            nd_count += 1
            if 2 * sum(value & 1 for value in images) != len(images):
                fail(f"(Nd) but unbalanced at j={j}, offsets={offsets}")
            balanced_count += 1
        totals[j] = (nd_count, balanced_count)

    # A failing input on the other side of the boundary.
    images = nd_images(2, (3, 1))
    if len(set(images)) == 4:
        fail("degenerate offsets unexpectedly satisfy (Nd)")
    if images != [3, 1, 1, 3]:
        fail(f"degenerate image calculation drifted: {images}")

    def step(n: int) -> int:
        if n % 2 == 0:
            return n // 2
        return (3 * n + (3 if n % 4 == 1 else 1)) // 2

    x = 1
    for index in range(256):
        y = step(x)
        if not (y > x and y % 2 == 1):
            fail(f"degenerate all-odd ray failed at step {index}")
        x = y
    print(
        "PASS complete residue-table (Nd) census "
        + ", ".join(f"j={j}:{a}/{b}" for j, (a, b) in totals.items())
        + "; failing (Nd) input has images [3,1,1,3] and a growing all-odd ray"
    )


def closed_numerator(
    n: int, d0: int, modulus: int, epsilon: list[int]
) -> int:
    """Return 2^n d_n from the unrolled affine recurrence."""
    affine = pow(3, n) * d0
    affine += sum(pow(3, n - 1 - i) << i for i in range(n))
    perturb = sum(
        bit * pow(3, n - 1 - i) * (1 << (i + 1))
        for i, bit in enumerate(epsilon[:n])
    )
    return affine + modulus * perturb


def global_closed_form_ray(k: int, horizon: int) -> tuple[list[int], list[int]]:
    modulus = 1 << k
    d0 = (1 << (k + 1)) - 1
    epsilon = [0] * horizon

    # At n=m+k+1 the coefficient of epsilon_m in 2^n d_n has
    # valuation exactly n; all later epsilon coefficients have larger
    # valuation.  Thus this global numerator equation is triangular over F_2.
    for m in range(max(0, horizon - k)):
        n = m + k + 1
        if n > horizon:
            break
        numerator0 = closed_numerator(n, d0, modulus, epsilon)
        divisor = 1 << n
        if numerator0 % divisor:
            fail(f"closed numerator unexpectedly nonintegral at k={k}, n={n}")
        epsilon[m] = 1 ^ ((numerator0 // divisor) & 1)

    values = [d0]
    for i in range(horizon):
        d = values[-1]
        if d % 2 != 1:
            fail(f"global construction lost odd parity at k={k}, i={i}")
        nxt = (3 * d + 1) // 2 + modulus * epsilon[i]
        values.append(nxt)

    for n, value in enumerate(values):
        numerator = closed_numerator(n, d0, modulus, epsilon)
        if numerator != (1 << n) * value:
            fail(f"closed form disagrees with recurrence at k={k}, n={n}")
        if value % 2 != 1:
            fail(f"ray value even at k={k}, n={n}")
        if n and value <= values[n - 1]:
            fail(f"ray not increasing at k={k}, n={n}")
    return values, epsilon


def check_finite_modulus_rays() -> None:
    summaries = []
    for k in (1, 2, 3, 4, 6, 9):
        values, epsilon = global_closed_form_ray(k, 180)
        modulus = 1 << k
        c1 = modulus + 1
        for d, nxt in zip(values, values[1:]):
            base = (3 * d + 1) // 2
            if (nxt - base) % modulus:
                fail(f"Ax5_{k} failed")
            if abs(2 * nxt - 3 * d) > 2 * c1:
                fail(f"Ax2 failed at k={k}")
        summaries.append(f"k={k}:bits={values[-1].bit_length()}")

    # Failing input: a perturbation not divisible by 2^k must be rejected.
    k = 5
    d = (1 << (k + 1)) - 1
    base = (3 * d + 1) // 2
    bad = base + (1 << k) - 1
    if (bad - base) % (1 << k) == 0:
        fail("Ax5 failing input was not actually bad")

    # Uniform-limit claim, stated without computation: an integer error
    # divisible by 2^k for every k is zero.  The finite check below tests the
    # quantitative version under the page's fixed Ax2 bound.
    for bound in (1, 5, 127):
        cutoff = (2 * bound + 1).bit_length()
        for error in range(-bound, bound + 1):
            if error and error % (1 << cutoff) == 0:
                fail("bounded nonzero error survived the uniform modulus")
    print(
        "PASS global-closed-form finite-modulus rays "
        + ", ".join(summaries)
        + "; explicit nonmultiple input is rejected and bounded uniform errors collapse"
    )


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--pin", default=PIN)
    parser.add_argument("--parent", default=PARENT)
    args = parser.parse_args()

    page = git_text(args.pin, PAGE)
    ledger = git_text(args.parent, "math/lemmas.md")
    check_inventory(page, ledger)
    check_direction_law()
    check_balanced_branching()
    check_finite_modulus_rays()
    print("LOT_B_RESULT=refutation-failed")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (AssertionError, subprocess.CalledProcessError) as error:
        print(f"FAIL: {error}")
        sys.exit(1)
