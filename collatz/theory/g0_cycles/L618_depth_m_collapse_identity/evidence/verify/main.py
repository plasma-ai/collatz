#!/usr/bin/env python3
"""Independent adversarial harness for frozen claim L618.

The mathematical legs import no author module.  Continued-fraction digits are
certified by the multiplicative Euclidean algorithm using exact comparisons of
2-3 monomials.  The Bohm--Sontacchi numerator is evaluated by a balanced
divide-and-conquer expansion of its defining power sum, not the author's
left-to-right Horner loop.  Continuants and their full S-unit expansions are
generated from recursive path matchings.  Gcds use a local capped Stein
implementation rather than ``math.gcd``.

The optional author-evidence leg is reproduction only: it extracts the frozen
program into a temporary directory and executes it without importing it.
Every domain is finite: 15 CF digits, 91 pairs through j=13, paths of at most
12 vertices, and one j=14 bit-count construction.
"""

from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from fractions import Fraction
from hashlib import sha256
import io
from itertools import product
import json
from pathlib import Path, PurePosixPath
import subprocess
import sys
import tarfile
import tempfile
from typing import Iterator


FROZEN_COMMIT = "cc80536bce517002b68f5ef7319a0ccdbaa940da"
# Exact verdict-time parent ledger recorded in report.md, not a later repair.
PARENT_COMMIT = "60088d0498436095d52b8cc1d1f74a6635444441"
CLAIM_PATH = "math/g0_cycles/L618_depth_m_collapse_identity"
EXPECTED_AUTHOR_REPORT_SHA256 = (
    "d921fb8a517d1ee772c5aafa764c606716d59e928d400d7b135cdf5203d6d029"
)

# a_0,...,a_14.  The frozen author's program stops at a_13; a_14 is needed
# only for the statement's explicit j=14 bit-count sentence.
CF = (1, 1, 1, 2, 2, 3, 1, 5, 2, 23, 2, 2, 1, 1, 55)
JMAX = 13
EXPECTED_W2S_LEVELS = (2, 6, 12, 13)
EXPECTED_K14_BITS = 16_609_676
EXPECTED_D14_BITS = 16_785_897


class Audit:
    def __init__(self) -> None:
        self.failures: list[str] = []

    def check(self, name: str, condition: bool, detail: str = "") -> None:
        ok = bool(condition)
        suffix = f": {detail}" if detail else ""
        print(f"{'PASS' if ok else 'FAIL'}  {name}{suffix}")
        if not ok:
            self.failures.append(name)

    def finish(self) -> None:
        if self.failures:
            raise AssertionError("failed checks: " + ", ".join(self.failures))


def monomial_ge_one(exponents: tuple[int, int]) -> bool:
    """Decide 2^x 3^y >= 1 exactly, including negative exponents."""
    x, y = exponents
    if x >= 0 and y >= 0:
        return True
    if x <= 0 and y <= 0:
        return x == 0 and y == 0
    if x > 0:
        return (1 << x) >= pow(3, -y)
    return pow(3, y) >= (1 << (-x))


def monomial_power_le(
    u: tuple[int, int], exponent: int, v: tuple[int, int]
) -> bool:
    """Decide u^exponent <= v for positive 2-3 monomials."""
    return monomial_ge_one(
        (v[0] - exponent * u[0], v[1] - exponent * u[1])
    )


def certify_cf_digits(
    digits: tuple[int, ...],
) -> tuple[bool, int | None, list[tuple[int, int]]]:
    """Certify candidate CF digits by exact multiplicative Euclidean descent.

    If u and v are the current positive monomials, the unique digit a obeys
    u^a <= v < u^(a+1).  The next pair is (v/u^a, u).
    """
    u = (1, 0)  # 2
    v = (0, 1)  # 3
    residuals: list[tuple[int, int]] = []
    for index, digit in enumerate(digits):
        lower = monomial_power_le(u, digit, v)
        upper = not monomial_power_le(u, digit + 1, v)
        if digit < 1 or not (lower and upper):
            return False, index, residuals
        u, v = (
            v[0] - digit * u[0],
            v[1] - digit * u[1],
        ), u
        residuals.append(u)
    return True, None, residuals


def convergents(digits: tuple[int, ...]) -> tuple[list[int], list[int]]:
    p_minus2, p_minus1 = 0, 1
    q_minus2, q_minus1 = 1, 0
    p: list[int] = []
    q: list[int] = []
    for digit in digits:
        p_now = digit * p_minus1 + p_minus2
        q_now = digit * q_minus1 + q_minus2
        p.append(p_now)
        q.append(q_now)
        p_minus2, p_minus1 = p_minus1, p_now
        q_minus2, q_minus1 = q_minus1, q_now
    return p, q


def standard_words(digits: tuple[int, ...], stop: int) -> list[tuple[int, ...]]:
    words: list[tuple[int, ...]] = [(1,), (2,)]
    for index in range(2, stop + 1):
        words.append(
            words[index - 1] * digits[index] + words[index - 2]
        )
    return words


def rho_balanced_power_sum(word: tuple[int, ...]) -> int:
    """Evaluate the literal BS sum by a balanced block decomposition.

    A block returns (rho, exponent sum, length).  Combining two blocks is
    exactly the separation of the defining power sum at the midpoint.  This
    neither uses the ladder recurrence nor the author's Horner evaluation.
    """

    def recurse(left: int, right: int) -> tuple[int, int, int]:
        if right - left == 1:
            return 1, word[left], 1
        middle = (left + right) // 2
        rho_left, p_left, q_left = recurse(left, middle)
        rho_right, p_right, q_right = recurse(middle, right)
        rho = pow(3, q_right) * rho_left + (1 << p_left) * rho_right
        return rho, p_left + p_right, q_left + q_right

    return recurse(0, len(word))[0]


def h_value(
    index: int, digits: tuple[int, ...], p: list[int], q: list[int]
) -> int:
    return sum(
        pow(3, (digits[index] - 1 - t) * q[index - 1])
        * (1 << (t * p[index - 1]))
        for t in range(digits[index])
    )


def k_recurrence(
    r: int, j: int, a_coeff: dict[int, int], b_coeff: dict[int, int]
) -> int:
    if j == r:
        return 0
    previous, current = 0, 1
    for index in range(r + 2, j + 1):
        previous, current = (
            current,
            a_coeff[index] * current + b_coeff[index] * previous,
        )
    return current


def matching_decompositions(
    vertices: tuple[int, ...],
) -> Iterator[tuple[tuple[tuple[int, int], ...], tuple[int, ...]]]:
    """Generate path matchings recursively, never by a bitmask."""
    if not vertices:
        yield (), ()
        return
    first = vertices[0]
    for edges, unmatched in matching_decompositions(vertices[1:]):
        yield edges, (first,) + unmatched
    if len(vertices) >= 2:
        second = vertices[1]
        for edges, unmatched in matching_decompositions(vertices[2:]):
            yield ((first, second),) + edges, unmatched


def a_monomials(
    index: int, digits: tuple[int, ...], p: list[int], q: list[int]
) -> tuple[tuple[int, int], ...]:
    return tuple(
        (
            t * p[index - 1],
            q[index - 2] + (digits[index] - 1 - t) * q[index - 1],
        )
        for t in range(digits[index])
    )


def matching_expansion(
    r: int,
    j: int,
    digits: tuple[int, ...],
    p: list[int],
    q: list[int],
    a_coeff: dict[int, int],
    b_coeff: dict[int, int],
    *,
    edge_weight_one: bool = False,
) -> tuple[int, Counter[tuple[int, int]], int]:
    """Return the numeric matching sum and its full monomial expansion."""
    vertices = tuple(range(r + 2, j + 1))
    total = 0
    coefficients: Counter[tuple[int, int]] = Counter()
    matching_count = 0
    for edges, unmatched in matching_decompositions(vertices):
        matching_count += 1
        numeric = 1
        edge_x = 0
        for _, right in edges:
            numeric *= 1 if edge_weight_one else b_coeff[right]
            edge_x += 0 if edge_weight_one else digits[right] * p[right - 1]
        options: list[tuple[tuple[int, int], ...]] = []
        for vertex in unmatched:
            numeric *= a_coeff[vertex]
            options.append(a_monomials(vertex, digits, p, q))
        total += numeric
        for selected in product(*options):
            x = edge_x + sum(term[0] for term in selected)
            y = sum(term[1] for term in selected)
            coefficients[(x, y)] += 1
    return total, coefficients, matching_count


def expected_monomial_count(
    r: int, j: int, digits: tuple[int, ...]
) -> int:
    if j == r:
        return 0
    previous, current = 0, 1
    for index in range(r + 2, j + 1):
        previous, current = (
            current,
            digits[index] * current + previous,
        )
    return current


def evaluate_sparse_polynomial(
    coefficients: Counter[tuple[int, int]],
) -> int:
    """Evaluate sum c[x,y] 2^x 3^y exactly by Horner in the y-coordinate."""
    if not coefficients:
        return 0
    by_y: defaultdict[int, int] = defaultdict(int)
    for (x, y), coefficient in coefficients.items():
        by_y[y] += coefficient << x
    descending = sorted(by_y, reverse=True)
    previous_y = descending[0]
    total = by_y[previous_y]
    for y in descending[1:]:
        total = total * pow(3, previous_y - y) + by_y[y]
        previous_y = y
    return total * pow(3, previous_y)


def trailing_zeros(value: int) -> int:
    return (value & -value).bit_length() - 1


def stein_gcd(left: int, right: int) -> int:
    """Positive gcd by capped binary Stein iteration."""
    left, right = abs(left), abs(right)
    if left == 0:
        return right
    if right == 0:
        return left
    initial_bits = left.bit_length() + right.bit_length()
    cap = 2 * (initial_bits + 1)
    common_shift = min(trailing_zeros(left), trailing_zeros(right))
    left >>= trailing_zeros(left)
    steps = 0
    while right:
        steps += 1
        if steps > cap:
            raise ArithmeticError(
                f"Stein cap exhausted: steps>{cap}, bits={initial_bits}"
            )
        right >>= trailing_zeros(right)
        if left > right:
            left, right = right, left
        right -= left
    return left << common_shift


def safe_extract_archive(data: bytes, destination: Path) -> None:
    with tarfile.open(fileobj=io.BytesIO(data), mode="r:") as archive:
        for member in archive.getmembers():
            path = PurePosixPath(member.name)
            if path.is_absolute() or ".." in path.parts:
                raise RuntimeError(f"unsafe archive member: {member.name}")
        archive.extractall(destination, filter="data")


def git_bytes(repo_root: Path, revision: str, path: str) -> bytes:
    result = subprocess.run(
        ["git", "-C", str(repo_root), "show", f"{revision}:{path}"],
        check=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        timeout=60,
    )
    return result.stdout


def parse_ledger_row(ledger: str, claim_id: str) -> tuple[str, str]:
    prefix = f"| {claim_id} |"
    rows = [line for line in ledger.splitlines() if line.startswith(prefix)]
    if len(rows) != 1:
        raise RuntimeError(
            f"expected one {claim_id} ledger row, found {len(rows)}"
        )
    # A claim statement itself contains TeX ``\|...\|`` tokens.  Only the
    # generated table's space-padded delimiters are structural separators.
    cells = [cell.strip() for cell in rows[0][2:-2].split(" | ")]
    return cells[3], cells[4]


def surface_attack(repo_root: Path, audit: Audit) -> dict[str, object]:
    index_text = git_bytes(
        repo_root, FROZEN_COMMIT, f"{CLAIM_PATH}/_index.md"
    ).decode()
    proof_text = git_bytes(
        repo_root, FROZEN_COMMIT, f"{CLAIM_PATH}/_proof.md"
    ).decode()
    live_ledger_bytes = git_bytes(
        repo_root, PARENT_COMMIT, "math/lemmas.md"
    )
    live_ledger = live_ledger_bytes.decode()
    l337_status, l337_tier = parse_ledger_row(live_ledger, "L337")
    l372_status, l372_tier = parse_ledger_row(live_ledger, "L372")
    l375_status, l375_tier = parse_ledger_row(live_ledger, "L375")
    depends_line = next(
        line for line in index_text.splitlines() if line.startswith("depends_on:")
    )
    l372_statement_use = (
        "L372(iii) Theorem CG's uniqueness" in index_text
    )
    proof_imports_l337_n2 = (
        "L337(N2) (tier 0 claim;" in proof_text
        and "The adjacent Wronskian at level" in proof_text
    )
    omission = "L372" not in depends_line and l372_statement_use
    tier_failure = l337_status == "proved" and l337_tier == "0"
    audit.check(
        "Surface attack exhibits tier-0 load-bearing L337(N2)",
        tier_failure and proof_imports_l337_n2,
        f"L337={l337_status}|{l337_tier}; depends={depends_line}",
    )
    audit.check(
        "Surface attack exhibits depends_on omission for statement-used L372",
        omission,
        f"L372={l372_status}|{l372_tier}; depends={depends_line}",
    )
    audit.check(
        "Surface attack confirms L375 is tier 2 and unstaled ledger has no marker",
        l375_status == "proved"
        and l375_tier == "2"
        and "standing: stale" not in live_ledger,
        f"L375={l375_status}|{l375_tier}",
    )
    print(
        "SURFACE ATTACK EXHIBITED: L337(N2) is load-bearing at live tier 0; "
        "the statement also consumes L372(iii) while depends_on omits L372."
    )
    return {
        "parent_ledger_sha256": sha256(live_ledger_bytes).hexdigest(),
        "L337": [l337_status, l337_tier],
        "L372": [l372_status, l372_tier],
        "L375": [l375_status, l375_tier],
        "depends_line": depends_line,
    }


def run_author_evidence(
    repo_root: Path, out_dir: Path, audit: Audit
) -> dict[str, object]:
    archive = subprocess.run(
        ["git", "-C", str(repo_root), "archive", FROZEN_COMMIT, CLAIM_PATH],
        check=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        timeout=60,
    ).stdout
    with tempfile.TemporaryDirectory(prefix="l618-author-") as temporary:
        extract_root = Path(temporary)
        safe_extract_archive(archive, extract_root)
        evidence = extract_root / CLAIM_PATH / "evidence"
        committed_report = (evidence / "output" / "report.json").read_bytes()
        result = subprocess.run(
            [sys.executable, "main.py"],
            cwd=evidence,
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            timeout=300,
            check=False,
        )
        regenerated_report = (evidence / "output" / "report.json").read_bytes()
        regenerated_version = (
            evidence / "output" / "python_version.txt"
        ).read_text().strip()
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "author_stdout.txt").write_text(result.stdout)
    (out_dir / "regenerated_report.json").write_bytes(regenerated_report)
    digest = sha256(regenerated_report).hexdigest()
    audit.check(
        "Leg F frozen author evidence exits 0 and prints ALL 16 CHECKS PASSED",
        result.returncode == 0 and "ALL 16 CHECKS PASSED" in result.stdout,
        f"returncode={result.returncode}",
    )
    audit.check(
        "Leg F regenerated report is byte-identical to committed output",
        regenerated_report == committed_report
        and digest == EXPECTED_AUTHOR_REPORT_SHA256,
        f"sha256={digest}; python={regenerated_version}",
    )
    return {
        "returncode": result.returncode,
        "marker": "ALL 16 CHECKS PASSED" in result.stdout,
        "report_sha256": digest,
        "byte_identical": regenerated_report == committed_report,
        "python_version": regenerated_version,
    }


def run_controls(
    core: dict[str, object],
    author: dict[str, object],
) -> None:
    audit = Audit()
    p = core["p"]
    d_values = core["D"]
    rho_values = core["rho"]
    k_values = core["K"]
    pairs = core["pairs"]

    corrupt = list(CF)
    corrupt[9] = 22
    corrupt_ok, corrupt_level, _ = certify_cf_digits(tuple(corrupt))
    audit.check(
        "CONTROL FLIPPED Leg A: a_9=22 fails exact CF certification",
        not corrupt_ok and corrupt_level == 9,
        f"failure_level={corrupt_level}",
    )

    sign_failures = [
        (r, j)
        for r, j in pairs
        if rho_values[j] * d_values[r] - rho_values[r] * d_values[j]
        != (-1) ** r
        * (1 << (p[r + 1] + p[r] - 2))
        * k_values[(r, j)]
    ]
    audit.check(
        "CONTROL FLIPPED Leg B: wrong determinant sign fails",
        len(sign_failures) == len(pairs),
        f"failed_pairs={len(sign_failures)}",
    )

    exponent_failures = [
        (r, j)
        for r, j in pairs
        if rho_values[j] * d_values[r] - rho_values[r] * d_values[j]
        != (-1) ** (r + 1)
        * (1 << (p[r + 1] + p[r] - 1))
        * k_values[(r, j)]
    ]
    audit.check(
        "CONTROL FLIPPED Leg B: off-by-one 2-power fails",
        len(exponent_failures) == len(pairs),
        f"failed_pairs={len(exponent_failures)}",
    )

    mutant_matching, _, _ = matching_expansion(
        0,
        3,
        CF,
        core["p"],
        core["q"],
        core["A"],
        core["B"],
        edge_weight_one=True,
    )
    audit.check(
        "CONTROL FLIPPED Legs B/C: matched-edge weight 1 fails",
        mutant_matching != k_values[(0, 3)],
        "witness=(r,j)=(0,3)",
    )

    largest: Counter[tuple[int, int]] = core["largest_expansion"]
    dropped = largest.copy()
    dropped.pop(next(iter(dropped)))
    audit.check(
        "CONTROL FLIPPED Leg C: dropped H monomial changes exact total",
        evaluate_sparse_polynomial(dropped) != k_values[(0, 13)],
        "witness=(r,j)=(0,13)",
    )
    duplicated = largest.copy()
    duplicated[next(iter(duplicated))] += 1
    audit.check(
        "CONTROL FLIPPED Leg C: duplicate monomial violates coefficient 1",
        any(coefficient != 1 for coefficient in duplicated.values()),
        "witness=(r,j)=(0,13)",
    )

    gcd_exceptions = core["gcd_exceptions"]
    audit.check(
        "CONTROL FLIPPED Leg D: universal-coprimality mutant fails exactly once",
        gcd_exceptions == [(4, 11, 23)],
        f"witnesses={gcd_exceptions}",
    )

    audit.check(
        "CONTROL FLIPPED Leg E: wrong K_11,14 bit count fails",
        core["K14_bits"] != EXPECTED_K14_BITS + 1,
        f"actual={core['K14_bits']}",
    )
    audit.check(
        "CONTROL FLIPPED Leg E: truncated W2S level set fails",
        tuple(core["w2s_levels"]) != (2, 6, 12),
        f"actual={core['w2s_levels']}",
    )

    invalid_digest = "0" * 64
    audit.check(
        "CONTROL FLIPPED Leg F: invalid regenerated-report digest is rejected",
        author["report_sha256"] != invalid_digest
        and author["report_sha256"] == EXPECTED_AUTHOR_REPORT_SHA256,
        f"actual={author['report_sha256']}",
    )
    audit.finish()
    print("ALL PLANTED CONTROLS FLIPPED")


def run(args: argparse.Namespace) -> int:
    repo_root = args.repo_root.resolve()
    out_dir = (
        args.out_dir.resolve()
        if args.out_dir is not None
        else Path(tempfile.mkdtemp(prefix="l618-independent-"))
    )
    out_dir.mkdir(parents=True, exist_ok=True)
    print(f"L618 independent harness; frozen={FROZEN_COMMIT}")
    print(f"independent_output={out_dir}")
    audit = Audit()

    # Leg A: exact multiplicative CF descent and the standard ladder.
    cf_ok, cf_failure, residuals = certify_cf_digits(CF)
    p, q = convergents(CF)
    words = standard_words(CF, JMAX)
    audit.check(
        "Leg A exact multiplicative descent certifies a_0..a_14",
        cf_ok and cf_failure is None,
        f"digits={list(CF)}",
    )
    audit.check(
        "Leg A convergents include the exact j=14 pair",
        (p[14], q[14]) == (16_785_921, 10_590_737)
        and residuals[14] == (-p[14], q[14]),
        f"(p14,q14)=({p[14]},{q[14]})",
    )
    audit.check(
        "Leg A standard words have length q_j and exponent p_j",
        all(
            len(words[j]) == q[j] and sum(words[j]) == p[j]
            for j in range(JMAX + 1)
        ),
        f"|s13|={len(words[13])}; E(s13)={sum(words[13])}",
    )

    # Direct defining data through j=13.
    rho_values = [
        rho_balanced_power_sum(words[j]) for j in range(JMAX + 1)
    ]
    d_values = [
        (1 << p[j]) - pow(3, q[j]) for j in range(JMAX + 1)
    ]
    h_values = {
        j: h_value(j, CF, p, q) for j in range(2, JMAX + 1)
    }
    a_coeff = {
        j: pow(3, q[j - 2]) * h_values[j]
        for j in range(2, JMAX + 1)
    }
    b_coeff = {
        j: 1 << (CF[j] * p[j - 1]) for j in range(2, JMAX + 1)
    }
    audit.check(
        "Leg A balanced defining-sum rho and D obey the shared recurrence",
        all(
            rho_values[j]
            == a_coeff[j] * rho_values[j - 1]
            + b_coeff[j] * rho_values[j - 2]
            and d_values[j]
            == a_coeff[j] * d_values[j - 1]
            + b_coeff[j] * d_values[j - 2]
            for j in range(2, JMAX + 1)
        ),
        "direct power-sum route, not Horner",
    )

    # Legs B and C: recursive matchings, determinant, and full expansions.
    pairs = [
        (r, j)
        for r in range(JMAX)
        for j in range(r + 1, JMAX + 1)
    ]
    k_values: dict[tuple[int, int], int] = {}
    coefficient_failures: list[tuple[int, int]] = []
    matching_failures: list[tuple[int, int]] = []
    count_failures: list[tuple[int, int]] = []
    total_failures: list[tuple[int, int]] = []
    monomial_counts: dict[tuple[int, int], int] = {}
    largest_expansion: Counter[tuple[int, int]] | None = None
    for r, j in pairs:
        matching_value, expansion, _ = matching_expansion(
            r, j, CF, p, q, a_coeff, b_coeff
        )
        recurrence_value = k_recurrence(r, j, a_coeff, b_coeff)
        k_values[(r, j)] = matching_value
        if matching_value != recurrence_value:
            matching_failures.append((r, j))
        if any(coefficient != 1 for coefficient in expansion.values()):
            coefficient_failures.append((r, j))
        expected_count = expected_monomial_count(r, j, CF)
        monomial_counts[(r, j)] = sum(expansion.values())
        if sum(expansion.values()) != expected_count:
            count_failures.append((r, j))
        if evaluate_sparse_polynomial(expansion) != recurrence_value:
            total_failures.append((r, j))
        if (r, j) == (0, 13):
            largest_expansion = expansion
    assert largest_expansion is not None
    audit.check(
        "Leg B recursive matching K equals the independent recurrence",
        not matching_failures,
        f"{len(pairs)} pairs",
    )
    audit.check(
        "Leg C every full S-unit expansion coefficient is 1",
        not coefficient_failures,
        f"{len(pairs)} pairs; max_terms={max(monomial_counts.values())}",
    )
    audit.check(
        "Leg C monomial counts obey the count recurrence",
        not count_failures,
        f"K_0,13 terms={monomial_counts[(0, 13)]}",
    )
    audit.check(
        "Leg C exact expanded totals equal K at all pairs",
        not total_failures,
        "full expansions, not m<=6",
    )

    determinant_failures: list[tuple[int, int]] = []
    elimination_failures: list[tuple[int, int]] = []
    for r, j in pairs:
        lhs = (
            rho_values[j] * d_values[r]
            - rho_values[r] * d_values[j]
        )
        adjacent = (
            rho_values[r + 1] * d_values[r]
            - rho_values[r] * d_values[r + 1]
        )
        rhs = (
            (-1) ** (r + 1)
            * (1 << (p[r + 1] + p[r] - 2))
            * k_values[(r, j)]
        )
        if lhs != rhs:
            determinant_failures.append((r, j))
        if Fraction(lhs, adjacent) != k_values[(r, j)]:
            elimination_failures.append((r, j))
    adjacent_wronskians = [
        rho_values[r + 1] * d_values[r]
        - rho_values[r] * d_values[r + 1]
        for r in range(JMAX)
    ]
    audit.check(
        "Leg B transfer determinant holds at all depths through j=13",
        not determinant_failures,
        f"{len(pairs)} pairs",
    )
    audit.check(
        "Leg B exact elimination ratio agrees with recursive matchings",
        not elimination_failures,
        f"{len(pairs)} pairs",
    )
    audit.check(
        "Leg B adjacent Wronskians have the stated sign and 2-power",
        all(
            adjacent_wronskians[r]
            == (-1) ** (r + 1)
            * (1 << (p[r + 1] + p[r] - 2))
            for r in range(JMAX)
        ),
        "base W_0=-2; W_r=-B_{r+1}W_{r-1}",
    )

    # Leg D: local Stein gcd at every one of the 91 pairs.
    gcd_failures: list[tuple[int, int]] = []
    gcd_exceptions: list[tuple[int, int, int]] = []
    for r, j in pairs:
        left = stein_gcd(k_values[(r, j)], d_values[j])
        right = stein_gcd(d_values[r], d_values[j])
        if left != right:
            gcd_failures.append((r, j))
        if left != 1:
            gcd_exceptions.append((r, j, left))
    rho_gcds = [
        stein_gcd(rho_values[j], d_values[j])
        for j in range(JMAX + 1)
    ]
    depth3_gcds = [
        stein_gcd(k_values[(j - 3, j)], d_values[j])
        for j in range(3, JMAX + 1)
    ]
    audit.check(
        "Leg D gcd(K_r,j,D_j)=gcd(D_r,D_j) by local Stein gcd",
        not gcd_failures,
        f"{len(pairs)} pairs",
    )
    audit.check(
        "Leg D sole nontrivial pair through j=13 is (4,11)=23",
        gcd_exceptions == [(4, 11, 23)]
        and d_values[4] == -7153
        and d_values[4] == -23 * 311
        and d_values[11] % 23 == 0,
        f"exceptions={gcd_exceptions}",
    )
    audit.check(
        "Leg D rho_j is coprime to D_j and every depth-3 gcd is 1",
        all(value == 1 for value in rho_gcds)
        and all(value == 1 for value in depth3_gcds),
        f"depth3 j=3..{JMAX}",
    )

    # Leg E: closed forms, W2S, and the statement's exact j=14 bit counts.
    depth2_ok = all(
        k_values[(j - 2, j)] == a_coeff[j]
        for j in range(2, JMAX + 1)
    )
    depth3_ok = True
    structural_ok = True
    for j in range(3, JMAX + 1):
        first = (
            pow(3, q[j - 2] + q[j - 3])
            * h_values[j]
            * h_values[j - 1]
        )
        second = 1 << (CF[j] * p[j - 1])
        value = k_values[(j - 3, j)]
        depth3_ok &= value == first + second
        structural_ok &= (
            h_values[j] % 2 == 1
            and h_values[j - 1] % 2 == 1
            and first % 2 == 1
            and first % 3 == 0
            and second % 2 == 0
            and value % 2 == 1
            and value % 3 != 0
        )
    w2s_levels = tuple(
        j for j in range(2, JMAX + 1) if CF[j] == 1
    )
    w2s_ok = w2s_levels == EXPECTED_W2S_LEVELS and all(
        rho_values[j] * d_values[j - 2]
        - rho_values[j - 2] * d_values[j]
        == (-1) ** (j - 1)
        * pow(3, q[j - 2])
        * (1 << (p[j - 1] + p[j - 2] - 2))
        for j in w2s_levels
    )
    audit.check(
        "Leg E depth-2 and depth-3 closed forms hold",
        depth2_ok and depth3_ok,
        f"j<=13; W2S levels={list(w2s_levels)}",
    )
    audit.check(
        "Leg E depth-3 cofactors are structurally odd and prime to 3",
        structural_ok,
        f"j=3..{JMAX}",
    )
    audit.check(
        "Leg E W2S pure-monomial anchor holds exactly at a_j=1 levels",
        w2s_ok,
        f"levels={list(w2s_levels)}",
    )

    h14 = h_value(14, CF, p, q)
    a14 = pow(3, q[12]) * h14
    b14 = 1 << (CF[14] * p[13])
    k_11_14 = a14 * a_coeff[13] + b14
    d14 = (1 << p[14]) - pow(3, q[14])
    k14_bits = k_11_14.bit_length()
    d14_bits = abs(d14).bit_length()
    audit.check(
        "Leg E j=14 disclaimer bit counts reproduce exactly",
        (k14_bits, d14_bits)
        == (EXPECTED_K14_BITS, EXPECTED_D14_BITS),
        f"K_11,14={k14_bits} bits; |D14|={d14_bits} bits",
    )
    audit.finish()

    surface_audit = Audit()
    surface = surface_attack(repo_root, surface_audit)
    surface_audit.finish()

    author_audit = Audit()
    author_dir = (
        args.author_out_dir.resolve()
        if args.author_out_dir is not None
        else out_dir / "author"
    )
    author = run_author_evidence(repo_root, author_dir, author_audit)
    author_audit.finish()

    core: dict[str, object] = {
        "p": p,
        "q": q,
        "rho": rho_values,
        "D": d_values,
        "A": a_coeff,
        "B": b_coeff,
        "K": k_values,
        "pairs": pairs,
        "largest_expansion": largest_expansion,
        "gcd_exceptions": gcd_exceptions,
        "w2s_levels": w2s_levels,
        "K14_bits": k14_bits,
        "D14_bits": d14_bits,
    }
    if args.controls:
        run_controls(core, author)

    report = {
        "frozen_commit": FROZEN_COMMIT,
        "cf_digits": list(CF),
        "p14": p[14],
        "q14": q[14],
        "pair_count": len(pairs),
        "monomial_count_K_0_13": monomial_counts[(0, 13)],
        "max_monomial_count": max(monomial_counts.values()),
        "gcd_exceptions": gcd_exceptions,
        "w2s_levels": list(w2s_levels),
        "K_11_14_bits": k14_bits,
        "D14_bits": d14_bits,
        "surface_attack": surface,
        "author_evidence": author,
    }
    (out_dir / "independent_report.json").write_text(
        json.dumps(report, indent=2) + "\n"
    )
    print(f"INFO  report={out_dir / 'independent_report.json'}")
    print("ALL INDEPENDENT L618 LEGS PASS")
    return 0


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo-root", type=Path, default=Path("."))
    parser.add_argument("--out-dir", type=Path)
    parser.add_argument("--author-out-dir", type=Path)
    parser.add_argument("--controls", action="store_true")
    return parser.parse_args()


if __name__ == "__main__":
    try:
        raise SystemExit(run(parse_args()))
    except (
        AssertionError,
        ArithmeticError,
        RuntimeError,
        subprocess.SubprocessError,
    ) as error:
        print(f"HARNESS FAILURE: {error}", file=sys.stderr)
        raise SystemExit(1)
