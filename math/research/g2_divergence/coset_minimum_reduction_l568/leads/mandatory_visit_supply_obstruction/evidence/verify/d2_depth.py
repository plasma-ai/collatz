"""D2: automaton gap count, closed-form reads, and CRT-side depth census."""

from __future__ import annotations

from collections import Counter

from common import (ALL_RUNGS, BASE_RUNGS, EXTENSION_RUNGS, KEYHOLE, QHI,
                    QLO, V, contexts, direct_tape_endpoints, gap_at_most_v,
                    local_classes, predicted_tape_endpoints, q_state,
                    state_record)


def automaton_gap_count(v: int = V) -> int:
    """Count qualifying 12-bit heads without enumerating heads.

    The top bit is fixed to one.  State ``z`` records zeros since the most
    recent set bit while another set bit remains legal; ``tail`` means at least
    ``v`` zeros have occurred, after which only zeros are legal because any
    later one would make a forbidden gap.
    """
    states: dict[object, int] = {0: 1}
    for _ in range(11):
        nxt: Counter = Counter()
        for state, count in states.items():
            if state == "tail":
                nxt["tail"] += count
                continue
            z = int(state)
            nxt[0] += count  # choose a one; its gap is z+1 <= v
            nxt[z + 1 if z + 1 < v else "tail"] += count
        states = dict(nxt)
    return sum(states.values())


def full_joint_row_count(ctxs) -> tuple[int, dict[tuple[int, int], int]]:
    """Recount the advertised 296 nonzero joint rows from all small windows."""
    by_rung: dict[tuple[int, int], int] = {}
    for rung in BASE_RUNGS:
        ctx = ctxs[rung]
        patterns: Counter = Counter()
        for R in range(1 << ctx.A):
            rec = state_record((1 << ctx.A) + R, ctx)
            if rec["sheet"] not in KEYHOLE:
                continue
            for label in local_classes(int(rec["m"]), ctx.A):
                patterns[(label, rec["sheet"], rec["dips"], rec["reads"])] += 1
        by_rung[rung] = len(patterns)
    return sum(by_rung.values()), by_rung


def run() -> dict[str, object]:
    ctxs = contexts()
    factor_certificates = {str(r): ctxs[r].factor_certificate()
                           for r in ALL_RUNGS}
    assert all(c["D"] == c["multiply_back"]
               for c in factor_certificates.values())

    inequality = {r: 127 * ctxs[r].D >= (1 << r[0]) for r in ALL_RUNGS}
    assert all(inequality.values()), inequality

    eligibility_mismatches = []
    for rung in ALL_RUNGS:
        ctx = ctxs[rung]
        for q in range(QLO, QHI):
            m = q << (ctx.A - 11)
            left = direct_tape_endpoints(m, ctx.A)
            right = predicted_tape_endpoints(q, ctx.A)
            if left != right:
                eligibility_mismatches.append((q, rung, left, right))
    assert not eligibility_mismatches, eligibility_mismatches[:2]

    gap_set = {q for q in range(QLO, QHI) if gap_at_most_v(q)}
    scan_count = len(gap_set)
    dp_count = automaton_gap_count()
    mutation_dp_count = automaton_gap_count(V - 1)
    assert scan_count == dp_count == 1968
    assert mutation_dp_count != 1968

    pure_runs = tuple((1 << 12) - (1 << (12 - t)) for t in range(2, 13))
    assert pure_runs == (3072, 3584, 3840, 3968, 4032, 4064,
                         4080, 4088, 4092, 4094, 4095)
    assert set(pure_runs) <= gap_set

    cells: dict[tuple[int, tuple[int, int]], dict[str, object]] = {}
    for rung in ALL_RUNGS:
        for q in range(QLO, QHI):
            cells[(q, rung)] = q_state(q, ctxs[rung])
    assert len(cells) == 2048 * 6

    bad_gap = [(q, r, cells[(q, r)]["reads"])
               for q in gap_set for r in ALL_RUNGS
               if cells[(q, r)]["reads"]]
    assert not bad_gap, bad_gap[:3]
    # Gap<=7 is an intentionally false widening: it includes actual readers.
    widened = {q for q in range(QLO, QHI) if gap_at_most_v(q, V + 1)}
    widened_readers = [(q, r) for q in widened - gap_set for r in ALL_RUNGS
                       if cells[(q, r)]["reads"]]
    assert widened_readers, "gap-bound mutation had no failing input"

    families = (
        BASE_RUNGS,
        (EXTENSION_RUNGS[0],) + BASE_RUNGS,
        (EXTENSION_RUNGS[1], EXTENSION_RUNGS[0]) + BASE_RUNGS,
        (EXTENSION_RUNGS[2], EXTENSION_RUNGS[1], EXTENSION_RUNGS[0])
        + BASE_RUNGS,
    )
    depth_rows = []
    admissible_sets = []
    zero_sets = []
    for family in families:
        admissible = {q for q in range(QLO, QHI)
                      if all(cells[(q, r)]["sheet"] in KEYHOLE
                             for r in family)}
        zero = {q for q in admissible
                if all(not cells[(q, r)]["reads"] for r in family)}
        ambient_zero = {q for q in range(QLO, QHI)
                        if all(not cells[(q, r)]["reads"] for r in family)}
        admissible_sets.append(admissible)
        zero_sets.append(zero)
        depth_rows.append({
            "depth": len(family),
            "keyhole": len(admissible),
            "zero_admissible": len(zero),
            "reading_threads": 2048 - len(ambient_zero),
            "ambient_zero": len(ambient_zero),
        })
    assert [(x["keyhole"], x["zero_admissible"], x["reading_threads"],
             x["ambient_zero"]) for x in depth_rows] == [
        (100, 92, 75, 1973), (37, 33, 79, 1969),
        (4, 4, 80, 1968), (2, 2, 80, 1968),
    ]
    assert zero_sets[-1] == {3072, 3584}
    assert 92 * 37 > 33 * 100  # 92/100 > 33/37: the density dips.

    q3072 = {r: cells[(3072, r)] for r in ALL_RUNGS}
    assert q3072[(46, 29)]["sheet"] == "merged"
    assert all(x["sheet"] in {"twin", "merged"} and not x["reads"]
               for x in q3072.values())
    for rung, rec in q3072.items():
        A = rung[0]
        m = int(rec["m"])
        assert ((m >> (A - 1 - V)) & 127) == 64
        assert ((m >> (A - V)) & 127) == 96
        B = int(rec["base"]) * ctxs[rung].inv_powers[A - 1] % ctxs[rung].D
        assert B == ctxs[rung].D - 1 and B % 2 == 0

    joint_total, joint_by_rung = full_joint_row_count(ctxs)
    assert joint_total == 296, (joint_total, joint_by_rung)

    result = {
        "factor_certificates": factor_certificates,
        "inequality": inequality,
        "eligibility_cells": 2048 * 6,
        "eligibility_mismatches": len(eligibility_mismatches),
        "gap_scan_count": scan_count,
        "gap_dp_count": dp_count,
        "gap5_mutation_count": mutation_dp_count,
        "gap7_mutation_readers": len(widened_readers),
        "pure_runs": pure_runs,
        "depth_rows": depth_rows,
        "depth6_survivors": tuple(sorted(zero_sets[-1])),
        "joint_nonzero_rows": joint_total,
        "joint_rows_by_rung": joint_by_rung,
    }
    print("D2 PASS", result)
    # Internal objects let D3 reuse this independently computed table without a
    # second sheet calculation; run_all removes them from JSON output.
    result["_contexts"] = ctxs
    result["_cells"] = cells
    result["_admissible_sets"] = admissible_sets
    result["_zero_sets"] = zero_sets
    return result


if __name__ == "__main__":
    run()
