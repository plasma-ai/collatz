"""Check complete modular-remainder families at two qualifying sign windows.

Full coverage: literal source domain; complete signed-score scans at r=570
and r=3072; actual jumps, full/untrapped ranks and complexity surplus over
5 and 23; the rational nonliftability certificate at r=570 over 5; a failed
primitive fixed section and its paid full boundary plane; complete saturated
constant-remainder planes, including the simultaneous two-prime rate-five
failure at r=3072; and three paid linear-remainder vectors at that SAME
r=3072 window over 5. --quick omits r=3072 and proves none of its clauses.
Small exact controls test congruence completeness and signed-limb products.

The proofs of the jump certificate, rational fullness, constant-remainder
saturation, and the Gauss lower bound are in the owning mathematical pages.
No asymptotic height, source exhaustion, or independent tier is claimed.

Input: assets/source.json. Dependencies: standard Python, one-thread
python-flint, tools.Checker/evidence_parser, and the two declared local
util modules. The subprocesses release dense solver storage and run
sequentially. Each exact section is freshly solved, then independently
checked by convolution before use. Only output/ receives generated data.
Run from the repository root: uv run --no-sync python -O <this file>.
Full runtime is about five minutes with a 2 GiB research allowance;
--quick takes several seconds. All required witnesses are reconstructible
from the literal input; saved output is never a verification input.
"""

from __future__ import annotations

import itertools
import json
import subprocess
import sys
import tempfile
from pathlib import Path

from flint import ctx, fmpz_mat, fmpz_poly, nmod_mat

from tools import Checker, evidence_parser
from util.arithmetic import (
    congruence_lattice,
    multiply_small,
    qualify,
    require,
    signed_score,
    toeplitz_section,
)

ctx.threads = 1
HERE = Path(__file__).resolve().parent
SOURCE = HERE / "assets/source.json"
WORKER = HERE / "util/worker.py"


def small_controls(checker):
    for size in range(1, 13):
        # Every leading principal minor is 1 modulo 5; off-diagonal
        # coefficients include both signs, zero entries, and nonunits.
        moments = [5 * ((j * j + 3 * j) % 7 - 3) for j in range(2 * size - 1)]
        moments[size - 1] = 6
        right_sides = [
            [(j * j + offset * j + 3) % 11 - 5 for j in range(size)]
            for offset in (1, 4)
        ]
        denominator, numerators = toeplitz_section(moments, right_sides)
        matrix = fmpz_mat(
            [[moments[size - 1 + i - j] for j in range(size)] for i in range(size)]
        )
        right = fmpz_mat(list(map(list, zip(*right_sides, strict=True))))
        exact = matrix.solve(right)
        require(
            all(
                exact[i, j] * denominator == numerators[j][i]
                for i in range(size)
                for j in range(2)
            ),
            "fraction-free Toeplitz section equals dense exact solve",
        )
    checker.check("fraction-free Toeplitz sections: twelve exact dense controls", True)
    for big, small in [
        ([-(2**700) + 17, 0, 2**1031 - 1], [1, -2, 2]),
        ([0, 0], [1, -1]),
        ([3, -5, 7], [-2, 1, 1, -3]),
    ]:
        exact = fmpz_poly(big) * fmpz_poly(small)
        output = multiply_small(big, small)
        checker.check(
            "signed-limb convolution equals direct exact product",
            output == [int(exact[i]) for i in range(len(output))],
        )
    for rows, denominator in [
        ([[2, 4], [3, 5]], 6),
        ([[0, 0], [4, 8]], 12),
        ([[2, 3, 4], [0, 6, 9]], 15),
    ]:
        basis = congruence_lattice(rows, denominator)
        dimension = len(rows[0])
        for point in itertools.product(range(-3, 4), repeat=dimension):
            expected = all(
                sum(x * y for x, y in zip(row, point, strict=True)) % denominator == 0
                for row in rows
            )
            coordinates = basis.solve(fmpz_mat([[x] for x in point]))
            actual = all(coordinates[i, 0].q == 1 for i in range(dimension))
            require(expected == actual, "complete bounded parameter cube")
        checker.check("congruence lattice agrees with the entire small cube", True)


def worker(phase, input_path, output_path, case, remainder):
    print(f"Running {phase}: case {case}, remainder {remainder}", flush=True)
    completed = subprocess.run(
        [
            sys.executable,
            "-O",
            str(WORKER),
            phase,
            "--input",
            str(input_path),
            "--output",
            str(output_path),
            "--case",
            str(case),
            "--m",
            str(remainder),
        ],
        check=False,
        text=True,
        capture_output=True,
    )
    if completed.returncode:
        sys.stderr.write(completed.stdout + completed.stderr)
        completed.check_returncode()
    return json.loads(completed.stdout)


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    small_controls(checker)
    data = json.loads(SOURCE.read_text())
    signs = data["a"]
    checker.check(
        "complete literal sign domain",
        len(signs) == 9217 and all(x in (-1, 1) for x in signs),
    )
    checker.check("exact logarithm lower bound", 243**250 > 2**1981)
    cases = data["cases"][:2] if args.quick else data["cases"]
    expected_cases = [
        (570, 5, 1139),
        (570, 23, 1138),
        (3072, 5, 6142),
        (3072, 23, 6142),
    ]
    checker.check(
        "case domain and coverage",
        [(c["r"], c["prime"], c["jump_index"]) for c in data["cases"]]
        == expected_cases,
    )
    for r in sorted({case["r"] for case in cases}):
        score = signed_score(signs, r)
        expected_runs = {570: 731867, 3072: 21238215}[r]
        checker.check(
            f"r={r}: entire signed-score domain qualifies",
            score["maximum"]["numerator"] == 14035 < 25 * r
            and score["maximal_runs"] == expected_runs,
        )
        print(json.dumps({"score": score}), flush=True)
    for case in cases:
        certificate = qualify(signs, case["r"], case["prime"], case["jump_index"])
        expected = (
            (569, 571, 855)
            if case["prime"] == 5 and case["r"] == 570
            else ((569, 570, 855) if case["r"] == 570 else (3071, 3072, 4608))
        )
        checker.check(
            f"r={case['r']}, p={case['prime']}: jump, ranks and surplus",
            tuple(certificate[key] for key in ("pre_order", "post_order", "surplus"))
            == expected
            and certificate["ranks"] == [case["r"], case["r"] + 1],
        )
        print(
            json.dumps(
                {key: value for key, value in certificate.items() if key != "C"}
            ),
            flush=True,
        )
    # A full-column-rank coefficient matrix and full-row-rank augmentation
    # modulo 3 prove the corresponding maximum ranks over Q.
    values = [signs[j] - signs[j - 1] for j in range(2, 1141)]
    rows = [[values[k - j] % 3 for j in range(1, 570)] for k in range(569, 1139)]
    augmented = [
        row + [-values[k] % 3] for row, k in zip(rows, range(569, 1139), strict=True)
    ]
    checker.check(
        "no rational order-569 lift of the F5 pre-jump connection",
        nmod_mat(rows, 3).rank() == 569 and nmod_mat(augmented, 3).rank() == 570,
    )
    del rows, augmented
    out = HERE / "output"
    out.mkdir(exist_ok=True)
    # These are new section data for this invocation, never a cached solve.
    with tempfile.TemporaryDirectory(prefix="remainder_", dir=out) as temporary:
        directory = Path(temporary)
        for index, case in enumerate(cases):
            r, prime = case["r"], case["prime"]
            maximum_remainder = 1 if (r, prime) == (3072, 5) else 0
            section = directory / f"section_{r}_{prime}.json"
            solved = worker("solve", SOURCE, section, index, maximum_remainder)
            checker.check(
                f"r={r}, p={prime}: fresh rational section solved",
                solved["r"] == r and solved["prime"] == prime,
            )
            for remainder in range(maximum_remainder + 1):
                output = out / f"basis_{r}_{prime}_{remainder}.json"
                result = worker("reconstruct", section, output, index, remainder)
                print(json.dumps(result), flush=True)
                checker.check(
                    f"r={r}, p={prime}, m={remainder}: exact integral family",
                    result["dimension"] == remainder + 2 and any(result["sums_modp"]),
                )
                if (r, prime, remainder) == (570, 5, 0):
                    fixed = result["fixed_section"]
                    checker.check(
                        "primitive fixed section fails, full boundary plane repairs it",
                        fixed["above_rate5"]
                        and fixed["sum_modp"] != 0
                        and all(result["paid_rate9half"]),
                    )
                elif remainder == 0:
                    checker.check(
                        f"r={r}, p={prime}: WHOLE constant-remainder plane exceeds rate five",
                        result["whole_plane_above_rate5"],
                    )
                else:
                    checker.check(
                        "SAME r=3072,p=5: linear remainder pays three independent escapes",
                        all(result["paid_rate9half"])
                        and all(result["sums_modp"])
                        and result["dimension"] == 3,
                    )
    return checker.finish()


if __name__ == "__main__":
    sys.exit(main())
