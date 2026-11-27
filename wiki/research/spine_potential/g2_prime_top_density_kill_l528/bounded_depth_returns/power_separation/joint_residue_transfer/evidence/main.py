"""Finite exact checks for joint residue transfer and its conditional consumers.

Default coverage: all named power/nonpower/periodic/control fixtures; exponent
identities; P5 bands 10,12,16,18,30,37,56,83; grammar bands 10,12,18,30,37,40;
canonical inverse, Haar, multiplicity and entropy certificates; the small
19/12 code census and 539 edge roots of the unresolved 68/43 instance.
The universal arguments and the open correlation bounds are not certified by
these finite checks. Integer/Fraction arithmetic; standard library plus tools.
No saved output is read. --quick omits the largest census and large fixtures.
"""

import contextlib
import io
import json
from pathlib import Path

from tools import Checker, evidence_parser
from util import code_search, cuts, grammar, p5


def captured(run):
    stream = io.StringIO()
    with contextlib.redirect_stdout(stream):
        run()
    return [json.loads(line) for line in stream.getvalue().splitlines() if line]


def main():
    arguments = evidence_parser(__doc__).parse_args()
    checker = Checker()
    output = Path(__file__).with_name("output")
    output.mkdir(exist_ok=True)
    records = {}

    def leg(name, run):
        try:
            rows = captured(run)
            records[name] = rows
            checker.check(name, bool(rows), f"{len(rows)} fresh result records")
            return rows
        except (Exception, SystemExit) as error:
            checker.check(name, False, f"{type(error).__name__}: {error}")
            return []

    leg("exponent_and_cylinders", p5.lift_tests)
    leg("literal_controls", p5.controls)
    leg("p5_multiplicity", grammar.multiplicity)
    leg("grammar_and_entropy", grammar.pressure)
    leg("periodic_cut_instrument", cuts.periodic)

    if not arguments.quick:
        leg("power_cut_instrument", lambda: [cuts.family_Z(3 ** (3*a+2),
            f"power a={a}", vp3=3*a+2) for a in (40806, 1778076)])

        def nonpowers():
            for name in ("weak_fake.json", "strong_fake.json"):
                rec = json.loads((cuts.ASSETS / name).read_text())
                cuts.family_Z(int(rec["U_hex"], 16), name,
                              sample=None if rec["kind"] == "weak" else 97)
        leg("nonpower_cut_instrument", nonpowers)
        leg("root_and_future_cut_instrument", cuts.past_and_future_cuts)
        leg("power_tail_conjugacy", p5.tail_tests)
        leg("broader_fixed_fixtures", grammar.fixtures)
    else:
        print("[scope] quick mode omits large powers, nonpowers and the root-cut replay")

    p5bands = [10, 12, 16, 18, 30, 37] if arguments.quick else [10, 12, 16, 18, 30, 37, 56, 83]
    p5rows = []
    for b in p5bands:
        p5rows += leg(f"p5_band_{b}", lambda b=b: p5.band(b))
    expected_p5 = {18:(37,2,3,0), 30:(351,9,10,0),
                   37:(1081,37,44,0), 56:(31572,1191,1446,0),
                   83:(3761840,143179,174588,0)}
    for row in p5rows:
        if row["b"] in expected_p5:
            checker.check(f"p5_recorded_census_{row['b']}",
                          (row["formal_words"], row["past_count"],
                           row["past_word_mass"], row["full_joint_count"])
                          == expected_p5[row["b"]])
    profiles = leg("p5_profiles", lambda: p5.profiles(p5rows))
    if profiles:
        from fractions import Fraction
        profile_rows = profiles[0]["survival_profiles"]
        checker.check("selected_p5_unit_tests", all(
            Fraction(*r["word_mass_distortion"]) <= 1
            for r in profile_rows if r["near_phase"]))
        counter = next(r for r in profile_rows if r["b"] == 30)
        checker.check("weakened_density_counterexample",
                      counter["max_distortion"] == [32768,387]
                      and counter["at_time"] == 11 and counter["survivors"] == 2)
    selected = [b for b in range(3,84)
                if 20*3**p5.threshold(1 << b) < 21*2**(b+1)]
    checker.check("all_selected_bands_through_83", selected == [18,37,56,83])
    leg("periodic_coverage_and_formal_h2", lambda: p5.coverage_tests(p5rows))
    grows = []
    for b in ([10, 12, 18, 30] if arguments.quick else [10, 12, 18, 30, 37, 40]):
        grows += leg(f"grammar_band_{b}", lambda b=b: grammar.grammar_band(b))
    expected_g = {10:(34,15,0), 12:(89,15,0), 18:(377,188,0),
                  30:(17711,5501,1), 37:(121393,58996,0), 40:(317811,137272,0)}
    for row in grows:
        checker.check(f"grammar_recorded_census_{row['b']}",
                      (row["formal_words"], row["past_count"], row["full_joint_count"])
                      == expected_g[row["b"]])
    profiles = leg("grammar_profiles", lambda: grammar.grammar_profiles(grows))
    if profiles:
        from fractions import Fraction
        checker.check("selected_grammar_unit_tests", all(
            Fraction(r["ratio"]) <= 1 for r in profiles[0]["profiles"]
            if r["selected_phase"]))
        witness = profiles[0]["full_joint_witness"]
        checker.check("literal_grammar_full_hit", witness["root"] == 8555498
                      and witness["future_time"] == 31)


    def code_checks():
        small = code_search.exhaustive_small()
        p5.require(small["candidates"] == 133 and not small["full_hits"],
                   "complete small-code finite census")
        L, O = 68, 43
        A, power = code_search.maximum_carry(L, O), 3**O
        p5.require(A == 88451628890023258294538, "maximum code carry")
        ceildiv = lambda a, b: -((-a) // b)
        outer_lo = ceildiv((1 << (2*L-1)) - A, power)
        outer_hi = ((1 << (2*L)) - 1) // power
        inner_lo = ceildiv(1 << (2*L-1), power)
        inner_hi = ((1 << (2*L)) - 1 - A) // power
        tested = 0
        for interval in (range(outer_lo, inner_lo), range(inner_hi+1, outer_hi+1)):
            for root in interval:
                tested += 1
                try:
                    code_search.replay(root, L, O)
                except ArithmeticError:
                    continue
                raise ArithmeticError("unexpected valid edge-root witness")
        p5.require(tested == 539, "complete edge intervals")
        print(json.dumps(dict(small=small, maximum_carry=A,
                              inner_interval=[inner_lo, inner_hi],
                              edge_roots_checked=tested, large_interior="open")))
    leg("finite_code_instance", code_checks)
    (output / "checks.json").write_text(json.dumps(records, indent=2) + "\n")
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
