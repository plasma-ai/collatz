"""Replay exact renewal evidence; default includes all 9,000,000-source rows.

Run from the repository root with uv run --no-sync python <this file>.
Dependencies: the repository Python environment (NumPy and tools.Checker).
The finite row theorem combines complete enumeration with the analytic tail
in L8939. Other panels are falsification tests, not uniform estimates.
Integer orbit arithmetic, rational fourth-root enclosures, and checked int64
operations supply decisions; printed floating values are diagnostic only.
Expected runtime: tens of seconds, single-threaded, below 4 GiB.
"""

from fractions import Fraction
from collections import Counter
import json
from pathlib import Path
import sys

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
ASSETS = HERE / "assets"
sys.path.insert(0, str(HERE / "util"))

from arithmetic import renewal, ratio_fourth, step  # noqa: E402
import boundaries  # noqa: E402
import elementary  # noqa: E402
import kernels  # noqa: E402
import rows  # noqa: E402
import max_envelope  # noqa: E402
import window_cohorts  # noqa: E402
import source_transport  # noqa: E402
import moment_gains  # noqa: E402


def require(ok, detail):
    if not ok:
        raise AssertionError(detail)


def witness_checks():
    paths = sorted(ASSETS.glob("operator_witness_*.json"))
    require(len(paths) == 14, "all 14 operator certificates are required")
    full, exterior, terms = set(), set(), 0
    for path in paths:
        data = json.loads(path.read_text())
        n, y, scale = data["depth"], data["endpoint"], data["denominator"]
        require(n > 0 and y > 0 and scale > 0, "certificate domain")
        sources = data["sources"]
        require(len({r["m"] for r in sources}) == len(sources), "distinct source atoms")
        total = 0
        for row in sources:
            m = row["m"]
            require(m > 0 and row["lower_numerator"] >= 0, "positive source and lower root")
            x, o, t = m, 0, 0
            for _ in range(n):
                x, oi, ti = renewal(x)
                o += oi
                t += ti
            require((x, o, t) == (y, row["o"], row["t"]), "forward witness replay")
            q = ratio_fourth(m, y, o, t)
            lower = row["lower_numerator"]
            require(lower**4*q.denominator <= scale**4*q.numerator, "lower root enclosure")
            total += lower
            terms += 1
        require(total == data["summed_lower_numerator"] and total > scale, "row exceeds one")
        if "exterior" in path.name:
            require(y > 2 and all(r["m"] > 2 for r in sources), "exterior row")
            exterior.add(n)
        else:
            full.add(n)
    require(full == {2, 4, 8, 12, 14, 16, 20, 24, 32}, "full-depth coverage")
    require(exterior == {2, 4, 8, 12, 14}, "exterior-depth coverage")
    print(f"Replayed {len(paths)} certificates, {terms} source terms.")


def single_term_checks():
    data = json.loads((ASSETS / "single_term_witnesses.json").read_text())
    require(len(data) == 66, "all 66 single-term certificates are required")
    require(len({(int(r["m"]), r["N"]) for r in data}) == 66, "distinct source-depth pairs")
    counts = Counter()
    for row in data:
        m, n = int(row["m"]), row["N"]
        require(m >= 3 and 12 <= n <= 17, "single-term certificate domain")
        x, o, t = m, 0, 0
        for _ in range(n):
            x, oi, ti = renewal(x)
            o += oi
            t += ti
            require(x >= 3, "every renewal point is exterior")
        require((x, o, t) == (int(row["y"]), row["O"], row["T"]), "single-term forward replay")
        require(2 ** boundaries.v3(m + 1) == row["a_m"] and
                2 ** boundaries.v3(x + 1) == row["a_y"], "single-term valuation fields")
        require(ratio_fourth(m, x, o, t) > 1, "single term exceeds the entire allowed row")
        counts[n] += 1
    require(dict(counts) == {12: 2, 13: 1, 14: 1, 15: 2, 16: 20, 17: 40}, "single-term depth coverage")
    pinned = next(r for r in data if int(r["m"]) == 193750432677795965819 and r["N"] == 16)
    require((int(pinned["y"]), pinned["O"], pinned["T"]) ==
            (39191921826368811259324, 661, 1040), "L8936 displayed witness")
    require(3 ** 12 > 2 ** 19 and 661 == 55 * 12 + 1 and 1040 < 55 * 19,
            "short integer proof that the displayed coefficient exceeds one")
    print(f"Replayed {len(data)} exterior single-term counterexamples at depths 12 through 17.")


def prescribed_atoms():
    # Exact one-step and complete-even-resolvent failure controls.
    require(ratio_fourth(26, 13, 0, 1) == Fraction(1101463552, 14348907), "x13 spike")
    require(ratio_fourth(26, 20, 1, 2) == Fraction(1075648, 19683), "x20 reset spike")
    require(ratio_fourth(11, 13, 2, 3) > 1, "same-band scalar failure")
    for j in (3, 5, 8, 16, 32, 64, 128):
        m, y = 3*2**(j-1)-1, (3**j-1)//2
        require(renewal(m) == (y, j-1, j), "moving renewal spike orbit")
        predicted = Fraction(16, 3**6) * Fraction(3, 2)**(6*j) * (1+Fraction(1, 3**j))**5
        require(ratio_fourth(m, y, j-1, j) == predicted, "moving spike ratio")
        m, y = 2**(j+1)-1, 2*3**j-1
        require(renewal(m) == (y, j, j), "all-odd renewal orbit")
        require(ratio_fourth(m, y, j, j) == Fraction(3**6, 2**10)**j, "all-odd source price")
    # Ordinary finite Green sums include time zero and never kill at cycle entry.
    targets = [(27,22,"35.0718","35.0719"), (27,55,"110.3283","110.3285"),
               (31,22,"36.6610","36.6612"), (31,55,"107.4351","107.4354"),
               (63728127,100,"540.5983","540.5986"),
               (63728127,375,"1533.3019","1533.3023")]
    for m, horizon, lo, hi in targets:
        x, o, upper = m, 0, 0
        denominator = 2**40
        for t in range(horizon+1):
            upper += rows.upper_root(Fraction(3**o, 2**t), denominator)
            o += x & 1
            x = step(x)
        lower = Fraction(upper-horizon-1, denominator)
        upper = Fraction(upper, denominator)
        require(Fraction(lo) < lower <= upper < Fraction(hi), "ordinary partial Green enclosure")
        print(f"F_{horizon}({m}) lies in ({lo}, {hi}).")


def panel_checks():
    samples = set(json.loads((ASSETS / "structured_sources.json").read_text()))
    require(len(samples) == 76 and all(isinstance(m, int) and m > 0 for m in samples), "structured source domain")
    samples.update([13, 20, 27, 31, 63728127])
    for j in (3,5,8,12,20,32,50,80,128,200,320,500,800):
        samples.update(c*2**j-1 for c in (1,3,5,7))
        samples.update([3**j-1, (3**j-1)//2])
    for m in sorted(samples):
        x, o, t = m, 0, 0
        for _ in range(16):
            x, oi, ti = renewal(x)
            o += oi
            t += ti
        if x > 2:
            require(16*ratio_fourth(m, x, o, t) < 1, "structured single-source half-factor test")
    witnesses = json.loads((ASSETS / "inverse_sources.json").read_text())
    require(len(witnesses) == 180, "inverse witness coverage")
    depths16 = set()
    for w in witnesses:
        m, y, n = int(w["source"]), int(w["target"]), w["depth"]
        require(m > 2 and y > 2 and 1 <= n <= 20, "inverse witness domain")
        x, o, t = m, 0, 0
        for _ in range(n):
            x, oi, ti = renewal(x)
            o += oi
            t += ti
        require((x, o, t) == (y, w["o"], w["t"]), "inverse source forward replay")
        if n == 16:
            depths16.add(y)
            require(16*ratio_fourth(m, y, o, t) < 1, "inverse single-source half-factor test")
    require(len(depths16) == 9, "all nine nonempty inverse tests at depth 16")
    kernels.selected_excursions()


def row_checks():
    params = json.loads((ASSETS / "row_parameters.json").read_text())
    require(params == dict(source_cutoff=9000000, depth=16, endpoint_range=[3,40], denominator=2**48), "full row parameters")
    result = rows.run()
    require(len(result["rows"]) == 38 and result["exact_A_M"] == 17956156, "full row coverage")
    largest = max(result["rows"], key=lambda r: Fraction(r["total_upper_numerator"], r["total_upper_denominator"]))
    require(largest["endpoint"] == 40, "largest retained row enclosure")
    require(Fraction(largest["total_upper_numerator"], largest["total_upper_denominator"]) ==
            Fraction(15417258070782743199173, 42221246506598400000000), "exact displayed enclosure")


def main():
    parser = evidence_parser(__doc__, quick=True)
    parser.add_argument("--section", choices=("all", "controls", "witnesses", "rows", "envelope", "transport"), default="all")
    args = parser.parse_args()
    checker = Checker()
    if args.quick:
        print("Reduced coverage: full 9,000,000-source row theorem is omitted.")
    checks = []
    if args.section in ("all", "controls"):
        checks += [("prescribed source atoms and ordinary partial masses", prescribed_atoms),
                   ("two-renewal exact constants", elementary.two_renewal_bound),
                   ("size-window countermodel", elementary.windows_only),
                   ("finite lift identities", elementary.lifting_test),
                   ("finite boundary and native control identities", boundaries.run),
                   ("odd kernel and positive carry", kernels.kernel_checks),
                   ("fixed ordinary and odd clocks", kernels.fixed_clock_obstruction),
                   ("finite structured, inverse, and phase panels", panel_checks)]
    if args.section in ("all", "witnesses"):
        checks.append(("exact finite operator refutations", witness_checks))
        checks.append(("exterior single-term counterexamples through depth 17", single_term_checks))
    if args.section in ("all", "envelope"):
        checks.append(("finite maximum envelopes and source-pulse boundaries", max_envelope.run))
        checks.append(("complete-band open-window cohort counterexamples", window_cohorts.run))
    if args.section in ("all", "transport"):
        checks.append(("all-odd source transport and complete short envelope", source_transport.run))
        checks.append(("complete-band squared maximum-gain counterexamples", moment_gains.run))
    if args.section in ("all", "rows") and not args.quick:
        checks.append(("complete infinite-source rows at endpoints 3 through 40", row_checks))
    for name, fn in checks:
        try:
            fn()
        except Exception as exc:
            checker.check(name, False, f"{type(exc).__name__}: {exc}")
        else:
            checker.check(name, True)
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
