"""First test of positivity-based exclusion of the short integer-root direction."""

from checks import require
import json
import random
from pathlib import Path
from two_free import Q, fmpq_mat, fmpz_mat, logq, matmul, r

HERE = Path(__file__).resolve().parents[1] / "output"
import minima


def study(record, family):
    K = [[int(x) for x in row] for row in record["saturated_kernel"]]
    P = [[int(x) for x in row] for row in record["original_image"]]
    inverse = fmpq_mat(P).inv()
    inv = [[inverse[i, j] for j in range(2)] for i in range(2)]
    D = int(record["image_clearing"])
    weights = [Q(x) for x in record["weights"]]
    T = [[D * w * x for x in row] for w, row in zip(weights, matmul(K, inv))]
    candidates = [Q(1)] + [a / b for a, b in T if b and a / b >= 1]
    k, point = min(((sum((abs(a - b * x) for a, b in T)), x) for x in candidates))
    area = minima.area(T)
    H = r.v2(int(fmpz_mat(P).det()))
    gain = (H + logq(area)) / 2 - 1
    margin = logq(k) - H + gain
    exact_cone_separation = area * k * k > 4 * (1 << H)
    require(
        exact_cone_separation == (margin > 0), "exact_cone_separation == (margin > 0)"
    )
    require(area * k <= 4, "area * k <= 4")
    result = dict(
        family=family,
        m=record["m"],
        N=record["N"],
        H=H,
        pin_minimum=str(k),
        minimizing_real_root=str(point),
        area=str(area),
        first_minimum_gain_bound=gain,
        root_exclusion_margin=margin,
        root_cone_excluded=exact_cone_separation,
        metric=[[str(x) for x in row] for row in T],
    )
    print(
        "cone",
        family,
        record["m"],
        record["N"],
        "H",
        H,
        "minimum gain",
        round(gain, 3),
        "root separation",
        round(margin, 3),
        "minimizer",
        point,
        flush=True,
    )
    return result


def main():
    rng = random.Random(527)
    for _ in range(40):
        T = [[Q(1), Q(0)], [Q(0), Q(1)]]
        T += [
            [Q(rng.randrange(-10, 11), rng.randrange(1, 9)) for _ in range(2)]
            for _ in range(5)
        ]
        candidates = [Q(1)] + [a / b for a, b in T if b and a / b >= 1]
        k = min((sum((abs(a - b * x) for a, b in T)) for x in candidates))
        require(minima.area(T) * k <= 4, "minima.area(T) * k <= 4")
    small = [[Q(1, 4), Q(0)], [Q(0), Q(1, 4)]]
    require(minima.area(small) * Q(1, 2) == 16, "minima.area(small) * Q(1, 2) == 16")
    output = []
    for name in ("two_free", "nonrecurrent"):
        for record in json.loads((HERE / f"{name}.json").read_text()):
            output.append(study(record, name))
            (HERE / "root_cone.json").write_text(json.dumps(output))


if __name__ == "__main__":
    main()
