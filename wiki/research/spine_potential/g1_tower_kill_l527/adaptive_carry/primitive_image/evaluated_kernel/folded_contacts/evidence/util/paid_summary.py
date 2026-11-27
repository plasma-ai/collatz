from checks import require
import json
from fractions import Fraction
from free_images import OUT, Q


def ceil_log(x):
    a, b = (int(x.p), int(x.q))
    k = a.bit_length() - b.bit_length()
    if a > b << k if k >= 0 else a << -k > b:
        k += 1
    require(
        a <= b << k if k >= 0 else a << -k <= b,
        "a <= b << k if k >= 0 else a << -k <= b",
    )
    return k


rows = []
for name in [
    "p2_0_2",
    "p2_0_4",
    "p2_0_8",
    "tm_0_1",
    "tm_0_2",
    "tm_0_3",
    "tm_1_1",
    "folded_2_2",
    "folded_3_3",
    "folded_4_4",
]:
    d = json.loads((OUT / f"{name}.json").read_text())
    f = d["forms"][1]
    rows.append(
        dict(
            name=name,
            H=d["H"],
            paid_floor=d["H"] - ceil_log(Q(f["paid_cost"])),
            precision=f["prec"],
            height=f["height"],
            surplus=f["surplus"],
            positive_original_root=Fraction(f["original_root"]) > 0,
            positive_local_root=Fraction(f["local_bank_root"]) > 0,
        )
    )
scalar = json.loads((OUT / "scalar_folded.json").read_text())
require(len(scalar) == 36, "len(scalar) == 36")
require(
    all((r["paid_surplus"] > 0 and (not r["original_integer_root"]) for r in scalar)),
    "all((r['paid_surplus'] > 0 and (not r['original_integer_root']) for r in scalar))",
)
selected = []
for a in (12, 20, 40):
    selected.extend(
        (
            dict(
                anchor=a,
                m=r["m"],
                L=r["L"],
                H=r["H"],
                floor=r["H"] - ceil_log(Q(r["paid_cost"])),
                paid=r["paid_surplus"],
            )
            for r in scalar
            if r["anchor"] == a and r["m"] == 8
        )
    )
allforms = scalar[:]
for name in [
    "p2_0_2",
    "p2_0_4",
    "p2_0_8",
    "tm_0_1",
    "tm_0_2",
    "tm_0_3",
    "tm_1_1",
    "folded_2_2",
    "folded_3_3",
    "folded_4_4",
]:
    allforms.extend(json.loads((OUT / f"{name}.json").read_text())["forms"])
require(len(allforms) == 56, "len(allforms) == 56")
rootcounts = dict(
    forms=len(allforms),
    positive_rational=sum((Fraction(r["original_root"]) > 0 for r in allforms)),
    positive_integer=sum((r["original_integer_root"] for r in allforms)),
    positive_local=sum((Fraction(r["local_bank_root"]) > 0 for r in allforms)),
)
(OUT / "summary.json").write_text(
    json.dumps(dict(rows=rows, scalar=selected, roots=rootcounts))
)
print(json.dumps(dict(rows=rows, scalar=selected, roots=rootcounts), indent=2))
