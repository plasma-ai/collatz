"""Independently replay the finite bank potential and the positive cycle.

The asset is a proposed potential, not cached success. Every edge inequality
in the declared finite box is recomputed with integer upper weights.
"""
import bisect
import json
import math
from pathlib import Path

from checks import require


def main():
    assets = Path(__file__).resolve().parents[1] / "assets"
    steps = json.loads((assets / "positive_cycle.json").read_text())["steps"]
    require(len(steps) == 7, "seven cycle edges")
    require(steps[0]["m"] == steps[-1]["n"] == 1, "cycle based at one")
    for i, edge in enumerate(steps):
        m, n, d, k, c = (edge[key] for key in ("m", "n", "D", "K", "C"))
        require((n << k) == 3 ** d * m + c, f"cycle identity {i}")
        require(d >= 10 and k >= 10, f"cycle separation {i}")
        require(all(x > 0 and math.gcd(x, 6) == 1 for x in (m, n, c)),
                f"positive primitive cycle data {i}")
        require(n == steps[(i + 1) % len(steps)]["m"], f"cycle join {i}")
    total_k = sum(edge["K"] for edge in steps)
    total_d = sum(edge["D"] for edge in steps)
    product_c = math.prod(edge["C"] for edge in steps)
    require((total_k, total_d) == (485, 306), "cycle total clocks")
    require((1 << (99 * total_k)) > (product_c ** 100 << (880 * len(steps))),
            "exact cycle mean strictly exceeds 8.8")

    data = json.loads((assets / "finite_potential.json").read_text())
    bound, h, max_k, rate = (data[key] for key in ("bound", "h", "max_k", "rate"))
    require((bound, h, max_k, rate) == (511, 2, 128, 1000),
            "declared potential range and slope")
    banks = [m for m in range(1, bound + 1) if math.gcd(m, 6) == 1]
    require(data["banks"] == banks and len(banks) == 171, "complete finite bank set")
    f = data["f"]
    require(len(f) == len(banks) and all(type(x) is int and x >= 0 for x in f),
            "finite nonnegative integer potential")
    require(f[0] == 0, "no source-one potential charge")
    powers = [1]
    while powers[-1] <= bound << max_k:
        powers.append(3 * powers[-1])
    checked = 0
    least_slack = None
    for i, m in enumerate(banks):
        for j, n in enumerate(banks):
            pair_slack = None
            for k in range(h, max_k + 1):
                y = n << k
                d = bisect.bisect_right(powers, (y - 1) // m) - 1
                if d < h:
                    continue
                c = y - powers[d] * m
                # At fixed m,n,K the largest admissible D minimizes C,
                # hence maximizes this upper bound on the edge loss.
                require(c > 0 and math.gcd(c, 6) == 1, "primitive graph coefficient")
                upper = 99 * k - 100 * (c.bit_length() - 1)
                slack = rate + f[i] - f[j] - upper
                pair_slack = slack if pair_slack is None else min(pair_slack, slack)
                checked += 1
            require(pair_slack is not None and pair_slack >= 0,
                    f"potential inequality for all K from {m} to {n}")
            least_slack = pair_slack if least_slack is None else min(least_slack, pair_slack)
    require(checked > 0, "nonempty full edge replay")
    print(json.dumps(dict(banks=len(banks), bank_bound=bound, h=h, max_k=max_k,
                          slope=rate / 100, tested_maximal_D_edges=checked,
                          least_integer_slack=least_slack)), flush=True)


if __name__ == "__main__":
    main()
