#!/usr/bin/env python3
"""Finite certificates of the entropy route to an explicit density constant.

From the repository root: uv run --no-sync python <this path> [--quick].
The default run rebuilds both integer kernels with a C++17 compiler that has
unsigned __int128 (the one CXX names, else c++) and runs every certificate.
--quick skips the level-17 kernel and reads its retained record from assets/;
it still rebuilds the depth-22 kernel. Measured cost: under a minute and
under 2 GB of memory for the default run, a few seconds for --quick.

Checked clauses. Section numbers are those of the owning research pages.
(a) Kernels. certify_small_digit_information.cpp, run to level 17, prints the
    enclosures J_h <= numerator/denominator of Section 5 and reproduces the
    retained record line for line. certify_joint_initial_mass_22.cpp prints
    the depth-22 joint mass of Section 8.4 and reproduces its retained record,
    apart from the floating-point rendering on the record's last line.
(b) Section 4. The 1760 interval comparisons behind J_h <= 6 2^128 h^-7, the
    largest ratio below 0.856833 at (a, i) = (100, 7).
(c) Section 5. The bounds J_h < 2/p_h for 3 <= h <= 17 follow from the
    kernel's enclosures; the harmonic profile on 1683 bins below 2^30, with
    179748 candidate rows and largest ratio below 0.810529 in the bin
    [16930649, 17099956); the scalar inequalities of the induction past 2^30.
(d) Section 6. The continuous-reference profile with 1729349 candidate rows
    and largest ratio below 0.677, hence J_h <= 6 2^96 h^-7.
(e) Section 8. The startup at d = 385000: every scalar gate, the packing
    margin for 0 <= j < 320 with least value 3233.25, and the propagation sum
    below 13/10 from the profile of (d) and the mass of (a).
(f) Section 9. The conductor intervals of Theorem 9.1 cover every conductor
    from 327503 through 4055466, with Fourier margin 2212347/20, by two
    implementations of the same closed-form bounds that share only require.
(g) Sections 10 to 14. The terminal, census, clock, seed and tower gates of
    certify_fixed_length_terminal_19.py.

Arithmetic: integers and Fraction in Python; fixed-point integers with
explicit error bounds in the kernels. Floating point is used only to print.
Each certificate states its obligations as require(...) calls, which raise
under python -O too; this entry point records each certificate as one check
through tools.Checker and pins the figures the pages quote.

Limits. These programs check finite inequalities and enclosures. They do not
check the entropy inequalities, the transport and census lemmas, the routing
construction, the local-limit count, or the theorem of Vandehey that Section 9
imports; those are the written arguments of the pages.
"""

from __future__ import annotations

import os
import shutil
import subprocess
from fractions import Fraction
from pathlib import Path
from typing import Callable

from util.require import CertificateFailure, require

from tools import Checker, evidence_parser


HERE = Path(__file__).resolve().parent
ASSETS = HERE / 'assets'
OUTPUT = HERE / 'output'
SMALL_DIGIT = 'small_digit_information_results_17.txt'
JOINT_MASS = 'joint_initial_mass_22_results.txt'
FAILED = object()


def exact_lines(text: str) -> list[str]:
    """Return the record's lines without the floating-point rendering of the mass."""
    return [line for line in text.splitlines() if not line.startswith('mass=')]


def run_kernel(name: str, arguments: list[str], record: str) -> Path:
    """Compile and run one kernel, compare its output with the retained record, return the fresh output."""
    compiler = shutil.which(os.environ.get('CXX', 'c++'))
    require(compiler is not None, 'no C++17 compiler found (set CXX)')
    OUTPUT.mkdir(exist_ok=True)
    binary = OUTPUT / name
    built = subprocess.run([compiler, '-O3', '-std=c++17', '-Wall', '-Wextra', str(HERE / 'util' / f'{name}.cpp'),
                            '-o', str(binary)], text=True, capture_output=True)
    require(built.returncode == 0, built.stderr[-400:])
    ran = subprocess.run([str(binary), *arguments], text=True, capture_output=True)
    require(ran.returncode == 0, ran.stderr[-400:])
    fresh = OUTPUT / record
    fresh.write_text(ran.stdout)
    require(exact_lines(ran.stdout) == exact_lines((ASSETS / record).read_text()), f'{name} differs from {record}')
    return fresh


def main() -> int:
    """Run the declared checks and return the exit code."""
    args = evidence_parser(__doc__.splitlines()[0]).parse_args()
    checker = Checker()

    def stage(label: str, body: Callable[[], object]) -> object:
        """Run one certificate, record it as a check and return its value, or FAILED."""
        try:
            value = body()
        except CertificateFailure as failure:
            checker.check(label, False, str(failure))
            return FAILED
        checker.check(label, True)
        return value

    print('Kernels')
    small_digit = ASSETS / SMALL_DIGIT
    if args.quick:
        print('  --quick: the level-17 kernel is not rebuilt; its retained record is read')
    else:
        fresh = stage('(a) the level-17 information kernel reproduces its record',
                      lambda: run_kernel('certify_small_digit_information', ['17'], SMALL_DIGIT))
        if fresh is not FAILED:
            small_digit = fresh
    joint_mass = ASSETS / JOINT_MASS
    fresh = stage('(a) the depth-22 joint mass kernel reproduces its record',
                  lambda: run_kernel('certify_joint_initial_mass_22', [], JOINT_MASS))
    if fresh is not FAILED:
        joint_mass = fresh

    print('Entropy tail')

    def adaptive() -> tuple[int, Fraction, tuple[int, int]]:
        from util import certify_sharpened_adaptive_entropy
        return certify_sharpened_adaptive_entropy.certify()

    value = stage('(b) Section 4: J_h <= 6 2^128 h^-7 on every checked interval', adaptive)
    if value is not FAILED:
        count, ratio, location = value
        checker.check('(b) 1760 comparisons, largest ratio below 0.856833 at (100, 7)',
                      count == 1760 and location == (100, 7) and ratio < Fraction(856833, 10**6),
                      f'{count} comparisons, ratio {float(ratio)} at {location}')

    def harmonic() -> tuple[int, int, int, Fraction, tuple[int, int, int]]:
        from util import certify_bootstrap_harmonic_entropy as entropy
        entropy.check_bootstrap(small_digit)
        profile = entropy.certify_profile()
        entropy.certify_induction()
        return profile

    value = stage('(c) Section 5: J_h <= 6 2^97 h^-7 from the kernel, the profile and the induction', harmonic)
    if value is not FAILED:
        points, rows, _, largest, location = value
        checker.check('(c) 1683 bins, 179748 rows, largest ratio below 0.810529 in [16930649, 17099956)',
                      (points, rows) == (1683, 179748) and location[:2] == (16930649, 17099956)
                      and largest < Fraction(810529, 10**6),
                      f'{points} bins, {rows} rows, ratio {float(largest)} at {location}')

    def continuous() -> tuple[list[int], list[int], Fraction, tuple[int, int, int], int, dict[int, int]]:
        from util import certify_continuous_reference_entropy as entropy
        entropy.old.check_bootstrap(small_digit)
        entropy.scalar_checks()
        return entropy.build_profile()

    profile = None
    value = stage('(d) Section 6: J_h <= 6 2^96 h^-7 from the continuous-reference profile', continuous)
    if value is not FAILED:
        xs, ps, largest, location, rows, _ = value
        profile = (xs, ps)
        checker.check('(d) 1729349 rows, largest ratio below 0.677',
                      rows == 1729349 and largest < Fraction(677, 1000),
                      f'{rows} rows, ratio {float(largest)} at {location}')

    print('Positive cylinder')

    def startup() -> tuple[Fraction, ...]:
        from util import certify_fixed_length_startup_385000 as startup_certificate
        require(profile is not None, 'the continuous-reference profile is missing')
        startup_certificate.check_seed_mass_output(joint_mass)
        return startup_certificate.certify(*profile)

    value = stage('(e) Section 8: finite gates, the sum (37) below 13/10 and the seed mass behind the root floor (41)', startup)
    if value is not FAILED:
        mix, physical, late, total, least_gap, initial_mass = value
        checker.check('(e) least packing margin 3233.25 and propagation sum below 13/10',
                      least_gap == Fraction(12933, 4) and total < Fraction(13, 10), f'{least_gap}, {float(total)}')
        print(f'  mixing {float(mix):.15f}, rejection {float(physical):.15f}, late tail {float(late):.3e}, '
              f'total {float(total):.15f}, initial mass {float(initial_mass):.10f}')

    print('Routing')

    def routing() -> dict[str, object]:
        from util import certify_korobov_routing
        return certify_korobov_routing.RESULT

    result = stage('(f) Section 9: conductor intervals and Fourier margin of Theorem 9.1', routing)
    if result is not FAILED:
        checker.check('(f) intervals reach 4055466, margin 2212347/20',
                      result['covered_through'] == 4055466 and result['fourier_log_margin_lower'] == '2212347/20',
                      f"{result['covered_through']}, {result['fourier_log_margin_lower']}")
        for row in result['conductor_intervals']:
            print(f"  k = {row['k']:2d}: conductors {row['lower']} to {row['upper']}")

    def routing_again() -> dict[str, object]:
        from util import certify_korobov_bridge_audit
        return certify_korobov_bridge_audit.RESULT

    result = stage('(f) Section 9: the same intervals by a second computation', routing_again)
    if result is not FAILED:
        checker.check('(f) second computation reaches 4055466 with margin 2212347/20',
                      result['covered_through'] == 4055466 and result['positivity_margin'] == '2212347/20',
                      f"{result['covered_through']}, {result['positivity_margin']}")

    print('Terminal crossing, census, clocks and the two constants')

    def terminal() -> None:
        from util import certify_fixed_length_terminal_19  # noqa: F401

    stage('(g) Sections 10 to 14: terminal, census, clock, seed and tower gates', terminal)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
