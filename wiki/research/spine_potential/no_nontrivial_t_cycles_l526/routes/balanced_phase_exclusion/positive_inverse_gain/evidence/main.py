"""Partial Green probes and literal tests of nonlocal occupation attempts.

From the repository root run:
uv run --no-sync python wiki/research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/positive_inverse_gain/evidence/main.py

Default and --quick agree. For n_t=2*3^t-1, check exactly that t consecutive
exponent-one inverse steps lead to 2^(t+1)-1 and that the exponent-three
child is divisible by three. Enumerate every inverse path from n_t whose
nodes stay at most 1000 n_t, at (s,t)=(1.2,19), (1.5,19) and (1.9,16), and
check that the partial complement of the exponent-one branch is below
0.9 s/600000 times the partial total. The masses are double-precision
partial sums of positive terms, and the margins of these comparisons are
far beyond their rounding error. They are lower bounds for both masses, so
the check is an illustration of the mechanism and not a counterexample to
the criterion. Also check exactly that 1819 is the least odd start whose
orbit has an odd value above 200000. The input files are the retained
assets/adaptive_windows.json and assets/integer_address.json; no output
files are written.
Also replay complete first-descent witnesses, including the length-971
time-charge obstruction, and full-digit potential families. Their all-root
conclusions use occupation_attempts.md. Finally, with 40-digit mpmath
arithmetic, minimize ln(gamma_theta)/theta over 1<theta<2, where
gamma_theta=3^(theta-1)/(2^theta-1) is the Haar mean of one inverse step,
and check that minus its reciprocal, converted to the shortcut stopping
constant by gamma=K log_2 3+1/ln 2, agrees with the printed model value
41.677647 of Lagarias and Weiss to within 10^(-6). This compares two
heuristic constants; it proves nothing about the map. Expected runtime:
under a minute.

Exact adaptive/source tests replay four failed logarithmic horizons,
the complete selected side exits of the length-512 height-4n spine,
same-word sibling copies through depth six, and positive modular chains
through depth eight for exponential Green-row divergence. Rational
comparisons certify the concrete price, Haar mean bound and auxiliary
finite-arm tails. The universal conclusions use adaptive_stopping.md
and source_reweighting.md; no all-integer stopping supplier is asserted.

Exact-price tests check the telescoping edge identity on every branch of
odd x<3000 with exponent at most 40, build complete exact-price height
certificates at s=3 with integer upper bounds at seven roots outside F
and at every odd root from 5 to 999 with F={1}, and check that 86093441
and 2*3^512-1 reach one. They replay the 971-step positive rational
cycle of the balanced word with exponent sum 1539, all its values
between 238670 and 477001, its Proposition 4 bounds, the 15601-step
convergent cycle with all values above 2*10^8, and an integer shadow of
the 971-step cycle's largest value. The universal conclusions use
exact_stopping_price.md.

Integer-address tests reconstruct a positive 2639-digit ternary shadow,
replay all its steps, and check the first mismatch, two competing repair
words, a twelve-step contraction, and the exact renewed matching depths.
They retain the positive fixed point and three negative cycles as controls.
All use integers; the infinite family and the complete geometric row sums
are proved in integer_address_tests.md. No Green tail or all-root rate is
certified by those finite witnesses.

Syracuse-measure tests check, for every word of length 5 with exponents at
most 8, that it is admissible from exactly one root in [1,3^5], the root
congruent to its series S_5, and that shifting the root by 3^5 keeps every
word set. They check the positivity identity for each such real series, the
3x-1 mirror of the negative roots and its cycles through 1, 5 and 17, the
recursion R_(a+2)=4R_a+1 with its residue cycling, and the row constants and
critical tilt u* with 40-digit mpmath. Finally they evaluate T_u^m 1 on every
residue modulo 3^m for m<=11 at u*, with exponents at most 64, in double
precision: the Haar means, the controls at -1 and one, and nine depth-5 tree
sums. This profile illustrates syracuse_measure.md and certifies no rate. On
it they check the even-root relations and refute the two-adic class
hypothesis of the interval recursion, at u* and six other tilts.

Phase-rigidity tests use only integers and rational intervals. They
replay positive exponent-one chains outside F and a large predecessor
for the two analytic-norm obstructions; certify a full zero-digit
window increase from depth four to five, with every omitted exponent
paid; enclose the 971-cycle's logarithmic phases to certify its
resonant moment; and check literal closing-word identities, including
returns and signed controls. A scalar endpoint family is explicitly
checked as a relaxation, and rejected as a literal word at depth one.
The universal conclusions are proved in phase_rigidity.md.

Chain-limit tests use integers and rationals only. They check the
identities S_m=n(1-P_m) and 3^m y_m=n 2^A_m P_m on five literal chains
of length 60 from roots outside F, the coincidence of the real and
three-adic sums at one and for the words (3,1,1) and the balanced
971-letter word, the latter two as inverse cycles of 3x+5 and 3x+D, the
scaling of 3x+q branches and their digit law, and the three witness
transitions that defeat finite-precision max-plus certificates. For
every word with at most 7 letters, exponents at most 6 and D>0, they
check that 3x+D returns exactly at C(w) and that D divides C(w) only
for powers of (2); for the 971-letter word they check that D does not
divide C(w). The universal conclusions are proved in
real_ternary_limit.md.

Simple-path occupation tests replay parity bijectivity and affine errors
through shortcut depth 10, the finite-path endpoint correction and exact
counting bound on 132 literal paths, selected reciprocal tails, and the
source-restricted first-visit renewal identity at one (u=2, all 501 odd
sources at most 1001, depths at most 24). They explicitly reject the
replacement of time occupation by occupation of distinct values. These
integer/rational checks illustrate simple_path_occupation.md; its
uniform reciprocal tail and coincidence classification are proved there,
and no exponential time estimate or cycle exclusion is certified.
"""

from __future__ import annotations

from flint import arb, ctx
from util.adaptive_checks import adaptive_checks
from util.address_checks import address_checks
from util.exact_price_checks import exact_price_checks
from util.limit_checks import limit_checks
from util.measure_checks import measure_checks
from util.occupation_checks import occupation_checks
from util.path_occupation_checks import path_occupation_checks
from util.phase_checks import phase_checks

from tools import Checker, evidence_parser

CAP_RATIO = 1000
CASES = ((1.2, 19), (1.5, 19), (1.9, 16))


def branch_masses(n: int, s: float, cap: int) -> dict[int, float]:
    """Return partial Green masses x_a of the admissible branches of n."""
    masses: dict[int, float] = {}
    if n % 3 == 0:
        return masses
    a = 2 if n % 3 == 1 else 1
    while ((n << a) - 1) // 3 <= cap:
        total = 0.0
        stack = [(((n << a) - 1) // 3, (3.0 / 2.0**a) ** s)]
        while stack:
            y, weight = stack.pop()
            total += weight
            if y % 3 == 0:
                continue
            b = 2 if y % 3 == 1 else 1
            while ((y << b) - 1) // 3 <= cap:
                stack.append((((y << b) - 1) // 3, weight * (3.0 / 2.0**b) ** s))
                b += 2
        masses[a] = total
        a += 2
    return masses


def odd_orbit_max(start: int) -> int:
    """Return the largest odd value on the orbit of an odd start to one."""
    n, largest, steps = start, start, 0
    while n != 1:
        n = 3 * n + 1
        while n % 2 == 0:
            n //= 2
        largest = max(largest, n)
        steps += 1
        if steps > 10000:
            raise ValueError('The start did not reach one within the cap')
    return largest


def main() -> int:
    """Check the chain structure and the partial-mass comparison."""
    evidence_parser(__doc__).parse_args()
    checks = Checker()

    # exact chain structure at n_t
    chain_ok = leaf_ok = True
    for t in range(2, 40):
        y = 2 * 3**t - 1
        for _ in range(t):
            if (2 * y - 1) % 3 != 0:
                chain_ok = False
                break
            y = (2 * y - 1) // 3
        chain_ok = chain_ok and y == 2 ** (t + 1) - 1
        leaf_ok = leaf_ok and ((8 * (2 * 3**t - 1) - 1) // 3) % 3 == 0
    checks.check(
        't exponent-one steps lead from 2*3^t-1 to 2^(t+1)-1 for 2<=t<40', chain_ok
    )
    checks.check(
        'the exponent-three child of 2*3^t-1 is divisible by three for 2<=t<40', leaf_ok
    )

    # partial masses at chain roots
    for s, t in CASES:
        n = 2 * 3**t - 1
        # A verified transient root excludes cycles in its bounded inverse tree.
        # A failed forward cap raises, rather than silently truncating the tree.
        odd_orbit_max(n)
        masses = branch_masses(n, s, CAP_RATIO * n)
        dominant = masses.get(1, 0.0)
        complement = 1.0 + sum(mass for a, mass in masses.items() if a != 1)
        ratio = complement / (dominant + complement)
        detail = f'x_1={dominant:.4g}, complement={complement:.4g}, ratio={ratio:.3g}'
        print(f'  s={s}, t={t}, n_t={n}: {detail}')
        checks.check(
            f'partial complement ratio at s={s}, t={t} is below 0.9 s/600000',
            ratio < 0.9 * s / 600000,
            detail,
        )

    # the least odd start rising above the verified bound
    first = next(start for start in range(1, 4000, 2) if odd_orbit_max(start) > 200000)
    checks.check(
        '1819 is the least odd start whose orbit has an odd value above 200000',
        first == 1819,
        str(first),
    )
    for label, passed in occupation_checks().items():
        checks.check(label, passed)
    for label, passed in adaptive_checks().items():
        checks.check(label, passed)
    for label, passed in exact_price_checks().items():
        checks.check(label, passed)
    for label, passed in address_checks().items():
        checks.check(label, passed)
    for label, passed in measure_checks().items():
        checks.check(label, passed)
    for label, passed in phase_checks().items():
        checks.check(label, passed)
    for label, passed in limit_checks().items():
        checks.check(label, passed)
    for label, passed in path_occupation_checks().items():
        checks.check(label, passed)

    # the first-moment speed of the averaged inverse map and the model constant
    # speed(t) = ((t - 1) ln 3 - ln(2^t - 1)) / t; speed'(t) has the sign of
    # h(t) = ln 3 + ln(2^t - 1) - t * 2^t * ln 2 / (2^t - 1), whose derivative
    # h'(t) = t * 2^t * (ln 2)^2 / (2^t - 1)^2 > 0 for all t > 0.
    ctx.prec = 256
    ln2 = arb(2).log()
    ln3 = arb(3).log()

    def speed_arb(t: arb) -> arb:
        return ((t - 1) * ln3 - ((t * ln2).exp() - 1).log()) / t

    def deriv_num(t: arb) -> arb:
        two_t = (t * ln2).exp()
        return ln3 + (two_t - 1).log() - t * two_t * ln2 / (two_t - 1)

    lo = arb(11) / 10
    hi = arb(19) / 10
    if not (bool(deriv_num(lo) < 0) and bool(deriv_num(hi) > 0)):
        raise AssertionError('initial bracket does not straddle unique minimizer')
    for _ in range(120):
        mid = (lo + hi) / 2
        val = deriv_num(mid)
        if bool(val < 0):
            lo = mid
        elif bool(val > 0):
            hi = mid
        else:
            break
    theta_ball = lo.union(hi)
    k_avg_ball = -1 / speed_arb(theta_ball)
    gamma_avg_ball = k_avg_ball * (ln3 / ln2) + 1 / ln2
    detail = (
        f'theta={float(theta_ball.mid()):.8f}, '
        f'K={float(k_avg_ball.mid()):.10f}, '
        f'gamma={float(gamma_avg_ball.mid()):.10f}'
    )
    print(f'  first-moment speed: {detail}')
    checks.check(
        'the averaged first-moment constant matches 41.677647 to within 10^(-6)',
        bool(theta_ball > 1)
        and bool(theta_ball < 2)
        and bool(abs(gamma_avg_ball - arb('41.677647')) < arb('1e-6')),
        detail,
    )
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
