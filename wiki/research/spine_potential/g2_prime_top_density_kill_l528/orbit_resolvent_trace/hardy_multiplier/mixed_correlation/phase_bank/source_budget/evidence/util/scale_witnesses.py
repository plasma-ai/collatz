"""Full shallow-cut counterexamples and exact source-charge profiles."""

from budget_paths import require
from collections import Counter
from flint import fmpq
import scale_dissipation as p


def constant_profile(k):
    N = 8 * 4**k

    def q(r):
        return fmpq(N, N + 4**r)

    defect = q(k) - fmpq(3, 4) * q(k - 1)
    require(defect == fmpq(16, 99), "scale_witnesses: defect == fmpq(16, 99)")
    J = 2 * k + 4
    S = sum((q(r) for r in range(J)), fmpq(0))
    require(S == k + 2, "scale_witnesses: S == k + 2")
    tail = fmpq(4, 3) * N * fmpq(1, 4**J)
    require(tail == fmpq(1, 3 * N), "scale_witnesses: tail == fmpq(1, 3 * N)")
    return dict(
        k=k,
        N=N,
        r=k,
        w=str(q(k)),
        previous=str(q(k - 1)),
        defect=str(defect),
        required_pointwise_charge=str(2**k * defect),
        exact_partial_sum=str(S),
        J=J,
        remaining_sum_upper=str(tail),
    )


def check_completed_powers(k, odd=False):
    N = 8 * 4**k
    n = (2**N - 1) // 3 if odd else 2**N
    xs, starts = p.complete_case(n, N)
    require(N in starts, "scale_witnesses: N in starts")
    for h in range(1, N):
        counts = Counter((xs[t + h] - xs[t] for t in range(N - h)))
        require(max(counts.values()) == 1, "scale_witnesses: max(counts.values()) == 1")
    successor = [p.step(x) for x in xs[:N]]
    require(successor == xs[1 : N + 1], "scale_witnesses: successor == xs[1:N + 1]")
    require(
        all((successor[t] == 2 ** (N - 1 - t) for t in range(N))),
        "scale_witnesses: all((successor[t] == 2 ** (N - 1 - t) for t in range(N)))",
    )
    return dict(
        k=k,
        N=N,
        family="odd_completion" if odd else "powers",
        seed=str(n),
        full_shallow_cut=True,
        all_lags_have_no_repeats=True,
    )


def run(base):
    xs, starts = p.complete_case(2081751768559, 606)
    rows = p.run_source(
        "glide_full_shallow_cut",
        xs,
        starts,
        [508, 509, 511, 513],
        full_certificate=True,
    )
    for row in rows:
        require(
            row["cut_is_shallow_pd"] and row["full_history_certificate"],
            "scale_witnesses: row['cut_is_shallow_pd'] and row['full_history_certificate']",
        )
        require(
            row["rows"][3]["P1"] is False,
            "scale_witnesses: row['rows'][3]['P1'] is False",
        )
        eps = fmpq(row["height_allowance"])
        defect = fmpq(row["rows"][3]["defect"])
        require(eps < fmpq(1, 10**40), "scale_witnesses: eps < fmpq(1, 10 ** 40)")
        require(
            defect - fmpq(1, 8) > fmpq(1, 32),
            "scale_witnesses: defect - fmpq(1, 8) > fmpq(1, 32)",
        )
    profiles = [constant_profile(k) for k in range(1, 31)]
    completions = [
        check_completed_powers(k, odd) for k in [1, 2, 3] for odd in [False, True]
    ]
    source27 = next(
        (row for row in base if row["source"] == "source27" and row["N"] == 64)
    )
    require(
        source27["cut_is_shallow_pd"] and source27["full_history_certificate"],
        "scale_witnesses: source27['cut_is_shallow_pd'] and source27['full_history_certificate']",
    )
    require(
        fmpq(source27["height_allowance"]) < fmpq(1, 10**5),
        "scale_witnesses: fmpq(source27['height_allowance']) < fmpq(1, 10 ** 5)",
    )
    require(
        fmpq(source27["rows"][1]["defect"]) == fmpq(224, 1105),
        "scale_witnesses: fmpq(source27['rows'][1]['defect']) == fmpq(224, 1105)",
    )
    for row in base:
        J, N = (row["J"], row["N"])
        baseline = sum((fmpq(N, N + 4**r) for r in range(J)), fmpq(0))
        costs = sum((fmpq(x["w"]) for x in row["rows"][:J]), fmpq(0))
        for r in range(J):
            require(
                fmpq(row["rows"][r]["w"]) <= fmpq(N, N + 4**r),
                "scale_witnesses: fmpq(row['rows'][r]['w']) <= fmpq(N, N + 4 ** r)",
            )
        row["baseline_sum"] = str(baseline)
        row["full_correlation_credit"] = str(baseline - costs)
        row["infinite_scale_sum_upper"] = str(costs + fmpq(4, 3) * N * fmpq(1, 4**J))
        require(baseline - costs >= 0, "scale_witnesses: baseline - costs >= 0")
    return dict(
        shallow_counterexamples=rows,
        constant_profiles=profiles,
        completed_power_controls=completions,
        finite_budget_controls=[
            {
                k: row[k]
                for k in [
                    "source",
                    "N",
                    "J",
                    "sum",
                    "baseline_sum",
                    "full_correlation_credit",
                    "infinite_scale_sum_upper",
                ]
            }
            for row in base
        ],
    )
