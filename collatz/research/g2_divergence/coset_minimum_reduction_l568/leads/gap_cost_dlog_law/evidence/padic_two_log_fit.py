#!/usr/bin/env python3
"""Exact census plus certified Bugeaud--Laurent zero-run fit.

The finite census uses Python integers only.  Every logarithm used in the
specialization of Bugeaud--Laurent (1996), Theorem 3, is enclosed by rational
intervals obtained from the atanh series

    log(x) = 2 * sum_{k >= 0} z^(2k+1)/(2k+1), z=(x-1)/(x+1),

after exact power-of-two range reduction.  Thus every reported integer upper
bound is obtained by flooring a *rational upper enclosure*, not by floating
point.

The output destination is explicit and defaults beside this script.  The
repository root is an explicit input because this scratch driver reconciles
against two tracked ground-truth JSON files.
"""

from __future__ import annotations

import argparse
import json
import platform
import sys
from dataclasses import dataclass
from fractions import Fraction
from functools import lru_cache
from pathlib import Path

if hasattr(sys, "set_int_max_str_digits"):
    # Certified interval numerators are intentionally much larger than the
    # default defensive formatting threshold.
    sys.set_int_max_str_digits(0)


@dataclass(frozen=True)
class Interval:
    lo: Fraction
    hi: Fraction

    def __post_init__(self) -> None:
        if self.lo > self.hi:
            raise ValueError("reversed interval")

    @staticmethod
    def point(q: int | Fraction) -> "Interval":
        qf = Fraction(q)
        return Interval(qf, qf)

    def __add__(self, other: "Interval") -> "Interval":
        return Interval(self.lo + other.lo, self.hi + other.hi)

    def __mul__(self, other: "Interval") -> "Interval":
        products = (
            self.lo * other.lo,
            self.lo * other.hi,
            self.hi * other.lo,
            self.hi * other.hi,
        )
        return Interval(min(products), max(products))

    def reciprocal(self) -> "Interval":
        if self.lo <= 0:
            raise ValueError("reciprocal interval crosses zero")
        return Interval(1 / self.hi, 1 / self.lo)

    def __truediv__(self, other: "Interval") -> "Interval":
        return self * other.reciprocal()

    def pow_nat(self, n: int) -> "Interval":
        if n < 0 or self.lo < 0:
            raise ValueError("unsupported interval power")
        return Interval(self.lo**n, self.hi**n)


def _pow2(e: int) -> Fraction:
    return Fraction(1 << e, 1) if e >= 0 else Fraction(1, 1 << (-e))


def _ln_unit_bounds(x: Fraction, terms: int) -> Interval:
    """Certified log(x) enclosure for 1 <= x <= 2."""
    if not (1 <= x <= 2):
        raise ValueError(f"unit-range log input {x}")
    if x == 1:
        return Interval.point(0)
    z = (x - 1) / (x + 1)
    z2 = z * z
    power = z
    partial = Fraction(0)
    for k in range(terms):
        partial += power / (2 * k + 1)
        power *= z2
    lower = 2 * partial
    # Positive-tail majorant: 1/(2k+1) <= 1/(2N+1).
    remainder = 2 * power / ((2 * terms + 1) * (1 - z2))
    return Interval(lower, lower + remainder)


@lru_cache(maxsize=None)
def _ln2_bounds(terms: int) -> Interval:
    return _ln_unit_bounds(Fraction(2), terms)


@lru_cache(maxsize=None)
def ln_fraction_bounds(x: Fraction, terms: int = 40) -> Interval:
    """Certified natural-log enclosure of a positive rational."""
    if x <= 0:
        raise ValueError("log input must be positive")
    if x == 1:
        return Interval.point(0)
    if x < 1:
        inv = ln_fraction_bounds(1 / x, terms)
        return Interval(-inv.hi, -inv.lo)

    # Exact e with 1 <= x/2^e < 2.
    e = x.numerator.bit_length() - x.denominator.bit_length()
    while x < _pow2(e):
        e -= 1
    while x >= _pow2(e + 1):
        e += 1
    y = x / _pow2(e)
    unit = _ln_unit_bounds(y, terms)
    l2 = _ln2_bounds(terms)
    if e >= 0:
        return Interval(unit.lo + e * l2.lo, unit.hi + e * l2.hi)
    return Interval(unit.lo + e * l2.hi, unit.hi + e * l2.lo)


def ln_interval(x: Interval, terms: int = 40) -> Interval:
    if x.lo <= 0:
        raise ValueError("log interval must be positive")
    lo = ln_fraction_bounds(x.lo, terms).lo
    hi = ln_fraction_bounds(x.hi, terms).hi
    return Interval(lo, hi)


def floor_fraction(q: Fraction) -> int:
    return q.numerator // q.denominator


def v2(n: int) -> int:
    if n == 0:
        raise ValueError("v2(0)")
    n = abs(n)
    return (n & -n).bit_length() - 1


def pure_power_of_three(m: int) -> int | None:
    """Return t for m=3^t, otherwise None."""
    if m < 1:
        return None
    t = 0
    while m % 3 == 0:
        m //= 3
        t += 1
    return t if m == 1 else None


def internal_runs(n: int, bits: int) -> list[tuple[int, int, int]]:
    """Rows (length, first_zero_bit, last_zero_bit), bracketed by ones."""
    positions = [i for i in range(bits) if (n >> i) & 1]
    return [
        (b - a - 1, a + 1, b - 1)
        for a, b in zip(positions, positions[1:])
        if b > a + 1
    ]


def bl_theorem3_cap(d: int, m: int, terms: int = 40) -> dict[str, object]:
    """Specialize BL96 Theorem 3 to 3^d - (1/m)^1.

    For m not a power of 3, alpha_1=3 and alpha_2=1/m are
    multiplicatively independent.  At p=2 over Q, D=f=g=1.  We choose
    A_1=3 and A_2=m, which meet log A_i >= max(h(alpha_i),log 2).

    The paper's b' is d/log(m) + 1/log(3), and

      v_2(3^d m-1)
        <= 48/(log 2)^4
           * max(log b' + log log 2 + 0.4, 10 log 2, 10)^2
           * log 3 * log m.
    """
    if d < 1 or m < 1 or m % 2 == 0:
        raise ValueError("expected d>=1 and positive odd m")
    dep = pure_power_of_three(m)
    if dep is not None:
        exponent = d + dep
        exact = 1 if exponent % 2 else 2 + v2(exponent)
        return {
            "case": "multiplicatively_dependent_LTE",
            "m_power_of_three_exponent": dep,
            "bound_floor": exact,
            "first_forbidden_total_valuation": exact + 1,
            "source": "elementary LTE, not BL96",
        }

    l2 = ln_fraction_bounds(Fraction(2), terms)
    l3 = ln_fraction_bounds(Fraction(3), terms)
    lm = ln_fraction_bounds(Fraction(m), terms)
    bprime = Interval.point(d) / lm + Interval.point(1) / l3
    log_bprime = ln_interval(bprime, terms)
    log_log_2 = ln_interval(l2, terms)
    first = log_bprime + log_log_2 + Interval.point(Fraction(2, 5))
    ten_log_2 = Interval(10 * l2.lo, 10 * l2.hi)
    h_lower = max(first.lo, ten_log_2.lo, Fraction(10))
    h_upper = max(first.hi, ten_log_2.hi, Fraction(10))

    # Rational lower and upper enclosures of the complete Theorem-3 RHS.
    rhs_lower = (
        Fraction(48, 1)
        / (l2.hi**4)
        * (h_lower**2)
        * l3.lo
        * lm.lo
    )
    rhs_upper = (
        Fraction(48, 1)
        / (l2.lo**4)
        * (h_upper**2)
        * l3.hi
        * lm.hi
    )
    floor_lower = floor_fraction(rhs_lower)
    floor_upper = floor_fraction(rhs_upper)
    if floor_lower != floor_upper:
        raise AssertionError(
            "increase log-series precision: RHS floor not yet certified"
        )
    cap = floor_upper
    return {
        "case": "BL96_Theorem_3",
        "parameters": {
            "p": 2,
            "D": 1,
            "f": 1,
            "g": 1,
            "alpha_1": "3",
            "alpha_2": f"1/{m}",
            "b_1": d,
            "b_2": 1,
            "A_1": "3",
            "A_2": str(m),
        },
        "bound_floor": cap,
        "bound_floor_certification": "matching rational lower/upper floors",
        "first_forbidden_total_valuation": cap + 1,
        "rational_interval_floor": [floor_lower, floor_upper],
        "log_series_terms": terms,
        "source": "Bugeaud--Laurent 1996, Theorem 3",
    }


def event_row(
    d: int,
    residue: int,
    run: tuple[int, int, int],
    *,
    fit_theorem: bool = True,
) -> dict[str, object]:
    length, lo, hi = run
    m = residue % (1 << lo)
    total_v = v2(pow(3, d) * m - 1)
    if total_v != hi + 1:
        raise AssertionError((d, run, m, total_v))
    row: dict[str, object] = {
        "d": d,
        "run": length,
        "zero_bits": [lo, hi],
        "preceding_one_bit": lo - 1,
        "following_one_bit": hi + 1,
        "prefix_m": str(m),
        "prefix_bits": m.bit_length(),
        "exact_total_valuation": total_v,
    }
    if fit_theorem:
        fit = bl_theorem3_cap(d, m)
        cap = int(fit["bound_floor"])
        if total_v > cap:
            raise AssertionError("published bound contradicted by exact event")
        row.update(
            {
                "theorem_fit": fit,
                "theorem_run_cap": cap - lo,
                "observed_to_cap_slack": cap - total_v,
            }
        )
    return row


def scan_64(max_d: int, bits: int) -> tuple[dict[str, object], dict[int, dict[str, object]]]:
    modulus = 1 << bits
    mask = modulus - 1
    inv3 = pow(3, -1, modulus)
    residue = 1
    global_best: tuple[int, int, int, int, int] = (0, 0, 0, -1, 0)
    bins: dict[int, tuple[int, int, int, int, int]] = {}
    for d in range(1, max_d + 1):
        residue = (residue * inv3) & mask
        run = max(internal_runs(residue, bits), default=(0, 0, -1))
        length, lo, hi = run
        row = (length, d, lo, hi, residue)
        if length > global_best[0]:
            global_best = row
        b = d.bit_length() - 1
        if b not in bins or length > bins[b][0]:
            bins[b] = row

    _, d, lo, hi, residue = global_best
    global_row = event_row(d, residue, (global_best[0], lo, hi))
    bin_rows: dict[int, dict[str, object]] = {}
    for b, (length, bd, blo, bhi, bresidue) in sorted(bins.items()):
        # Reconciliation needs the exact census row, not twenty additional
        # expensive transcendental fits.  The global maximum and named deep
        # witness receive the theorem fit.
        bin_rows[b] = event_row(
            bd, bresidue, (length, blo, bhi), fit_theorem=False
        )
    return global_row, bin_rows


def reconcile_recorded(
    root: Path,
    global_row: dict[str, object],
    bin_rows: dict[int, dict[str, object]],
    deep_row: dict[str, object],
    max_d: int,
    bits: int,
) -> dict[str, object]:
    base = (
        root
        / "collatz/research/g2_divergence/coset_minimum_reduction_l568/leads"
        / "gap_cost_dlog_law/evidence"
    )
    recorded = json.loads((base / "output.json").read_text())
    recorded_deep = json.loads((base / "deep_output.json").read_text())
    if recorded["bounds"]["zero_run_d"] != f"1..{max_d}":
        raise AssertionError("requested max_d does not match recorded census")
    if recorded["bounds"]["zero_run_bits"] != bits:
        raise AssertionError("requested bits does not match recorded census")
    expected_global = recorded["zero_run_global_max"]
    if (global_row["run"], global_row["d"]) != (
        expected_global["run"],
        expected_global["d"],
    ):
        raise AssertionError("64-bit global maximum mismatch")
    for b, row in bin_rows.items():
        expected = recorded["zero_run_dyadic_bin_maxima"][str(b)]
        if (row["run"], row["d"]) != (expected["run"], expected["d"]):
            raise AssertionError(f"dyadic-bin mismatch at {b}")

    cert = recorded_deep["first_failure_certificate"]
    if (
        deep_row["d"] != cert["d"]
        or deep_row["run"] != cert["run"]
        or deep_row["zero_bits"] != cert["zero_bits"]
        or deep_row["prefix_m"] != cert["least_positive_representative_m"]
    ):
        raise AssertionError("deep witness mismatch")
    return {
        "tracked_64_bit_global_and_all_dyadic_bins_match": True,
        "tracked_deep_first_witness_matches": True,
        "tracked_files": [
            str(base.relative_to(root) / "output.json"),
            str(base.relative_to(root) / "deep_output.json"),
        ],
    }


def write_report(path: Path, result: dict[str, object]) -> None:
    global_row = result["scan_64"]["global_max"]
    deep = result["deep_witness"]
    text = f"""# Certified p-adic two-log fit

## Result

The integer-exact rerun agrees with the tracked 64-bit census through
`d={result['bounds']['max_d']}` (global maximum and every dyadic-bin
maximum) and with the tracked deep witness at `d=5`.

For a zero run from bits `j` through `j+r-1`, let `m` be the low `j`-bit
prefix of `3^(-d)` in `Z_2`.  Then

    v_2(3^d m - 1) = j+r.

If `m` is not a power of 3, Bugeaud--Laurent (1996), Theorem 3 applies
to `alpha_1=3`, `alpha_2=1/m`, `b_1=d`, `b_2=1`.  At `p=2` over `Q`,
`D=f=g=1`, and with `A_1=3`, `A_2=m` its explicit bound is

    v_2(3^d m-1) <= 48/(log 2)^4 *
      max(log b' + log log 2 + 0.4, 10 log 2, 10)^2 *
      log 3 * log m,
    b' = d/log m + 1/log 3.

Every logarithm used below was enclosed by exact rational atanh-series
bounds; the printed caps are floors of rational upper enclosures.
Power-of-3 prefixes are handled separately by exact LTE.

## Named events

* 64-bit global maximum: `d={global_row['d']}`, zero bits
  `{global_row['zero_bits']}`, run `{global_row['run']}`, exact total
  valuation `{global_row['exact_total_valuation']}`.  Published cap:
  `{global_row['theorem_fit']['bound_floor']}`; hence its run cap at this
  offset is `{global_row['theorem_run_cap']}`.
* Deep coefficient-2 counterexample: `d={deep['d']}`, zero bits
  `{deep['zero_bits']}`, run `{deep['run']}`, prefix
  `m={deep['prefix_m']}`, exact total valuation
  `{deep['exact_total_valuation']}`.  Published cap:
  `{deep['theorem_fit']['bound_floor']}`; first total valuation excluded
  by the fitted theorem is
  `{deep['theorem_fit']['first_forbidden_total_valuation']}`.

## Verdict

The published theorem is valid here but quantitatively inert at the
recorded scales.  More importantly, its right side contains `log m`,
which is of order the offset `j`; after subtracting `j` it permits a run
linear in `j`.  It therefore supplies an explicit per-prefix cap, not an
offset-uniform polylogarithmic cap in `d`.  A useful bridge needs extra
arithmetic controlling the moving prefix height; merely importing the
two-log theorem does not sharpen the lead's failed coefficient-2 law.

The sign-site is the `-1` in `3^d m-1`, equivalently the `-1` of the
anchor hop's `2^g-1` carry.  The theorem itself is sign-blind; the
Collatz orientation enters only when this congruence is identified with
the positive carry.
"""
    path.write_text(text)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, required=True)
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path(__file__).resolve().with_name("padic_fit_output"),
    )
    parser.add_argument("--max-d", type=int, default=1_000_000)
    parser.add_argument("--bits", type=int, default=64)
    args = parser.parse_args()
    if args.max_d != 1_000_000 or args.bits != 64:
        raise SystemExit("record reconciliation is pinned to max_d=1000000, bits=64")

    root = args.root.resolve()
    output_dir = args.output_dir.resolve()
    output_dir.mkdir(parents=True, exist_ok=True)

    global_row, bin_rows = scan_64(args.max_d, args.bits)

    deep_d = 5
    deep_bits = 256
    deep_residue = pow(pow(3, deep_d), -1, 1 << deep_bits)
    deep_runs = internal_runs(deep_residue, deep_bits)
    target = next(run for run in deep_runs if run[1:] == (74, 80))
    deep_row = event_row(deep_d, deep_residue, target)

    reconciliation = reconcile_recorded(
        root,
        global_row,
        bin_rows,
        deep_row,
        args.max_d,
        args.bits,
    )
    result = {
        "arithmetic": "Python arbitrary-precision integers + Fraction intervals; no floats",
        "python": platform.python_version(),
        "bounds": {"max_d": args.max_d, "bits": args.bits},
        "source_specialization": {
            "paper": "Y. Bugeaud and M. Laurent, JNT 61 (1996), 311-342",
            "doi": "10.1006/jnth.1996.0152",
            "result": "Theorem 3",
        },
        "scan_64": {
            "global_max": global_row,
            "dyadic_bin_maxima": {str(k): v for k, v in bin_rows.items()},
        },
        "deep_witness": deep_row,
        "reconciliation": reconciliation,
        "structural_fit_verdict": {
            "per_prefix_effective_cap": True,
            "offset_uniform_polylog_cap_in_d": False,
            "obstruction": (
                "Theorem-3 RHS contains log(m), and log(m) scales with "
                "the zero-run offset j."
            ),
        },
    }
    (output_dir / "results.json").write_text(json.dumps(result, indent=2, sort_keys=True))
    write_report(output_dir / "report.md", result)
    print(json.dumps({"status": "ok", "output_dir": str(output_dir)}, sort_keys=True))


if __name__ == "__main__":
    main()
