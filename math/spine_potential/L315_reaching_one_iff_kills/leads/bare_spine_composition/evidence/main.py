#!/usr/bin/env python3
"""Exact certification for the 61.6 bare-spine reconstruction candidate.

Universal arguments live in THEOREM.md.  This stdlib-only driver certifies:

* the spine list is imported from the tracked rigidity evidence, never retyped;
* one output row is emitted for every imported nondegenerate spine cell;
* the reading-only lift filter equals direct brute-force fibers at every
  imported prefix through the named height A=19 (or A=8 in --quick mode);
* at every deeper imported prefix, exact sample fibers equal the independently
  computed Theorem-2 translate intervals;
* the empty support-exception census and the exact positive/negative first-rung
  fibers;
* the {-6,...,-1} same-reading fiber and the -6/-5 H1 split witness;
* a bounded continuation check of the universal Q>=6 Stern--Brocot lemma.

The output directory is configurable and defaults beside this script, so a
verifier can rerun without touching the attack's preserved artifacts.
"""

from __future__ import annotations

import argparse
import ast
import hashlib
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path
from typing import Iterable, Sequence

sys.set_int_max_str_digits(0)

EXPECTED_IMPORTED_SPINE_LEN = 9
EXPECTED_BRUTE_HEIGHTS = (5, 8, 19)
EXPECTED_EXCEPTIONAL_READING_COUNT = 0
EXPECTED_NEGATIVE_FIBER = (-6, -5, -4, -3, -2, -1)
EXPECTED_POSITIVE_FIBER = (0, 1, 2, 3, 4, 5, 6)
EXPECTED_MIN_Q = 6
EXPECTED_WITNESS_SIGNATURE = (True, True, False, True)


def default_root() -> Path:
    """The repository root, found from this file's own location so the
    canonical bare invocation `python3 evidence/main.py` runs with no
    arguments (the fleet battery's evidence-leg contract); called only
    when --root is not supplied, so relocated copies with explicit --root
    never walk."""
    p = Path(__file__).resolve().parent
    while p != p.parent:
        if (p / "math" / "lemmas.md").exists():
            return p
        p = p.parent
    raise AssertionError(f"repository root not found above {__file__}")


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser()
    p.add_argument("--root", type=Path, default=None)
    p.add_argument("--output-dir", type=Path, default=Path(__file__).with_name("output"))
    p.add_argument("--brute-height", type=int, default=19)
    p.add_argument("--continuation-terms", type=int, default=20)
    p.add_argument("--deep-samples", type=int, default=160)
    p.add_argument("--quick", action="store_true")
    return p.parse_args()


CHECKS: list[dict[str, object]] = []
FAILURES: list[str] = []


def check(name: str, condition: bool, detail: object) -> None:
    status = "PASS" if condition else "FAIL"
    print(f"{status} {name}: {detail}")
    CHECKS.append({"name": name, "status": status, "detail": detail})
    if not condition:
        FAILURES.append(name)


def conductor(a: int, k: int) -> int:
    return abs((1 << a) - 3**k)


def load_imported_spine(root: Path) -> tuple[list[tuple[int, int]], str, str]:
    source = root / (
        "math/spine_potential/L315_reaching_one_iff_kills/leads/"
        "keyhole_ladder_rigidity/evidence/main.py"
    )
    raw = source.read_bytes()
    tree = ast.parse(raw)
    for node in tree.body:
        if not isinstance(node, (ast.Assign, ast.AnnAssign)):
            continue
        targets = node.targets if isinstance(node, ast.Assign) else [node.target]
        if any(isinstance(target, ast.Name) and target.id == "SPINE" for target in targets):
            rows = [tuple(row) for row in ast.literal_eval(node.value)]
            return rows, str(source.relative_to(root)), hashlib.sha256(raw).hexdigest()
    raise RuntimeError(f"SPINE assignment absent from {source}")


def rung_data(rung: tuple[int, int]) -> tuple[int, int, int, int]:
    a, k = rung
    m = 1 << a
    d = conductor(a, k)
    q, s = divmod(m, d)
    return m, d, q, s


def direct_read(seed: int, rung: tuple[int, int]) -> int:
    """Direct side: multiply the seed residue and reduce twice."""
    m, d, _, _ = rung_data(rung)
    seed_residue = seed % m
    canonical = (d * seed_residue) % m
    return canonical % d


def lift_count(reading: int, rung: tuple[int, int]) -> int:
    _, d, q, s = rung_data(rung)
    if not 0 <= reading < d:
        return 0
    return q + (1 if reading < s else 0)


def one_rung_candidates(reading: int, rung: tuple[int, int]) -> set[int]:
    """Formula side: enumerate canonical numerators, then invert D modulo 2^A."""
    m, d, _, _ = rung_data(rung)
    inverse = pow(d, -1, m)
    return {
        ((reading + t * d) * inverse) % m
        for t in range(lift_count(reading, rung))
    }


def reconstruct(readings: Sequence[int], rungs: Sequence[tuple[int, int]]) -> set[int]:
    """Reading-only dynamic lift filter E_J."""
    if len(readings) != len(rungs) or not rungs:
        return set()
    current = one_rung_candidates(readings[0], rungs[0])
    previous_modulus = 1 << rungs[0][0]
    for reading, rung in zip(readings[1:], rungs[1:]):
        candidates = one_rung_candidates(reading, rung)
        current = {
            candidate
            for candidate in candidates
            if candidate % previous_modulus in current
        }
        previous_modulus = 1 << rung[0]
    return current


def direct_groups(rungs: Sequence[tuple[int, int]]) -> dict[tuple[int, ...], set[int]]:
    """Independent direct side for an exhaustive top residue ring."""
    top = 1 << rungs[-1][0]
    groups: dict[tuple[int, ...], set[int]] = defaultdict(set)
    for seed in range(top):
        key = tuple(direct_read(seed, rung) for rung in rungs)
        groups[key].add(seed)
    return groups


def brute_prefix(rungs: Sequence[tuple[int, int]]) -> dict[str, object]:
    groups = direct_groups(rungs)
    mismatch = 0
    histogram: Counter[int] = Counter()
    for readings, members in groups.items():
        recovered = reconstruct(readings, rungs)
        if recovered != members:
            mismatch += 1
        histogram[len(members)] += 1
    return {
        "top_height": rungs[-1][0],
        "residue_count": 1 << rungs[-1][0],
        "reading_count": len(groups),
        "mismatch_count": mismatch,
        "fiber_histogram_readings": dict(sorted(histogram.items())),
        "max_fiber": max(histogram),
    }


def interval_fiber(seed: int, rungs: Sequence[tuple[int, int]]) -> set[int]:
    """Independent Theorem-2 side, deliberately using the hidden lift indices."""
    lo = -10**9
    hi = 10**9
    for rung in rungs:
        m, d, q, s = rung_data(rung)
        canonical = d * (seed % m) % m
        reading, index = canonical % d, canonical // d
        ell = q + (1 if reading < s else 0)
        lo = max(lo, -index)
        hi = min(hi, ell - 1 - index)
    top = 1 << rungs[-1][0]
    return {(seed + delta) % top for delta in range(lo, hi + 1)}


def deep_prefix_checks(rungs: Sequence[tuple[int, int]], count: int) -> list[dict[str, object]]:
    rows = []
    for end in range(3, len(rungs) + 1):
        prefix = rungs[:end]
        top = 1 << prefix[-1][0]
        mismatch = 0
        max_size = 0
        for n in range(count):
            seed = (
                (n + 1) * 6364136223846793005
                + 1442695040888963407
                + (n % 17) * (top - 1)
            ) % top
            readings = tuple(direct_read(seed, rung) for rung in prefix)
            reading_side = reconstruct(readings, prefix)
            interval_side = interval_fiber(seed, prefix)
            mismatch += reading_side != interval_side
            max_size = max(max_size, len(reading_side))
        rows.append(
            {
                "through": list(prefix[-1]),
                "samples": count,
                "mismatch_count": mismatch,
                "max_fiber": max_size,
            }
        )
    return rows


def sb_spine(n: int) -> list[tuple[int, int]]:
    """Generate the transport path; the universal bound is proved in THEOREM.md."""
    lo, hi = (1, 1), (2, 1)
    path: list[tuple[int, int]] = []
    while len(path) < n + 8:
        med = (lo[0] + hi[0], lo[1] + hi[1])
        path.append(med)
        if (1 << med[0]) < 3**med[1]:
            lo = med
        else:
            hi = med
    return [rung for rung in path if rung != (11, 7) and rung[0] >= 3][:n]


def continuation_rows(n: int) -> list[dict[str, object]]:
    rows = []
    for a, k in sb_spine(n):
        m = 1 << a
        p = 3**k
        d = abs(m - p)
        q = m // d
        if m > p:
            ratio_bound = 32 * d <= 5 * m
            side = "2^A>3^K"
        else:
            ratio_bound = 8 * d <= m
            side = "3^K>2^A"
        rows.append(
            {
                "rung": [a, k],
                "side": side,
                "D_bit_length": d.bit_length(),
                "Q": q,
                "endpoint_ratio_bound": ratio_bound,
                "Q_at_least_6": q >= 6,
            }
        )
    return rows


def orbit_cycle(seed: int, limit: int = 100) -> tuple[list[int], int, int, list[int]]:
    seen: dict[int, int] = {}
    states: list[int] = []
    bits: list[int] = []
    x = seed
    for _ in range(limit):
        if x in seen:
            return bits, seen[x], len(bits) - seen[x], states
        seen[x] = len(bits)
        states.append(x)
        bit = x & 1
        bits.append(bit)
        x = (3 * x + 1) // 2 if bit else x // 2
    raise RuntimeError(f"orbit did not repeat within {limit}: seed {seed}")


def periodic_predicates(seed: int) -> tuple[bool, bool, dict[str, object]]:
    """Classify an eventually periodic orbit.

    For an eventually periodic word, H1 holds exactly when the eventual
    period is all ones; DIV* holds exactly when its period multiplier exceeds
    one.  Both equivalences are proved in the tracked shell-rendering lead and
    are re-derived for the two concrete cycles in THEOREM.md.
    """
    bits, pre, period, states = orbit_cycle(seed)
    tail = bits[pre : pre + period]
    h1 = all(tail)
    div = 3 ** sum(tail) > 1 << period
    return h1, div, {
        "seed": seed,
        "states_to_repeat": states,
        "preperiod": pre,
        "period": period,
        "period_word": "".join(map(str, tail)),
        "H1": h1,
        "DIV*": div,
        "period_comparison": f"3^{sum(tail)} {'>' if div else '<'} 2^{period}",
    }


def signed_census(rungs: Sequence[tuple[int, int]]) -> dict[str, object]:
    bound = 7
    groups: dict[tuple[int, ...], list[int]] = defaultdict(list)
    for seed in range(-(bound - 1), bound - 1):
        groups[tuple(direct_read(seed, rung) for rung in rungs)].append(seed)
    mixed = [members for members in groups.values() if min(members) < 0 <= max(members)]
    first = rungs[0]
    m, d, q, s = rung_data(first)
    zero = sorted(one_rung_candidates(0, first))
    s_fiber_unsigned = sorted(one_rung_candidates(s, first))
    s_fiber_signed = tuple(value if value < m // 2 else value - m for value in s_fiber_unsigned)
    return {
        "signed_range": [-(bound - 1), bound - 2],
        "groups": sorted((sorted(v) for v in groups.values()), key=lambda x: x[0]),
        "mixed_sign_readings": mixed,
        "exceptional_reading_count": len(mixed),
        "first_rung": list(first),
        "first_rung_Q": q,
        "first_rung_S": s,
        "zero_fiber": zero,
        "S_fiber_signed": list(s_fiber_signed),
    }


def main() -> int:
    ns = parse_args()
    root = (ns.root or default_root()).resolve()
    output = ns.output_dir.resolve()
    output.mkdir(parents=True, exist_ok=True)
    if ns.quick:
        brute_height = min(ns.brute_height, 8)
        continuation_terms = min(ns.continuation_terms, 12)
        deep_samples = min(ns.deep_samples, 12)
    else:
        brute_height = ns.brute_height
        continuation_terms = ns.continuation_terms
        deep_samples = ns.deep_samples

    imported, source_path, source_sha = load_imported_spine(root)
    check(
        "imported spine length",
        len(imported) == EXPECTED_IMPORTED_SPINE_LEN,
        {"got": len(imported), "expected": EXPECTED_IMPORTED_SPINE_LEN},
    )
    check("imported first rung is the D=1 anchor", imported[0] == (3, 2), imported[0])
    rungs = [rung for rung in imported if conductor(*rung) > 1]

    spine_rows = []
    previous = None
    for rung in rungs:
        m, d, q, s = rung_data(rung)
        row = {
            "rung": list(rung),
            "D": str(d),
            "Q": q,
            "S": str(s),
            "max_lifts": q + 1,
        }
        if previous is not None:
            pm, _, pq, _ = rung_data(previous)
            lhs = (pq + 1) + (q + 1) - 2
            row["LC_from_previous"] = {
                "previous": list(previous),
                "lhs_max": lhs,
                "rhs": str(pm),
                "holds": lhs < pm,
            }
            check(f"LC {previous}->{rung}", lhs < pm, {"lhs": lhs, "rhs": pm})
        spine_rows.append(row)
        print(
            "ROW imported-spine "
            f"rung={rung} D={d} Q={q} S={s} max_lifts={q + 1}"
        )
        previous = rung

    brute_rows = []
    heights = [
        height
        for height in EXPECTED_BRUTE_HEIGHTS
        if height <= brute_height and any(a == height for a, _ in rungs)
    ]
    for height in heights:
        prefix = [rung for rung in rungs if rung[0] <= height]
        row = brute_prefix(prefix)
        brute_rows.append(row)
        check(
            f"brute reconstruction through A={height}",
            row["mismatch_count"] == 0,
            row,
        )

    deep_rows = deep_prefix_checks(rungs, deep_samples)
    for row in deep_rows:
        check(
            f"deep reconstruction through {tuple(row['through'])}",
            row["mismatch_count"] == 0 and row["max_fiber"] <= 7,
            row,
        )

    census = signed_census(rungs)
    check(
        "empty support-exception census",
        census["exceptional_reading_count"] == EXPECTED_EXCEPTIONAL_READING_COUNT,
        {
            "got": census["exceptional_reading_count"],
            "expected": EXPECTED_EXCEPTIONAL_READING_COUNT,
            "mixed": census["mixed_sign_readings"],
        },
    )
    check(
        "first-rung zero fiber",
        tuple(census["zero_fiber"]) == EXPECTED_POSITIVE_FIBER,
        census["zero_fiber"],
    )
    check(
        "first-rung negative fiber",
        tuple(census["S_fiber_signed"]) == EXPECTED_NEGATIVE_FIBER,
        census["S_fiber_signed"],
    )

    continuation = continuation_rows(continuation_terms)
    generated = [tuple(row["rung"]) for row in continuation]
    check(
        "generated continuation imports the tracked prefix exactly",
        generated[: len(imported)] == imported,
        {"generated": generated[: len(imported)], "imported": imported},
    )
    nondegenerate_q = [row["Q"] for row in continuation if conductor(*row["rung"]) > 1]
    check(
        "continuation endpoint bounds",
        all(row["endpoint_ratio_bound"] for row in continuation),
        {"rows": continuation_terms},
    )
    check(
        "continuation minimum Q",
        min(nondegenerate_q) == EXPECTED_MIN_Q
        and all(row["Q_at_least_6"] for row in continuation if conductor(*row["rung"]) > 1),
        {"minimum": min(nondegenerate_q), "expected": EXPECTED_MIN_Q},
    )

    negative_keys = {
        seed: tuple(direct_read(seed, rung) for rung in rungs)
        for seed in EXPECTED_NEGATIVE_FIBER
    }
    check(
        "negative six share every imported reading",
        len(set(negative_keys.values())) == 1,
        {str(seed): list(key) for seed, key in negative_keys.items()},
    )
    h1_neg6, div_neg6, detail_neg6 = periodic_predicates(-6)
    h1_neg5, div_neg5, detail_neg5 = periodic_predicates(-5)
    signature = (h1_neg6, div_neg6, h1_neg5, div_neg5)
    check(
        "same-fiber H1 split witness",
        signature == EXPECTED_WITNESS_SIGNATURE,
        {"got": signature, "expected": EXPECTED_WITNESS_SIGNATURE},
    )

    result = {
        "scope": {
            "brute_height": brute_height,
            "brute_scope": "every imported nondegenerate prefix through the named height",
            "deep_samples_per_prefix": deep_samples,
            "continuation_terms": continuation_terms,
            "arithmetic": "exact Python integers; stdlib only",
            "universal_limit_claims": "proved in THEOREM.md, not inferred from finite rows",
        },
        "spine_import": {
            "source": source_path,
            "sha256": source_sha,
            "rows_including_degenerate": [list(rung) for rung in imported],
        },
        "spine_rows": spine_rows,
        "brute_rows": brute_rows,
        "deep_rows": deep_rows,
        "signed_census": census,
        "continuation_rows": continuation,
        "predicate_witness": {
            "fiber": list(EXPECTED_NEGATIVE_FIBER),
            "seed_minus_6": detail_neg6,
            "seed_minus_5": detail_neg5,
            "interpretation": "same infinite fiber by the universal Q>=6 lemma; H1 differs; DIV* is true for both",
        },
        "checks": CHECKS,
        "failure_count": len(FAILURES),
        "failures": FAILURES,
    }
    result_path = output / "certificate.json"
    result_path.write_text(json.dumps(result, indent=2) + "\n")
    print(f"artifact: {result_path}")
    if FAILURES:
        print(f"BARE-SPINE CERTIFICATE: FAIL ({len(FAILURES)} checks)")
        return 1
    print(f"BARE-SPINE CERTIFICATE: PASS ({len(CHECKS)} checks)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
