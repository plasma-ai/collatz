"""Exact finite evidence for L8778--L8784 and their coverage limitations.

Default and --quick have identical coverage: six inverse-cover precision
rows K=2,4,6,8,10,12 at depths 1--4; a different literal per-residue
implementation through K=6; sixteen full leading-tree excursion holes;
proper-price banks (p,bound)=(1,1024),(3,100000); all 318 mixed certificates
with their uniform CRT guards and two literal positive integer replays each;
five shadow-accounting instances; negative paired cycles and modular exponent
lifts at horizons 120 and 660, with materialized horizon-12 replays; 1000
Mersenne endpoints and matched controls to their complete periodic tail;
and the all-parameter five/thirty affine join and peak. Integer/Fraction
arithmetic, standard library and tools only. Normally under two minutes
and 1 GiB. No scratch or cached success input. The proof pages, not finite
samples, carry the quantified conclusions. Run from repository root with
uv run --no-sync python followed by this file's repository-relative path.
"""

import json
from fractions import Fraction
from pathlib import Path

from util import (
    inverse_checks,
    inverse_cover,
    mersenne_pair,
    mersenne_samples,
    mixed_literal,
    mixed_uniform,
)

from tools import Checker, evidence_parser


def require(ok, label):
    if not ok:
        raise RuntimeError(label)


def exact_inverse_checks():
    expected = {
        2: (5, 5, 6, 6),
        4: (35, 41, 49, 53),
        6: (279, 341, 418, 463),
        8: (2222, 2815, 3565, 4037),
        10: (18324, 23706, 30771, 35432),
        12: (148551, 196734, 262642, 308874),
    }
    for K, counts in expected.items():
        for D, number in enumerate(counts, 1):
            result = inverse_cover.cover(D, K)
            require(result["survivor_units"] == number, "exact inverse-cover row")
    require(
        len(inverse_checks.cover_crosscheck()) == 24, "entire per-residue comparison"
    )
    require(
        [r for r in range(1, 9) if (4 * r - 1) % 9 in (3, 6)] == [1, 4],
        "one exact valuation has two ternary cylinders",
    )
    require(
        inverse_checks.top_core(5, 1, 0) == (19, 0), "unrefreshed depth-zero branch"
    )


def inverse_barriers():
    rows = [
        inverse_checks.excursion_hole(D, lam)
        for D in (1, 2, 3, 4)
        for lam in (1, 4, 16, 64)
    ]
    expected = {
        (1, 64): (18, 194),
        (2, 16): (7, 15),
        (2, 64): (10, 54),
        (3, 64): (7, 34),
        (4, 64): (2, 11),
    }
    for row in rows:
        key = (row["D"], row["lambda_"])
        if key in expected:
            require(
                (row["precision"], row["states"]) == expected[key],
                "complete leading-tree witness",
            )
    first = inverse_checks.proper_minima(1, 1024)
    second = inverse_checks.proper_minima(3, 100000)
    require(
        (first["roots"], len(first["inverse_minima"])) == (342, 263),
        "entire first proper-price bank",
    )
    require(
        (second["roots"], len(second["inverse_minima"])) == (60, 44),
        "entire second proper-price bank",
    )


def mixed_certificates():
    path = Path(__file__).resolve().parent / "assets/mixed_shadow_certificates.json"
    data = json.loads(path.read_text())
    require(len(data) == 318, "complete retained certificate input")
    verified = [mixed_uniform.verify(row) for row in data]
    base = [row for row in verified if row["K"] == 8]
    residues = {row["r"] for row in base}
    require(len(base) == len(residues) == 317, "317 distinct precision-eight guards")
    require(all(r % 9 == 2 for r in residues), "correct ternary source family")
    require(max(row["minM"] for row in base) == 25, "uniform binary precision")
    require(max(Fraction(row["peak"]) for row in base) == 3456, "actual leading peak")
    base_input = [row for row in data if row["K"] == 8]
    require(
        sum(any(edge[0] == "F" for edge in row["path"]) for row in base_input) == 173,
        "173 certificates use later attachments",
    )
    require(max(len(row["path"]) for row in base_input) == 27, "longest retained path")
    extra = [row for row in verified if row["K"] != 8]
    require(
        len(extra) == 1
        and (extra[0]["r"], extra[0]["K"], extra[0]["minM"]) == (2, 12, 7),
        "one specified successful refinement",
    )
    require(
        extra[0]["leading"] == "524288/531441" and 2 not in residues,
        "refinement is a new precision-eight residue",
    )
    B, seen, exponents = 2, set(), []
    for j in range(3**6):
        require(B not in seen, "exponent parameter injective")
        seen.add(B)
        if B in residues:
            exponents.append(2 * j + 1)
        B = B * 64 % (3**8)
    require(B == 2 and len(exponents) == 317, "full exponent period and coverage")
    replays = 0
    for row, result in zip(data, verified):
        augmented = dict(
            row,
            leading=result["leading"],
            negative_center=result["offset"],
            exact_terminal_valuation=row["path"][-1][2] >= 0,
        )
        modulus = 3 ** row["K"]
        power = 2 ** row["minM"]
        B = power * ((row["r"] * pow(power, -1, modulus)) % modulus)
        if B == 0:
            B = power * modulus
        for t in (0, 1):
            mixed_literal.check_certificate(augmented, B + t * power * modulus)
            replays += 1
    require(replays == 636, "all original-source literal CRT checks")
    # Different native words, even when some endpoints happen to merge.
    m = 41647
    require(mixed_literal.T(m) % 2 == 1, "positive-three next letter")
    require(mixed_literal.T(m, 3, -1) % 2 == 0, "signed next letter differs")
    require(mixed_literal.T(m, 5, 1) % 2 == 0, "quinary next letter differs")


def shadow_accounting():
    for N in (3, 7, 23, 25, 101):
        mixed_literal.literal_shadow_accounting(N)
    require(9**22 > 12 * 8**22, "last shadow price at the uniform barrier threshold")


def mersenne_pair_checks():
    for x, y, L, last in [
        (-118, -14, 120, (-1, -5, 35, "200126180395998828")),
        (-406, -46, 660, (-7, -136, 17, "17433921999")),
    ]:
        rows = mersenne_pair.residual(x, y, L)
        require(
            tuple(rows[-1][k] for k in ("x", "y", "k", "C")) == last,
            "exact growing-residual witness",
        )
        e = mersenne_pair.lift_exponent(y + 1, L)
        require(pow(3, e, 2**L) == (y + 1) % (2**L), "positive output finite word")
        require(pow(3, e + 2, 2**L) == (x + 1) % (2**L), "positive input finite word")
        small = mersenne_pair.lift_exponent(y + 1, 12)
        pos = mersenne_pair.residual(3 ** (small + 2) - 1, 3**small - 1, 12)
        neg = mersenne_pair.residual(x, y, 12)
        require(
            [(r["k"], r["C"]) for r in pos] == [(r["k"], r["C"]) for r in neg],
            "materialized ordinary positive pair",
        )
    c1 = mersenne_pair.cycle(-406)
    c2 = mersenne_pair.cycle(-46)
    require(
        c1["density"] - c2["density"] == Fraction(1, 33), "bounded-envelope cycle drift"
    )
    require(
        mersenne_pair.lift_exponent(-13, 120) == 287532951336997808024402350661134917,
        "explicit exponent witness",
    )


def complete_envelope_samples():
    result = mersenne_samples.main(1999)
    summaries = result["summaries"]
    require(
        summaries["mersenne"]["initial_envelopes"].get(1) == 775,
        "Mersenne complete initial envelopes",
    )
    require(
        summaries["random"]["initial_envelopes"].get(1) == 786,
        "matched complete initial envelopes",
    )
    require(
        all(
            row["mersenne"]["capped"] is False and row["random"]["capped"] is False
            for row in result["rows"]
        ),
        "all sampled complete periodic tails",
    )


def affine_join_comparison():
    inverse_checks.join_peak()
    for k in (0, 1, 7):
        n = 26379591 + 1377495072 * k
        m = 20562591 + 1073741824 * k
        require(
            mixed_literal.advance(m, 30) == mixed_literal.advance(n, 5),
            "five/thirty original join",
        )
        U = (n + 1) // 8
        require(
            mixed_literal.psi(mixed_literal.advance(m, 29)) == ((81 * U + 1) // 2, 0),
            "attained exact peak",
        )


def main():
    evidence_parser(__doc__ or "").parse_args()
    checker = Checker()
    legs = [
        ("exact inverse covers and literal crosscheck", exact_inverse_checks),
        ("inverse excursion holes and proper-price banks", inverse_barriers),
        ("uniform mixed certificates and original integer joins", mixed_certificates),
        ("original shadow return price", shadow_accounting),
        ("Mersenne residual controls and positive finite lifts", mersenne_pair_checks),
        ("complete convergent envelope comparison", complete_envelope_samples),
        ("all-parameter affine join and exact peak", affine_join_comparison),
    ]
    for label, run in legs:
        try:
            run()
        except (
            ArithmeticError,
            AssertionError,
            ValueError,
            KeyError,
            IndexError,
            RuntimeError,
            OSError,
        ) as error:
            checker.check(label, False, str(error))
        else:
            checker.check(label, True)
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
