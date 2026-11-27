"""Zero-block identities and the first exact test of a phase-growth budget.

The reset test uses integers only. Its input is the full binomial root,
not a freely chosen residue, and its cost uses the whole finite word.
"""

import json, math
from util.arithmetic import OUT, need
from util.resonant_returns import F, evolve, tq


def reset(J):
    # beta=(10*3^J+32)/(17*3^J). While a ternary denominator remains,
    # an odd step removes one factor three. Afterwards beta=p/17.
    power = 3**J
    p = 10 * power + 32
    A = 0
    N = 0
    excess = 1
    w = ""
    while True:
        crossed = (p + 17 <= 32 * excess) if power == 1 else False
        if crossed:
            break
        need(N < 100000, "reset termination cap")
        e = p & 1
        w += str(e)
        if power > 1:
            if e:
                power //= 3
                p = (p + 17 * power) // 2
                A += 1
            else:
                p //= 2
        else:
            if e:
                p = (3 * p + 17) // 2
                A += 1
                excess *= 3
            else:
                p //= 2
        N += 1
    need(A >= J, "crossing a positive root requires final J<=0")
    # The proposed 1/32 bit tax per input odd step is exactly this test.
    margin = 32 * N - A
    passes = margin >= 0 and (1 << margin) >= 3 ** (32 * A)
    return dict(
        J=J,
        length=N,
        input_ones=A,
        final_J=J - A,
        root_numerator=str(p),
        excess_power=str(excess),
        passes_tax=passes,
        tax_per_odd=N / A - math.log2(3),
        W=w,
    )


def main():
    # Check both descriptions against actual one-step pole arithmetic.
    for J in (0, 9, 17, 81):
        for N in (8, 16, 40, 168, 176):
            a = F(17, 32) * F(3) ** J
            beta = -1 + 1 / a
            q = -1 - (2**N - 1) / a
            c = F(-1)
            jj = J
            z = beta
            v = q
            W = ""
            for _ in range(N):
                jj, c, e = evolve(jj, c, 0)
                need(
                    e == str(z.numerator & 1) == str(v.numerator & 1),
                    "both literal input shadows",
                )
                z = tq(z)
                v = tq(v)
                W += e
            need(
                c == v == z - 1 / (F(17, 32) * F(3) ** jj),
                "complete zero-block endpoint",
            )
            need(q.denominator % 17 != 0, "17 cancellation for N divisible by eight")
    beta = -1 + F(32, 17 * 3**81)
    w = ""
    z = beta
    for _ in range(168):
        w += str(z.numerator & 1)
        z = tq(z)
    need(z == F(15, 17) and w.count("1") == 81, "canonical 81-root normalization")
    w += str(z.numerator & 1)
    z = tq(z)
    need(z == F(31, 17), "cycle entrance")
    cyc = ""
    start = z
    for _ in range(31):
        cyc += str(z.numerator & 1)
        z = tq(z)
    need(z == start and cyc.count("1") == 18, "positive root cycle and cost")
    rows = [reset(113 + 5 * k) for k in range(257)]
    # Replay selected resets via fractions, independent of the fast recurrence.
    for k in (0, 1, 2, 4, 8, 16, 32, 64, 128, 256):
        r = rows[k]
        c = F(10, 17)
        J = r["J"]
        for e in r["W"]:
            need(c > -1, "first cone crossing")
            J, c, ee = evolve(J, c, 0)
            need(ee == e, "literal reset word")
        need(c <= -1 and J == r["final_J"], "terminal reset crossing")
    failed = [
        {k: v for k, v in r.items() if k != "W"} for r in rows if not r["passes_tax"]
    ]
    need(len(rows) == 257 and not failed, "all 257 specified binomial reset tests")
    least = min(rows, key=lambda r: F(r["length"], r["input_ones"]))
    need(
        (least["J"], least["length"], least["input_ones"]) == (458, 840, 458),
        "exact minimum reset-length ratio in the stated grid",
    )
    coarse = []
    for J in (17, 81, 113, 458):
        D = 17 * 3**J
        R = (D + 32).bit_length()
        N = R - 5
        c = F(2**R - D - 32, D)
        jj = J
        initial = c
        need(0 < c < 1, "coarse positive cone")
        for _ in range(N):
            need(c > -1, "first coarse crossing")
            jj, c, e = evolve(jj, c, 0)
            need(e == "1", "coarse all-one input")
        need(c == -1 and jj == J - N, "exact coarse expanding return")
        x = 2**R - 1
        y = 2**N * (D - 1)
        need(F(y + 1) == F(17, 32) * 3**J * (x - initial), "ordinary local pair")
        need(F(3, 2) ** N > 1, "coarse reset expands")
        coarse.append(
            dict(
                J=J,
                R=R,
                N=N,
                initial_pole=str(initial),
                final_J=jj,
                source=str(x),
                companion=str(y),
            )
        )
    # A potential log2(P)-J/32 strictly decreases on both named cycles.
    need(3**56 < 2**89, "negative eleven-cycle potential decrement")
    need(3**64 < 2**229, "positive seven-cycle potential decrement")
    res = dict(
        zero_root_81_word=w,
        root_cycle=cyc,
        root_cycle_multiplier="3^18/2^31",
        proposed_tax="2^(32*N-A) >= 3^(32*A)",
        tested_progression="J=113+5k, 0<=k<=256",
        failures=failed,
        minimum_tax_per_odd={k: v for k, v in least.items() if k != "W"},
        coarse_counterexamples=coarse,
        rows=rows,
    )
    (OUT / "zero_budget.json").write_text(json.dumps(res, indent=2) + "\n")
    print(
        json.dumps(
            {
                k: v
                for k, v in res.items()
                if k not in ("rows", "zero_root_81_word", "coarse_counterexamples")
            },
            sort_keys=True,
        )
    )
    print("coarse expanding resets:", [(r["J"], r["N"], r["final_J"]) for r in coarse])


if __name__ == "__main__":
    main()
