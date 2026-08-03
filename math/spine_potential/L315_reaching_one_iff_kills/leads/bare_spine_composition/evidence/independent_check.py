#!/usr/bin/env python3
"""Independent exact corroboration of the reconstruction and witness.

This file shares no imports with main.py.  It uses direct exhaustive grouping
at the first three nondegenerate imported rungs, a separately written
canonical-lift intersection, and direct rational/integer orbit arithmetic.
"""

from __future__ import annotations

import argparse
import ast
import json
from collections import Counter, defaultdict
from pathlib import Path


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
    p.add_argument("--output-dir", type=Path, default=Path(__file__).with_name("output") / "independent")
    p.add_argument("--height", type=int, default=19)
    return p.parse_args()


def spine(root: Path) -> list[tuple[int, int]]:
    path = root / (
        "math/spine_potential/L315_reaching_one_iff_kills/leads/"
        "keyhole_ladder_rigidity/evidence/main.py"
    )
    tree = ast.parse(path.read_text())
    for node in tree.body:
        if isinstance(node, ast.Assign) and any(
            isinstance(t, ast.Name) and t.id == "SPINE" for t in node.targets
        ):
            return [tuple(row) for row in ast.literal_eval(node.value)]
    raise RuntimeError("SPINE missing")


def d_of(rung: tuple[int, int]) -> int:
    return abs((1 << rung[0]) - 3 ** rung[1])


def observed(seed: int, rung: tuple[int, int]) -> int:
    modulus = 1 << rung[0]
    d = d_of(rung)
    return (d * (seed % modulus) % modulus) % d


def possible_top(readings: tuple[int, ...], rungs: list[tuple[int, int]]) -> set[int]:
    """Alternative formulation: top-rung lifts filtered by direct lower reads."""
    atop, _ = rungs[-1]
    mtop, dtop = 1 << atop, d_of(rungs[-1])
    qtop, stop = divmod(mtop, dtop)
    candidates = {
        ((readings[-1] + t * dtop) * pow(dtop, -1, mtop)) % mtop
        for t in range(qtop + (readings[-1] < stop))
    }
    return {
        seed
        for seed in candidates
        if all(
            observed(seed, rung) == reading
            for reading, rung in zip(readings[:-1], rungs[:-1])
        )
    }


def repeat(seed: int) -> tuple[list[int], int, int]:
    seen = {}
    bits = []
    x = seed
    for _ in range(100):
        if x in seen:
            return bits, seen[x], len(bits) - seen[x]
        seen[x] = len(bits)
        bit = x & 1
        bits.append(bit)
        x = (3 * x + 1) // 2 if bit else x // 2
    raise RuntimeError("no repeat")


def main() -> int:
    ns = parse_args()
    out = ns.output_dir.resolve()
    out.mkdir(parents=True, exist_ok=True)
    rungs = [r for r in spine((ns.root or default_root()).resolve()) if d_of(r) > 1 and r[0] <= ns.height]
    top = 1 << rungs[-1][0]
    groups: dict[tuple[int, ...], set[int]] = defaultdict(set)
    for seed in range(top):
        groups[tuple(observed(seed, rung) for rung in rungs)].add(seed)
    mismatch = 0
    hist = Counter()
    for readings, members in groups.items():
        alternative = possible_top(readings, rungs)
        mismatch += alternative != members
        hist[len(members)] += 1

    # Algebraic exceptional check: S is nonzero because odd D>1 cannot divide 2^A.
    exception_rows = []
    for rung in rungs:
        m, d = 1 << rung[0], d_of(rung)
        s = m % d
        exception_rows.append(
            {
                "rung": list(rung),
                "r(0)": observed(0, rung),
                "r(-1)": observed(-1, rung),
                "S": s,
                "separated": observed(0, rung) == 0 < s == observed(-1, rung),
            }
        )

    b6, p6, l6 = repeat(-6)
    b5, p5, l5 = repeat(-5)
    t6, t5 = b6[p6 : p6 + l6], b5[p5 : p5 + l5]
    witness = {
        "minus_6_tail": "".join(map(str, t6)),
        "minus_5_tail": "".join(map(str, t5)),
        "minus_6_H1": all(t6),
        "minus_5_H1": all(t5),
        "minus_6_DIV": 3 ** sum(t6) > 1 << l6,
        "minus_5_DIV": 3 ** sum(t5) > 1 << l5,
    }
    ok = (
        mismatch == 0
        and all(row["separated"] for row in exception_rows)
        and witness
        == {
            "minus_6_tail": "1",
            "minus_5_tail": "110",
            "minus_6_H1": True,
            "minus_5_H1": False,
            "minus_6_DIV": True,
            "minus_5_DIV": True,
        }
    )
    result = {
        "height": ns.height,
        "rungs": [list(r) for r in rungs],
        "direct_groups": len(groups),
        "mismatch_count": mismatch,
        "fiber_histogram_readings": dict(sorted(hist.items())),
        "exception_rows": exception_rows,
        "witness": witness,
        "status": "PASS" if ok else "FAIL",
    }
    path = out / "independent.json"
    path.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))
    print(f"artifact: {path}")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
