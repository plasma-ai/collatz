#!/usr/bin/env python3
"""Exact class-weighted keyhole census and finite-scope supply refutation.

Domain: every height-A state at the rungs (19,12), (13,8), (12,7),
with v=6.  Standard library only; all decisions use exact integers.

The driver takes an explicit output directory.  Its normal run is pinned by
human-readable aggregate rows and SHA-256 digests of the complete joint
(class, sheet, dip endpoints, read endpoints) tables.  Hidden mutations exist
only so mutation_controls.py can demonstrate that advertised clauses are
exit-determining.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import shutil
import sys
from collections import Counter, defaultdict
from math import gcd
from pathlib import Path

RUNGS = ((19, 12), (13, 8), (12, 7))
V = 6
KEYHOLE_SHEETS = {"plus", "twin", "merged"}
MUTATIONS = {"none", "threshold_half", "sheet_collapse", "read_top_zero",
             "proxy_odd", "thread_stride"}

# pattern_digest is the SHA-256 of the neutral-encoded joint-table rows the
# run recomputes for each rung (see pattern_digest below), not a file pin.
EXPECTED_META = {
    (19, 12): {
        "D": 7153,
        "period": 1705,
        "sheets_merged": False,
        "category": {"nonunit": 24408, "other": 249936,
                     "plus": 124962, "twin": 124982},
        "pattern_digest": "81567c2b1f2dc4500703fb2f7b2c486003e751304dcf9ac08d65598f462b5bc2",
    },
    (13, 8): {
        "D": 1631,
        "period": 87,
        "sheets_merged": False,
        "category": {"nonunit": 1201, "other": 6114,
                     "plus": 435, "twin": 442},
        "pattern_digest": "f76ed97c6c06528e54d1cac4d3393e21d6dfff30629e02b7ed27802e92e62caf",
    },
    (12, 7): {
        "D": 1909,
        "period": 902,
        "sheets_merged": False,
        "category": {"nonunit": 226, "plus": 1933, "twin": 1937},
        "pattern_digest": "09b1e5d38890b666d6dd8b05669daf22bd86c4dcba04383ee086d9c13d8ec39c",
    },
}

# Primary proxy pins: (total, dip-free, read-free, read-count histogram).
EXPECTED_DOWN2 = {
    (19, 12, "plus"): (62469, 55597, 58520, {0: 58520, 1: 3948, 2: 1}),
    (19, 12, "twin"): (62490, 55817, 59193, {0: 59193, 1: 3297}),
    (13, 8, "plus"): (209, 170, 189, {0: 189, 1: 20}),
    (13, 8, "twin"): (228, 228, 228, {0: 228}),
    (12, 7, "plus"): (967, 913, 939, {0: 939, 1: 28}),
    (12, 7, "twin"): (968, 917, 935, {0: 935, 1: 33}),
}

EXPECTED_THREAD_SWEEP = {
    "total": 2048,
    "designated_keyhole_total": 100,
    "designated_read_histogram": {0: 1973, 1: 9, 2: 15, 3: 51},
    "designated_keyhole_read_histogram": {0: 92, 2: 5, 3: 3},
    "designated_keyhole_sheet_patterns": {
        "plus/plus/plus": 14,
        "plus/plus/twin": 10,
        "plus/twin/plus": 5,
        "plus/twin/twin": 15,
        "twin/plus/plus": 15,
        "twin/plus/twin": 9,
        "twin/twin/plus": 18,
        "twin/twin/twin": 14,
    },
    "zero_designated": 1973,
    "zero_designated_keyhole": 92,
    "zero_designated_keyhole_reaches_one": 92,
    "sheet_patterns": {
        "plus/plus/plus": 12,
        "plus/plus/twin": 8,
        "plus/twin/plus": 5,
        "plus/twin/twin": 13,
        "twin/plus/plus": 13,
        "twin/plus/twin": 9,
        "twin/twin/plus": 18,
        "twin/twin/twin": 14,
    },
    "global_same_sheet_zero_read": {"plus": 8, "twin": 3},
}


class Verdict:
    def __init__(self) -> None:
        self.failed: list[str] = []
        self.count = 0

    def expect(self, name: str, got, want) -> None:
        self.count += 1
        ok = got == want
        if not ok:
            self.failed.append(name)
        print(f"[{'ok' if ok else 'FAIL'}] {name}: got={got!r} want={want!r}")


def conductor(a: int, k: int) -> int:
    return abs((1 << a) - 3**k)


def subgroup_two(d: int) -> tuple[int, ...]:
    values = []
    x = 1
    while True:
        values.append(x)
        x = (2 * x) % d
        if x == 1:
            return tuple(values)
        if len(values) > d:
            raise AssertionError("<2> did not close")


def make_context(a: int, k: int, mutation: str) -> dict[str, object]:
    d = conductor(a, k)
    powers = subgroup_two(d)
    plus = set(powers)
    twin = {(-x) % d for x in powers}
    if mutation == "sheet_collapse":
        twin = set(plus)
    return {"A": a, "K": k, "D": d, "powers": powers,
            "plus": plus, "twin": twin}


def classify_base(base: int, ctx: dict[str, object]) -> str:
    d = int(ctx["D"])
    if base == 0 or gcd(base, d) != 1:
        return "nonunit"
    in_plus = base in ctx["plus"]
    in_twin = base in ctx["twin"]
    if in_plus and in_twin:
        return "merged"
    if in_plus:
        return "plus"
    if in_twin:
        return "twin"
    return "other"


def local_classes(m: int, a: int, mutation: str) -> tuple[str, ...]:
    labels = ["all"]
    down2 = (m % 2 == 0)
    if mutation == "proxy_odd":
        down2 = not down2
    if down2:
        labels.append("down2")
    if m % (1 << 8) == 0:
        labels.append("down8")
    numerator = 2 * m - 1
    if numerator % 3 == 0:
        predecessor = numerator // 3
        if predecessor % 2 == 1 and predecessor < (1 << a):
            labels.append("up_entry")
    return tuple(labels)


def classify_state(
    m: int,
    ctx: dict[str, object],
    mutation: str = "none",
) -> dict[str, object]:
    a = int(ctx["A"])
    k = int(ctx["K"])
    d = int(ctx["D"])
    residue = m - (1 << a)
    if residue < 0 or residue >= (1 << a):
        raise ValueError(f"{m} is outside the height-{a} window")
    xhat = (d * residue) % (1 << a)
    base = (-xhat) % d
    sheet = classify_base(base, ctx)
    states = []
    dips = []
    reads = []
    b = base
    for endpoint in range(a + 1):
        states.append(b)
        threshold_shift = V + (1 if mutation == "threshold_half" else 0)
        if endpoint >= V and b % 2 == 1 and (b << threshold_shift) < d:
            dips.append(endpoint)
            mask = (1 << (V + 1)) - 1
            target = 0 if mutation == "read_top_zero" else (1 << V)
            if ((m >> (endpoint - V)) & mask) == target:
                reads.append(endpoint)
        b = (b + (b % 2) * d) // 2
    return {
        "A": a, "K": k, "D": d, "m": m, "R": residue,
        "base": base, "sheet": sheet,
        "classes": local_classes(m, a, mutation),
        "dips": tuple(dips), "reads": tuple(reads),
        "states": tuple(states),
    }


def encode_pattern_counter(counter: Counter) -> list[dict[str, object]]:
    rows = []
    for key, count in sorted(counter.items(), key=lambda item: repr(item[0])):
        label, sheet, dips, reads = key
        rows.append({"class": label, "sheet": sheet,
                     "dips": list(dips), "reads": list(reads),
                     "count": count})
    return rows


def pattern_digest(rows: list[dict[str, object]]) -> str:
    # Use the same neutral key/count encoding preserved in the exploratory
    # pre-registration, so the pin covers every exact joint-table row.
    neutral = [
        {"key": [r["class"], r["sheet"], r["dips"], r["reads"]],
         "count": r["count"]}
        for r in rows
    ]
    payload = json.dumps(neutral, sort_keys=True, separators=(",", ":")).encode()
    return hashlib.sha256(payload).hexdigest()


def aggregate_patterns(rows: list[dict[str, object]]) -> dict[str, object]:
    raw = defaultdict(lambda: {
        "total": 0, "dip_free": 0, "read_free": 0,
        "read_histogram": Counter(),
    })
    for row in rows:
        key = (row["class"], row["sheet"])
        count = int(row["count"])
        raw[key]["total"] += count
        raw[key]["dip_free"] += count if not row["dips"] else 0
        raw[key]["read_free"] += count if not row["reads"] else 0
        raw[key]["read_histogram"][len(row["reads"])] += count
    out = {}
    for (label, sheet), value in sorted(raw.items()):
        out[f"{label}/{sheet}"] = {
            "total": value["total"],
            "dip_free": value["dip_free"],
            "read_free": value["read_free"],
            "read_histogram": dict(sorted(value["read_histogram"].items())),
        }
    return out


def census_rung(ctx: dict[str, object], mutation: str) -> dict[str, object]:
    a = int(ctx["A"])
    k = int(ctx["K"])
    category = Counter()
    patterns = Counter()
    for residue in range(1 << a):
        rec = classify_state((1 << a) + residue, ctx, mutation)
        sheet = str(rec["sheet"])
        category[sheet] += 1
        if sheet not in KEYHOLE_SHEETS:
            continue
        for label in rec["classes"]:
            patterns[(label, sheet, rec["dips"], rec["reads"])] += 1
    rows = encode_pattern_counter(patterns)
    return {
        "A": a, "K": k, "D": int(ctx["D"]),
        "period": len(ctx["powers"]),
        "sheets_merged": ctx["plus"] == ctx["twin"],
        "all_residues": 1 << a,
        "category": dict(sorted(category.items())),
        "pattern_digest": pattern_digest(rows),
        "aggregate": aggregate_patterns(rows),
        "joint_patterns": rows,
    }


def t_step(n: int) -> int:
    return n // 2 if n % 2 == 0 else (3 * n + 1) // 2


def trajectory(seed: int, cap: int = 10_000_000) -> tuple[int, ...]:
    values = [seed]
    while values[-1] != 1 and len(values) <= cap:
        values.append(t_step(values[-1]))
    return tuple(values)


def visits_on_rungs(values: tuple[int, ...], contexts, mutation: str):
    out = []
    for a, k in RUNGS:
        ctx = contexts[(a, k)]
        rows = [classify_state(m, ctx, mutation) for m in values
                if m.bit_length() - 1 == a]
        out.append({"A": a, "K": k, "visits": rows})
    return out


def thread_sweep(contexts, mutation: str) -> dict[str, object]:
    step = 1 << (7 if mutation == "thread_stride" else 8)
    patterns = Counter()
    zero_designated = 0
    zero_keyhole = 0
    zero_convergent = 0
    global_same = Counter()
    global_examples = {}
    keyhole_total = 0
    read_histogram = Counter()
    keyhole_read_histogram = Counter()
    keyhole_patterns = Counter()
    total = 0
    for top in range(1 << 19, 1 << 20, step):
        total += 1
        points = ((19, 12, top), (13, 8, top >> 6), (12, 7, top >> 7))
        rows = [classify_state(m, contexts[(a, k)], mutation)
                for a, k, m in points]
        read_count = sum(len(r["reads"]) for r in rows)
        read_histogram[read_count] += 1
        sheets = tuple(str(r["sheet"]) for r in rows)
        is_keyhole = all(s in KEYHOLE_SHEETS for s in sheets)
        if is_keyhole:
            keyhole_total += 1
            keyhole_read_histogram[read_count] += 1
            keyhole_patterns["/".join(sheets)] += 1
        if read_count:
            continue
        zero_designated += 1
        if not is_keyhole:
            continue
        zero_keyhole += 1
        values = trajectory(2 * top)
        if values[-1] != 1:
            continue
        zero_convergent += 1
        patterns["/".join(sheets)] += 1
        if len(set(sheets)) != 1 or sheets[0] not in {"plus", "twin"}:
            continue
        all_visits = visits_on_rungs(values, contexts, mutation)
        flattened = [r for rung in all_visits for r in rung["visits"]]
        sheet = sheets[0]
        if flattened and all(r["sheet"] == sheet and not r["reads"]
                             for r in flattened):
            global_same[sheet] += 1
            global_examples.setdefault(sheet, {
                "seed": 2 * top,
                "top": top,
                "steps": len(values) - 1,
                "peak": max(values),
                "designated": rows,
                "all_visits": all_visits,
            })
    return {
        "total": total,
        "designated_keyhole_total": keyhole_total,
        "designated_read_histogram": dict(sorted(read_histogram.items())),
        "designated_keyhole_read_histogram":
            dict(sorted(keyhole_read_histogram.items())),
        "designated_keyhole_sheet_patterns": dict(sorted(keyhole_patterns.items())),
        "zero_designated": zero_designated,
        "zero_designated_keyhole": zero_keyhole,
        "zero_designated_keyhole_reaches_one": zero_convergent,
        "sheet_patterns": dict(sorted(patterns.items())),
        "global_same_sheet_zero_read": dict(sorted(global_same.items())),
        "global_examples": global_examples,
    }


def serializable(value):
    if isinstance(value, tuple):
        return [serializable(x) for x in value]
    if isinstance(value, list):
        return [serializable(x) for x in value]
    if isinstance(value, dict):
        return {str(k): serializable(v) for k, v in value.items()}
    return value


def write_outputs(output_dir: Path, result: dict[str, object]) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "census.json").write_text(
        json.dumps(serializable(result), indent=2, sort_keys=True) + "\n"
    )
    with (output_dir / "joint_patterns.csv").open("w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(("A", "K", "class", "sheet", "dip_endpoints",
                         "read_endpoints", "count"))
        for rung in result["rungs"]:
            for row in rung["joint_patterns"]:
                writer.writerow((rung["A"], rung["K"], row["class"],
                                 row["sheet"], ";".join(map(str, row["dips"])),
                                 ";".join(map(str, row["reads"])), row["count"]))

    lines = [
        "# Mandatory-visit class-weighted census",
        "",
        "All fractions below are exact. `C_down2` is the primary proxy:",
        "one canonical oriented germ `2m -> m -> m/2` is assigned to every",
        "even `m`.  It is an actual segment only when the orbit's predecessor",
        "is `2m`; this holds for every designated state in the thread sweep.",
        "`C_up` is the control germ entered from below by an odd step.",
        "Plus is `H=<2>` modulo `D`; twin is `-H`. Dip threshold: `v=6`.",
        "The complete endpoint-pattern table is `joint_patterns.csv`.",
        "",
        "| rung | class | sheet | total | dip-free | read-free | reading |",
        "|---|---|---:|---:|---:|---:|---:|",
    ]
    for rung in result["rungs"]:
        for key, value in rung["aggregate"].items():
            label, sheet = key.split("/")
            reading = value["total"] - value["read_free"]
            lines.append(
                f"| ({rung['A']},{rung['K']}) | {label} | {sheet} | "
                f"{value['total']} | {value['dip_free']} | {value['read_free']} | "
                f"{reading}/{value['total']} |"
            )
    lines.extend([
        "",
        "## Supply-law verdict at this proxy",
        "",
        "The positive law `every C_down2 orbit thread supplies at least one",
        "read over the three required rungs` is false on both sign sheets.",
        "The machine certificates in `census.json` replay every orbit visit,",
        "not only the designated descending visits.  The sharp universal lower",
        "bound at this finite local proxy is therefore zero. Exactly 92/100 =",
        "23/25 of the keyhole-admissible eight-halving threads are read-free",
        "at all three designated visits (92/2048 = 23/512 of the full thread",
        "census).",
    ])
    (output_dir / "TABLES.md").write_text("\n".join(lines) + "\n")


def validate(result: dict[str, object], verdict: Verdict) -> None:
    for rung in result["rungs"]:
        key = (rung["A"], rung["K"])
        expected = EXPECTED_META[key]
        verdict.expect(f"{key} conductor", rung["D"], expected["D"])
        verdict.expect(f"{key} order", rung["period"], expected["period"])
        verdict.expect(f"{key} sheets-merged flag", rung["sheets_merged"],
                       expected["sheets_merged"])
        verdict.expect(f"{key} category partition sums to 2^A",
                       sum(rung["category"].values()), 1 << rung["A"])
        verdict.expect(f"{key} category table", rung["category"],
                       expected["category"])
        verdict.expect(f"{key} full joint-table digest", rung["pattern_digest"],
                       expected["pattern_digest"])
        for sheet in ("plus", "twin"):
            aggregate = rung["aggregate"].get(f"down2/{sheet}")
            want = EXPECTED_DOWN2[(rung["A"], rung["K"], sheet)]
            got = None if aggregate is None else (
                aggregate["total"], aggregate["dip_free"],
                aggregate["read_free"], aggregate["read_histogram"],
            )
            verdict.expect(f"{key} C_down2 {sheet} exact aggregate", got, want)

    sweep = result["thread_sweep"]
    for field in ("total", "designated_keyhole_total",
                  "designated_read_histogram",
                  "designated_keyhole_read_histogram",
                  "designated_keyhole_sheet_patterns",
                  "zero_designated", "zero_designated_keyhole",
                  "zero_designated_keyhole_reaches_one", "sheet_patterns",
                  "global_same_sheet_zero_read"):
        verdict.expect(f"thread sweep {field}", sweep[field],
                       EXPECTED_THREAD_SWEEP[field])

    plus = sweep["global_examples"].get("plus")
    twin = sweep["global_examples"].get("twin")
    verdict.expect("all-plus zero-read witness seed",
                   None if plus is None else plus["seed"], 1_090_048)
    verdict.expect("all-plus witness steps/peak",
                   None if plus is None else (plus["steps"], plus["peak"]),
                   (90, 1_090_048))
    verdict.expect("all-plus designated bases",
                   None if plus is None else tuple(r["base"] for r in plus["designated"]),
                   (3859, 737, 1760))
    verdict.expect("all-plus every required-height visit has zero reads",
                   None if plus is None else all(
                       r["sheet"] == "plus" and not r["reads"]
                       for block in plus["all_visits"] for r in block["visits"]),
                   True)

    verdict.expect("all-twin zero-read witness seed",
                   None if twin is None else twin["seed"], 3 * (1 << 19))
    verdict.expect("all-twin witness steps/peak",
                   None if twin is None else (twin["steps"], twin["peak"]),
                   (24, 3 * (1 << 19)))
    verdict.expect("all-twin designated bases",
                   None if twin is None else tuple(r["base"] for r in twin["designated"]),
                   (2517, 797, 1770))
    verdict.expect("all-twin every required-height visit has zero reads",
                   None if twin is None else all(
                       r["sheet"] == "twin" and not r["reads"]
                       for block in twin["all_visits"] for r in block["visits"]),
                   True)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output-dir", type=Path,
        default=Path(__file__).with_name("output"),
        help="artifact directory (default: output/ beside this script)",
    )
    parser.add_argument("--mutation", choices=sorted(MUTATIONS), default="none",
                        help=argparse.SUPPRESS)
    args = parser.parse_args()
    mutation = args.mutation
    python3_found = shutil.which("python3")
    contexts = {(a, k): make_context(a, k, mutation) for a, k in RUNGS}
    result = {
        "scope": {
            "rungs": [list(r) for r in RUNGS],
            "v": V,
            "exhaustive_residues_per_rung": True,
            "primary_proxy": (
                "C_down2: canonical germ 2m -> m -> m/2 for even m; "
                "actual only when the orbit predecessor is 2m"
            ),
            "control_proxy": "C_up: m=(3n+1)/2 for odd n<2^A",
            "plus_sheet": "H=<2> modulo D",
            "twin_sheet": "-H",
            "conclusion_free": True,
            "interpreter_command": Path(sys.executable).name,
            "python_version": sys.version.split()[0],
            "python3_available": python3_found is not None,
            "python3_command": None if python3_found is None else
                Path(python3_found).name,
            "mutation": mutation,
        },
        "rungs": [census_rung(contexts[r], mutation) for r in RUNGS],
        "thread_sweep": thread_sweep(contexts, mutation),
    }
    write_outputs(args.output_dir, result)
    verdict = Verdict()
    validate(result, verdict)
    status = "PASS" if not verdict.failed else "FAIL"
    print(f"MANDATORY VISIT CENSUS: {status} checks={verdict.count} "
          f"failed={verdict.failed if verdict.failed else 'none'}")
    print(f"artifacts={args.output_dir}")
    return 0 if not verdict.failed else 1


if __name__ == "__main__":
    raise SystemExit(main())
