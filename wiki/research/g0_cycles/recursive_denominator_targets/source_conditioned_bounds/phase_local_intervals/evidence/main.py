"""Replay phase-local quotients, fixed-floor failures and paid orbit bands.

Default: all retained finite obligations. --section reports partial coverage.
Integer and Fraction arithmetic decide every claim; logarithms are diagnostics.
The large all-pairs check uses the proved repeated-factor pruning bound, then
cross-checks a separate cyclic prefix-tree implementation. Both are author
work, not independent examination. No ordinary-source selector is proved.
"""

import itertools
import json
import math
from fractions import Fraction
from pathlib import Path
import sys
import time

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / "pyproject.toml").is_file())
OUT = HERE / "output"
sys.path.insert(0, str(HERE / "util"))
sys.set_int_max_str_digits(0)

from phases import phases, require, scan
from audit import coupled_quotients, orbit, replay, strip23
from pairs import audit_pairs, near_prefix
from bands import band, small_source
import excursions
import residue_floors
import guarded_returns


def load(name):
    return json.loads((HERE / "assets" / (name + ".json")).read_text())


def save(name, result):
    (OUT / (name + ".json")).write_text(json.dumps(result, indent=2) + "\n")


def word(name):
    w = list(map(int, load(name)["word"]))
    require(set(w) <= {1, 2}, "binary input required")
    return w


def oldword():
    path = ROOT / "wiki/research/g0_cycles/recursive_denominator_targets/complete_source_carries/variable_height_carries/evidence/assets/binary_pair_word.json"
    return list(map(int, json.loads(path.read_text())["word"]))


def rootword(w):
    return next(w[:p] for p in range(1, len(w)+1)
                if len(w) % p == 0 and w == w[:p] * (len(w)//p))


def inside(value, lo, hi, label):
    require(Fraction(lo) < value < Fraction(hi), label)


def fixed_failures(checker):
    small_results = []
    for label, w in (("size_only", oldword()), ("mod6", word("mod6_word"))):
        d, ns = phases(w)
        require((len(w), sum(w), math.gcd(d, ns[0])) == (306, 485, 1),
                "complete small source parameters")
        require(all(n > d and n % 2 for n in ns) and len(set(ns)) == len(w),
                "small source positivity and primitivity")
        tests = {m: replay(w, m) for m in (6, 12, 18)}
        if label == "size_only":
            require(not scan(w)["excludes"] and tests[6][0] < 1,
                    "size-only failure and modulus-six repair")
        else:
            inside(tests[6][0], "1.18077411", "1.18077412", "mod6 minimum")
            require(tests[12][0] < 1 and tests[18][0] < 1,
                    "mod6 source repairs")
            require(tests[12][4] == 7, "mod12 positive floor")
            require(strip23(ns[221]-ns[274]) == tests[12][3], "literal repaired small pair")
            inside(Fraction(tests[12][3], d), "1.26269759", "1.26269761",
                   "mod6 source repaired quotient")
        rows = coupled_quotients(w)
        require(rows["T_floor"] and rows["H_floor"], "small strong source floors")
        small_results.append({"label": label, "tests": {
            m: [str(t[0]), *t[1:]] for m, t in tests.items()}, "rows": rows})

    w = word("mod12_word")
    require((len(w), sum(w), w.count(1), w.count(2)) == (15601, 24727, 6475, 9126),
            "large source word counts")
    d, ns, g, audit, seeds = audit_pairs(w)
    require(g == 1 and d.bit_length() == 24712 and all(n > d for n in ns),
            "large native source and positive nontrivial phases")
    require((audit["R"], audit["all_pairs"], audit["checked_pairs"]) ==
            (46, 121687800, 417595), "complete all-pairs coverage")
    u, _, _, _, residue = audit["minimum"]
    require(residue == 5 and u == audit["minimum_size"][0], "common minima")
    inside(Fraction(u, d), "9.65882835", "9.65882836", "large minimum size")
    inside(Fraction(u, d*residue), "1.93176567", "1.93176568", "large floor failure")
    i, j = 15569, 15549
    f = list(map(int, "122212212222"))
    require(all(w[(i+t) % len(w)] == w[(j+t) % len(w)] == e
                for t, e in enumerate(f)), "literal common factor")
    require(w[i-1] != w[j-1] and w[(i+12) % len(w)] != w[(j+12) % len(w)],
            "maximal future and no common past")
    require(ns[j]-ns[i] == u * 2**22
            and ns[(j+12) % len(w)]-ns[(i+12) % len(w)] == u*2*3**12,
            "complete divisor transport")
    require(u * pow(d, -1, 12) % 12 == 5 and 5*d < u < 17*d,
            "translated residue band is outside first-floor failure")
    rows = coupled_quotients(w)
    require(rows["T_floor"] and rows["H_floor"], "large strong coupled rows")
    inside(Fraction(rows["minimum_u_over_c"]), "681.54251341", "681.54251342",
           "large one-cut minimum")
    repair = near_prefix(w, d, g, seeds[0])
    require(repair is not None and repair["target_word"] == [3, 1, 1]
            and repair["prefix_start"] == 0 and repair["source_E"] == 9126,
            "same paid seed gives a strict original-rank prefix")
    require((repair["K"], repair["A"], repair["E"], repair["b"],
             repair["target_D"], repair["target_N"]) == (3, 5, 2, 1, 5, 49),
            "literal nonbinary target parameters")
    inside(Fraction(repair["error_over_c"]), "0.02205806", "0.02205808",
           "strict even return error")
    require(Fraction(repair["minimum_over_c"]) > Fraction("3.74706063"),
            "every prefix state above the unit boundary")
    require(5*u == 49*d - 32*g*repair["error"], "full original return seam")
    hit = band(u//g, d//g, 9126)
    require(hit is not None and hit["word"] == [3, 1, 1, 2]
            and (hit["B"], hit["number_of_states"], hit["odd_slots_at_unit"], hit["E"])
            == (10, 5, 4, 3), "finite band repair and excess charge")
    save("fixed_failures", {"small": small_results, "large": {
        "D": d, "G": g, "primitive_rank": [9126, 9126, min(ns)],
        "all_pairs": audit, "coupled_rows": rows, "near_return": repair, "band": hit}})
    checker.check("complete fixed-floor failures, exact all-pairs minima and paid 311/3112 repairs", True)


def retained_and_controls(checker):
    path = ROOT / "wiki/research/g0_cycles/integral_return_folding/evidence/assets/binary_targets.json"
    cells = json.loads(path.read_text())
    require(len(cells) == 77, "retained cells")
    rows, cache = [], {}
    for cell in cells:
        for item in cell["classes"]:
            w = item["source"]
            r = rootword(w)
            key = tuple(r)
            if key not in cache:
                cache[key] = {"floors": {m: replay(r, m) for m in (6, 12)},
                              "band": small_source(r)}
            tested = cache[key]
            d, ns = phases(w)
            dr, nr = phases(r)
            q, rem = divmod(d, dr)
            g, gr = math.gcd(d, ns[0]), math.gcd(dr, nr[0])
            require(rem == 0 and math.gcd(q, 6) == 1 and g == q*gr == item["g"],
                    "complete repetition divisor and gcd")
            require(all(n == q*nr[i % len(r)] for i, n in enumerate(ns)),
                    "all repeated rotations paid")
            for m, t in tested["floors"].items():
                _, i, j, u, residue = t
                lifted = strip23(ns[j]-ns[i])
                require(lifted == q*u and Fraction(lifted, d*residue) == t[0] < 1,
                        "whole repeated floor certificate")
            hit = tested["band"]
            if hit["band"]:
                ur = hit["seed_U"]
                require(q*ur//g == ur//gr and d//g == dr//gr,
                        "unchanged native seed and forcing under repetition")
            rows.append({"word": w, "root": r, "Q": q, "D": d, "G": g,
                         "primitive_rank": [sum(r)-len(r), sum(e > 1 for e in r), min(nr)//gr],
                         "floors": {m: [str(t[0]), *t[1:]] for m, t in tested["floors"].items()},
                         "band": hit})
    require(len(rows) == 206 and sum(len(r["word"]) > len(r["root"]) for r in rows) == 38,
            "all retained presentations and repetitions")
    require(sum(r["band"]["band"] is not None for r in rows) == 155, "finite band coverage")
    stress = []
    for label, w in (("old306", oldword()), ("mod6", word("mod6_word")),
                     ("nonbinary", list(map(int, "111111324")))):
        hit = small_source(w)
        require(hit["trials"] == 1 and hit["band"]["word"] == [1]
                and hit["band"]["B"] == 3 and hit["band"]["E"] == 0,
                "zero-excess direct unit exclusion")
        if label == "nonbinary":
            d, ns = phases(w)
            require((d, math.gcd(d, ns[0])) == (13085, 5), "nonbinary native input")
            require(scan(w, 12)["residue_excludes"], "paid nonbinary factor certificate")
        stress.append({"label": label, "certificate": hit})
    controls = []
    for mult, c, start in ((3,-1,5), (3,-1,17), (5,1,13), (5,1,17),
                           (3,1,-1), (3,1,-5), (3,1,-17), (3,1,1), (3,5,49)):
        control = orbit(mult, c, start)
        e = sum(control["word"]) - len(control["word"])
        require(band(start, abs(c), e, multiplier=mult, offset=c) is None,
                "actual control cannot spend less than its own primitive excess")
        controls.append(control)
    relaxed = []
    for mult, c, start in ((3,-1,5), (5,1,13), (5,1,17)):
        hit = band(start, 1, 100, multiplier=mult, offset=c)
        require(hit is not None, "relaxed rank must retain existing trapped cycles")
        relaxed.append(hit)
    require(phases([2, 2]) == (7, [7, 7]), "excluded A=2K unit boundary")
    save("retained", {"presentations": rows, "stress": stress,
                      "controls": controls, "relaxed_rank_controls": relaxed})
    checker.check("206 retained classes, all 38 repetitions, 155 bands and nine native controls", True)


def packing_and_local(checker):
    count = 0
    for k in range(2, 10):
        for w in itertools.product((1, 2), repeat=k):
            if sum(w) == 2*k or (1 << sum(w)) <= 3**k or len(rootword(w)) < k:
                continue
            replay(w, 6)
            count += 1
    require(count == 282, "small exhaustive tree/all-pairs comparison")
    past_count = 0
    for length in range(1, 8):
        for c in (-1, 1, 5):
            modulus, residues = 3**length, set()
            for w in itertools.product((1, 2), repeat=length):
                x = 0
                for e in w:
                    x = (3*x+c) * pow(2, -e, modulus) % modulus
                require(x not in residues, "binary past injection")
                residues.add(x)
                past_count += 1
    require(past_count == 762, "past injection scope")
    native_path = HERE.parents[1] / "evidence/assets/native_cycles.json"
    native = json.loads(native_path.read_text())
    packing = []
    for r in native:
        w = r["word"]
        if len(w) < 2 or max(w) > 2 or len(rootword(w)) < len(w):
            continue
        control = orbit(3, r["c"], r["min"])
        actual, xs = control["word"], control["phases"]
        require(any(actual == w[i:] + w[:i] for i in range(len(w))), "native word rotation")
        width = max(xs)-min(xs)
        lstar = 0
        while 2*3**lstar <= width:
            lstar += 1
        for length in range(len(w)+2):
            modulus, classes = 2*3**length, {}
            for i, x in enumerate(xs):
                key = tuple(actual[(i-length+t) % len(w)] for t in range(length))
                representative = classes.setdefault(key, x)
                require((x-representative) % modulus == 0, "past-class separation")
            require(len(w) <= 2**length * (1 + width//modulus), "packing bound")
        packing.append({"c": r["c"], "K": len(w), "A": sum(w), "minimum": min(xs),
                        "width": width, "Lstar": lstar,
                        "slack": str(Fraction(2**lstar, len(w))),
                        "reduced": math.gcd(r["c"], min(xs)) == 1})
    require(len(packing) == 306 and sum(r["reduced"] for r in packing) == 22,
            "native versus scaled binary records")
    require(len({r["c"] for r in packing if r["reduced"]}) == 13,
            "reduced native map count")
    require(min(Fraction(r["slack"]) for r in packing) == Fraction(4, 3), "packing slack")
    require(any((r["c"], r["K"], r["A"], r["minimum"], r["width"], r["slack"])
                == (5, 3, 5, 23, 14, "4/3") for r in packing), "attained least slack")
    necklace_count, excluded, seen = 0, 0, set()
    for positions in itertools.combinations(range(16), 10):
        w = [1]*16
        for p in positions:
            w[p] = 2
        key = min(tuple(w[i:]+w[:i]) for i in range(16))
        if key in seen or len(rootword(w)) < 16:
            continue
        seen.add(key)
        d, ns = phases(w)
        length = 0
        while 2*3**length*d <= max(ns)-min(ns):
            length += 1
        necklace_count += 1
        excluded += 16 > 2**length
    require((necklace_count, excluded) == (497, 496), "finite packing cell")
    sample_results = []
    expected = [(41,65,400,398), (306,485,200,174), (971,1539,60,32), (15601,24727,6,0)]
    samples = load("local_samples")
    require(len(samples) == len(expected), "sample cells")
    for cell, (k,a,total,global_count) in zip(samples, expected):
        require((cell["K"], cell["A"], len(cell["words"])) == (k,a,total), "sample input scope")
        results = []
        for s in cell["words"]:
            w = list(map(int, s))
            require(len(w) == k and sum(w) == a and set(w) == {1,2}, "sample counts")
            results.append(scan(w))
        require(sum(r["excludes"] for r in results) == total
                and sum(r["global_excludes"] for r in results) == global_count,
                "global and local finite coverage")
        sample_results.append({"K": k, "A": a, "results": results})
    drift = load("drift_samples")
    require(len(drift) == 12, "two-drift input scope")
    require({(len(r["word"]), r["seed"]) for r in drift}
            == {(k, seed) for k in (971, 15601) for seed in range(64001, 64007)},
            "two-drift cells and seed labels")
    for r in drift:
        w = list(map(int, r["word"]))
        require((len(w), sum(w)) in ((971,1539), (15601,24727)) and set(w) == {1,2},
                "two-drift cell")
        r["result"] = scan(w, 12)
        require(r["result"]["residue_excludes"], "finite capped-run first tests")
    save("packing_and_local", {"native": packing, "samples": sample_results, "drift": drift})
    checker.check("binary separation, 282 small words, 762 pasts, 306 native records and finite local samples", True)


def adaptive_excursions(checker):
    save("excursions", excursions.replay())
    save("residue_floors", residue_floors.replay())
    checker.check("raw35 obstruction, 206 subunit seeds, 413 weighted inputs, conductor and adaptive-floor witnesses", True)


def guarded_return_repair(checker):
    save("guarded_returns", guarded_returns.replay())
    checker.check("guarded native higher return and same-source full-gcd strict target", True)


def main():
    parser = evidence_parser(__doc__, quick=False)
    parser.add_argument("--section", choices=("all", "fixed", "retained", "local", "excursions", "guarded"), default="all")
    args = parser.parse_args()
    OUT.mkdir(exist_ok=True)
    checker, started = Checker(), time.monotonic()
    try:
        for label, run in (("fixed", fixed_failures), ("retained", retained_and_controls),
                           ("local", packing_and_local), ("excursions", adaptive_excursions),
                           ("guarded", guarded_return_repair)):
            if args.section in ("all", label):
                print("Recomputing " + label, flush=True)
                run(checker)
                print(f"Completed {label}; elapsed {time.monotonic()-started:.1f}s", flush=True)
    except Exception as exc:
        checker.check("complete exact replay", False, repr(exc))
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
