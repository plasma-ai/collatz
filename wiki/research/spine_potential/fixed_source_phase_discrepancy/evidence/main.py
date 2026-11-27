"""Replay exact finite evidence for L7750--L7785 and their research argument.

Run from the repository root:
uv run --no-sync python -O \
wiki/research/spine_potential/fixed_source_phase_discrepancy/evidence/main.py

The default check covers the universal area bound through H=64; selected
ordinary orbits; complete word sums through D=12; tight words through L=15;
potential identities; selected-cut Walsh, phase and quadratic identities;
and the stated finite control witnesses. It also covers the retained
45,537-source structured sample, rank and shifted-carry identities,
past-future incidence, run-valuation boundaries, the absolute-burst
counterexample, integer burst families, and positive-word odd-core returns
through length 30. It also replays 56 rational joint-root block certificates,
their root disks, full carry polynomials and two source-27 obstructions.
It also checks eight paid-source certificates, the 91-interval dual
counterexample, complete inverse phases through 12 bits, negative-cycle
embeddings, cyclic binary primitives and exact small-modulus Gauss identities.
It also checks eleven optimal finite phase banks, selected-cut corrections,
reflection scope, fractional profile failures, and the finite source Green
experiment through 262144. The Green sums are diagnostic floats; no
asymptotic claim is inferred. Inequality decisions use integers, Fractions, or the outward Decimal intervals
described below. Printed
floating-point values are illustrations only.
It also checks exact original-source inverse phases, sampling counterexamples,
and the radial residue witnesses of L7774--L7776. Sparse Fourier, transported
covariance and fixed-radius calculations are explicitly floating diagnostics.
Time-Abel means use rational fourth-root enclosures for the fixed blocks
j=4,5 at r=1-2^(-k), k=1,...,10, with verified complete cycle tails, plus
the minus-cycle convergence boundary and finite five-map controls through 1024.
Realizer tests retain full affine companions and terminals on fixed sources,
exact canonical lifts and quartic residue signs through depth twelve, and
floating Fourier-Laplace comparisons through depth eight. Harmonic tests
check the exact modular pole identity through depth twelve and certify the
signed root inequality at n=0,...,12 by rational intervals, 32 canonical
lifts and the proved infinite-tail bound. SciPy's digamma is used only for
separate floating evaluations of the derived harmonic series and hierarchy.
Laplace tests retain complete source tails for E24(1/4)>E23(1/4) and a
positive d9(2^-30), using 60-digit outward Decimal exp and sqrt intervals.
Exact rational integrated-hinge tests cover n=0,...,8 and all real t in
[0,256]; the shifted polynomial cone covers n=1,...,12 on that interval
and its period increments. Only n<=6 has an entirely checked first period.
It also refutes the universal integrated cone at n=16,t=1245, total
hinge domination at n=50,t=1500, full-tail fair block insertion, and local
and 48-step coalesced contraction. Coalesced packing is checked on every
first-period jump through depth eight and at every horizon for t<=20000.
Complete bit-pressure profiles cover depths through twelve; monotone
source-band extinction certifies all positive sources through horizon 34190
and every horizon with eta<=20000. The few-even proof checks all 10,699
words through length 39 and its analytic-tail integer constants. The
ordered-window cone is only tested through depth twelve. All these new
checks retain full coverage under --quick and use integers, Fractions or
the stated outward Decimal enclosures. No all-depth bit/window bound is
certified outside its proved class or explicit finite domains.
Dependencies: Python standard library, NumPy, SciPy, and the tools harness.
Expected runtime: under five minutes on a contemporary workstation.
No unbounded area estimate, infinite-source extinction, or L529 proof is
certified. --quick reduces the universal horizon to 32 and omits the
longest potential/generating-function truncations, and reduces the odd-core
word enumeration to length 23. The structured source sample is unchanged.
"""

import sys
import time

from tools import evidence_parser

from util import (
    coalesced,
    phase_pressure,
    abel,
    aligned_cores,
    fractional_green,
    frequency,
    harmonic,
    laplace,
    laplace_cone,
    radial,
    radial_exact,
    realizer,
    sampling,
    phase_optimum,
    area,
    arithmetic,
    binary_primitive,
    corrections,
    digit_blocks,
    escape,
    fibers,
    incidence,
    odd_cores,
    paid,
    potential,
    renewal,
    scale_phase,
    structured,
    time_abel,
    valuation,
    walsh,
)
from util.checks import checker


def main():
    args = evidence_parser(__doc__).parse_args()
    sys.setrecursionlimit(10000)
    started = time.monotonic()
    print('REDUCED COVERAGE' if args.quick else 'FULL DECLARED FINITE COVERAGE')
    try:
        renewal.run()
        potential.run(quick=args.quick)
        corrections.run(quick=args.quick)
        fibers.run()
        walsh.run()
        abel.run()
        area.run(quick=args.quick)
        arithmetic.run()
        escape.run()
        incidence.run()
        valuation.run()
        structured.run()
        odd_cores.run(quick=args.quick)
        digit_blocks.run()
        scale_phase.run()
        paid.run()
        binary_primitive.run()
        phase_optimum.run()
        aligned_cores.run()
        fractional_green.run()
        sampling.run()
        frequency.run()
        radial.run()
        radial_exact.run()
        time_abel.run()
        realizer.run()
        harmonic.run()
        laplace.run()
        laplace_cone.run()
        coalesced.run()
        phase_pressure.run()
    except Exception as error:
        checker.check('completed all declared evidence', False, str(error))
        print(f'Evidence failed: {error}')
    print(f'Elapsed seconds: {time.monotonic() - started:.2f}')
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
