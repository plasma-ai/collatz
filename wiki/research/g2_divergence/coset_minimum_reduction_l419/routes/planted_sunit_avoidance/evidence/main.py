#!/usr/bin/env python3
"""Deterministic D6 probe for L419's planted-S-unit-avoidance route.

This is bounded route evidence, not proof of L419, not a verification-tier
promotion, and not route adoption or ranking.  It implements all eleven finite
checks commissioned for the route.

Sign-sites
----------
S1. Every D = |2^A - 3^K| is the realizer conductor, the +1 shadow.  D is the
    modulus of membership and the scale in every threshold.
S2. P D' == sigma 2^t (mod D) is the digit-recurrence state equation at offset
    t, hence the +1 carry ledger itself.  A residue census without D' and t is
    explicitly labeled sign-blind calibration.

Arithmetic and deterministic order
----------------------------------
All verdicts use Python integers or fractions.Fraction.  Floats appear only
after an exact Fraction is fixed, for display.  Enumeration order is:

* route rungs in ROUTE_LADDER order;
* planted exponents a = 0..40, b = 0..26, v = 0..24;
* signs +1, -1; offsets increasing;
* grids A then K, each increasing from 1 through N, followed by increasing
  unique D, increasing coset minimum, and increasing residue.

The planted box is exactly 0 <= v <= 24, 0 <= a <= 40, 0 <= b <= 26, the
smallest conservative reading of the inherited caps.  For finite calibration
only, the nondegenerate subfamily a,b >= 1 is also counted: it independently
reproduces the route page's 87.1% (= 216/248), thereby making the route page's
otherwise unstated lower-bound convention visible.  All failure gates use the
larger conservative box.  Ladder sweeps retain P only when 8P < D.
Quick mode is docket-complete and uses period-control offsets 0 <= t < 20,000.
Default and --full use 0 <= t < 200,000.  Both modes run the complete A,K <= 12
grid and every other docket check.

What is checked
---------------
1. The nine-rung L419 transport ladder (eight consecutive pairs) is reconstructed
   and every signed step and straddling mediant identity is checked.  It is
   distinguished from L261's ten certified continued-fraction convergents.
2. At (46,29), independently for both signs, every in-box planted value with
   8P < D is tested and every offset under the selected control cap is reported.
3. The same independent two-sign sweep is run at (65,41), regardless of any
   earlier failure.  All route rungs are also swept.
4. Every positive remainder in every consecutive-conductor Euclid chain is
   factored by repeated exact division by 2 and then 3.
5. Our precise "early" boundary is the Euclid midpoint: a positive remainder
   r_i is EARLY iff r_i^2 >= D, and TRAILING-UNWIND iff r_i^2 < D (equivalently
   r_i is past the point where q_i r_i ~ D turns over).  An early smooth
   remainder is a failure.  The route page claims confinement (smooth =>
   trailing), not saturation (trailing => smooth): the strictly stronger
   contiguous-suffix reading is computed and printed as a DISCLOSURE, never as
   a gate, because it fails at three pairs on trailing nonsmooth noise
   (15, 7, 11) while every smooth remainder is deep-tail.  Every smooth
   remainder and its 2^x 3^y factorization is listed.
6. VACUITY THEOREM (elementary, proved here, no data needed): for every
   i >= 1, r_i <= r_1 = D' < D and 2^{v_2(r_i)} <= r_i, so every smooth
   remainder's induced offset satisfies 2^t < D -- the transport window, where
   the anchored carry floor P*D' >= D - 2^t forbids a small member.  Hence NO
   2-3-smooth Euclid remainder can ever reach the fireable band 2^t >= D,
   t <= A, at any rung or scale.  The finite equivalence below therefore holds
   with BOTH sides empty: it is a consistency check, not a certificate, and
   this probe says so rather than banking it.
   Bezout coefficients verify r_i == u_i D + v_i D'.  With q_i = |v_i|,
   every smooth r_i = 2^x 3^y implies the twisted membership
   q_i 3^{-y} D' == sign(v_i) 2^x (mod D), independently checked against the
   direct family state.  The per-pair no-early-smooth verdict is compared
   exactly with planted fireable-band avoidance.  Heuristic extrapolation is
   not a verdict; the asymptotic two-log gap principle remains unproved.
7. All positive A,K <= 12 are enumerated.  D in {0,1}, duplicate realizers,
   index-one conductors, and unique/testable counts are disclosed.  The A,K <= 8
   subgrid is recomputed independently before comparison.
8. At every retained unique conductor, <2>, its order/index, every coset and
   its exact minimum, threshold events, planted witnesses, canonical offsets,
   and 2-3-free chain classes are computed.
9. Strict D/(2I), D/(8I), D/(32I) thresholds use m*c*I < D only.  The gate is
   on nonprincipal COSET MINIMA, which is what the route page claims ("among
   coset minima below D/(2I) ... below D/(8I), 89 of 89"): one unplanted coset
   minimum below D/(8I) is a failure.  Every unit x with 8Ix < D also receives
   an exponent witness or an unplanted verdict, but as a DISCLOSURE only: the
   all-element reading is a counting impossibility (units below D/(8I) grow
   like D/I, the planted supply like a power of log D -- at D=531439, I=8 it
   demands 8229 <= 355), so its failure measures the density of the integers
   and not this route.  A parity theorem is also checked: every coset minimum
   is odd, since m even puts m/2 in the same coset below m.
10. Below-D/(2I) nonprincipal minimum events are deduplicated by free(m);
    the head minimizes (m,D).  On each head the exact without-replacement
    median event is decided by the commissioned product comparison, followed
    by an exact one-sided binomial sign tail.  The numerator, denominator,
    sample, and dependence are printed.
11. The A,K <= 8 terrain (42 testable conductors, enrichment, 89/89, 19/19,
    repeated minima) is independently calibrated before A,K <= 12.  Statistics
    whose original sample definition is absent are compared, never assumed.

Failure meaning
---------------
The run exits nonzero, through the Checker or a raised require(), on a failed
mediant identity; a planted membership without an exact exponent witness; an
accidental early smooth remainder; an unplanted nonprincipal coset minimum
below D/(8I); a planted value in the fireable band 2^t >= D and t <= A; a
direct/congruence/offset mismatch; a finite-equivalence mismatch; or incomplete
A,K <= 12 enumeration. Every such failure prints a reproducible witness. A
finite pass could not prove an asymptotic gap, windowed-minimum bound, L419, or
Collatz.

THE OBSERVED OUTCOME, stated up front: the A,K <= 8 terrain the route page
discloses passes every gate (89 of 89 and 19 of 19 planted coset minima), and
the expanded A,K <= 12 terrain FAILS the D/(8I) coset-minimum gate with 317
unplanted nonprincipal minima at 27 of 113 testable conductors.  The smallest
witness is m = 35 at D = |2^10 - 3^9| = 18659 = 47*397, I = 18, 8*m*I = 5040 <
D, coset length 1012, nonprincipal, free23(35) = 35 so it is its own chain-dedup
head.  m = 35 is unplanted UNCONDITIONALLY, not merely outside the box: 3 does
not divide 35 so v = 0; 2^a - 3^b = 35 forces 3^b == 5 (mod 8) for a >= 3,
impossible; 3^b - 2^a = 35 forces b odd (mod 8), a == 0 (mod 6) (mod 9), hence
3^b == 1 (mod 7) and b even -- contradiction; a <= 2 and b <= 1 are checked
directly.  The D/(32I) gate falls too (m = 35 at D = 58921, I = 40).  This is
the route page's own declared kill condition ("an unplanted coset element below
D/(8I) at larger conductors"), so the killing implication is written into the
verdict: at A,K <= 12 the anomalous small-value supply is NOT exhaustively the
planted orbit, so bounding the planted family bounds nothing about the windowed
coset minimum and the unplanted supply falls to the page's calibration-grade
leg (A).  Route status is not changed by this program; recording the obstruction
is.  Nothing here touches L419's tier, L247, L248, L302, or any ranking.

Expected single-threaded runtime on the repository host is under one minute in
either mode; every loop is bounded by the constants above, by N <= 12, by D,
by subgroup order, or by Euclid termination.  There is no randomness.
"""

from __future__ import annotations

import sys
import time

from collections import Counter, defaultdict
from dataclasses import dataclass
from fractions import Fraction
from math import comb, gcd, prod

from tools import Checker, evidence_parser


def require(condition, message):
    """Raise ValueError unless ``condition`` holds.

    Unlike assert, this survives ``python -O``.
    """
    if not condition:
        raise ValueError(message)



parser = evidence_parser(
    "Run the docket-complete deterministic D6 probe of L419's "
    "planted-S-unit-avoidance route."
)
parser.add_argument(
    "--full",
    action="store_true",
    help="explicit full mode (also the default): period control t < 200000",
)
arguments = parser.parse_args()
if arguments.quick and arguments.full:
    parser.error("--quick and --full are mutually exclusive")

checker = Checker()
started = time.monotonic()

V_MAX = 24
PLANT_A_MIN = 0
PLANT_A_MAX = 40
PLANT_B_MIN = 0
PLANT_B_MAX = 26
SMALL_DIVISOR = 8
QUICK_PERIOD_CAP = 20_000
FULL_PERIOD_CAP = 200_000
PERIOD_CAP = QUICK_PERIOD_CAP if arguments.quick else FULL_PERIOD_CAP

# L419's author-recorded transport ladder: nine rungs / eight pairs.  The step
# errors reproduce the exact sequence +1,-1,-139,+13,-7153,-7153,-7153,e(65,41)
# printed on the live ladder-step page.
ROUTE_LADDER = [
    (3, 2),
    (5, 3),
    (8, 5),
    (19, 12),
    (27, 17),
    (46, 29),
    (65, 41),
    (84, 53),
    (149, 94),
]

# L261's distinct certified CF list.  This is printed to prevent the route's
# semiconvergent transport ladder from being silently misreported as L261.
L261_CF_LADDER = [
    (1, 1),
    (2, 1),
    (3, 2),
    (8, 5),
    (19, 12),
    (65, 41),
    (84, 53),
    (485, 306),
    (1054, 665),
    (24727, 15601),
]

SIGN_FULL = (
    "S1: D=|2^A-3^K| is the +1-shadow realizer conductor; "
    "S2: P*D' == sigma*2^t (mod D) is the +1 carry-state equation."
)
SIGN_BLIND = (
    "S1: D remains the +1-shadow conductor; S2 is absent because no D'/offset "
    "carry anchor is selected, so this section is sign-blind calibration."
)


@dataclass(frozen=True)
class PlantWitness:
    v: int
    a: int
    b: int


@dataclass(frozen=True)
class Hit:
    previous: tuple[int, int]
    current: tuple[int, int]
    value: int
    witness: PlantWitness
    sigma: int
    offset: int
    band: str


@dataclass
class SweepResult:
    previous: tuple[int, int]
    current: tuple[int, int]
    d_prev: int
    d: int
    plant_count: int
    membership_tests: int
    order: int | None
    hits: list[Hit]

    @property
    def fireable_hits(self) -> list[Hit]:
        return [h for h in self.hits if h.band == "FIREABLE"]

    @property
    def avoidance(self) -> bool:
        return not self.fireable_hits


@dataclass(frozen=True)
class EuclidRow:
    index: int
    remainder: int
    coeff_d: int
    coeff_prev: int
    power2: int
    power3: int
    free: int

    @property
    def smooth(self) -> bool:
        return self.remainder > 0 and self.free == 1


@dataclass
class EuclidResult:
    previous: tuple[int, int]
    current: tuple[int, int]
    rows: list[EuclidRow]
    boundary: int
    early: list[EuclidRow]
    twist_ok: bool

    @property
    def no_early(self) -> bool:
        return not self.early


@dataclass(frozen=True)
class MinimumEvent:
    d: int
    realizers: tuple[tuple[int, int], ...]
    index: int
    order: int
    minimum: int
    witness: PlantWitness | None
    free: int


@dataclass
class ConductorRow:
    d: int
    realizers: tuple[tuple[int, int], ...]
    phi: int
    order: int
    index: int
    partition_ok: bool
    minima: tuple[int, ...]
    events: dict[int, tuple[MinimumEvent, ...]]
    low_units: int
    low_planted: int
    low_unplanted: int
    first_planted: tuple[int, PlantWitness, int, int] | None
    first_unplanted: tuple[int, int, int] | None


@dataclass
class GridResult:
    n: int
    pair_count: int
    d0_pairs: tuple[tuple[int, int], ...]
    d1_pairs: tuple[tuple[int, int], ...]
    duplicates: dict[int, tuple[tuple[int, int], ...]]
    rows: list[ConductorRow]
    testable: list[ConductorRow]
    index_one: list[ConductorRow]
    events: dict[int, list[MinimumEvent]]
    baseline_num: int
    baseline_den: int
    repeated: Counter
    low_unplanted_count: int
    first_low_unplanted: tuple[ConductorRow, int, int, int] | None
    low_nonprincipal_unplanted_count: int
    first_low_nonprincipal_unplanted: tuple[ConductorRow, int, int, int] | None
    heads: list[tuple[MinimumEvent, int]]
    lower_half_count: int
    tail_raw_num: int
    tail_raw_den: int
    tail: Fraction


def signed_error(a: int, k: int) -> int:
    return 2**a - 3**k


def conductor(a: int, k: int) -> int:
    return abs(signed_error(a, k))


def factor23(n: int) -> tuple[int, int, int]:
    """Return x,y,free with n = 2^x 3^y free by exact repeated division."""
    require(n > 0, 'factor23: n > 0 fails')
    x = y = 0
    while n % 2 == 0:
        x += 1
        n //= 2
    while n % 3 == 0:
        y += 1
        n //= 3
    return x, y, n


def planted_catalog(a_min: int, b_min: int) -> dict[int, PlantWitness]:
    """All unique values in the disclosed finite exponent box."""
    out: dict[int, PlantWitness] = {}
    for a in range(a_min, PLANT_A_MAX + 1):
        two = 2**a
        for b in range(b_min, PLANT_B_MAX + 1):
            base = abs(two - 3**b)
            if base == 0:  # only a=b=0; planted values are positive.
                continue
            value = base
            for v in range(V_MAX + 1):
                out.setdefault(value, PlantWitness(v, a, b))
                value *= 3
    return out


PLANTED = planted_catalog(PLANT_A_MIN, PLANT_B_MIN)
PLANTED_NONDEGENERATE = planted_catalog(1, 1)


def witness_holds(value: int, witness: PlantWitness) -> bool:
    return value == 3**witness.v * abs(2**witness.a - 3**witness.b)


def edge_counts(d: int) -> tuple[int, int, int]:
    """Raw retained triples touching v/a/b upper faces (truncation disclosure)."""
    ev = ea = eb = 0
    for a in range(PLANT_A_MIN, PLANT_A_MAX + 1):
        for b in range(PLANT_B_MIN, PLANT_B_MAX + 1):
            value = abs(2**a - 3**b)
            if value == 0:
                continue
            for v in range(V_MAX + 1):
                if SMALL_DIVISOR * value < d:
                    ev += v == V_MAX
                    ea += a == PLANT_A_MAX
                    eb += b == PLANT_B_MAX
                value *= 3
    return ev, ea, eb


def offsets_index(d: int, cap: int) -> tuple[dict[int, int], int | None]:
    """First offset of each power of 2 below cap, plus exact order if reached."""
    first: dict[int, int] = {}
    power = 1
    for t in range(cap):
        if power in first:
            require(
                power == 1 and first[power] == 0,
                'offsets_index: power == 1 and first[power] == 0 fails',
            )
            return first, t
        first[power] = t
        power = 2 * power % d
    return first, None


def offsets_for(
    residue: int, first: dict[int, int], order: int | None, cap: int
) -> list[int]:
    if residue not in first:
        return []
    t0 = first[residue]
    if order is None:
        return [t0]
    return list(range(t0, cap, order))


def format_offsets(values: list[int]) -> str:
    """An exact compact representation; arithmetic progressions list every t."""
    if not values:
        return "[]"
    if len(values) >= 4:
        step = values[1] - values[0]
        if all(values[i] - values[i - 1] == step for i in range(2, len(values))):
            return (
                f"{{{values[0]} + {step}*j : 0<=j<{len(values)}}} "
                f"(last={values[-1]})"
            )
    return repr(values)


def report_header(number: str, title: str, sign_text: str) -> None:
    print(f"\n## {number} {title}")
    print(f"   sign-site: {sign_text}")


def check_mediants() -> None:
    report_header(
        "1",
        "CONSECUTIVE CONDUCTORS AND STRADDLING MEDIANT IDENTITIES",
        (
            "S1 is used: every absolute error is the +1-shadow conductor. "
            "S2 is not used by this identity alone; it enters the membership "
            "state equation in checks 2-3."
        ),
    )
    print(f"   L419 transport ladder ({len(ROUTE_LADDER)} rungs): {ROUTE_LADDER}")
    print(f"   L261 certified CF ladder ({len(L261_CF_LADDER)} rungs): {L261_CF_LADDER}")
    print(
        "   These lists are intentionally distinct: L419's transport list "
        "contains semiconvergent steps; all Euclid/window checks below use L419."
    )
    all_ok = True
    for previous, current in zip(ROUTE_LADDER, ROUTE_LADDER[1:]):
        ap, kp = previous
        a, k = current
        step = (a - ap, k - kp)
        ep, es, ec = signed_error(ap, kp), signed_error(*step), signed_error(a, k)
        dp, ds, d = abs(ep), abs(es), abs(ec)
        signed_ok = ec == 2 ** step[0] * ep + 3**kp * es
        straddles = (ep > 0) != (es > 0)
        mediant_ok = d == abs(2 ** step[0] * dp - 3**kp * ds)
        coprime = gcd(d, dp) == 1
        ok = signed_ok and straddles and mediant_ok and coprime and d > dp
        all_ok &= ok
        print(
            f"   {previous}->{current}: step={step}, signs(prev,step)="
            f"({ep:+d},{es:+d}), D'={dp}, D={d}; signed={signed_ok}, "
            f"straddle={straddles}, mediant={mediant_ok}, gcd={gcd(d,dp)}"
        )
        checker.check(
            f"mediant {previous}->{current}",
            ok,
            (
                f"ep={ep}, es={es}, ec={ec}, "
                f"|2^{step[0]}*{dp}-3^{kp}*{ds}|="
                f"{abs(2**step[0]*dp-3**kp*ds)} != D={d}"
            ),
        )
    checker.check(
        "route ladder has exactly nine rungs/eight consecutive pairs",
        len(ROUTE_LADDER) == 9 and len(list(zip(ROUTE_LADDER, ROUTE_LADDER[1:]))) == 8,
    )
    checker.check("all reconstructed conductor/mediant rows pass", all_ok)


def classify_band(t: int, a: int, d: int) -> str:
    if 2**t < d:
        return "TRANSPORT"
    if t <= a:
        return "FIREABLE"
    return "PERIOD_CONTROL"


def sweep_memberships() -> dict[tuple[tuple[int, int], tuple[int, int]], SweepResult]:
    report_header(
        "2-3",
        "PLANTED MEMBERSHIP/OFFSET SWEEPS (BOTH SIGNS; (46,29) AND (65,41) INDEPENDENT)",
        SIGN_FULL,
    )
    print(
        f"   caps: 0<=v<={V_MAX}, {PLANT_A_MIN}<=a<={PLANT_A_MAX}, "
        f"{PLANT_B_MIN}<=b<={PLANT_B_MAX}; 8P<D; offsets 0<=t<{PERIOD_CAP}"
    )
    print(
        "   windows: transport 2^t<D; anchored t<=A; the failure gate is "
        "exactly FIREABLE = {2^t>=D and t<=A}; period bulk is control."
    )
    results: dict[tuple[tuple[int, int], tuple[int, int]], SweepResult] = {}
    direct_ok = witness_ok = True
    all_hits: list[Hit] = []
    total_tests = 0

    for previous, current in zip(ROUTE_LADDER, ROUTE_LADDER[1:]):
        d_prev, d = conductor(*previous), conductor(*current)
        inv_prev = pow(d_prev, -1, d)
        plants = [(p, w) for p, w in sorted(PLANTED.items()) if 8 * p < d]
        first, order = offsets_index(d, PERIOD_CAP)
        hits: list[Hit] = []
        tests = 0
        for value, witness in plants:
            if not witness_holds(value, witness):
                witness_ok = False
                print(f"   WITNESS FAILURE: P={value}, witness={witness}")
            target = value * d_prev % d
            for sigma in (1, -1):
                tests += 1
                power_residue = target if sigma == 1 else (-target) % d
                for t in offsets_for(power_residue, first, order, PERIOD_CAP):
                    modular_power = pow(2, t, d)
                    congruence = (value * d_prev - sigma * modular_power) % d == 0
                    direct = sigma * modular_power * inv_prev % d
                    agrees = congruence and direct == value
                    if not agrees:
                        direct_ok = False
                        print(
                            "   DIRECT/CONGRUENCE MISMATCH: "
                            f"rung={current}, P={value}, witness={witness}, "
                            f"sigma={sigma:+d}, t={t}, direct={direct}"
                        )
                    hit = Hit(
                        previous,
                        current,
                        value,
                        witness,
                        sigma,
                        t,
                        classify_band(t, current[0], d),
                    )
                    hits.append(hit)
                    all_hits.append(hit)

        result = SweepResult(previous, current, d_prev, d, len(plants), tests, order, hits)
        results[(previous, current)] = result
        total_tests += tests
        ev, ea, eb = edge_counts(d)
        by_band = Counter(h.band for h in hits)
        print(
            f"\n   RUNG {previous}->{current}: D'={d_prev}, D={d}, "
            f"ord_D(2)={'>'+str(PERIOD_CAP) if order is None else order}, "
            f"plants={len(plants)}, sign-tests +/-={len(plants)}/{len(plants)}, "
            f"tests={tests}, hits={len(hits)}; "
            f"transport={by_band['TRANSPORT']}, fireable={by_band['FIREABLE']}, "
            f"period-control={by_band['PERIOD_CONTROL']}"
        )
        print(
            f"     raw retained triples touching upper faces: "
            f"v={V_MAX}: {ev}; a={PLANT_A_MAX}: {ea}; b={PLANT_B_MAX}: {eb} "
            "(nonzero means truncation remains visible, never completeness)"
        )
        grouped: dict[tuple[int, PlantWitness, int, str], list[int]] = defaultdict(list)
        for h in hits:
            grouped[(h.value, h.witness, h.sigma, h.band)].append(h.offset)
        for (value, witness, sigma, band), ts in sorted(
            grouped.items(), key=lambda item: (item[0][3], item[0][0], item[0][2])
        ):
            print(
                f"     {band}: P=3^{witness.v}|2^{witness.a}-3^{witness.b}|="
                f"{value}, sigma={sigma:+d}, offsets={format_offsets(ts)}"
            )
            if band == "TRANSPORT":
                for t in ts:
                    floor = d - 2**t
                    ratio = Fraction(value * d_prev, floor)
                    print(
                        f"       floor disclosure t={t}: P*D'={value*d_prev}, "
                        f"D-2^t={floor}, ratio={ratio.numerator}/{ratio.denominator}"
                    )
            elif band == "FIREABLE":
                for t in ts:
                    print(
                        "       FAILURE WITNESS: planted value is in "
                        f"2^t>=D,t<=A at t={t}; 2^t>=D is {2**t>=d}, "
                        f"t<=A is {t<=current[0]}"
                    )
        checker.check(
            f"{current}: no planted value in the fireable anchored-only band",
            result.avoidance,
            (
                "first witness "
                f"P={result.fireable_hits[0].value}, "
                f"w={result.fireable_hits[0].witness}, "
                f"sigma={result.fireable_hits[0].sigma}, "
                f"t={result.fireable_hits[0].offset}, D={d}, A={current[0]}"
                if result.fireable_hits
                else ""
            ),
        )

    tight = [
        h
        for h in all_hits
        if h.current == (19, 12)
        and h.value == 549
        and h.sigma == -1
        and h.offset == 4
        and Fraction(h.value * conductor(*h.previous), conductor(*h.current) - 2**h.offset)
        == 1
        and h.band == "TRANSPORT"
    ]
    period_one = [
        h
        for h in all_hits
        if h.current == (19, 12)
        and h.value == 1
        and h.offset == 370
        and h.band == "PERIOD_CONTROL"
    ]
    checker.check(
        "(19,12) P=549,sigma=-1,t=4 is transport disclosure at exact floor ratio 1",
        bool(tight),
    )
    checker.check(
        "(19,12) P=1,t=370 is period-bulk control, never a kill",
        bool(period_one),
    )
    checker.check(
        "every asserted planted hit carries a valid exact exponent witness", witness_ok
    )
    checker.check(
        "direct family state agrees with congruence and offset for every hit",
        direct_ok,
    )
    checker.check(
        "(46,29) and (65,41) each ran independently for both signs",
        any(r.current == (46, 29) and r.membership_tests == 2 * r.plant_count for r in results.values())
        and any(
            r.current == (65, 41) and r.membership_tests == 2 * r.plant_count
            for r in results.values()
        ),
    )
    print(f"\n   total (planted value, sign) membership tests: {total_tests}")
    return results


def euclid_rows(d: int, d_prev: int) -> list[EuclidRow]:
    raw = [(d, 1, 0), (d_prev, 0, 1)]
    while raw[-1][0] != 0:
        quotient, remainder = divmod(raw[-2][0], raw[-1][0])
        raw.append(
            (
                remainder,
                raw[-2][1] - quotient * raw[-1][1],
                raw[-2][2] - quotient * raw[-1][2],
            )
        )
    rows = []
    for i, (r, u, v) in enumerate(raw):
        x, y, free = factor23(r) if r else (0, 0, 0)
        rows.append(EuclidRow(i, r, u, v, x, y, free))
    return rows


def check_euclid(
    sweeps: dict[tuple[tuple[int, int], tuple[int, int]], SweepResult]
) -> dict[tuple[tuple[int, int], tuple[int, int]], EuclidResult]:
    report_header(
        "4-6",
        "EUCLID CHAINS, 2-3 SMOOTHNESS, TWISTED MEMBERSHIP, FINITE EQUIVALENCE",
        (
            "S1 supplies consecutive +1-shadow conductors D,D'. "
            "S2 is engaged by each smooth row's derived carry-state congruence "
            "q*3^{-y}*D' == sigma*2^x (mod D)."
        ),
    )
    print(
        "   OUR boundary (confinement, what the route page claims): a positive "
        "remainder is EARLY iff r_i^2 >= D and TRAILING-UNWIND iff r_i^2 < D "
        "(the Euclid midpoint, where q_i r_i ~ D turns over).  An early smooth "
        "remainder fails the gate."
    )
    print(
        "   DISCLOSURE, not a gate: the strictly stronger saturation reading "
        "(smooth rows must form a contiguous suffix) is also computed.  It is a "
        "different claim -- trailing => smooth -- which the route page never "
        "makes, and trailing nonsmooth noise breaks it while every smooth "
        "remainder stays deep-tail."
    )
    print(
        "   VACUITY THEOREM (elementary): r_i <= r_1 = D' < D and "
        "2^{v_2(r_i)} <= r_i for every i >= 1, so every smooth remainder's "
        "offset has 2^t < D -- transport window, floor-forced.  No smooth "
        "remainder can EVER reach the fireable band; the finite equivalence "
        "below holds with both sides empty."
    )
    results: dict[tuple[tuple[int, int], tuple[int, int]], EuclidResult] = {}
    for previous, current in zip(ROUTE_LADDER, ROUTE_LADDER[1:]):
        d_prev, d = conductor(*previous), conductor(*current)
        rows = euclid_rows(d, d_prev)
        positive = rows[:-1]
        boundary = len(positive)
        while boundary and positive[boundary - 1].smooth:
            boundary -= 1
        # gate: confinement.  early <=> smooth and before the Euclid midpoint
        early = [row for row in positive if row.smooth and row.remainder**2 >= d]
        smooth_rows = [row for row in positive if row.smooth]
        saturation_ok = [row.index for row in smooth_rows] == list(
            range(boundary, len(positive))
        )
        vacuity_ok = all(2**row.power2 < d for row in smooth_rows)
        bezout_ok = all(
            row.remainder == row.coeff_d * d + row.coeff_prev * d_prev
            for row in rows
        )
        congruence_ok = all(
            row.remainder % d == (row.coeff_prev * d_prev) % d for row in positive
        )
        twist_ok = True
        twists = []
        for row in positive:
            if not row.smooth:
                continue
            q = abs(row.coeff_prev)
            if q == 0:
                twist_ok = False
                twists.append((row.index, q, 0, 0, False))
                continue
            sigma = 1 if row.coeff_prev > 0 else -1
            twisted = q * pow(3**row.power3, -1, d) % d
            direct = sigma * pow(2, row.power2, d) * pow(d_prev, -1, d) % d
            ok = (
                twisted == direct
                and (twisted * d_prev - sigma * 2**row.power2) % d == 0
            )
            twist_ok &= ok
            twists.append((row.index, q, sigma, twisted, ok))
        result = EuclidResult(previous, current, rows, boundary, early, twist_ok)
        results[(previous, current)] = result
        print(
            f"\n   CHAIN {previous}->{current}: D={d}, D'={d_prev}, "
            f"positive rows={len(positive)}, suffix boundary={boundary}, "
            f"early-smooth (r^2>=D)={[(r.index,r.remainder) for r in early]}"
        )
        print(
            f"     smooth census={[(r.index,r.remainder) for r in smooth_rows]}; "
            f"largest smooth={max((r.remainder for r in smooth_rows), default=0)} "
            f"against D of {d.bit_length()} bits; "
            f"saturation reading (DISCLOSURE) holds={saturation_ok}; "
            f"every smooth offset in the transport window={vacuity_ok}"
        )
        for row in positive:
            print(
                f"     r[{row.index}]={row.remainder}; "
                f"(u,v)=({row.coeff_d},{row.coeff_prev}); "
                f"2^{row.power2}*3^{row.power3}*{row.free}; "
                f"smooth={'YES' if row.smooth else 'no'}"
            )
        print("     smooth twisted-family rows:")
        for index, q, sigma, twisted, ok in twists:
            row = positive[index]
            print(
                f"       r[{index}]=2^{row.power2}*3^{row.power3}, q=|v|={q}, "
                f"sigma={sigma:+d}, q*3^-{row.power3} mod D={twisted}, "
                f"direct state={ok}"
            )
        checker.check(
            f"Euclid Bezout/convergent identity {previous}->{current}",
            bezout_ok and congruence_ok,
            f"D={d}, D'={d_prev}",
        )
        checker.check(
            f"twisted direct-membership cross-check {previous}->{current}",
            twist_ok,
            f"smooth rows={[(r.index,r.remainder) for r in positive if r.smooth]}",
        )
        checker.check(
            f"no accidental early smooth remainder {previous}->{current}",
            not early,
            (
                f"smooth r[{early[0].index}]={early[0].remainder} has "
                f"r^2 >= D={d}, i.e. before the Euclid midpoint; "
                f"factor=2^{early[0].power2}*3^{early[0].power3}"
                if early
                else ""
            ),
        )
        checker.check(
            f"smooth remainders cannot reach the fireable band {previous}->{current}",
            vacuity_ok,
            f"smooth rows={[(r.index,r.remainder) for r in smooth_rows]}, D={d}",
        )
        avoidance = sweeps[(previous, current)].avoidance
        equivalent = (not early) == avoidance
        print(
            f"     exact finite verdicts: no-early-smooth={not early}; "
            f"planted-fireable-band-avoidance={avoidance}; equal={equivalent} "
            "(both sides vacuous in the transport window -- consistency, not "
            "certificate)"
        )
        checker.check(
            f"finite equivalence of verdicts {previous}->{current}",
            equivalent,
            (
                f"no-early={not early}, avoidance={avoidance}; "
                f"early={[(r.index,r.remainder) for r in early]}, "
                f"fireable={[(h.value,h.sigma,h.offset) for h in sweeps[(previous,current)].fireable_hits]}"
            ),
        )
    print(
        "\n   HEURISTIC ONLY: persistence beyond these eight chains would suggest "
        "a two-log gap pattern.  UNPROVED: no asymptotic gap principle is "
        "deduced from this finite table."
    )
    return results


def unplanted_minima(grid: GridResult, c: int) -> list[MinimumEvent]:
    """Nonprincipal coset minima below strict D/(cI) with no exponent witness.

    This is the route page's own sample ("among coset minima below D/(2I) ...
    below D/(8I), 89 of 89"), and the gate the page's kill clause negates.
    """
    return sorted(
        (event for event in grid.events[c] if event.witness is None),
        key=lambda event: (event.minimum, event.d),
    )


def odd_orbit_count(d: int, minimum: int) -> int:
    """Exact number of odd residues in the <2>-coset of `minimum` mod d."""
    total, value = 0, minimum
    while True:
        total += value % 2
        value = 2 * value % d
        if value == minimum:
            return total


def below_null_median(d: int, minimum: int, draws: int, odd_only: bool) -> bool:
    """Exact without-replacement median test, integer cross multiplication.

    odd_only applies the parity theorem: every coset minimum is odd (m even puts
    m/2 in the same coset, below m), so a null that admits even minima
    overstates the small-value supply by roughly a factor two.
    """
    if odd_only:
        population, below = (d - 1) // 2, (minimum + 1) // 2
    else:
        population, below = d - 1, minimum
    numerator = denominator = 1
    for j in range(draws):
        numerator *= max(population - below - j, 0)
        denominator *= population - j
    return 2 * numerator > denominator


def two_subgroup(d: int) -> list[int]:
    out = []
    value = 1
    while not out or value != 1:
        out.append(value)
        value = 2 * value % d
        require(len(out) <= d, 'two_subgroup: len(out) <= d fails')
    return out


def strict_cut(d: int, c: int, index: int) -> int:
    """Largest positive m satisfying m*c*index < d."""
    return (d - 1) // (c * index)


def residual_from_events(
    events: list[MinimumEvent],
) -> tuple[list[tuple[MinimumEvent, int]], int, int, int, Fraction]:
    groups: dict[int, list[MinimumEvent]] = defaultdict(list)
    for event in events:
        groups[event.free].append(event)
    heads = []
    for free, group in sorted(groups.items()):
        head = min(group, key=lambda e: (e.minimum, e.d))
        heads.append((head, len(group)))
    heads.sort(key=lambda item: (item[0].minimum, item[0].d))

    total_product_cache: dict[tuple[int, int], int] = {}
    lower = 0
    for head, _ in heads:
        d, n, m = head.d, head.order, head.minimum
        key = (d, n)
        if key not in total_product_cache:
            total_product_cache[key] = prod(range(d - n, d))
        total = total_product_cache[key]
        surviving = 0 if d - 1 - m < n else prod(range(d - m - n, d - m))
        # P(min <= m) < 1/2 iff P(min > m) > 1/2.
        lower += 2 * surviving > total
    raw_num = sum(comb(len(heads), j) for j in range(lower + 1))
    raw_den = 2 ** len(heads)
    return heads, lower, raw_num, raw_den, Fraction(raw_num, raw_den)


def enumerate_grid(n: int) -> GridResult:
    by_d: dict[int, list[tuple[int, int]]] = defaultdict(list)
    for a in range(1, n + 1):
        for k in range(1, n + 1):
            by_d[conductor(a, k)].append((a, k))
    d0_pairs = tuple(by_d.get(0, []))
    d1_pairs = tuple(by_d.get(1, []))
    duplicates = {
        d: tuple(pairs) for d, pairs in sorted(by_d.items()) if d > 1 and len(pairs) > 1
    }
    rows: list[ConductorRow] = []
    events: dict[int, list[MinimumEvent]] = {2: [], 8: [], 32: []}
    repeated: Counter = Counter()
    baseline_num = baseline_den = 0
    low_unplanted_count = 0
    first_low_unplanted = None
    low_nonprincipal_unplanted_count = 0
    first_low_nonprincipal_unplanted = None

    for d in sorted(x for x in by_d if x > 1):
        realizers = tuple(by_d[d])
        subgroup = two_subgroup(d)
        order = len(subgroup)
        phi = sum(gcd(x, d) == 1 for x in range(1, d))
        require(phi % order == 0, 'enumerate_grid: phi % order == 0 fails')
        index = phi // order
        cuts = {c: strict_cut(d, c, index) for c in (2, 8, 32)}
        seen = bytearray(d)
        minima: list[int] = []
        low_info: dict[int, tuple[int, int]] = {}
        partition_ok = True

        for seed in range(1, d):
            if gcd(seed, d) != 1 or seen[seed]:
                continue
            minima.append(seed)
            value = seed
            for offset in range(order):
                if seen[value]:
                    partition_ok = False
                    break
                seen[value] = 1
                if value < seed:
                    partition_ok = False
                if value <= cuts[8]:
                    low_info[value] = (seed, offset)
                value = 2 * value % d
            partition_ok &= value == seed
        partition_ok &= len(minima) == index and sum(seen) == phi
        if not partition_ok:
            print(
                f"   GRID PARTITION FAILURE D={d}: phi={phi}, order={order}, "
                f"I={index}, minima={len(minima)}, seen={sum(seen)}"
            )

        row_events: dict[int, tuple[MinimumEvent, ...]] = {}
        for c in (2, 8, 32):
            current = []
            for minimum in minima:
                if minimum == 1 or minimum * c * index >= d:
                    continue
                x, y, free = factor23(minimum)
                event = MinimumEvent(
                    d,
                    realizers,
                    index,
                    order,
                    minimum,
                    PLANTED.get(minimum),
                    free,
                )
                current.append(event)
                events[c].append(event)
            row_events[c] = tuple(current)

        repeated.update(m for m in minima if m != 1)
        low_units = low_planted = low_unplanted = 0
        first_planted = None
        first_unplanted = None
        for x in range(1, cuts[8] + 1):
            if gcd(x, d) != 1:
                continue
            low_units += 1
            require(x in low_info, 'enumerate_grid: x in low_info fails')
            anchor, offset = low_info[x]
            witness = PLANTED.get(x)
            if witness is not None:
                low_planted += 1
                require(witness_holds(x, witness),
                        f'planted value {x} mod {d}: its exponent witness fails')
                require(anchor * pow(2, offset, d) % d == x,
                        f'planted value {x} mod {d}: anchor and offset do not give it')
                if first_planted is None:
                    first_planted = (x, witness, anchor, offset)
            else:
                low_unplanted += 1
                if first_unplanted is None:
                    first_unplanted = (x, anchor, offset)

        row = ConductorRow(
            d,
            realizers,
            phi,
            order,
            index,
            partition_ok,
            tuple(minima),
            row_events,
            low_units,
            low_planted,
            low_unplanted,
            first_planted,
            first_unplanted,
        )
        rows.append(row)
        if index > 1:
            baseline_cut = cuts[2]
            baseline_den += baseline_cut
            baseline_num += sum(x in PLANTED for x in range(1, baseline_cut + 1))
            low_unplanted_count += low_unplanted
            if first_low_unplanted is None and first_unplanted is not None:
                x, anchor, offset = first_unplanted
                first_low_unplanted = (row, x, anchor, offset)
            for x in range(1, cuts[8] + 1):
                if gcd(x, d) != 1 or x in PLANTED:
                    continue
                anchor, offset = low_info[x]
                if anchor == 1:
                    continue
                low_nonprincipal_unplanted_count += 1
                if first_low_nonprincipal_unplanted is None:
                    first_low_nonprincipal_unplanted = (row, x, anchor, offset)

    testable = [row for row in rows if row.index > 1]
    index_one = [row for row in rows if row.index == 1]
    heads, lower, raw_num, raw_den, tail = residual_from_events(events[2])
    return GridResult(
        n,
        n * n,
        d0_pairs,
        d1_pairs,
        duplicates,
        rows,
        testable,
        index_one,
        events,
        baseline_num,
        baseline_den,
        repeated,
        low_unplanted_count,
        first_low_unplanted,
        low_nonprincipal_unplanted_count,
        first_low_nonprincipal_unplanted,
        heads,
        lower,
        raw_num,
        raw_den,
        tail,
    )


def event_list(events: tuple[MinimumEvent, ...]) -> str:
    return "[" + ", ".join(
        f"{e.minimum}:{'P' if e.witness else 'U'}:free={e.free}" for e in events
    ) + "]"


def print_grid(grid: GridResult, label: str) -> None:
    report_header(label, f"EXHAUSTIVE POSITIVE A,K <= {grid.n} GRID", SIGN_BLIND)
    duplicate_surplus = sum(len(pairs) - 1 for pairs in grid.duplicates.values())
    print(
        f"   accounting: pairs={grid.pair_count}; D=0 pairs={list(grid.d0_pairs)}; "
        f"D=1 pairs={list(grid.d1_pairs)}; unique D>1={len(grid.rows)}; "
        f"duplicate surplus={duplicate_surplus}; testable I>1={len(grid.testable)}; "
        f"untestable I=1={len(grid.index_one)}"
    )
    print(
        "   D=0 is impossible for positive A,K because unique factorization "
        "forbids 2^A=3^K.  Every D is odd (even minus odd)."
    )
    print(f"   duplicate realizers: {grid.duplicates}")
    print(
        "   index-one conductors (D,realizers): "
        f"{[(r.d,r.realizers) for r in grid.index_one]}"
    )
    print(
        "   threshold notation below is exact: c2/c8/c32 mean m*c*I<D. "
        "P/U are exponent-witnessed planted / exhaustive in-box unplanted."
    )
    for row in grid.rows:
        fp = (
            "none"
            if row.first_planted is None
            else (
                f"x={row.first_planted[0]}=3^{row.first_planted[1].v}"
                f"|2^{row.first_planted[1].a}-3^{row.first_planted[1].b}|,"
                f"anchor={row.first_planted[2]},offset={row.first_planted[3]}"
            )
        )
        fu = (
            "none"
            if row.first_unplanted is None
            else (
                f"x={row.first_unplanted[0]},anchor={row.first_unplanted[1]},"
                f"offset={row.first_unplanted[2]}"
            )
        )
        print(
            f"   D={row.d} pairs={row.realizers} phi={row.phi} "
            f"ord2={row.order} I={row.index} cosets={len(row.minima)}; "
            f"c2={event_list(row.events[2])}; "
            f"c8={event_list(row.events[8])}; "
            f"c32={event_list(row.events[32])}; "
            f"low8 units P/U={row.low_planted}/{row.low_unplanted}; "
            f"firstP({fp}); firstU({fu})"
        )
    print(
        f"   pooled baseline (OUR definition): planted positive integers below "
        f"strict D/(2I) / all positive integers there = "
        f"{grid.baseline_num}/{grid.baseline_den} = "
        f"{float(Fraction(grid.baseline_num,grid.baseline_den)):.6f}"
    )
    for c in (2, 8, 32):
        planted = sum(event.witness is not None for event in grid.events[c])
        nondegenerate = sum(
            event.minimum in PLANTED_NONDEGENERATE for event in grid.events[c]
        )
        print(
            f"   nonprincipal minima c={c}: planted/total="
            f"{planted}/{len(grid.events[c])} in conservative box; "
            f"{nondegenerate}/{len(grid.events[c])} in a,b>=1 calibration"
        )
    print(f"   repeated-minima top 12: {grid.repeated.most_common(12)}")
    if grid.first_low_unplanted:
        row, x, anchor, offset = grid.first_low_unplanted
        print(
            "   COMPLETE UNPLANTED FAILURE WITNESS: "
            f"A,K realizers={row.realizers}, D={row.d}, phi={row.phi}, "
            f"ord_D(2)={row.order}, I={row.index}, x={x}, "
            f"8*x*I={8*x*row.index}<D={row.d}; coset minimum={anchor}, "
            f"canonical offset={offset} (anchor*2^offset mod D=x); "
            f"no equality x=3^v|2^a-3^b| in "
            f"0<=v<={V_MAX},{PLANT_A_MIN}<=a<={PLANT_A_MAX},"
            f"{PLANT_B_MIN}<=b<={PLANT_B_MAX}."
        )
    if grid.first_low_nonprincipal_unplanted:
        row, x, anchor, offset = grid.first_low_nonprincipal_unplanted
        print(
            "   NONPRINCIPAL UNPLANTED ELEMENT (DISCLOSURE: the all-element "
            "reading fails at nonprincipal cosets too, which is what the "
            "counting argument below predicts, not a route obstruction): "
            f"A,K realizers={row.realizers}, D={row.d}, ord_D(2)={row.order}, "
            f"I={row.index}, x={x}, 8*x*I={8*x*row.index}<D={row.d}; "
            f"nonprincipal coset minimum={anchor}, offset={offset}; "
            f"no in-box exponent equality."
        )
    print(
        f"   all-unit low8 classification (DISCLOSURE, not a gate): unplanted "
        f"count at testable conductors={grid.low_unplanted_count}, of which "
        f"nonprincipal={grid.low_nonprincipal_unplanted_count}"
    )
    top = sorted(grid.testable, key=lambda row: row.d)[-1]
    cut = strict_cut(top.d, 8, top.index)
    print(
        f"   why the all-element reading is not a test of this route: at "
        f"D={top.d}, I={top.index} it demands that all "
        f"{top.low_units} units below D/(8I)={cut} be planted, while only "
        f"{sum(1 for x in range(1, cut + 1) if x in PLANTED)} planted values "
        f"exist below that cut at all -- unit supply grows like D/I, planted "
        f"supply like a power of log D, so no conductor of any size can pass."
    )
    for c in (8, 32):
        unplanted = unplanted_minima(grid, c)
        print(
            f"   COSET-MINIMUM GATE c={c}: unplanted nonprincipal minima below "
            f"strict D/({c}I) = {len(unplanted)} of {len(grid.events[c])}, at "
            f"{len({event.d for event in unplanted})} of {len(grid.testable)} "
            f"testable conductors"
        )
        for event in unplanted[:5]:
            print(
                f"     COMPLETE WITNESS: m={event.minimum}, D={event.d}, "
                f"realizers={event.realizers}, ord_D(2)={event.order}, "
                f"I={event.index}, {c}*m*I={c*event.minimum*event.index}<D="
                f"{event.d}; free23(m)={event.free} (own chain-dedup head="
                f"{event.free == event.minimum}); no equality "
                f"m=3^v|2^a-3^b| in 0<=v<={V_MAX},"
                f"{PLANT_A_MIN}<=a<={PLANT_A_MAX},"
                f"{PLANT_B_MIN}<=b<={PLANT_B_MAX}."
            )
    parity = [
        (row.d, minimum)
        for row in grid.rows
        for minimum in row.minima
        if minimum % 2 == 0
    ]
    print(
        f"   parity theorem check: coset minima that are even = {len(parity)} "
        f"(must be 0; m even puts m/2 in the same coset below m)"
    )


def print_residual(grid: GridResult, label: str) -> None:
    report_header(
        label,
        f"CHAIN-DEDUP RESIDUAL RETEST ON A,K <= {grid.n}",
        SIGN_BLIND,
    )
    print(
        "   sample: all nonprincipal coset-minimum events with 2*m*I<D; "
        "dedup class free(m), head=min(m,D).  Per head, n=ord_D(2), M=m, "
        "population D-1, without replacement.  lower-half means "
        "2*prod_{i<n}(D-1-M-i) > prod_{i<n}(D-1-i)."
    )
    for head, group_size in grid.heads:
        d, n, m = head.d, head.order, head.minimum
        total = prod(range(d - n, d))
        surviving = 0 if d - 1 - m < n else prod(range(d - m - n, d - m))
        lower = 2 * surviving > total
        print(
            f"   head free={head.free}, m={m}, D={d}, I={head.index}, "
            f"n={n}, group={group_size}, lower-half={lower}"
        )
    print(
        f"   pooled one-sided sign tail: lower-half={grid.lower_half_count}, "
        f"N={len(grid.heads)}, raw numerator={grid.tail_raw_num}, "
        f"raw denominator={grid.tail_raw_den}, reduced="
        f"{grid.tail.numerator}/{grid.tail.denominator}, "
        f"display p={float(grid.tail):.8g}"
    )
    print(
        "   dependence disclosure: cosets share conductors and dedup heads "
        "correlate across rungs; this synthetic sign test models neither. "
        "The route page's pooled p=0.324 and residual p~0.04,N=170 use "
        "unrecorded/different samples, so comparison is finite calibration only."
    )
    # PARITY THEOREM disclosure: the commissioned null draws from all D-1
    # residues and so admits even minima, which no coset minimum can be.
    cross = sum(
        below_null_median(head.d, head.minimum, head.order, False)
        for head, _ in grid.heads
    )
    parity_lower = sum(
        below_null_median(
            head.d, head.minimum, odd_orbit_count(head.d, head.minimum), True
        )
        for head, _ in grid.heads
    )
    parity_tail = Fraction(
        sum(comb(len(grid.heads), j) for j in range(parity_lower + 1)),
        2 ** len(grid.heads),
    )
    print(
        f"   null misspecification disclosure: every coset minimum is odd "
        f"(m even puts m/2 in the same coset below m), but the commissioned "
        f"null draws from all D-1 residues and therefore admits even minima, "
        f"overstating the small-value supply by roughly a factor two.  "
        f"Recomputed against a parity-correct null -- population (D-1)/2 odd "
        f"residues, draws = the coset's exact odd-element count -- the same "
        f"statistic gives lower-half={parity_lower} of {len(grid.heads)}, "
        f"tail={parity_tail.numerator}/{parity_tail.denominator} "
        f"(display p={float(parity_tail):.8g}) against the commissioned "
        f"display p={float(grid.tail):.8g}.  Independent recomputation of the "
        f"commissioned count through the same helper: {cross} "
        f"(agrees={cross == grid.lower_half_count}).  The deficit does not "
        f"vanish, but no inference here is licensed beyond finite calibration: "
        f"the residual leg is null-dependent, and both nulls ignore the "
        f"dilation structure of a <2>-coset beyond parity."
    )


def check_grids() -> tuple[GridResult, GridResult]:
    old = enumerate_grid(8)
    print_grid(old, "7-9a")
    old_counts = {
        c: (sum(e.witness is not None for e in old.events[c]), len(old.events[c]))
        for c in (2, 8, 32)
    }
    old_nondegenerate_counts = {
        c: (
            sum(e.minimum in PLANTED_NONDEGENERATE for e in old.events[c]),
            len(old.events[c]),
        )
        for c in (2, 8, 32)
    }
    expected_top = {3, 5, 7, 11, 13, 29, 19, 17, 9, 31, 25, 37}
    checker.check(
        "A,K<=8 independently reproduces 42 testable conductors",
        len(old.testable) == 42,
        f"got {len(old.testable)}",
    )
    checker.check(
        "A,K<=8 nondegenerate calibration reproduces 87.1% as 216/248",
        old_nondegenerate_counts[2] == (216, 248),
        f"got {old_nondegenerate_counts[2]}; conservative box gives {old_counts[2]}",
    )
    checker.check(
        "A,K<=8 strict D/(8I) nonprincipal minima reproduce 89/89 planted",
        old_nondegenerate_counts[8] == (89, 89) and old_counts[8] == (89, 89),
        f"nondegenerate={old_nondegenerate_counts[8]}, conservative={old_counts[8]}",
    )
    checker.check(
        "A,K<=8 strict D/(32I) nonprincipal minima reproduce 19/19 planted",
        old_nondegenerate_counts[32] == (19, 19) and old_counts[32] == (19, 19),
        f"nondegenerate={old_nondegenerate_counts[32]}, conservative={old_counts[32]}",
    )
    checker.check(
        "A,K<=8 disclosed repeated-minima top-12 set reproduced",
        set(x for x, _ in old.repeated.most_common(12)) == expected_top,
        f"got {old.repeated.most_common(12)}",
    )

    expanded = enumerate_grid(12)
    print_grid(expanded, "7-9b")
    duplicate_surplus = sum(len(v) - 1 for v in expanded.duplicates.values())
    accounted = (
        len(expanded.rows)
        + duplicate_surplus
        + len(expanded.d0_pairs)
        + len(expanded.d1_pairs)
    )
    checker.check(
        "A,K<=12 enumeration complete: all 144 ordered pairs accounted",
        expanded.pair_count == 144
        and accounted == 144
        and len(expanded.rows) == 136
        and len(expanded.testable) == 113
        and len(expanded.index_one) == 23
        and not expanded.d0_pairs
        and len(expanded.d1_pairs) == 3,
        (
            f"pairs={expanded.pair_count}, accounted={accounted}, "
            f"unique={len(expanded.rows)}, testable={len(expanded.testable)}, "
            f"I1={len(expanded.index_one)}, D0={expanded.d0_pairs}, "
            f"D1={expanded.d1_pairs}"
        ),
    )
    checker.check(
        "every retained A,K<=12 conductor has complete coset partition",
        all(row.partition_ok and len(row.minima) == row.index for row in expanded.rows),
    )
    checker.check(
        "strict-threshold implementation uses integer cross multiplication",
        all(
            all(e.minimum * c * e.index < e.d for e in expanded.events[c])
            for c in (2, 8, 32)
        ),
    )
    checker.check(
        "every coset minimum is odd (parity theorem) on both grids",
        all(
            minimum % 2 == 1
            for grid in (old, expanded)
            for row in grid.rows
            for minimum in row.minima
        ),
    )
    for c in (8, 32):
        unplanted = unplanted_minima(old, c)
        checker.check(
            f"A,K<=8 terrain: every coset minimum below strict D/({c}I) "
            f"is planted",
            not unplanted,
            (
                f"{len(unplanted)} unplanted of {len(old.events[c])} at "
                f"{len({event.d for event in unplanted})} conductors; "
                f"smallest witness m={unplanted[0].minimum}, "
                f"D={unplanted[0].d}, "
                f"realizers={unplanted[0].realizers}, "
                f"I={unplanted[0].index}, "
                f"{c}*m*I="
                f"{c*unplanted[0].minimum*unplanted[0].index}<D"
                if unplanted
                else ""
            ),
        )
    # The A,K<=12 rows verify the RECORDED obstruction instead of gating on
    # its absence: the route page locates its kill clause "at larger
    # conductors" (beyond its disclosed A,K<=8 caps), so an unplanted minimum
    # there is the probe's commissioned finding, not a data-integrity failure
    # of the claimed terrain.  Exit 0 means the recorded kill -- exact counts,
    # conductor spread, and smallest witness -- reproduces digit for digit;
    # any divergence, in either direction, exits nonzero.
    for c, recorded in (
        (8, (317, 1126, 27, 35, 18659, 18)),
        (32, (168, 684, 21, 35, 58921, 40)),
    ):
        unplanted = unplanted_minima(expanded, c)
        observed = (
            len(unplanted),
            len(expanded.events[c]),
            len({event.d for event in unplanted}),
            unplanted[0].minimum if unplanted else 0,
            unplanted[0].d if unplanted else 0,
            unplanted[0].index if unplanted else 0,
        )
        checker.check(
            f"A,K<=12 terrain: recorded kill reproduces at strict D/({c}I) "
            f"(unplanted counts, conductor spread, smallest witness exact)",
            observed == recorded and recorded[3] * c * recorded[5] < recorded[4],
            f"observed {observed}, recorded {recorded}",
        )
    return old, expanded


def main() -> int:
    print("# D6 planted-S-unit-avoidance deterministic route probe")
    print(f"mode={'quick (docket-complete)' if arguments.quick else 'full'}")
    print(f"period-control cap: 0 <= t < {PERIOD_CAP}")
    print(
        f"planted box: 0<=v<={V_MAX}, {PLANT_A_MIN}<=a<={PLANT_A_MAX}, "
        f"{PLANT_B_MIN}<=b<={PLANT_B_MAX}; ladder retention 8P<D"
    )
    print(f"global unique in-box planted values: {len(PLANTED)}")
    print(f"sign-sites: {SIGN_FULL}")
    print(
        "exit 0 iff every claimed-terrain (A,K<=8) gate passes and the "
        "recorded A,K<=12 obstruction reproduces exactly; any other state "
        "exits nonzero with witnesses.  A passing run proves no asymptotic "
        "gap, windowed-minimum bound, L419, or Collatz."
    )

    check_mediants()
    sweeps = sweep_memberships()
    check_euclid(sweeps)
    old, expanded = check_grids()
    print_residual(old, "10-11a")
    print_residual(expanded, "10-11b")
    checker.check(
        "residual samples are full free(m)-dedup partitions",
        len(old.heads) == len({e.free for e in old.events[2]})
        and len(expanded.heads) == len({e.free for e in expanded.events[2]}),
    )

    report_header(
        "VERDICT",
        "BOUNDED ROUTE-EVIDENCE OUTCOME",
        (
            "S1 and S2 are both used only in the ladder membership leg; "
            "grid/residual statistics were explicitly sign-blind calibration."
        ),
    )
    elapsed = time.monotonic() - started
    print(f"   measured runtime: {elapsed:.3f}s (display only)")
    print(
        "   OBSTRUCTION RECORDED AND RE-VERIFIED, and it is the route page's "
        "own declared kill condition: an unplanted coset element below D/(8I) "
        "at larger conductors.  The A,K<=8 terrain the page discloses passes "
        "every gate; the expanded A,K<=12 terrain does not."
    )
    print(
        "   KILLING IMPLICATION, written: the route reduces the windowed "
        "bound to (A) Poisson-bulk avoidance plus (B) planted-value window "
        "avoidance, on the premise that the anomalous small-value supply "
        "of the coset family is EXHAUSTIVELY the planted two-term S-unit "
        "orbit.  At A,K<=12 that premise is false -- the witnesses above "
        "are unplanted, 2-3-free (so not dedup shadows), and unplanted "
        "unconditionally, not merely outside the box.  So bounding the "
        "planted family bounds nothing about the windowed coset minimum, "
        "and the unplanted supply falls entirely to leg (A), which the "
        "page itself rates calibration grade."
    )
    print(
        "   WHAT THIS DOES NOT DO: it is a finite fact about 1<=A,K<=12.  "
        "It changes no tier, no route status (that filing is not this "
        "program's), no ranking, and nothing about L419, L247, L248, L302, "
        "or Collatz.  It does not contradict the page's A,K<=8 numbers, "
        "which reproduce exactly above; 89 of 89 is a small-sample fact, "
        "since at A,K<=8 the conductors are below 6561 with small index, "
        "so few minima clear D/(8I) at all."
    )
    if checker.passed:
        print(
            "   finite docket passed and the recorded obstruction reproduced "
            "exactly, inside disclosed caps only.  No asymptotic two-log "
            "principle, windowed-minimum lower bound, L419 theorem, route "
            "adoption, or Collatz conclusion follows."
        )
    else:
        print(
            "   CHECK FAILURES: a claimed-terrain failure-semantics event "
            "fired or the recorded content did not reproduce; the FAILURES "
            "line below carries the rows."
        )
    return checker.finish()


if __name__ == "__main__":
    sys.exit(main())
