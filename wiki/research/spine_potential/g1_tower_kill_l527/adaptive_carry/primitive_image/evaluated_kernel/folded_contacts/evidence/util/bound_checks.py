"""Exact rounded-bound audit for the finite coefficient-paid bounds."""

from checks import require
import json
from free_images import OUT, Q

claims = [
    ("transport.json", [80, 267, 378, 607, 1236, 627]),
    ("folded_transport.json", [1248, 7064, 6423, 16677]),
]
checked = 0
for filename, powers in claims:
    data = json.loads((OUT / filename).read_text())
    rows = data["comparisons"] if isinstance(data, dict) else data
    require(len(rows) == len(powers), "len(rows) == len(powers)")
    for row, k in zip(rows, powers):
        C = Q(row["dilation"])
        require(int(C.p) << k <= int(C.q), "int(C.p) << k <= int(C.q)")
        checked += 1
summary = json.loads((OUT / "summary.json").read_text())
for row in summary["rows"]:
    d = json.loads((OUT / (row["name"] + ".json")).read_text())
    cost = Q(d["forms"][1]["paid_cost"])
    require(
        int(cost.p) <= int(cost.q) << row["H"] - row["paid_floor"],
        "int(cost.p) <= int(cost.q) << row['H'] - row['paid_floor']",
    )
    require(row["precision"] >= row["H"], "row['precision'] >= row['H']")
    require(
        not d["forms"][1]["original_integer_root"],
        "not d['forms'][1]['original_integer_root']",
    )
print(
    "exact contraction exponents",
    checked,
    "exact paid lower bounds",
    len(summary["rows"]),
    flush=True,
)
