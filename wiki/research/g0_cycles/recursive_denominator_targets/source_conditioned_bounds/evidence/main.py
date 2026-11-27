"""Replay source-conditioned contraction, sparse sources and finite certificates.

Run from the repository root with uv run --no-sync python -O <this file>.
The default runs all three disjoint sections; --section is explicitly partial.
All arithmetic is integer or Fraction arithmetic. Retained assets are witnesses,
never cached success receipts; every row and search claim is reconstructed.
The written proofs carry uniform statements. These finite tests do not supply
an ordinary binary or nonbinary selection theorem.
"""
import json
from fractions import Fraction
from math import comb, gcd
from pathlib import Path
import sys
import time

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
OUT = HERE / "output"
ROOT = next(p for p in HERE.parents if (p / "pyproject.toml").is_file())
sys.path.insert(0, str(HERE / "util"))
from audit import need, numer, phases, native_audit, norms_audit, cell
import certificates
import colored
import companion_survey
import graph
import near_return
import quotient
import sparse_binary

V = tuple(map(int, "11112121222222122"))


def asset(name):
    return json.loads((HERE / "assets" / (name + ".json")).read_text())


def save(name, value):
    (OUT / (name + ".json")).write_text(json.dumps(value, indent=2) + "\n")


def serialized(value):
    """Compare tuple-valued search indices to their JSON list representation."""
    return json.loads(json.dumps(value))


def longword():
    p = ROOT / "wiki/research/g0_cycles/recursive_denominator_targets/complete_source_carries/variable_height_carries/evidence/assets/binary_pair_word.json"
    return list(map(int, json.loads(p.read_text())["word"]))


def retained():
    p = ROOT / "wiki/research/g0_cycles/integral_return_folding/evidence/assets/binary_targets.json"
    cells = json.loads(p.read_text())
    need(len(cells) == 77, "retained cell coverage")
    return [r["source"] for c in cells for r in c["classes"]]


def sparse(checker):
    rows = [sparse_binary.data(2), sparse_binary.data(80),
            sparse_binary.data(80, V, 3)]
    need(rows[0]["all_cell_norm"] == 0, "primitive full-algebra zero norm")
    expected = [(38880, 64800, 1602, 63199, 62909),
                (220320, 349920, 8644, 341277, 332749)]
    for r, e in zip(rows[1:], expected):
        need(tuple(r[k] for k in ("K", "A", "forcing_bits", "gcd_bits", "count_bits")) == e,
             "sparse complete-source bit counts")
        need(r["count_less_than_G"] and r["target"]["exact_G"], "sparse full-gcd targets")
    high = rows[-1]
    need(high["near_macro_boundaries"] == 12960, "every actual macro error has sub-two native size")
    need(high["target"]["source_rank_counts"] == [129600,129600]
         and high["target"]["target_rank_counts"] == [129600,116640], "original ranks")
    need(65 < Fraction(high["native_min_over_c"]) < 66
         and 64 < Fraction(high["target"]["minimum_over_c"]) < 65, "original-forcing minima")
    X,Y = 2**27,3**17
    n0 = numer(V)
    W = list(V); W[3:5] = [2,1]
    n1 = numer(W)
    need((n0,n1,X-Y,n1-n0) == (330667235,339170291,5077565,8503056), "two block constants")
    lower = Fraction(n0,X-Y)
    upper = lower + (n1-n0) * (Fraction(Y**3,X**4-Y**4)+Fraction(X*Y**2,X**4-Y**4))
    need(65 < lower < upper < 66 and 66 < Fraction(n1,X-Y) < 67, "uniform interval endpoints")
    need(n1-n0 < 2*X, "common-count contraction margin")
    need(Fraction(high["quotient"]).denominator % (X-Y) == 0, "complete chart denominator paid")
    save("sparse", rows)
    checker.check("primitive sparse sources, all literal rows, full gcd, original ranks and contraction constants", True)


def selection(checker):
    ws = retained()
    need(len(ws) == 206, "all retained denominator classes")
    nr = near_return.run_retained(True)
    need(serialized(nr) == asset("near_floor") and all(r["hit"] for r in nr), "all retained near-return witnesses")
    need(sum(r["presented_K"] > r["K"] for r in nr) == 38, "repeated presentations reduced first")
    need(max(r["attempts"] for r in nr) == 79
         and max(r["hit"]["height"] for r in nr) == 2, "finite prefix search charges")
    need(all(r["hit"]["error"] != 0 for r in nr), "native errors do not masquerade as returns")
    lr = near_return.long_test()
    need(lr == asset("near_long") and not lr["half_minimum_floor"], "long actual prefix and its floor failure")
    lf = near_return.long_floor()
    need(lf["hit"] is None and lf["attempts"] == 58405, "complete unscaled half-minimum prefix failure")
    stress_words = [list(map(int,s)) for s in ("111111324", "11112121222222122", "112111121212222222222")]
    ns = {name:near_return.search(w,True) for name,w in zip(
        ("nonbinary_rank_floor","native14303","level_two"),stress_words)}
    need(serialized(ns) == asset("near_stress"), "three actual-prefix stress witnesses")
    save("near", dict(retained=nr,long=lr,long_floor=lf,stress=ns))
    checker.check("complete-prefix identities, repeated sources and exact long floor failure", True)

    undivided = [colored.test(w) for w in ws]
    need(sum(r["passed"] for r in undivided) == 202, "unscaled residue selector failure scope")
    bad = colored.test([1,1,2,2,2])
    need(bad["c"] == 13 and abs(bad["error"]) == 30 and bad["indices"] == [4,0,3], "first counterexample")
    divided = [colored.divided(w) for w in ws]
    need(divided == asset("colored_retained_divided") and all(r["passed"] for r in divided), "repaired retained coverage")
    stresses = [longword(),list(V),stress_words[2],[1,1,2,2,2],stress_words[0]]
    cs = [colored.divided(w) for w in stresses]
    need(cs == asset("colored_stress_divided") and all(r["passed"] for r in cs), "five residue stress witnesses")
    need(certificates.colored_checks() == 211, "independent residue certificate reconstruction")
    save("colored", dict(unscaled=undivided,divided=divided,stress=cs))
    checker.check("opposite residues, paid dyadic repair, all 211 certificates", True)

    qr = [quotient.test(w) for w in ws]
    qs = [quotient.test(w) for w in stresses[:3]]
    need(qr == asset("quotient_retained") and qs == asset("quotient_stress"), "canonical quotient witnesses")
    need(all(r["residue_exclusion"] for r in qr) and sum(r["near"] is not None for r in qr) == 18, "quotient finite scope")
    need(not qs[0]["residue_exclusion"] and all(r["near"] for r in qs), "long quotient floor failure and prefix repair")
    need(certificates.quotient_checks() == 209, "independent complete quotient reconstruction")
    save("quotient",dict(retained=qr,stress=qs))
    checker.check("one-cut divisibility, complete quotient seams and original excess of actual prefixes", True)

    gw = longword()
    nearest = graph.run(gw)
    need((nearest["seed_count"],nearest["edges"]) == (58711,33654)
         and nearest["hit"] is None and nearest["cycles"] == [dict(k=306,a=485,E=179,exact=True)], "nearest graph")
    all_edges = graph.run(gw,edge_mode="all")
    need((all_edges["seed_count"],all_edges["edges"]) == (58711,37388)
         and all_edges["hit"] is None and all_edges["component_sizes"] == [341], "complete lower-excess graph test")
    ranked = graph.run(gw,edge_mode="all",fullrank=True)
    divided_graph = graph.run(gw,edge_mode="all",dyadic=True,fullrank=True)
    need(ranked == asset("graph_long_rank") and divided_graph == asset("graph_long_dyadic_rank"), "fresh graph certificates")
    gc = certificates.graph_checks()
    need([(r["k"],r["a"],r["nonzero_edges"],r["target_gcd"]) for r in gc] == [(306,485,25,1),(147,233,132,5)], "complete error and admission distinctions")
    need(gc[0]["word_admitted_at_original_c"] and not gc[1]["word_admitted_at_original_c"]
         and all(not r["graph_seed_is_actual_fixed_point"] for r in gc), "native graphs are not actual marker returns")
    save("graphs",dict(nearest=nearest,all_edges=all_edges,ranked=ranked,dyadic=divided_graph,independent=gc))
    need(certificates.controls() == 9, "native signed and multiplier-five controls")
    need(numer([2,2]) == 7 and numer([1,3]) == 5, "admission cannot be omitted")
    for c in (3,5,13):
        need(near_return.prefix(c+8,c,3,0)["error"] == -2, "unrestricted near-base artifact")
    checker.check("whole-error graph transport, strict original ranks, admission caveats and nine native controls", True)


def survey(checker):
    data = native_audit()
    need(data["records_checked"] == 9449 and data["native_maps"] == 615, "retained found-cycle scope")
    br = data["binary"]
    need(len(br) == 22 and len({r["c"] for r in br}) == 13, "native binary subset")
    need(all(r["nonbinary"] for r in br)
         and sum(r["nonbinary_b2"] > 0 for r in br) == 21, "same-cell native targets")
    need(sorted({(r["c"],r["K"],r["A"],r["G"],r["admitted"]) for r in br if r["G"]>1})
         == [(59,6,10,5,36),(233,8,13,7,120),(499,10,16,13,410),(1753,12,20,295,300),(2617,9,15,5,504)], "full closing divisor counts")
    # These are bounds for completing a minimum search, not proof that the
    # original height-capped walk census was exhaustive.
    need((data["lower_E_certified"],data["through_E_certified"]) == (31,30), "finite minimum-bound diagnostics")
    lim, found = cell(355,17,27)
    need(lim == 52103 and len(found) == 23, "exceptional cell completed without a walk height cap")
    native = [(sum(e>1 for e in w),m) for m,w in found.items() if gcd(m,355)==1]
    need(min(native) == (5,13781), "original forcing and native gcd in exceptional cell")
    norms = norms_audit()
    need([(r["K"],r["A"],r["necklaces"],r["nonzero_below_D"],r["zero_norm"],r["D_divides"]) for r in norms[:-1]]
         == [(13,21,99,90,0,0),(14,23,143,127,0,0),(16,26,504,412,7,7),(17,27,1144,512,0,0)], "exact full-algebra norm table")
    try:
        from multiples import poly
        poly([2,2],2,4)
    except ValueError:
        pass
    else:
        raise ValueError("coprime-only polynomial must reject noncoprime counts under -O")
    w = [1,2,2]*4
    d = 2**sum(w)-3**len(w)
    need(comb(sum(w)-1,len(w)-1)==75582 and gcd(numer(w),d)==103427, "repetition already enters the sparse regime")
    companions = [companion_survey.run(k,a) for k,a in ((13,21),(14,23))]
    need([(r["binary"],r["with_multiple"],r["large_norm"],r["large_with_multiple"],r["large_with_unit"])
          for r in companions] == [(99,60,42,5,0),(143,89,60,12,0)], "complete finite multiplier counts")
    save("survey",dict(native=data,exceptional_cell=dict(bound=lim,cycles=found),norms=norms,companions=companions))
    checker.check("9449 literal found cycles, exact 22-cell admission counts and four full-algebra norm cells", True)


def main():
    parser = evidence_parser(__doc__, quick=False)
    parser.add_argument("--section", choices=("all","sparse","selection","survey"), default="all")
    args = parser.parse_args()
    OUT.mkdir(exist_ok=True)
    checker = Checker()
    started = time.monotonic()
    try:
        for name,fun in (("sparse",sparse),("selection",selection),("survey",survey)):
            if args.section in ("all",name):
                print("Recomputing " + name, flush=True)
                fun(checker)
                print(f"Completed {name}; elapsed {time.monotonic()-started:.1f}s", flush=True)
    except Exception as exc:
        checker.check("complete exact replay",False,repr(exc))
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
