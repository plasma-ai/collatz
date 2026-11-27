"""Exact finite evidence for signed windows and paid integral descent.

Checks the declared deterministic finite domains, four retained witnesses,
full primitive/original prices, and native signed/quinary cycle controls.
Uses Python integers/Fraction and single-threaded python-flint. Logarithms
are diagnostics only. No finite enumeration proves an infinite-orbit claim.
See the owning evidence page for domains, command, runtime and limitations.
"""
import json
from fractions import Fraction as F
from pathlib import Path

from flint import fmpz_mat
from tools import Checker, evidence_parser
from util import descent as d
from util import windows as w
from util import native_chain, rational_base, relative, saturation, relative_height, weighted

ASSETS = Path(__file__).parent / "assets"


def coverage(function, records):
    """Keep the declared finite coverage and control conclusions executable."""
    if function is w.algebra:
        w.need(records[0]["counts"] == {"A": 180, "B": 180, "C": 180,
                                      "D": 121, "G": 150, "rank": 26},
               "complete finite algebra domain")
    elif function is w.rigidity:
        cylinders = [r for r in records if r["part"] == "low_source_native"]
        w.need([(r["K"], len(r["rows"])) for r in cylinders] == [(20, 3), (30, 5), (40, 5)],
               "all declared source-height domains")
        w.need(all(r["rows"][-1]["surviving_cylinders"] == 0 for r in cylinders),
               "finite cylinder exhaustion")
    elif function is w.decoders:
        rows = records[0]["rows"]
        w.need([(r["m"], r["J"]) for r in rows] == [(4, 10), (8, 18), (12, 26)],
               "all decoder cases")
        w.need(all(not r["output_source_zero"] for r in rows), "three actual decoder escapes")
    elif function is w.general:
        w.need(len(records) == 14, "all general signed cases")
        controls = [r for r in records if r["kind"] in ("minus5", "minus17", "five13", "five17")]
        w.need(len(controls) == 8 and all(r["classes"]["source_zero"] == r["rows"] for r in controls),
               "all actual affine cycle controls remain source-zero")
    elif function is w.defect:
        w.need(records[0]["guarded_bursts"] == 60044 and records[0]["cert"] == 210147,
               "full defect guard and certificate domain")
    elif function is d.division:
        w.need(len(records) == 5, "all integral descent source/control cases")
    elif function is d.telescope:
        w.need(len(records) == 7, "all whole-image volume cases")
    elif function is d.amortization:
        totals = records[0]["totals"]
        w.need([(r["m"], r["tested"], r["good"]) for r in totals]
               == [(3, 128, 98), (4, 128, 98), (6, 128, 101), (8, 64, 59)],
               "all 448 draws and 356 good balanced orders")
    elif function is d.multiplicity:
        w.need(len(records) == 3 and all([r["t"] for r in z["rows"]] == [0, 2, 4] for z in records),
               "all nine multiplicity banks")
    elif function is d.volume_repairs:
        native = records[-1]
        w.need(native["tested"] == native["good"] == 80 and not native["witness"],
               "all 80 native cumulative-volume cases")
    elif function is d.zero_pairs:
        w.need(len(records) == 36, "all 18 pair banks and their rebases")
        for record in records:
            if record["kind"] in ("minus5", "five13"):
                rows = record.get("outputs", record.get("rows"))
                w.need(all(r["zero_affine"] or r["source_zero"] for r in rows),
                       "actual cycle descendants remain source-zero")


    elif function is native_chain.run:
        w.need(len(records)==5 and records[0]["native_bursts"]==48 and records[0]["literal_steps"]==168,
               "full native cumulative witness and four affine controls")
    elif function is rational_base.run:
        w.need(len(records)==5 and records[0]["periodic_words"]==1022 and records[2]["two_sided_rows"]==120
               and len(records[3]["periodic_completion_products"])==6 and records[4]["formal_error_intervals"]==1500,
               "full declared rational-base finite domains")
    elif function is relative.run:
        w.need(len(records)==9 and [r["case"] for r in records]==[
            "native_volume_counterexample","actual27","mersenne40","primitive_short4","primitive_short8",
            "minus5","minus17","five13","five17"], "all source-relative native and control cases")
    elif function is saturation.run:
        r=records[0]
        w.need(r["full_image_domains"]==[
            {"m":2,"total_words":16,"good_words":12},{"m":3,"total_words":64,"good_words":48},
            {"m":4,"total_words":256,"good_words":192}] and
            (r["odd_good"],r["even_good"],r["rank_domain_m5_good"])==(168,84,816),
            "complete word and parity domains")
        w.need(r["even_good_loss_witness"]["word"]=="0001", "literal even-good scope control")
    elif function is relative_height.run:
        w.need(len(records)==1 and len(records[0]["native_shift_family"])==3 and
               len(records[0]["fixed_source_rows"])==30, "all native shifts and fixed-source critical rows")
    elif function is weighted.run:
        w.need([r["part"] for r in records] == ["weighted_examples", "coordinate_ideal",
               "shift_index", "triangular", "selection_controls"], "all weighted-kernel domains")
        w.need(len(records[0]["rows"]) == 10 and len(records[3]["rows"]) == 18 and
               records[1]["native_bursts"] == 382, "complete basis and native witness coverage")


def near_witnesses():
    witnesses = json.loads((ASSETS / "near_bases.json").read_text())
    w.need([(z["m"], z["J"]) for z in witnesses] == [(8, 18), (9, 20), (10, 22)],
           "all three consecutive near-basis orders")
    longest = witnesses[-1]["word"]
    for z, bound in zip(witnesses, (40, 47, 58)):
        m, width, word = z["m"], z["J"], z["word"]
        w.need(word == longest[:len(word)] and set(word) <= {0, 1}, "one binary prefix chain")
        matrix = [[word[i+h] for i in range(width)] for h in range(m)]
        w.need(fmpz_mat(matrix).rank() == m, "full digit-row rank")
        determinant = int(fmpz_mat([[word[i+j] for j in range(m+1)]
                                   for i in range(m+1)]).det())
        w.need(determinant == z["hankel_det"] and determinant != 0, "good leading minor")
        for key, classification in (("near_rows", "near"), ("ordinary_rows", "dominant")):
            rows = z[key]
            w.need(len(rows) == width-m and all(len(r) == width for r in rows), "full witness dimensions")
            w.need(fmpz_mat(rows).rank() == width-m, "full rational basis")
            for row in rows:
                w.need(all(w.win(row, word, h) == 0 for h in range(m)), "literal window equations")
                w.need(w.classify(row, m) == classification, "exact rational near/dominant test")
        w.need(max(map(w.norm, z["near_rows"])) == bound, "retained near height")
    return "three full near bases and three dominant comparison bases"


def volume_witnesses():
    z = json.loads((ASSETS / "native_volume.json").read_text())
    word = z["native_word"]
    w.need(word == list(map(int, "010101010010")), "literal binary volume word")
    ys = w.realize(word)
    original = (36*ys[0]-251)//115
    w.need(str(ys[0]) == z["native_y0"] and str(original) == z["native_original"], "native volume source")
    native_word, _ = d.actual(original, 2*len(word))
    expected = [(k, 1) for bit in word for k in ((2, 3) if bit else (3, 2))]
    w.need(native_word == expected and len(expected) == z["native_bursts"], "all 24 native conductors")
    data = d.native(original, len(word))
    w.need(min(data["endpoints"][:-1]) >= original, "noncontracting complete finite word")
    rows = [r[::-1] for r in z["basis"]]
    constraints = d.rows(data, 7, 4, F(128, 243))
    w.need(fmpz_mat(rows).rank() == 4 and all(len(r) == 8 for r in rows), "native next-kernel dimension")
    w.need(all(sum(a*b for a,b in zip(r,c)) == 0 for r in rows for c in constraints), "native next-kernel equations")
    ratio = F(d.gramdet([d.multiply(r) for r in rows]), d.gramdet(rows)*243**8)
    w.need(ratio == F(z["ratio_squared"]) < 1, "native pointwise volume counterexample")
    minor = d.qmat([[data["u"][1+i+j] for j in range(6)] for i in range(6)]).det()
    w.need(not minor and not z["full_chain_order6_good"], "first witness final-minor scope")

    z = json.loads((ASSETS / "good_volume.json").read_text())
    w.need((z["original"], z["T"], z["n"], z["t"]) == (27, 12, 9, 2), "good-order witness domain")
    data = d.native(27, 12)
    w.need([list(r) for r in data["word"]] == z["word"] and data["V"] == z["V"], "literal actual-27 conductors")
    rows = z["next_basis"]
    constraints = d.rows(data, 8, 3, F(128, 243))
    w.need(fmpz_mat(rows).rank() == 6 and all(len(r) == 9 for r in rows), "good-order next-kernel dimension")
    w.need(all(sum(a*b for a,b in zip(r,c)) == 0 for r in rows for c in constraints), "good-order kernel equations")
    ratio = F(d.gramdet([d.multiply(r) for r in rows]), d.gramdet(rows)*243**12)
    w.need(ratio == F(z["ratio_squared"]) < 1, "good-order native pointwise counterexample")
    minor = d.qmat([[data["u"][1+i+j] for j in range(6)] for i in range(6)]).det()
    w.need(str(minor) == z["good_final_minor"] and minor != 0, "nonzero final minor")
    return "two exact native pointwise counterexamples, one at a good final order"


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker, results = Checker(), {}
    records = []
    for module in (w,d,native_chain,rational_base,relative,saturation,relative_height,weighted):
        module.emit = lambda **row: records.append(row)

    def run(label, function):
        records.clear()
        try:
            value = function()
            coverage(function, records)
        except (ArithmeticError, ValueError, RuntimeError, OSError, KeyError) as error:
            checker.check(label + ": " + str(error), False)
        else:
            results[label] = {"result": value, "records": list(records)}
            checker.check(label, True)

    run("finite signed windows and conditional decoder identities", w.algebra)
    run("finite vacuity and original-height cylinder domains", w.rigidity)
    run("three gcd-normalized decoder cancellations", w.decoders)
    run("literal consecutive near-basis witnesses", near_witnesses)
    run("general finite signs and full original prices", w.general)
    run("period-10007 signed row and all 60044 native guards", w.defect)
    run("same-landing row coordinate comparison only", w.paired_handoff)
    run("forward-coordinate zero-output division", w.general_descent)
    run("integral lattice equality and exact paid descent", d.division)
    run("literal pointwise volume counterexamples", volume_witnesses)
    run("whole integer-image volume identities", d.telescope)
    run("448 balanced volume draws with 356 good orders", d.amortization)
    run("nine forced-multiplicity native banks", d.multiplicity)
    run("positive-data counterexample and 80 native volume cases", d.volume_repairs)
    run("18 source-zero pair banks with paid rebasing", d.zero_pairs)
    run("native cumulative-volume counterexample by rational RREF", native_chain.run)
    run("rational-base periodic, two-sided and three-place identities", rational_base.run)
    run("whole source-relative images, lifts and repaired row selection", relative.run)
    run("complete odd-saturation finite domains", saturation.run)
    run("native lift-height shifts and fixed-source critical rows", relative_height.run)
    run("full weighted kernels, native coordinate ideals and selection controls", weighted.run)
    output = Path(__file__).parent / "output"
    output.mkdir(exist_ok=True)
    (output / "results.json").write_text(json.dumps(results, indent=2) + "\n")
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
