"""First test of a coefficient-divisibility lower bound on the short direction."""

from checks import require
import itertools
import json
import math
from pathlib import Path
from two_free import Q, ctx, fmpz_mat, logq, matmul, r

ctx.threads = 1
HERE = Path(__file__).resolve().parents[1] / "output"
import minima


def study(record):
    K = [[int(x) for x in row] for row in record["saturated_kernel"]]
    V = record["smith_right"]
    P = [[int(x) for x in row] for row in record["original_image"]]
    D = int(record["image_clearing"])
    G = int(record["smith2_away6"])
    index = G // int(record["smith1_away6"])
    L = [[V[0][0] * index, V[0][1]], [V[1][0] * index, V[1][1]]]
    coefficients = matmul(K, L)
    weights = [Q(x) for x in record["weights"]]
    scale = Q(D, G)
    T = [[scale * w * x for x in row] for row, w in zip(coefficients, weights)]
    require(
        all(
            (
                int(fmpz_mat([a, b]).det())
                for a, b in itertools.combinations(coefficients, 2)
            )
        ),
        "all((int(fmpz_mat([a, b]).det()) for a, b in itertools.combinations(coefficients, 2)))",
    )
    individual = [scale * w * math.gcd(*row) for w, row in zip(weights, coefficients)]
    lower = sum(individual) - max(individual)
    area = minima.area(T)
    H = r.v2(int(fmpz_mat(P).det()))
    require(math.gcd(*P[0]) % 2 == 1, "math.gcd(*P[0]) % 2 == 1")
    source = r.fast_source(record["depths"], H + 20)
    require(
        all(((P[0][j] * source + P[1][j]) % (1 << H) == 0 for j in range(2))),
        "all(((P[0][j] * source + P[1][j]) % (1 << H) == 0 for j in range(2)))",
    )
    gain_bound = H + logq(area * lower) - 3
    exact = minima.certified_minima([[x / (1 << H) for x in row] for row in T])
    result = dict(
        m=record["m"],
        N=record["N"],
        H=H,
        lower=str(lower),
        area=str(area),
        divisibility_gain_bound=gain_bound,
        shortest_gain=exact["gain1"],
        independent_gain=exact["gain2"],
        first_minimum_shortfall=H - exact["gain1"] - logq(lower),
        coordinate_divisors=list(map(str, individual)),
        exact_minima=exact,
    )
    print(
        "divisibility",
        record["m"],
        record["N"],
        "H",
        H,
        "certified bound",
        round(gain_bound, 3),
        "actual minima gains",
        round(exact["gain1"], 3),
        round(exact["gain2"], 3),
        "lower-bound shortfall",
        round(result["first_minimum_shortfall"], 3),
        flush=True,
    )
    return result


def main():
    output = []
    for record in json.loads((HERE / "two_free.json").read_text()):
        if record["starts"][-1] <= 125:
            output.append(study(record))
            (HERE / "divisibility.json").write_text(json.dumps(output))


if __name__ == "__main__":
    main()
