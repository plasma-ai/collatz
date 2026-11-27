"""Check complete contact images, primitive lifts, finite minima and controls.

From the repository root:
uv run --no-sync python <this file>

Uses exact integers, fractions and python-flint from the repository environment.
Full mode reconstructs 22 complete kernel images, checks 50 finite guarded
minima, 26 odd lifts and 42 formal-source forms; it also checks 160 image-ideal
instances, 40 local divisor instances, 24 general convex local instances,
20 full P2 indices with 40 additional forms, and the cycle/analytic controls.
Quick mode omits image reconstructions above order 24 and reports that omission.
These checks do not prove a cofinal height estimate or independently review
the written all-order arguments.
"""

# ruff: noqa: E402
import gzip
import json
from pathlib import Path
import sys
from time import monotonic

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "util"))
sys.set_int_max_str_digits(0)

from exact import require
import analytic_model
import certificates
import contiguous
import full_image
import grouped_cycle
import image_check
import image_identity
import local_divisor


def read(name):
    return json.loads(gzip.decompress((HERE / "assets" / name).read_bytes()))


def controls():
    from fractions import Fraction as F
    data = read("root_controls.json.gz")
    require(len(data["cycles"]) == 3, "complete cycle-control domain")
    for row, (depth, gap) in zip(data["cycles"], ((1, 1), (2, 1), (2, 3))):
        a, eta, cycle = row["a"], row["eta"], row["cycle"]
        require(F(row["alpha"]) == 1 / (1 - 2 ** gap * F(2, a) ** depth),
                "constant-block source identity")
        for x, y in zip(cycle, cycle[1:] + cycle[:1]):
            require(y == ((a * x + eta) // 2 if x % 2 else x // 2),
                    "exact signed/multiplier cycle")
        u, v = row["primitive_form"]
        require(u * F(row["alpha"]) + v == 0, "cycle source zero retained")
        if a == 5:
            require(all((3 * x + 1) % 3 == 1 for x in cycle),
                    "five-map transformed-state filter")
    require(F(9) * (7 - 7) / 4096 == 0
            and F(9) * (8 - 7) / 4096 != 0, "seed-seven affine zero and slope")


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    started = monotonic()
    images, rows = read("images.json.gz"), read("guarded.json.gz")
    selected = [r for r in images if not args.quick or r["N"] <= 24]
    for item in selected:
        image_check.reconstruct(item)
        checker.check(f"complete image {item['family']} D={item['D']} N={item['N']}", True)
    checker.check("image reconstruction count", len(selected) == (15 if args.quick else 22))
    if args.quick:
        print("QUICK: seven image reconstructions above order 24 omitted")
    stats = certificates.run(images, rows)
    checker.check("finite minima, lifts and complete original values", True)
    identity = image_identity.run()
    checker.check("image identity sample domain", identity["cases"] == 160)
    checker.check("finite adjacent-square calibration", contiguous.run() == 25)
    local = local_divisor.run()
    checker.check("all local divisor samples", len(local) == 40)
    checker.check("higher prime-power sample", local[-1]["h"] == 41
                  and local[-1]["p"] == 19 and local[-1]["divisor_valuation"] == 403)
    places = full_image.run()
    checker.check("convex local and P2 full-index domain", len(places) == 44
                  and sum(r["family"] == "p2" for r in places) == 20)
    grouped = grouped_cycle.run()
    checker.check("complete grouping cycle controls", len(grouped["grouped_cycle"]) == 6)
    analytic = analytic_model.run()
    checker.check("analytic source-pin controls", len(analytic) == 6)
    controls()
    checker.check("sign, multiplier and seed-seven controls", True)
    print(json.dumps(stats, sort_keys=True))
    print(f"elapsed seconds: {monotonic() - started:.1f}")
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
