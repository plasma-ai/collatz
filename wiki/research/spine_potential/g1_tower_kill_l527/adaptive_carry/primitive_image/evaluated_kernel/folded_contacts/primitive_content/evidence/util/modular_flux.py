"""Exact interval-sum obstruction to retaining the selected modulus."""

from checks import require
import json
import math
from pathlib import Path
from two_free import r

HERE = Path(__file__).resolve().parents[1] / "output"


def main():
    record = next(
        (
            row
            for row in json.loads((HERE / "nonrecurrent.json").read_text())
            if (row["m"], row["N"]) == (2, 6)
        )
    )
    s, t = record["starts"]
    require((s, t) == (3, 39), "(s, t) == (3, 39)")
    ds = record["depths"]
    a, S = r.series(ds, 0, len(ds) - 1)
    C = [sum((a[k - i] for k in range(s, t))) for i in range(3)]
    require(C[1] - C[0] == a[s - 1] - a[t - 1], "C[1] - C[0] == a[s - 1] - a[t - 1]")
    require(C[2] - C[1] == a[s - 2] - a[t - 2], "C[2] - C[1] == a[s - 2] - a[t - 2]")
    gap = ds[t - 1] - ds[s - 1]
    require(gap == 738, "gap == 738")
    require(
        record["coefficient_minor_divisor"] == record["mixed_minor_divisor"] == "133",
        "record['coefficient_minor_divisor'] == record['mixed_minor_divisor'] == '133'",
    )
    G = int(record["smith2_away6"])
    require(
        G == (3**738 - 2**738) // 133 and math.gcd(G, 665) == 5,
        "G == (3 ** 738 - 2 ** 738) // 133 and math.gcd(G, 665) == 5",
    )
    remainders = {}
    for prime in (5, 7, 19):
        remainders[prime] = [int(x.p) * pow(int(x.q), -1, prime) % prime for x in C]
    require(
        remainders[7] == remainders[19] == [0, 0, 0],
        "remainders[7] == remainders[19] == [0, 0, 0]",
    )
    require(any(remainders[5]), "any(remainders[5])")
    result = dict(
        starts=[s, t],
        depth_gap=gap,
        raw_contact_residues=remainders,
        selected_modulus=665,
        removed_modulus_factor=133,
        maximal_content_formula="(3^738-2^738)/133",
        retained_modulus_factor=5,
    )
    (HERE / "modular_flux.json").write_text(json.dumps(result))
    print(result, flush=True)


if __name__ == "__main__":
    main()
