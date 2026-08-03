"""D3: designated-state and every-actual-visit quantifiers."""

from __future__ import annotations

from common import BASE_RUNGS, KEYHOLE, QHI, QLO, orbit, q_state, state_record

HEIGHT_RUNG = {A: (A, K) for A, K in BASE_RUNGS}


def run(d2: dict[str, object]) -> dict[str, object]:
    ctxs = d2["_contexts"]
    cells = d2["_cells"]
    admissible = set(d2["_admissible_sets"][0])
    zero_designated = set(d2["_zero_sets"][0])
    assert len(admissible) == 100 and len(zero_designated) == 92

    zero_all: set[int] = set()
    all_visit_records: dict[int, list[tuple[int, str, tuple[int, ...]]]] = {}
    step_counts: dict[int, int] = {}
    for q in sorted(admissible):
        values = orbit(q << 9)  # N=2M, M=q*2^8.
        step_counts[q] = len(values) - 1
        records = []
        total_reads = 0
        for n in values[:-1]:
            A = n.bit_length() - 1
            if A not in HEIGHT_RUNG:
                continue
            rung = HEIGHT_RUNG[A]
            rec = state_record(n, ctxs[rung])
            total_reads += len(rec["reads"])
            records.append((n, str(rec["sheet"]), tuple(rec["reads"])))
        all_visit_records[q] = records
        if total_reads == 0:
            zero_all.add(q)
    assert len(zero_all) == 83
    assert zero_all < zero_designated
    quantifier_delta = tuple(sorted(zero_designated - zero_all))
    assert len(quantifier_delta) == 9
    # Planted designated-only mutation returns 92 and is therefore killed by
    # the independent all-visits expected value 83.
    assert len(zero_designated) != len(zero_all)

    witnesses = {}
    for q, seed, wanted_sheet, wanted_steps in (
        (2129, 1090048, "plus", 90),
        (3072, 3 * (1 << 19), "twin", 24),
    ):
        assert seed == q << 9 and q in zero_all
        records = all_visit_records[q]
        assert records and all(sheet == wanted_sheet and not reads
                               for _n, sheet, reads in records)
        assert step_counts[q] == wanted_steps
        designated = [q_state(q, ctxs[r]) for r in BASE_RUNGS]
        assert all(rec["sheet"] == wanted_sheet and not rec["reads"]
                   for rec in designated)
        witnesses[str(q)] = {
            "seed": seed,
            "sheet": wanted_sheet,
            "steps": wanted_steps,
            "required_height_visits": len(records),
            "states": tuple(n for n, _s, _r in records),
        }

    # Family identity and the nonunit power-of-two corner.
    assert {q << 9 for q in range(QLO, QHI)} == \
        set(range(1 << 20, 1 << 21, 1 << 9))
    corner = [cells[(2048, r)] for r in BASE_RUNGS]
    assert all(rec["base"] == 0 and rec["sheet"] == "nonunit"
               and not rec["reads"] for rec in corner)

    result = {
        "family_threads": 2048,
        "keyhole_admissible": len(admissible),
        "zero_designated": len(zero_designated),
        "zero_all_visits": len(zero_all),
        "quantifier_delta_q": quantifier_delta,
        "joint_nonzero_rows": d2["joint_nonzero_rows"],
        "witnesses": witnesses,
        "corner_2048_nonunit": True,
    }
    print("D3 PASS", result)
    result["_zero_all"] = zero_all
    return result


if __name__ == "__main__":
    from d2_depth import run as run_d2
    run(run_d2())
