"""Exact evidence for L2354--L2359 and the coupled-clock repair tests.

From the repository root: uv run --no-sync python -O <this path>.
Python uses integers and Fraction. Full mode also needs a C compiler supporting
unsigned __int128; it rebuilds the complete 5 <= d <= 100000 seed domain with
explicit arithmetic and state-cap refusals. --quick omits only that census.
The other checks reconstruct 400 retained complete changed-forcing sources,
certify all heights and ones tails for 245 declared cores, replay 20 symbolic
additive-excess examples, test 160 height certificates and exact finite lifts,
and replay the conductor failures and seven literal changed-map controls.
Normally a few minutes in full mode and under a minute in quick mode.
No cached success is consumed. No check proves the open uniform supplier or
constructs an ordinary forcing-one cycle. The infinite results use the proofs.
"""

from fractions import Fraction
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

from tools import Checker, evidence_parser


def controls(checker):
    cases = [
        (3, -1, 5, [1, 2]),
        (3, -1, 17, [1, 1, 1, 2, 1, 1, 4]),
        (3, 1, -1, [1]),
        (3, 1, -5, [1, 2]),
        (3, 1, -17, [1, 1, 1, 2, 1, 1, 4]),
        (5, 1, 13, [1, 1, 5]),
        (5, 1, 17, [1, 3, 3]),
    ]
    from seed_distance import val
    for p, f, start, word in cases:
        x = start
        for a in word:
            q = p*x+f
            checker.check(f"literal {p}x+({f}) valuation at {x}", val(q) == a)
            x = q // (1 << a)
        checker.check(f"literal cycle through {start} closes", x == start)
    checker.check("local (213,35) transition remains ordinary",
                  (3*213+1)//128 == 5 and (3*35+1)//2 == 53
                  and val(3*213+1) == 7 and val(3*35+1) == 1)


def census(here, checker):
    compiler = shutil.which("cc")
    if compiler is None:
        raise RuntimeError("Full evidence requires cc with unsigned __int128 support")
    output = here / "output"
    output.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="clock_census_", dir=output) as folder:
        exe = Path(folder) / "retained_domain"
        subprocess.run([compiler, "-O2", "-std=c11", str(here / "util/retained_domain.c"),
                        "-o", str(exe)], check=True)
        result = subprocess.run([str(exe)], check=True, text=True, capture_output=True)
    print(result.stdout, end="")
    checker.check("complete retained-domain all-output calculation",
                  "complete=33332 maxGamma=27 first=46949 single_order_failures=3" in result.stdout
                  and "computed_steps=1216558367 largest_Y=10754074805711" in result.stdout
                  and "split_denominators=9622" in result.stdout)


def main():
    args = evidence_parser(__doc__).parse_args()
    here = Path(__file__).resolve().parent
    sys.path.insert(0, str(here / "util"))
    import mean_denominator, exact_clock_spacings, joint_square_clock, full_clock
    import doubled_core, fermat_seed_family, seed_distance, core_clock_cutoff
    import adjacent_lift, closed_clock_padding, relocation, free_conductor

    checker = Checker()
    means = mean_denominator.main()
    checker.check("400 complete primitive changed-forcing source controls",
                  means["summary"] == dict(sources=400, groups=680,
                                           phase_checks=3197, max_d_bits=195))
    clocks = exact_clock_spacings.main(means["rows"])
    checker.check("exact ternary spacings and actual half-return roots",
                  clocks["summary"]["groups"] == 680
                  and clocks["summary"]["interior_ternary_units"] == 2517)
    joint = joint_square_clock.main()
    checker.check("guarded denominator survives; full H31 fails even-repetition clock",
                  next(r for r in joint if r["d"] == 616318177)["joint_admissible"]
                  and not next(r for r in joint if r["d"] == 2147483647)["joint_admissible"])
    full = full_clock.main()
    checker.check("uniform proof certificates and exact Fermat subset tests",
                  len(full["certificates"]) == 160 and len(full["group_checks"]) == 16
                  and len(full["fermat_subsets"]) == 11)
    cores = doubled_core.main()
    checker.check("all-height certificate for exactly the declared 245 cores",
                  cores["summary"] == dict(cores=245, cylinders=2630040, failures=0,
                                           max_H0=288, max_m=488))
    families = fermat_seed_family.main()
    checker.check("symbolic additive excess family without allocating huge heights",
                  len(families) == 20 and families[1]["k"] == 67)
    distances = seed_distance.main()
    checker.check("nine complete distance controls and eight ternary preloads",
                  len(distances["rows"]) == 9 and len(distances["preloads"]) == 8
                  and all(r["U2_failures"] == 0 for r in distances["rows"]))
    cutoffs = core_clock_cutoff.main()
    checker.check("single-two cone remains unbounded under the tested fixed cofactor bounds",
                  len(cutoffs) == 55 and all(r["interval_not_empty"] for r in cutoffs if r["J"] >= 64))
    lifted = adjacent_lift.main(means["rows"])
    checker.check("three consecutive groups with both ordinary rows and one common sum path",
                  lifted["summary"] == dict(fixtures=14, from_complete_sources=12,
                    windows=28, ordinary_phases=822, max_H=8, max_S_bits=22982,
                    closed_sum_windows=0))
    padding = closed_clock_padding.main(lifted["results"])
    checker.check("all six clock-compatible paddings fail both full conductors",
                  padding["summary"] == dict(cases=6, clocks_passed=6,
                    actual_difference_failures=6, sum_conductor_failures=6, max_n=78, max_b=143))
    short = next(r for r in padding["results"] if r["d"] == 25 and r["J"] == 2)
    checker.check("compact padding witness uses the actual initial-cut sign",
                  short["initial_root"] == 18 and short["n"] == 14 and short["b"] == 23
                  and short["exact_initial"]["S"] == Fraction(2266094175, 3605639)
                  and short["actual_difference_denominator"] == 93245536632625)
    moved = relocation.main()
    checker.check("compact relocation destroys the difference conductor",
                  moved["compact"]["source_pairs"][0] == ["6010127597", "128317817"]
                  and moved["compact"]["new_pairs"][0] == ["4089636737/5", "3886714241/5"])
    free = free_conductor.main()
    checker.check("free conductor lattice is inhabited but the word numerator differs",
                  free["gD"] == 5 and free["gM"] == 6223
                  and free["inverse_pair"] == [17410085941383899931214161, 3958595230275]
                  and not free["word_numerator_equal"])
    controls(checker)
    if args.quick:
        print("QUICK: omitted the complete d<=100000 all-output census only.")
    else:
        census(here, checker)
    print("Exact source identities, fixed-core certificates, finite lifts and conductor failures replayed. "
          "The uniform supplier and E_min remain open.")
    return checker.finish()


if __name__ == "__main__":
    sys.exit(main())
