"""Exact finite outputs quoted by the mathematical account."""

from fractions import Fraction

from .checking import require


def check_quoted_outputs(records):
    rows = {(r["fixture"], r["poles"], r["lattice"]): r for r in records}
    unit_three = rows["unit", 3, "outside"]
    require(
        unit_three["minimum_height"] == unit_three["fully_paid_height"]
        == 1232368997940368,
        "quoted Unit three-pole fully paid minimum",
    )
    expected_vector = [1409920959902, -1598054489544, -4580967234347, 4769100763989]
    for kind in ("bank", "outside"):
        row = rows["unit", 4, kind]
        require(
            row["minimum_height"] == row["fully_paid_height"] == 4769100763989,
            f"quoted Unit four-pole {kind} fully paid minimum",
        )
        require(
            row["coefficients"] == row["primitive_coefficients"] == expected_vector,
            f"quoted Unit four-pole {kind} coefficient vector",
        )
        require(
            Fraction(row["primitive_image"]) == Fraction(1, 2**27),
            f"quoted Unit four-pole {kind} image",
        )
    require(
        rows["unit", 4, "bank"]["bank_weights"] == [2834, -1128, -757, 123],
        "quoted Unit four-pole bank weights",
    )
    bit_counts = {
        ("shallow", 3, "bank"): 427,
        ("shallow", 3, "outside"): 427,
        ("shallow", 4, "bank"): 369,
        ("shallow", 4, "outside"): 368,
        ("core_one", 3, "bank"): 212,
        ("core_one", 3, "outside"): 212,
        ("core_one", 4, "bank"): 168,
        ("core_one", 4, "outside"): 168,
    }
    for key, expected in bit_counts.items():
        row = rows[key]
        require(
            row["minimum_height_bits"] == row["minimum_height"].bit_length() == expected,
            f"quoted minimum bit count {key}",
        )
        require(
            row["fully_paid_height_bits"] == row["fully_paid_height"].bit_length() == expected,
            f"quoted paid bit count {key}",
        )
    for size in (3, 4):
        for kind in ("bank", "outside"):
            row = rows["seed_seven", size, kind]
            require(
                Fraction(row["primitive_image"]) == Fraction(5, 32),
                f"quoted seed-seven {size}-pole {kind} image",
            )
