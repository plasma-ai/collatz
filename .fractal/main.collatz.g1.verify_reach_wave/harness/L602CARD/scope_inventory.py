#!/usr/bin/env python3
"""Reproduce the actual query inventory behind L602's scope prose.

This is a coverage audit, not mathematical evidence.  It imports the frozen
drivers only to enumerate the loops they actually execute, then compares those
inventories with the card's literal "at every anchor" reproducibility note.
"""

from __future__ import annotations

import argparse
import importlib.util
import random
from pathlib import Path


def load(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot load {path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def reach_inventory(rc) -> tuple[int, int, int, int]:
    rng = random.Random(20260731)
    named = [
        ((1, 3), (4, 4), (1, 1), (1, 1)),
        ((1, 3), (2, 5), (1, 1), (2, 3)),
        ((1, 3), (7, 2), (1, 1), (3, 1)),
        ((1, 3), (4, 4), (0, 2), (1, 1)),
        ((1, 3), (2, 5), (0, 2), (2, 3)),
        ((1, 3), (7, 2), (0, 2), (3, 1)),
        ((1, 2, 4), (3, 4, 5), (1, 1, 1), (1, 2, 3)),
    ]
    schedules = list(named)
    for _ in range(400):
        k = rng.randint(1, 4)
        a = tuple(rng.randint(0, 4) for _ in range(k))
        if sum(a) == 0:
            a = tuple(x + 1 for x in a)
        c = tuple(rng.randint(0, 4) for _ in range(k))
        b = tuple(rng.randint(1, 6) for _ in range(k))
        e = tuple(rng.randint(1, 6) for _ in range(k))
        schedules.append((a, b, c, e))

    raw = lemma_a = lemma_b = lemma_c = 0
    for schedule in schedules:
        closed = rc.closed(schedule)
        anchors, depths, scores = rc.brute_anchor_data(schedule, 400)
        raw += len(scores)
        lemma_a += len(scores) - 1  # the driver's exact range
        keep = 3 * 400 // 5
        cut = rc.asymptotic_start(closed) * closed["K"]
        assert cut < keep - 4 * closed["K"]
        lemma_b += keep - cut
        pd, _clear = rc.brute_pd_and_clearance(anchors, depths, scores, keep)
        lemma_c += sum(i >= cut for i in pd)
    return raw, lemma_a, lemma_b, lemma_c


def k4_inventory(ak) -> tuple[int, int, int, int, int]:
    rng = random.Random(315)
    schedules = [
        ((1, 1, 2, 3), (1, 1, 1, 1), (0, 0, 2, 1), (1, 2, 1, 1)),
        ((1, 2, 4, 1), (2, 1, 1, 3), (1, 1, 1, 1), (1, 1, 2, 1)),
        ((2, 0, 1, 3), (1, 3, 2, 1), (0, 1, 0, 2), (2, 1, 1, 1)),
        ((1, 1, 1, 1), (1, 1, 1, 1), (0, 0, 0, 0), (1, 1, 1, 1)),
        ((3, 1, 0, 2), (1, 2, 3, 1), (2, 0, 1, 0), (1, 3, 1, 2)),
        ((0, 0, 1, 4), (2, 2, 1, 1), (3, 1, 0, 0), (1, 1, 1, 3)),
    ]
    while len(schedules) < 260:
        a = tuple(rng.randint(0, 3) for _ in range(4))
        if sum(a) == 0:
            continue
        b = tuple(rng.randint(1, 3) for _ in range(4))
        c = tuple(rng.randint(0, 3) for _ in range(4))
        e = tuple(rng.randint(1, 3) for _ in range(4))
        schedules.append((a, b, c, e))

    raw = lemma_b = lemma_c = skipped = 0
    for a, b, c, e in schedules:
        sd = ak.schedule_data(list(a), list(b), list(c), list(e))
        raw += len(ak.raw_anchors(sd, 140))
        n0 = ak.stable_n0(sd)
        if n0 + 12 > 80:
            skipped += 1
            continue
        lemma_b += 6 * 4  # n=n0+2,...,n0+7 and all four residues
        lemma_c += 4 * len(ak.lemma_b_set(sd))
    r1_schedules = len(range(0, 260, 13))
    return raw, lemma_b, lemma_c, r1_schedules, skipped


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", required=True, type=Path)
    args = parser.parse_args()
    rc = load(args.source / "reach_cell.py", "l602_reach_scope")
    ak = load(args.source / "audit_k4_reach.py", "l602_k4_scope")

    raw, la, lb, lc = reach_inventory(rc)
    kraw, kb, kc, kr1, skipped = k4_inventory(ak)
    print(f"reach_cell schedules=407 raw_anchors={raw}")
    print(f"reach_cell Lemma_A_queries={la}")
    print(f"reach_cell Lemma_B_late_anchor_queries={lb}")
    print(f"reach_cell Lemma_C_late_pd_queries={lc}")
    print("reach_cell raw_H1_DIV_schedule_probes=6")
    print(f"audit_k4 schedules=260 raw_anchors_counted={kraw}")
    print(f"audit_k4 Lemma_B_anchor_queries={kb}")
    print(f"audit_k4 Lemma_C_pd_anchor_queries={kc}")
    print(f"audit_k4 R1_schedule_probes={kr1} skipped_schedules={skipped}")
    # Literal every-anchor coverage for A-C/R would require each relevant
    # query inventory to equal the raw-anchor inventory.  It does not.
    scope_matches_literal = la == lb == lc == raw and kb == kc == kraw
    print(f"EVERY_ANCHOR_SCOPE_MATCHES_LITERAL={scope_matches_literal}")
    return 1 if scope_matches_literal else 0


if __name__ == "__main__":
    raise SystemExit(main())
