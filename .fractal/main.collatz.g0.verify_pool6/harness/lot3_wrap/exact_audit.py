#!/usr/bin/env python3
"""Independent exact audit of the frozen wrap-transport batch.

The candidate modules are neither imported nor executed.  The four legs are:

1. a word-space derivation/check of the rotation-unit transport;
2. a generic prefix-height census of every cyclic base row, with the seam-zero
   normal form reconstructed without the candidate's four-case formulas;
3. an exact continued-fraction/corridor-table and covering-witness check;
4. a committed-artifact integrity check reproducing the frozen manifest defect.

``VERDICT=PASS`` means the verifier report's observations were independently
reproduced.  It does not mean the frozen dossier passed: the fourth leg
deliberately detects the exact artifact defects supporting the
``refuted-as-stated`` report verdict.
"""

from __future__ import annotations

import argparse
import ast
import csv
import hashlib
import io
import itertools
import math
import subprocess
import tarfile
import tempfile
from collections import Counter
from fractions import Fraction
from pathlib import Path


PIN = "f5846e4a723a0204af3de740b1ea7deb75f726ec"
LOT = (
    "math/spine_potential/L526_no_nontrivial_t_cycles/leads/"
    "split_support_three_frame_rung"
)
CF = [1, 1, 1, 2, 2, 3, 1, 5, 2, 23, 2, 2, 1, 1, 55, 1, 4, 3, 1, 1, 15, 1]
EXPECTED_CASES = {"absent", "singleton0", "pair01", "pair_last0"}
EXPECTED_COUNTS = {
    7: {
        "valid": 171_274,
        "seam_zero": 1_660,
        "fixed": 168_555,
        "cases": {
            "absent": 169_614,
            "singleton0": 954,
            "pair01": 353,
            "pair_last0": 353,
        },
    },
    8: {
        "valid": 814_892,
        "seam_zero": 3_366,
        "fixed": 810_753,
        "cases": {
            "absent": 811_526,
            "singleton0": 1_047,
            "pair01": 0,
            "pair_last0": 2_319,
        },
    },
}


def checked_root(argument: str) -> Path:
    root = Path(argument).resolve()
    actual = Path(
        subprocess.check_output(
            ["git", "-C", str(root), "rev-parse", "--show-toplevel"], text=True
        ).strip()
    ).resolve()
    if actual != root:
        raise ValueError(f"--root must be the Git toplevel: got {root}, expected {actual}")
    return root


def extract_frozen(root: Path, destination: Path) -> Path:
    archive = subprocess.check_output(
        ["git", "-C", str(root), "archive", "--format=tar", PIN, LOT]
    )
    with tarfile.open(fileobj=io.BytesIO(archive), mode="r:") as bundle:
        bundle.extractall(destination, filter="data")
    return destination / LOT


def rho(word: tuple[int, ...] | list[int]) -> int:
    value = 0
    two = 1
    for letter in word:
        value = 3 * value + two
        two <<= letter
    return value


def convergents(digits: list[int]) -> list[tuple[int, int]]:
    rows: list[tuple[int, int]] = []
    pm2, pm1, qm2, qm1 = 0, 1, 1, 0
    for digit in digits:
        p = digit * pm1 + pm2
        q = digit * qm1 + qm2
        rows.append((p, q))
        pm2, pm1, qm2, qm1 = pm1, p, qm1, q
    return rows


def ladder_words() -> list[tuple[int, ...]]:
    words = [(1,), (2,)]
    for j in range(2, len(CF)):
        words.append(words[j - 1] * CF[j] + words[j - 2])
    return words


def transport_leg(mutant: str) -> tuple[bool, list[str]]:
    """Check the concatenation transport on a word-first inventory.

    The candidate starts with its two CF words and rotates perturbations.  This
    leg instead enumerates every positive word over {1,2,3,4} through seven
    letters and checks every nontrivial cut by direct rho evaluation.
    """

    cuts = failures = 0
    first_failure: tuple[tuple[int, ...], int, int] | None = None
    concatenation_failures = 0
    for q in range(2, 8):
        for word in itertools.product(range(1, 5), repeat=q):
            p = sum(word)
            modulus = abs((1 << p) - 3**q)
            for i in range(1, q):
                cuts += 1
                u, v = word[:i], word[i:]
                h = sum(u)
                uv = rho(word)
                vu = rho(v + u)
                if uv != 3 ** len(v) * rho(u) + (1 << h) * rho(v):
                    concatenation_failures += 1
                if vu != 3**i * rho(v) + (1 << (p - h)) * rho(u):
                    concatenation_failures += 1
                if mutant == "swap-transport":
                    difference = 3**i * vu - (1 << h) * uv
                else:
                    difference = (1 << h) * vu - 3**i * uv
                if difference % modulus:
                    failures += 1
                    if first_failure is None:
                        first_failure = (word, i, modulus)
    passed = failures == 0 and concatenation_failures == 0
    return passed, [
        f"word_alphabet=1..4",
        f"word_lengths=2..7",
        f"cut_checks={cuts}",
        f"transport_failures={failures}",
        f"concatenation_failures={concatenation_failures}",
        f"first_failure={first_failure}",
    ]


def seam_signs_and_delta(
    q: int, r: int, singleton: int, signs: tuple[int, int, int]
) -> tuple[dict[int, int], dict[int, int]]:
    seams = (r, (r + 1) % q, singleton)
    by_seam = dict(zip(seams, signs))
    delta: dict[int, int] = {}
    for seam, sign in by_seam.items():
        delta[(seam - 1) % q] = delta.get((seam - 1) % q, 0) + sign
        delta[seam] = delta.get(seam, 0) - sign
    return by_seam, delta


def case_name(q: int, r: int, singleton: int, by_seam: dict[int, int]) -> str:
    if 0 not in by_seam:
        return "absent"
    if singleton == 0:
        return "singleton0"
    if r == 0:
        return "pair01"
    if r == q - 1:
        return "pair_last0"
    raise AssertionError((q, r, singleton, by_seam))


def generic_rho_prime(
    base: int,
    base0: int,
    term_values: list[int],
    by_seam: dict[int, int],
) -> int:
    """Use Delta E_i=-d_0+d_i, without a case-specific update formula."""

    tail = base - base0
    for seam, sign in by_seam.items():
        if seam == 0:
            continue
        term = term_values[seam]
        if sign > 0:
            tail += term
        else:
            assert term % 2 == 0
            tail -= term // 2
    d0 = by_seam.get(0, 0)
    if d0 == 1:
        assert tail % 2 == 0
        return base0 + tail // 2
    if d0 == -1:
        return base0 + 2 * tail
    return base0 + tail


def moved_word(
    word: tuple[int, ...], delta: dict[int, int]
) -> tuple[int, ...]:
    return tuple(letter + delta.get(index, 0) for index, letter in enumerate(word))


def strip_23(value: int) -> tuple[int, int, int]:
    assert value
    v2 = v3 = 0
    while value % 2 == 0:
        value //= 2
        v2 += 1
    while value % 3 == 0:
        value //= 3
        v3 += 1
    return value, v2, v3


def internal_change(term: int, sign: int) -> int:
    if sign > 0:
        return term
    assert term % 2 == 0
    return -(term // 2)


def generic_two_terms(
    *,
    p: int,
    q: int,
    r: int,
    singleton: int,
    signs: tuple[int, int, int],
    by_seam: dict[int, int],
    heights: list[int],
    terms: list[int],
) -> tuple[int, int, list[tuple[int, int]], str]:
    """Compress the generic prefix-height defect into two site terms.

    Returns ``(multiplier, head, [(site,value),...], case)``.  Only the
    pair-last/zero case uses the congruence 3^q == 2^p (mod D); the other
    three are integer equalities before reduction modulo D.
    """

    r1 = (r + 1) % q
    d_r, d_r1, d_t = signs
    name = case_name(q, r, singleton, by_seam)
    d0 = by_seam.get(0, 0)
    scale = Fraction(2) ** (-d0)
    clearing = math.lcm(scale.denominator, (1 - scale).denominator)

    if name == "pair_last0":
        multiplier = 3 * clearing
        head = int(3 * clearing * scale)
        boundary_factor = int(clearing * (1 - scale))
        pair = boundary_factor * (1 << p) + head * internal_change(
            terms[q - 1], d_r
        )
        single = head * internal_change(terms[singleton], d_t)
        located = [(q - 1, pair), (singleton, single)]
    else:
        multiplier = clearing
        head = int(clearing * scale)
        boundary = (multiplier - head) * 3 ** (q - 1)
        if name == "absent":
            pair = head * (
                internal_change(terms[r], d_r)
                + internal_change(terms[r1], d_r1)
            )
            single = head * internal_change(terms[singleton], d_t)
            located = [(r, pair), (singleton, single)]
        elif name == "singleton0":
            pair = head * (
                internal_change(terms[r], d_r)
                + internal_change(terms[r1], d_r1)
            )
            located = [(0, boundary), (r, pair)]
        elif name == "pair01":
            pair = boundary + head * internal_change(terms[1], d_r1)
            single = head * internal_change(terms[singleton], d_t)
            located = [(0, pair), (singleton, single)]
        else:
            raise AssertionError(name)

    located.sort()
    assert len(located) == 2 and located[0][0] < located[1][0]
    assert all(value != 0 for _, value in located)
    return multiplier, head, located, name


def normalized_frame(
    *,
    j: int,
    p: int,
    q: int,
    pp: int,
    qp: int,
    head: int,
    located: list[tuple[int, tuple[int, int, int]]],
    shifts: tuple[int, int],
) -> int:
    raw = [(head * ((-1) ** j), p + pp - 2, 0)]
    U = (1 << pp) - 3**qp
    for (_site, term), shift in zip(located, shifts):
        coefficient, v2, v3 = term
        raw.append((coefficient * U, v2 + shift * p, v3 - shift * q))
    min2 = min(v2 for _, v2, _ in raw)
    min3 = min(v3 for _, _, v3 in raw)
    return sum(
        coefficient * (1 << (v2 - min2)) * 3 ** (v3 - min3)
        for coefficient, v2, v3 in raw
    )


def power3_gt(exponent: int, bound: int) -> bool:
    return exponent >= 0 and 3**exponent > bound


def seam_census_leg(mutant: str) -> tuple[bool, list[str]]:
    conv = convergents(CF)
    words = ladder_words()
    total_valid = total_zero = total_fixed = total_hits = 0
    direct_reconstructions = normal_rows = normal_failures = 0
    frame_failures = region_failures = subset_failures = 0
    observed_cases: set[str] = set()
    first_problem = None
    level_summaries = []

    allowed_cases = set(EXPECTED_CASES)
    if mutant == "drop-pair-last-case":
        allowed_cases.remove("pair_last0")

    for j in (7, 8):
        p, q = conv[j]
        pp, qp = conv[j - 1]
        qnext = conv[j + 1][1]
        word = words[j]
        assert len(word) == q and sum(word) == p
        heights = [0]
        for letter in word:
            heights.append(heights[-1] + letter)
        term_values = [
            (1 << heights[site]) * 3 ** (q - 1 - site) for site in range(q)
        ]
        base = sum(term_values)
        assert base == rho(word)
        base0 = 3 ** (q - 1)
        D = (1 << p) - 3**q
        modulus = abs(D)
        U = (1 << pp) - 3**qp
        A = p + pp - 2
        assert base * U - rho(words[j - 1]) * D == (-1) ** j * (1 << A)

        cyclic_keys: set[int] = set()
        counts = Counter()
        for signs in itertools.product((1, -1), repeat=3):
            sign_bits = sum((1 if sign > 0 else 0) << k for k, sign in enumerate(signs))
            for singleton in range(q):
                for r in range(q):
                    if singleton in {
                        (r - 1) % q,
                        r,
                        (r + 1) % q,
                        (r + 2) % q,
                    }:
                        continue
                    by_seam, delta = seam_signs_and_delta(q, r, singleton, signs)
                    if any(
                        word[index] + change <= 0 for index, change in delta.items()
                    ):
                        continue
                    key = ((r * q + singleton) << 3) | sign_bits
                    cyclic_keys.add(key)
                    name = case_name(q, r, singleton, by_seam)
                    observed_cases.add(name)
                    counts["valid"] += 1
                    counts[name] += 1
                    rho_prime = generic_rho_prime(base, base0, term_values, by_seam)
                    if rho_prime % modulus == 0:
                        counts["hits"] += 1
                    if 0 in by_seam:
                        counts["seam_zero"] += 1
                        candidate = moved_word(word, delta)
                        direct_reconstructions += 1
                        if rho(candidate) != rho_prime:
                            normal_failures += 1
                            first_problem = first_problem or (
                                "direct-rho",
                                j,
                                r,
                                singleton,
                                signs,
                            )

                        multiplier, head, raw_located, generic_case = generic_two_terms(
                            p=p,
                            q=q,
                            r=r,
                            singleton=singleton,
                            signs=signs,
                            by_seam=by_seam,
                            heights=heights,
                            terms=term_values,
                        )
                        if generic_case not in allowed_cases:
                            normal_failures += 1
                            first_problem = first_problem or (
                                "case-coverage",
                                j,
                                generic_case,
                            )
                        located = [
                            (site, strip_23(value)) for site, value in raw_located
                        ]
                        (early_site, early), (late_site, late) = located
                        if not (
                            multiplier in {1, 2, 3, 6, 12}
                            and abs(head) in {1, 2, 3, 6}
                            and all(abs(term[0]) in {1, 5, 7} for _, term in located)
                            and -1
                            <= early[1] - heights[early_site]
                            <= 2
                            and -1
                            <= late[1] - heights[late_site]
                            <= 2
                            and 0 <= q - early_site - early[2] <= 2
                            and 0 <= q - late_site - late[2] <= 2
                            and early[1] < late[1]
                            and early[2] > late[2]
                            and early[2] < q
                        ):
                            normal_failures += 1
                            first_problem = first_problem or (
                                "taxonomy",
                                j,
                                r,
                                singleton,
                                signs,
                                located,
                            )
                        C = head * ((-1) ** j) * (1 << A) + U * sum(
                            value for _, value in raw_located
                        )
                        if (C - multiplier * U * rho_prime) % modulus:
                            normal_failures += 1
                            first_problem = first_problem or (
                                "normal-congruence",
                                j,
                                r,
                                singleton,
                                signs,
                            )

                        gap = late_site - early_site
                        regions: list[tuple[str, tuple[int, int]]] = []
                        if power3_gt(early_site - qp, 228 * qnext):
                            regions.append(("N", (0, 0)))
                        if early[1] <= pp - 2:
                            if power3_gt(q - qp - gap, 596 * qnext):
                                regions.append(("H1", (1, 1)))
                        elif power3_gt(q - late_site, 8568 * qnext):
                            regions.append(("H2", (1, 1)))
                        if power3_gt(gap - qp, 1412 * qnext):
                            regions.append(("X", (1, 0)))
                        if not regions:
                            region_failures += 1
                            first_problem = first_problem or (
                                "region-cover",
                                j,
                                r,
                                singleton,
                                signs,
                            )
                        else:
                            selected_name, shifts = regions[0]
                            normalized = normalized_frame(
                                j=j,
                                p=p,
                                q=q,
                                pp=pp,
                                qp=qp,
                                head=head,
                                located=located,
                                shifts=shifts,
                            )
                            if not (0 < abs(normalized) < modulus):
                                frame_failures += 1
                                first_problem = first_problem or (
                                    "frame-window",
                                    selected_name,
                                    j,
                                    r,
                                    singleton,
                                    signs,
                                )
                        normal_rows += 1

        # Independently regenerate the fixed-cut inventory, then do literal
        # set containment against the cyclic key set above.
        fixed_keys: set[int] = set()
        for r in range(1, q - 2):
            for singleton in range(1, q):
                if singleton in (r - 1, r, r + 1, r + 2):
                    continue
                for signs in itertools.product((1, -1), repeat=3):
                    sign_bits = sum(
                        (1 if sign > 0 else 0) << k
                        for k, sign in enumerate(signs)
                    )
                    _by_seam, delta = seam_signs_and_delta(
                        q, r, singleton, signs
                    )
                    if any(
                        word[index] + change <= 0
                        for index, change in delta.items()
                    ):
                        continue
                    fixed_keys.add(((r * q + singleton) << 3) | sign_bits)
        missing = fixed_keys - cyclic_keys
        subset_failures += len(missing)
        counts["fixed"] = len(fixed_keys)

        expected = EXPECTED_COUNTS[j]
        level_ok = (
            counts["valid"] == expected["valid"]
            and counts["seam_zero"] == expected["seam_zero"]
            and counts["fixed"] == expected["fixed"]
            and counts["hits"] == 0
            and all(counts[name] == value for name, value in expected["cases"].items())
        )
        if not level_ok:
            first_problem = first_problem or ("counts", j, dict(counts))
        counts["level_ok"] = int(level_ok)
        level_summaries.append((j, dict(counts)))
        total_valid += counts["valid"]
        total_zero += counts["seam_zero"]
        total_fixed += counts["fixed"]
        total_hits += counts["hits"]

    case_coverage = observed_cases <= allowed_cases and {
        "singleton0",
        "pair01",
        "pair_last0",
    } <= observed_cases
    passed = all(
        (
            total_valid == 986_166,
            total_zero == 5_026,
            total_fixed == 979_308,
            total_hits == 0,
            direct_reconstructions == 5_026,
            normal_rows == 5_026,
            normal_failures == 0,
            frame_failures == 0,
            region_failures == 0,
            subset_failures == 0,
            case_coverage,
            all(row[1]["level_ok"] for row in level_summaries),
        )
    )
    return passed, [
        f"level_summaries={level_summaries}",
        f"total_valid={total_valid}",
        f"seam_zero={total_zero}",
        f"fixed_subset={total_fixed}",
        f"hits={total_hits}",
        f"direct_seam_zero_rho_checks={direct_reconstructions}",
        f"generic_normal_form_rows={normal_rows}",
        f"normal_form_failures={normal_failures}",
        f"region_failures={region_failures}",
        f"frame_failures={frame_failures}",
        f"subset_failures={subset_failures}",
        f"observed_cases={sorted(observed_cases)}",
        f"first_problem={first_problem}",
    ]


def atanh_interval(denominator: int, terms: int) -> tuple[Fraction, Fraction]:
    x = Fraction(1, denominator)
    lower = 2 * sum(
        x ** (2 * k + 1) / (2 * k + 1) for k in range(terms)
    )
    tail = (
        2
        * x ** (2 * terms + 1)
        / ((2 * terms + 1) * (1 - x * x))
    )
    return lower, lower + tail


def exact_cf_prefix(count: int) -> list[int]:
    l2_lo, l2_hi = atanh_interval(3, 80)
    l32_lo, l32_hi = atanh_interval(5, 80)
    lo = 1 + l32_lo / l2_hi
    hi = 1 + l32_hi / l2_lo
    digits = []
    for _ in range(count):
        floor_lo = lo.numerator // lo.denominator
        floor_hi = hi.numerator // hi.denominator
        assert floor_lo == floor_hi
        digits.append(floor_lo)
        lo, hi = 1 / (hi - floor_lo), 1 / (lo - floor_lo)
    return digits


def ceil_log3_integer(n: int) -> int:
    exponent = 0
    value = 1
    while value < n:
        value *= 3
        exponent += 1
    return exponent


def corridor_leg(frozen: Path, mutant: str) -> tuple[bool, list[str]]:
    digits = exact_cf_prefix(len(CF))
    conv = convergents(digits)
    fixed_constants = {"N": 116, "H1": 148, "H2": 596, "X": 412}
    if mutant == "corrupt-region":
        fixed_constants["H2"] = 595
    cyclic_constants = {"N": 228, "H1": 596, "H2": 8568, "X": 1412}

    fixed_failures = []
    cyclic_failures = []
    a1 = []
    negative_margins = []
    rows = []
    for j in range(7, 21):
        _p, q = conv[j]
        qp = conv[j - 1][1]
        qnext = conv[j + 1][1]
        margin = q - 2 * qp
        fixed = margin - 15 >= ceil_log3_integer(qnext**3)
        cyclic = margin - 20 >= ceil_log3_integer(qnext**3)
        if not fixed:
            fixed_failures.append(j)
        if not cyclic:
            cyclic_failures.append(j)
        if digits[j] == 1:
            a1.append(j)
        if margin < 0:
            negative_margins.append(j)
        rows.append((j, digits[j], margin, fixed, cyclic))

    expected_failures = [12, 13, 15, 18, 19]
    fixed_relations = (
        fixed_constants["N"] == 12 * 29 // 3
        and fixed_constants["H1"] == 4 * 37
        and fixed_constants["H2"] == 4 * 149
        and fixed_constants["X"] == 4 * 103
    )
    witnesses = {
        "fixed_H1": (3**15, fixed_constants["H1"] * fixed_constants["X"]),
        "fixed_H2": (
            3**16,
            fixed_constants["H2"] * fixed_constants["N"] * fixed_constants["X"],
        ),
        "cyclic_H1": (
            3**13,
            cyclic_constants["H1"] * cyclic_constants["X"],
        ),
        "cyclic_H2": (
            3**20,
            cyclic_constants["H2"]
            * cyclic_constants["N"]
            * cyclic_constants["X"],
        ),
    }
    witnesses_hold = all(left > right for left, right in witnesses.values())

    card = (frozen / "_index.md").read_text(encoding="utf-8")
    card_constants = all(
        text in card
        for text in (
            "116 q+",
            "148 q+",
            "596 q+",
            "412 q+",
            "228 q+",
            "8568 q+",
            "1412 q+",
        )
    )

    committed_table = frozen / "evidence/output/envelope/corridor_table.tsv"
    table_rows = list(csv.DictReader(committed_table.open(), delimiter="\t"))
    table_matches = len(table_rows) == 14
    for computed, committed in zip(rows, table_rows):
        j, digit, margin, fixed, _cyclic = computed
        table_matches &= (
            int(committed["j"]) == j
            and int(committed["a_j"]) == digit
            and int(committed["q_minus_2qprev"]) == margin
            and (committed["corridor"] == "True") == fixed
        )

    passed = all(
        (
            digits == CF,
            fixed_failures == expected_failures,
            cyclic_failures == expected_failures,
            a1 == expected_failures,
            negative_margins == expected_failures,
            fixed_relations,
            witnesses_hold,
            card_constants,
            table_matches,
        )
    )
    return passed, [
        f"cf_prefix_exact={digits == CF}",
        f"fixed_failures={fixed_failures}",
        f"cyclic_failures={cyclic_failures}",
        f"a_j_equals_1={a1}",
        f"negative_margins={negative_margins}",
        f"fixed_constants={fixed_constants}",
        f"cyclic_constants={cyclic_constants}",
        f"constant_factor_relations={fixed_relations}",
        f"witnesses={witnesses}",
        f"witnesses_hold={witnesses_hold}",
        f"committed_table_matches={table_matches}",
    ]


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def artifact_surface_leg(frozen: Path, mutant: str) -> tuple[bool, list[str]]:
    evidence = frozen / "evidence"
    manifest = evidence / "output/SHA256SUMS"
    rows = []
    for line in manifest.read_text(encoding="utf-8").splitlines():
        digest, relative = line.split("  ", 1)
        rows.append((digest, relative))

    if mutant == "repair-manifest":
        rows = [
            (sha256(path), path.relative_to(evidence).as_posix())
            for path in sorted(evidence.glob("*.py"))
        ]

    missing = []
    mismatched = []
    for digest, relative in rows:
        path = evidence / relative
        if not path.is_file():
            missing.append(relative)
        elif sha256(path) != digest:
            mismatched.append(relative)

    listed = {relative for _digest, relative in rows}
    load_bearing = {
        "envelope_hardening.py",
        "cyclic_wrap_census.py",
        "cyclic_wrap_frames.py",
    }
    omitted_load_bearing = sorted(load_bearing - listed)

    float_literals = []
    for path in sorted(evidence.glob("*.py")):
        tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
        for node in ast.walk(tree):
            if isinstance(node, ast.Constant) and isinstance(node.value, float):
                float_literals.append((path.name, node.lineno, repr(node.value)))

    hard_path_files = []
    for path in sorted(evidence.glob("*.py")):
        text = path.read_text(encoding="utf-8")
        if ".fractal/main.collatz.g0.scout/tmp/" in text:
            hard_path_files.append(path.name)

    envelope_text = (evidence / "envelope_hardening.py").read_text(
        encoding="utf-8"
    )
    missing_report = "REPORT.md" in envelope_text and not (
        evidence / "REPORT.md"
    ).exists()
    no_main = not (evidence / "main.py").exists()

    # These are exact frozen-artifact observations.  The normal leg passes by
    # reproducing the defect vector supporting the report's adverse verdict.
    observed_refutation_surface = (
        len(rows) == 50
        and len(missing) == 46
        and not mismatched
        and omitted_load_bearing
        == [
            "cyclic_wrap_census.py",
            "cyclic_wrap_frames.py",
            "envelope_hardening.py",
        ]
        and any(name == "horizon_sample.py" for name, _line, _value in float_literals)
        and hard_path_files == ["j12_extended_shifts.py", "kill_tests.py"]
        and missing_report
        and no_main
    )
    return observed_refutation_surface, [
        f"manifest_entries={len(rows)}",
        f"direct_manifest_missing={len(missing)}",
        f"manifest_mismatches={mismatched}",
        f"omitted_load_bearing={omitted_load_bearing}",
        f"float_literals={float_literals}",
        f"hard_path_files={hard_path_files}",
        f"referenced_REPORT_missing={missing_report}",
        f"main_py_missing={no_main}",
    ]


def print_leg(name: str, outcome: tuple[bool, list[str]]) -> bool:
    passed, details = outcome
    print(f"{'PASS' if passed else 'FAIL'} LEG {name}")
    for detail in details:
        print(f"  {detail}")
    return passed


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", required=True)
    parser.add_argument(
        "--mutant",
        choices=(
            "none",
            "swap-transport",
            "drop-pair-last-case",
            "corrupt-region",
            "repair-manifest",
        ),
        default="none",
    )
    args = parser.parse_args()
    root = checked_root(args.root)

    with tempfile.TemporaryDirectory(prefix="lot3-wrap-audit-") as temp:
        frozen = extract_frozen(root, Path(temp))
        outcomes = [
            print_leg("transport", transport_leg(args.mutant)),
            print_leg("cyclic-seam-census", seam_census_leg(args.mutant)),
            print_leg("corridor-table", corridor_leg(frozen, args.mutant)),
            print_leg("artifact-surface", artifact_surface_leg(frozen, args.mutant)),
        ]

    passed = all(outcomes)
    if args.mutant == "none":
        print("AUDIT_OUTCOME=REFUTED_AS_STATED")
    else:
        print(f"AUDIT_OUTCOME=CONTROL_RED:{args.mutant}")
    print(f"VERDICT={'PASS' if passed else 'FAIL'}")
    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
