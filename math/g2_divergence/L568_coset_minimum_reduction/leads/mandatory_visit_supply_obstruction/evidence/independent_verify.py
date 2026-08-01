#!/usr/bin/env python3
"""Independent replay of mandatory_visit_census.py.

This verifier does not import the producer.  Its completion states use the
closed modular form B_h = [b 2^{-h}]_D, not the producer's digit recurrence.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
from collections import Counter
from math import gcd
from pathlib import Path

RUNGS = ((19, 12), (13, 8), (12, 7))
V = 6
SHEETS = {"plus", "twin", "merged"}


class Audit:
    def __init__(self) -> None:
        self.failures = []
        self.checks = 0

    def check(self, name, got, want) -> None:
        self.checks += 1
        ok = got == want
        if not ok:
            self.failures.append(name)
        print(f"[{'ok' if ok else 'FAIL'}] {name}: "
              f"got={describe(got)} want={describe(want)}")


def describe(value) -> str:
    rendered = repr(value)
    if len(rendered) <= 500:
        return rendered
    payload = json.dumps(value, sort_keys=True, separators=(",", ":")).encode()
    return (f"<{type(value).__name__} len={len(value)} "
            f"sha256={hashlib.sha256(payload).hexdigest()}>")


def conductor(a: int, k: int) -> int:
    return abs(2**a - 3**k)


def context(a: int, k: int):
    d = conductor(a, k)
    powers = []
    x = 1
    while True:
        powers.append(x)
        x = 2 * x % d
        if x == 1:
            break
    h = set(powers)
    return d, tuple(powers), h, {-x % d for x in h}, pow(2, -1, d)


def sheet_of(base: int, d: int, plus: set[int], twin: set[int]) -> str:
    if base == 0 or gcd(base, d) != 1:
        return "nonunit"
    p = base in plus
    t = base in twin
    if p and t:
        return "merged"
    if p:
        return "plus"
    if t:
        return "twin"
    return "other"


def labels(m: int, a: int):
    out = ["all"]
    if m & 1 == 0:
        out.append("down2")
    if m % 256 == 0:
        out.append("down8")
    q, r = divmod(2 * m - 1, 3)
    if r == 0 and q & 1 and q < 2**a:
        out.append("up_entry")
    return tuple(out)


def direct_record(m: int, a: int, k: int, ctx):
    d, _powers, plus, twin, inv2 = ctx
    r = m - 2**a
    xhat = d * r % 2**a
    base = -xhat % d
    sh = sheet_of(base, d, plus, twin)
    dips = []
    reads = []
    state = base
    states = []
    for endpoint in range(a + 1):
        states.append(state)
        if endpoint >= V and state & 1 and 2**V * state < d:
            dips.append(endpoint)
            quotient, block = divmod(m // 2**(endpoint - V), 2**(V + 1))
            del quotient
            if block == 2**V:
                reads.append(endpoint)
        state = state * inv2 % d
    return {"A": a, "K": k, "D": d, "m": m, "R": r,
            "base": base, "sheet": sh, "classes": labels(m, a),
            "dips": tuple(dips), "reads": tuple(reads),
            "states": tuple(states)}


def encode(counter: Counter):
    rows = []
    for (label, sh, dips, reads), count in sorted(
            counter.items(), key=lambda item: repr(item[0])):
        rows.append({"class": label, "sheet": sh, "dips": list(dips),
                     "reads": list(reads), "count": count})
    return rows


def full_rung(a: int, k: int, ctx):
    category = Counter()
    patterns = Counter()
    for r in range(2**a):
        rec = direct_record(2**a + r, a, k, ctx)
        sh = rec["sheet"]
        category[sh] += 1
        if sh not in SHEETS:
            continue
        for label in rec["classes"]:
            patterns[(label, sh, rec["dips"], rec["reads"])] += 1
    return dict(sorted(category.items())), encode(patterns)


def t(n: int) -> int:
    return n // 2 if n % 2 == 0 else (3 * n + 1) // 2


def orbit(seed: int):
    values = [seed]
    while values[-1] != 1 and len(values) <= 10_000_000:
        values.append(t(values[-1]))
    return tuple(values)


def independent_thread_sweep(contexts):
    """Recompute the finite thread family without producer code.

    The family consists of seeds N=2M with 2^19 <= M < 2^20 and
    2^8 | M.  Its designated actual visits are M, M/2^6, M/2^7.
    """
    read_histogram = Counter()
    keyhole_read_histogram = Counter()
    keyhole_sheet_patterns = Counter()
    zero_sheet_patterns = Counter()
    global_same = Counter()
    total = keyhole_total = zero_total = zero_keyhole = zero_reaches_one = 0
    for top in range(2**19, 2**20, 2**8):
        total += 1
        designated = (
            direct_record(top, 19, 12, contexts[(19, 12)]),
            direct_record(top // 2**6, 13, 8, contexts[(13, 8)]),
            direct_record(top // 2**7, 12, 7, contexts[(12, 7)]),
        )
        reads = sum(len(row["reads"]) for row in designated)
        sheets = tuple(row["sheet"] for row in designated)
        pattern = "/".join(sheets)
        keyhole = all(sheet in SHEETS for sheet in sheets)
        read_histogram[reads] += 1
        if keyhole:
            keyhole_total += 1
            keyhole_read_histogram[reads] += 1
            keyhole_sheet_patterns[pattern] += 1
        if reads:
            continue
        zero_total += 1
        if not keyhole:
            continue
        zero_keyhole += 1
        values = orbit(2 * top)
        if values[-1] != 1:
            continue
        zero_reaches_one += 1
        zero_sheet_patterns[pattern] += 1
        if len(set(sheets)) != 1 or sheets[0] not in {"plus", "twin"}:
            continue
        sheet = sheets[0]
        all_rows = []
        for a, k in RUNGS:
            all_rows.extend(
                direct_record(m, a, k, contexts[(a, k)])
                for m in values if m.bit_length() - 1 == a
            )
        if all_rows and all(
                row["sheet"] == sheet and not row["reads"] for row in all_rows):
            global_same[sheet] += 1
    return {
        "total": total,
        "designated_keyhole_total": keyhole_total,
        "designated_read_histogram": dict(sorted(read_histogram.items())),
        "designated_keyhole_read_histogram":
            dict(sorted(keyhole_read_histogram.items())),
        "designated_keyhole_sheet_patterns":
            dict(sorted(keyhole_sheet_patterns.items())),
        "zero_designated": zero_total,
        "zero_designated_keyhole": zero_keyhole,
        "zero_designated_keyhole_reaches_one": zero_reaches_one,
        "sheet_patterns": dict(sorted(zero_sheet_patterns.items())),
        "global_same_sheet_zero_read": dict(sorted(global_same.items())),
    }


def json_normalize(value):
    """Normalize integer mapping keys exactly as JSON serialization does."""
    return json.loads(json.dumps(value, sort_keys=True))


def verify_witness(name: str, payload, contexts, audit: Audit):
    values = orbit(payload["seed"])
    audit.check(f"{name} reaches one", values[-1], 1)
    audit.check(f"{name} step count", len(values) - 1, payload["steps"])
    audit.check(f"{name} peak", max(values), payload["peak"])
    replay = []
    for a, k in RUNGS:
        visits = [direct_record(m, a, k, contexts[(a, k)]) for m in values
                  if m.bit_length() - 1 == a]
        replay.append(visits)
    recorded = [block["visits"] for block in payload["all_visits"]]
    compact_replay = [[(r["m"], r["base"], r["sheet"], list(r["dips"]),
                        list(r["reads"])) for r in block] for block in replay]
    compact_recorded = [[(r["m"], r["base"], r["sheet"], r["dips"],
                          r["reads"]) for r in block] for block in recorded]
    audit.check(f"{name} all required-height visit rows",
                compact_replay, compact_recorded)


def explicit_certificate(m: int, a: int, k: int, contexts):
    ctx = contexts[(a, k)]
    d, powers, _plus, _twin, _inv2 = ctx
    row = direct_record(m, a, k, ctx)
    xhat = d * row["R"] % 2**a
    target = row["base"] if row["sheet"] == "plus" else -row["base"] % d
    exponent = powers.index(target)
    q_min = min(
        state for h, state in enumerate(row["states"])
        if h >= V and state & 1
    )
    dip_blocks = tuple(
        (h, (m >> (h - V)) % 2**(V + 1)) for h in row["dips"]
    )
    return (a, k, m, row["R"], xhat, row["base"], row["sheet"],
            exponent, q_min, row["dips"], row["reads"], dip_blocks)


def parse_csv(path: Path):
    with path.open(newline="") as handle:
        rows = list(csv.DictReader(handle))
    return [
        {
            "A": int(r["A"]), "K": int(r["K"]), "class": r["class"],
            "sheet": r["sheet"],
            "dips": [] if not r["dip_endpoints"] else
                    [int(x) for x in r["dip_endpoints"].split(";")],
            "reads": [] if not r["read_endpoints"] else
                     [int(x) for x in r["read_endpoints"].split(";")],
            "count": int(r["count"]),
        }
        for r in rows
    ]


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input-dir", type=Path, required=True)
    parser.add_argument("--output", type=Path,
                        default=Path(__file__).with_name("independent.json"))
    args = parser.parse_args()
    data = json.loads((args.input_dir / "census.json").read_text())
    audit = Audit()
    contexts = {r: context(*r) for r in RUNGS}
    independent_rows = []
    for (a, k), recorded in zip(RUNGS, data["rungs"], strict=True):
        category, patterns = full_rung(a, k, contexts[(a, k)])
        audit.check(f"({a},{k}) category by modular-form replay",
                    category, recorded["category"])
        audit.check(f"({a},{k}) full joint table by modular-form replay",
                    patterns, recorded["joint_patterns"])
        independent_rows.extend(
            [{"A": a, "K": k, **row} for row in patterns]
        )
    audit.check("CSV is exactly the JSON joint table",
                parse_csv(args.input_dir / "joint_patterns.csv"), independent_rows)
    sweep = independent_thread_sweep(contexts)
    fields = (
        "total", "designated_keyhole_total", "designated_read_histogram",
        "designated_keyhole_read_histogram",
        "designated_keyhole_sheet_patterns", "zero_designated",
        "zero_designated_keyhole", "zero_designated_keyhole_reaches_one",
        "sheet_patterns", "global_same_sheet_zero_read",
    )
    for field in fields:
        audit.check(f"thread sweep {field} by independent replay",
                    json_normalize(sweep[field]),
                    data["thread_sweep"][field])
    examples = data["thread_sweep"]["global_examples"]
    verify_witness("plus witness", examples["plus"], contexts, audit)
    verify_witness("twin witness", examples["twin"], contexts, audit)
    plus_certificate = [
        explicit_certificate(m, a, k, contexts)
        for a, k, m in (
            (19, 12, 545024), (13, 8, 8516),
            (12, 7, 4258), (12, 7, 4616),
        )
    ]
    audit.check("plus witness displayed coordinate certificates",
                plus_certificate, [
                    (19, 12, 545024, 20736, 475392, 3859, "plus",
                     347, 331, (), (), ()),
                    (13, 8, 8516, 324, 4156, 737, "plus",
                     19, 37, (), (), ()),
                    (12, 7, 4258, 162, 2058, 1760, "plus",
                     384, 75, (), (), ()),
                    (12, 7, 4616, 520, 1448, 461, "plus",
                     143, 27, (9,), (), ((9, 65),)),
                ])
    twin_certificate = [
        explicit_certificate(m, a, k, contexts)
        for a, k, m in (
            (19, 12, 786432), (13, 8, 12288), (12, 7, 6144),
        )
    ]
    audit.check("twin witness displayed coordinate certificates",
                twin_certificate, [
                    (19, 12, 786432, 262144, 262144, 2517, "twin",
                     18, 3057, (), (), ()),
                    (13, 8, 12288, 4096, 4096, 797, "twin",
                     12, 815, (), (), ()),
                    (12, 7, 6144, 2048, 2048, 1770, "twin",
                     11, 1877, (), (), ()),
                ])
    result = {"checks": audit.checks, "failures": audit.failures,
              "method": "closed modular form B_h=[b*2^(-h)]_D"}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    status = "PASS" if not audit.failures else "FAIL"
    print(f"INDEPENDENT MODULAR REPLAY: {status} checks={audit.checks} "
          f"failures={audit.failures if audit.failures else 'none'}")
    return 0 if not audit.failures else 1


if __name__ == "__main__":
    raise SystemExit(main())
