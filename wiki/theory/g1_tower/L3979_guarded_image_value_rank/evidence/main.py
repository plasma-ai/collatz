"""Check finite original-source images accompanying L3979.

Default checks six exact contact images and 24 retained witnesses at four
precisions, four quadratic relation-height certificates, the integer-seven
control, and four rank-two-value examples at sqrt(73). It also checks the
source splitting identities, rapid affine calibration and actual signed
cycles. Arithmetic is exact (python-flint and Python integers); stored floats
are diagnostic only. Literal parity letters independently supply the source.
Runtime: under two minutes. --quick uses only the first precision per image.
These finite checks do not prove the written value-rank theorem or L527.
Run from the repository root:
uv run --no-sync python wiki/theory/g1_tower/L3979_guarded_image_value_rank/evidence/main.py
All obligations remain active under python -O; products go to output/.
"""

from __future__ import annotations

import json
import math
import sys
from pathlib import Path

from flint import fmpq_mat, fmpz_mat

from tools import evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "util"))
import identity_checks
import image_lattice as im
from literal import evaluate, literal_source


def verify_polynomial(record, sources, normals=()):
    """Recheck full content, membership, guard, source order and norm."""
    c = list(map(int, record["coefficients"]))
    im.check(math.gcd(*c) == 1, "full coefficient gcd")
    im.check(all(im.dot(c, row) == 0 for row in normals), "original image equations")
    im.check(im.modular_guard(c), "no root modulo three")
    im.check(max(j for j, x in enumerate(c) if x) == record["degree"], "degree")
    norm = sum(map(abs, c))
    im.check(norm == int(record["norm"]), "exact integer coefficient norm")
    for bits, xi in sources.items():
        value = evaluate(c, xi, 1 << bits)
        im.check(value != 0, "source valuation resolved")
        im.check(
            (value & -value).bit_length() - 1 == record["H"],
            "literal exact source order",
        )
    im.check(
        (norm < (1 << record["H"])) == record["positive_gain_exact"],
        "integer gain sign",
    )
    return c


def relation_bound(profile):
    """Inverse-coordinate certificate, without a shortest-vector premise."""
    v = profile["target"]
    basis = [[int(x) for x in row] for row in profile["lll_basis"]]
    xi = literal_source(v + 257)
    im.check(
        all(evaluate(row, xi, 1 << v) == 0 for row in basis),
        "relation lattice membership",
    )
    im.check(abs(int(fmpz_mat(basis).det())) == 1 << v, "full relation lattice index")
    inv = fmpq_mat(basis).inv()
    product = fmpq_mat(basis) * inv
    im.check(
        all(product[i, j] == int(i == j) for i in range(3) for j in range(3)),
        "inverse identity",
    )
    bound = max(abs(inv[i, j]) for i in range(3) for j in range(3))
    a, b = int(bound.p), int(bound.q)
    h = b.bit_length() - a.bit_length()
    while (1 << h) * a >= b:
        h -= 1
    while (1 << (h + 1)) * a < b:
        h += 1
    im.check((1 << h) * a < b, "strict inverse-norm certificate")
    return h


def sqrt73(bits):
    """Lift 2y^2+y-9=0, x=1+4y, with odd derivative."""
    y, precision = 1, 1
    while precision < bits:
        precision = min(2 * precision, bits)
        modulus = 1 << precision
        y = (y - (2 * y * y + y - 9) * pow(4 * y + 1, -1, modulus)) % modulus
    x = (1 + 4 * y) % (1 << bits)
    im.check(
        (x * x - 73) % (1 << bits) == 0 and x % 4 == 1, "quadratic root and branch"
    )
    return x


def main():
    """Run every retained finite obligation; stop on a failed check."""
    args = evidence_parser(__doc__).parse_args()
    sources = {bits: literal_source(bits) for bits in (12288, 12545)}
    im.check(
        sources[12545] % (1 << 12288) == sources[12288], "literal cutoff agreement"
    )
    total, bounds = 0, []
    pairs = ((2, 2), (2, 3), (3, 2), (3, 3), (4, 3), (4, 4))
    for degree, free in pairs:
        data = json.loads(
            (HERE / "assets" / f"growing_image_d{degree}r{free}.json").read_text()
        )
        basis, rebuilt = im.image(degree, 2, free)
        normals = [[int(x) for x in row] for row in data["integer_normals"]]
        im.check(
            data["integer_normals"] == rebuilt["integer_normals"],
            "rebuilt original image",
        )
        im.check(
            data["saturated_basis"] == [[str(x) for x in row] for row in basis],
            "exact saturation",
        )
        im.check(
            [p["target"] for p in data["profiles"]] == [1199, 2398, 4796, 9592],
            "precision coverage",
        )
        profiles = data["profiles"][:1] if args.quick else data["profiles"]
        for profile in profiles:
            record = profile["best"]
            c = verify_polynomial(record, sources, normals)
            lattice = [[int(x) for x in row] for row in profile["lll_basis"]]
            for row in lattice:
                im.check(
                    all(im.dot(row, normal) == 0 for normal in normals),
                    "basis image membership",
                )
                im.check(
                    evaluate(row, sources[12545], 1 << profile["target"]) == 0,
                    "basis source congruence",
                )
            raw = [
                sum(w * row[j] for w, row in zip(record["weights"], lattice))
                for j in range(degree + 1)
            ]
            content = math.gcd(*raw)
            im.check(
                content == int(record["full_content"]),
                "selected combination full content",
            )
            im.check(
                raw == [content * x for x in c] or raw == [-content * x for x in c],
                "selected lattice combination",
            )
            im.check(record["positive_gain_exact"], "positive finite witness")
            if (degree, free) == (2, 3):
                bounds.append(relation_bound(profile))
            total += 1
    im.check(total == (6 if args.quick else 24), "finite image coverage")
    im.check(
        bounds == ([399] if args.quick else [399, 799, 1597, 3197]),
        "relation-height certificates",
    )

    control = json.loads((HERE / "assets/growing_image_seed7_control.json").read_text())
    for profile in control["profiles"][:1] if args.quick else control["profiles"]:
        c = verify_polynomial(profile["best"], {12288: 7, 12545: 7})
        record = profile["best"]
        im.check(
            (1 << record["H"]) <= sum(map(abs, c)) * 7 ** record["degree"],
            "integer-seven ceiling",
        )
        basis = [[int(x) for x in row] for row in profile["lll_basis"]]
        im.check(
            any(sum(x * 7**j for j, x in enumerate(row)) == 0 for row in basis),
            "exact-zero direction survives",
        )

    examples = json.loads((HERE / "assets/rank_two_values_probe.json").read_text())
    im.check(
        [x["target"] for x in examples] == [128, 256, 512, 1024],
        "rank-two-value coverage",
    )
    quadratic_sources = {bits: sqrt73(bits) for bits in (8192, 8449)}
    for example in examples[:1] if args.quick else examples:
        c = verify_polynomial(example["best"], quadratic_sources)
        im.check(
            not (c[1] == 0 and c[0] == -73 * c[2]), "not the exact quadratic relation"
        )

    diagnostics = {
        "image_count": total,
        "relation_height_exponents": bounds,
        "rapid_anchors": identity_checks.affine_ramp(),
        "splits": identity_checks.splits(),
        "cycles": identity_checks.controls(),
        "real_place": identity_checks.adelic_clean(),
    }
    output = HERE / "output"
    output.mkdir(exist_ok=True)
    (output / "checks.json").write_text(json.dumps(diagnostics, indent=2) + "\n")
    return im.checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
