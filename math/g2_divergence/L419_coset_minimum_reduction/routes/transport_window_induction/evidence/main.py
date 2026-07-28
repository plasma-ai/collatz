#!/usr/bin/env python3
"""Deterministic D6 evidence candidate for transport_window_induction.

Scope and arithmetic
--------------------
This finite probe uses exactly the ten rungs

    (1,1),(2,1),(3,2),(8,5),(19,12),(27,17),
    (46,29),(65,41),(84,53),(149,94),

all nine consecutive pairs, both family signs, descent offsets 0 <= t <= 128,
the full beta range 0 <= beta <= K, anchored-floor offsets
0 <= t <= min(A,128), and fixed telescope windows T in {8,16,24,32}.
The canonical window in each of the 18 prediction rows is

    T(D) = min(128, max{t >= 0 : 2^t < D});

the two current-conductor D=1 seed pairs use the explicitly labeled trivial
residue-0 calibration convention.  ``--quick``, default, and ``--full`` run
the identical full docket; there is no beyond-docket sweep.  Enumeration is
lexicographic and deterministic.  Verdicts use Python integers and Fractions
only: no float decides a check, no randomness or external package is used,
and inverses are ``pow(x,-1,m)`` after an exact gcd check.

The two +1 sign-sites are named in every report header:

* S1: D_k = |2^A-3^K| is the realizer denominator/conductor, the +1 shadow;
* S2: S and the Bezout quotient s_t are carries of the digit recurrence.

A header engaging neither site is explicitly ``CALIBRATION (sign-blind)``.

The ten checks
--------------
1. Ladder/index reconstruction, rung table, pair/sign count, and the honest
   non-rung step (11,7) at (8,5)->(19,12).
2. Step identity and both gcd assertions at every consecutive pair.
3. Direct family generation, exact S divisibility/congruence/nonzero
   characterization/size, same-offset transport, index shift, and e' twist.
4. Independent digit/Bezout recurrence for b_t and s_t, compared with the
   direct transported objects and the displayed quotient formula.
5. Fresh offset-minimum/anchor recomputation; no recorded table is input.
6. Both anchored floors on both signs outside the singular seed
   carry-degenerate rung/sign cell, that cell's five internal exceptions
   recorded separately, and the disclosed 549 tight cell.
7. Exact Zone-I rule 0 <= offset <= A (endpoints included), Zone II otherwise,
   with the mediant translate t -> t-A_prev and its earlier-rung basis.
8. Full s-walk and beta-shift grid at (149,94), step (65,41), regardless of
   any earlier Checker failure.
9. A stable 18-row exact prediction table (nine pairs x two signs).
10. Exact one-step amplification/error identities from that table and the
    finite telescoped loss expression for T in {8,16,24,32}.

Failure semantics
-----------------
C1 failure is a ladder/index contract mismatch.  C2-C4 failure falsifies the
corresponding exact transport arithmetic on a printed cell.  C5/C7 failure
means the derived anchor or zone convention was implemented inconsistently.
C6 failure falsifies a finite anchored floor (the disclosed degenerate cell is
expected and is not suppressed).  C8 failure is the route's stated collapse-
rung obstruction.  C9 failure is a reproducible failed zero-parameter finite
prediction.  C10 failure falsifies the printed finite amplification/loss
evaluation, not a generic theorem.  Checker records all failures and exits
nonzero once, after C8 and every later check have run.

Finite success cannot prove the generic descent lemma, the induction
inequality beyond this grid, an asymptotic window bound, or L419's missing
windowed coset-minimum bound.  It neither adopts nor ranks the route and
warrants no tier promotion.  Expected runtime is below two seconds in every
mode.  Invoke ``python main.py --quick`` or ``python main.py --full``.
"""

from __future__ import annotations

import sys
from dataclasses import dataclass
from fractions import Fraction
from math import gcd

from tools import Checker, evidence_parser


OFFSET_CAP = 128
WINDOW_CAPS = (8, 16, 24, 32)
ROUTE_LADDER = (
    (1, 1),
    (2, 1),
    (3, 2),
    (8, 5),
    (19, 12),
    (27, 17),
    (46, 29),
    (65, 41),
    (84, 53),
    (149, 94),
)
L261_CERTIFIED = (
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
)


@dataclass(frozen=True)
class Pair:
    """One oriented consecutive ladder pair."""

    index: int
    previous: tuple[int, int]
    current: tuple[int, int]

    @property
    def Ap(self) -> int:
        return self.previous[0]

    @property
    def Kp(self) -> int:
        return self.previous[1]

    @property
    def A(self) -> int:
        return self.current[0]

    @property
    def K(self) -> int:
        return self.current[1]

    @property
    def a(self) -> int:
        return self.A - self.Ap

    @property
    def c(self) -> int:
        return self.K - self.Kp

    @property
    def e_previous(self) -> int:
        return error(self.previous)

    @property
    def e_current(self) -> int:
        return error(self.current)

    @property
    def e_prime(self) -> int:
        return (1 << self.a) - 3**self.c

    @property
    def Dp(self) -> int:
        return abs(self.e_previous)

    @property
    def D(self) -> int:
        return abs(self.e_current)

    @property
    def epsilon(self) -> int:
        return 1 if self.e_current > 0 else -1


@dataclass(frozen=True)
class PredictionRow:
    """One stable row of the 18-row finite prediction table."""

    pair: Pair
    sigma: int
    T: int
    offset: int
    translated_offset: int
    predicted: Fraction
    computed: int
    transported_minimum: int
    zone: str
    ok: bool
    calibration: bool = False


def error(rung: tuple[int, int]) -> int:
    """Signed conductor error 2^A-3^K."""
    A, K = rung
    return (1 << A) - 3**K


def sign(n: int) -> int:
    """Return +/-1 for a nonzero integer."""
    return 1 if n > 0 else -1


def sign_text(sigma: int) -> str:
    """Stable sign display."""
    return "+" if sigma == 1 else "-"


def fmt_fraction(value: Fraction) -> str:
    """Render a Fraction exactly and stably."""
    if value.denominator == 1:
        return str(value.numerator)
    return f"{value.numerator}/{value.denominator}"


def pairs() -> tuple[Pair, ...]:
    """All nine consecutive pairs."""
    return tuple(
        Pair(i, ROUTE_LADDER[i - 1], ROUTE_LADDER[i])
        for i in range(1, len(ROUTE_LADDER))
    )


def inverse(value: int, modulus: int) -> int | None:
    """Exact modular inverse, with the trivial modulus-1 convention."""
    if modulus == 1:
        return 0
    if gcd(value, modulus) != 1:
        return None
    return pow(value, -1, modulus)


def family_member(pair: Pair, sigma: int, offset: int) -> int | None:
    """S1: least positive y with y D' == sigma 2^offset (mod D)."""
    if pair.D <= 1:
        return None
    inv = inverse(pair.Dp, pair.D)
    if inv is None:
        return None
    return sigma * pow(2, offset, pair.D) * inv % pair.D


def descent_values(
    pair: Pair,
    sigma: int,
    offset: int,
) -> tuple[int, int, int] | None:
    """Return (y,S,s), with s the D-carry and S=s/epsilon."""
    y = family_member(pair, sigma, offset)
    if y is None:
        return None
    numerator = y * pair.Dp - sigma * (1 << offset)
    if numerator % pair.e_current != 0 or numerator % pair.D != 0:
        return None
    S = numerator // pair.e_current
    s = numerator // pair.D
    return y, S, s


def b_direct(pair: Pair, sigma: int, beta: int, t: int) -> int | None:
    """S1+S2: direct section state at the (2^t,3^beta) anchor."""
    if pair.D <= 1:
        return None
    inv_prev = inverse(pair.Dp, pair.D)
    inv_two = inverse(pow(2, t, pair.D), pair.D)
    if inv_prev is None or inv_two is None:
        return None
    return sigma * pow(3, beta, pair.D) * inv_two * inv_prev % pair.D


def borrow_step(value: int, modulus: int) -> int:
    """S2: one digit-recurrence step x -> (x+(x mod 2)D)/2."""
    return (value + (value & 1) * modulus) // 2


def zone(offset: int, A: int) -> str:
    """The mission-bound exact boundary: Zone I iff 0 <= offset <= A."""
    return "I" if 0 <= offset <= A else "II/period bulk"


def canonical_T(D: int) -> int:
    """Largest admissible T under the cap; D=1 is calibration T=0."""
    if D <= 1:
        return 0
    return min(OFFSET_CAP, D.bit_length() - 1)


def print_header(number: int, title: str, sites: str) -> None:
    """Print a mandatory check header with its sign-site."""
    print()
    print(f"## CHECK {number}: {title}")
    print(f"   sign-site: {sites}")


def check_1(checker: Checker) -> None:
    """Ladder/index calibration."""
    print_header(
        1,
        "ladder, both indices, pair/sign count",
        "CALIBRATION (sign-blind sequence bookkeeping)",
    )
    print("  reconstructed route ladder (not L261 and not plain Stern-Brocot):")
    for i, rung in enumerate(ROUTE_LADDER):
        print(
            f"  rung {i:2d} (0-based) / {i + 1:2d} (1-based): "
            f"{rung!s:>10}  e={error(rung)}  D={abs(error(rung))}"
        )
    print(
        f"  rung count={len(ROUTE_LADDER)}, pair count={len(pairs())}, "
        f"pair/sign rows={2 * len(pairs())}"
    )
    checker.check("C1 exact prescribed ten-rung ladder", len(ROUTE_LADDER) == 10)
    checker.check(
        "C1 exactly nine consecutive pairs and 18 sign rows",
        len(pairs()) == 9 and 2 * len(pairs()) == 18,
    )
    checker.check(
        "C1 route ladder differs from L261 certified list",
        ROUTE_LADDER != L261_CERTIFIED
        and all(r in ROUTE_LADDER for r in ((27, 17), (46, 29), (149, 94)))
        and all(r not in L261_CERTIFIED for r in ((27, 17), (46, 29), (149, 94))),
    )
    index = {rung: i for i, rung in enumerate(ROUTE_LADDER)}
    exceptional = next(p for p in pairs() if p.current == (19, 12))
    checker.check(
        "C1 honest counterweight: (8,5)->(19,12) step (11,7) is not a rung",
        (exceptional.a, exceptional.c) == (11, 7) and (11, 7) not in index,
    )
    later = [p for p in pairs() if p.previous[0] >= 19]
    checker.check(
        "C1 only from predecessor (19,12) onward every step is an earlier rung",
        bool(later)
        and all((p.a, p.c) in index and index[(p.a, p.c)] < p.index for p in later),
    )
    checker.check(
        "C1 tight-cell conductors force predecessor (8,5)",
        abs(error((19, 12))) == 7153 and abs(error((8, 5))) == 13,
    )


def check_2(checker: Checker) -> None:
    """Step identity and gcds."""
    print_header(
        2,
        "step identity and two gcd assertions on every pair",
        "S1 conductor D=|2^A-3^K| (+1 shadow); algebraic expansion is calibration",
    )
    identity_bad: list[str] = []
    gcd_bad: list[str] = []
    for pair in pairs():
        rhs = (1 << pair.a) * pair.e_previous + 3**pair.Kp * pair.e_prime
        identity_ok = pair.e_current == rhs
        gcds = (gcd(pair.D, pair.Dp), gcd(abs(pair.e_prime), pair.Dp))
        if not identity_ok:
            identity_bad.append(str(pair.current))
        if gcds != (1, 1):
            gcd_bad.append(f"{pair.current}:{gcds}")
        print(
            f"  {pair.previous}->{pair.current}: step=({pair.a},{pair.c}), "
            f"e'={pair.e_prime}, identity={'PASS' if identity_ok else 'FAIL'}, "
            f"gcd(D,Dp)={gcds[0]}, gcd(eprime,Dp)={gcds[1]}"
        )
    checker.check(
        "C2 step identity at all nine pairs", not identity_bad, f"bad={identity_bad}"
    )
    checker.check(
        "C2 both gcd assertions at all nine pairs", not gcd_bad, f"bad={gcd_bad}"
    )


def check_3(checker: Checker) -> None:
    """Direct descent and transport checks."""
    print_header(
        3,
        "family member, S, congruence, size, same offset, shift and twist",
        "S1 conductor section plus S2 descent/digit carry",
    )
    failures: dict[str, list[str]] = {
        name: []
        for name in (
            "section",
            "divisibility",
            "congruence",
            "size",
            "same-offset",
            "index-shift",
            "basis-twist",
            "transport-carry",
        )
    }
    zero_actual: list[tuple[tuple[int, int], int, int]] = []
    zero_expected: list[tuple[tuple[int, int], int, int]] = []
    tested = 0
    for pair in pairs():
        if pair.D == 1:
            print(
                f"  {pair.previous}->{pair.current}: D=1 positive section empty; "
                "both signs are calibration rows only"
            )
            continue
        previous_residue: dict[int, int] = {}
        for sigma in (1, -1):
            for t in range(OFFSET_CAP + 1):
                values = descent_values(pair, sigma, t)
                label = f"{pair.current}/{sign_text(sigma)}/t={t}"
                if values is None:
                    failures["divisibility"].append(label)
                    continue
                y, S, carry = values
                tested += 1
                if not 0 < y < pair.D:
                    failures["section"].append(label)
                numerator = y * pair.Dp - sigma * (1 << t)
                if numerator != S * pair.e_current:
                    failures["divisibility"].append(label)
                modulus = pair.Dp
                inv3 = inverse(pow(3, pair.Kp, modulus), modulus)
                invep = inverse(pair.e_prime, modulus)
                want = 0
                if modulus > 1 and inv3 is not None and invep is not None:
                    want = -sigma * inv3 * invep * pow(2, t, modulus) % modulus
                if (S - want) % modulus != 0:
                    failures["congruence"].append(label)
                if abs(S) * pair.D > y * pair.Dp + (1 << t):
                    failures["size"].append(label)
                if (
                    S * pair.e_prime * pow(3, pair.Kp, modulus)
                    + sigma * pow(2, t, modulus)
                ) % modulus != 0:
                    failures["index-shift"].append(label)
                if inv3 is not None:
                    untwisted = -sigma * inv3 * pow(2, t, modulus) % modulus
                    if (S * pair.e_prime - untwisted) % modulus != 0:
                        failures["basis-twist"].append(label)
                carry_want = pair.epsilon * want % modulus
                if (carry - carry_want) % modulus != 0:
                    failures["transport-carry"].append(label)
                if sigma in previous_residue:
                    if (S - 2 * previous_residue[sigma]) % modulus != 0:
                        failures["same-offset"].append(label)
                previous_residue[sigma] = S
                predicted_zero = pair.Dp == 1 and sigma == 1 and (1 << t) < pair.D
                if S == 0:
                    zero_actual.append((pair.current, sigma, t))
                if predicted_zero:
                    zero_expected.append((pair.current, sigma, t))
    for name, bad in failures.items():
        checker.check(f"C3 {name}", not bad, f"first={bad[:1]}")
    checker.check(
        "C3 S!=0 above seeds, with the exact seed-zero exceptions recorded",
        zero_actual == zero_expected
        and all(rung == (8, 5) and sigma == 1 for rung, sigma, _ in zero_actual),
        f"actual={zero_actual}, expected={zero_expected}",
    )
    print(f"  exact descent cells exercised={tested}; seed zeros={zero_actual}")


def check_4(checker: Checker) -> None:
    """Independent b/s digit recurrence."""
    print_header(
        4,
        "independent Bezout b_t/s_t digit walk and transported-object match",
        "S2: s_t is the carry of the digit recurrence; D is S1 conductor",
    )
    bad_b: list[str] = []
    bad_s: list[str] = []
    bad_ledger: list[str] = []
    bad_transport: list[str] = []
    cells = 0
    for pair in pairs():
        if pair.D == 1:
            continue
        t_cap = min(pair.A, OFFSET_CAP)
        for sigma in (1, -1):
            canonical: dict[int, int] = {}
            for t in range(t_cap + 1):
                b = b_direct(pair, sigma, pair.K, t)
                if b is None:
                    bad_transport.append(f"{pair.current}/{sigma}/{t}")
                    continue
                numerator = b * pair.Dp - sigma * (1 << (pair.A - t))
                if numerator % pair.D != 0:
                    bad_transport.append(f"{pair.current}/{sigma}/{t}")
                    continue
                canonical[t] = numerator // pair.D
            for beta in range(pair.K + 1):
                q = 3 ** (pair.K - beta)
                b_walk = b_direct(pair, sigma, beta, 0)
                if b_walk is None:
                    bad_b.append(f"{pair.current}/{sigma}/{beta}/seed")
                    continue
                first_num = b_walk * q * pair.Dp - sigma * (1 << pair.A)
                if first_num % pair.D != 0:
                    bad_ledger.append(f"{pair.current}/{sigma}/{beta}/seed")
                    continue
                s_walk = first_num // pair.D
                for t in range(t_cap + 1):
                    direct = b_direct(pair, sigma, beta, t)
                    label = f"{pair.current}/{sigma}/beta={beta}/t={t}"
                    if direct != b_walk:
                        bad_b.append(label)
                    if direct is None:
                        continue
                    numerator = direct * q * pair.Dp - sigma * (1 << (pair.A - t))
                    if numerator % pair.D != 0:
                        bad_ledger.append(label)
                        continue
                    s_direct = numerator // pair.D
                    if s_direct != s_walk:
                        bad_s.append(label)
                    if (
                        s_direct * pair.D + sigma * (1 << (pair.A - t))
                        != direct * q * pair.Dp
                    ):
                        bad_ledger.append(label)
                    if t in canonical and (s_direct - canonical[t]) % pair.Dp != 0:
                        bad_transport.append(label)
                    if beta == pair.K and t in canonical:
                        u = pair.A - t
                        values = descent_values(pair, sigma, u)
                        if (
                            values is None
                            or values[2] != s_direct
                            or values[0] != direct
                        ):
                            bad_transport.append(label)
                    cells += 1
                    if t < t_cap:
                        digit = b_walk & 1
                        s_numerator = s_walk + digit * q * pair.Dp
                        if s_numerator % 2:
                            bad_s.append(label + "/parity")
                        b_walk = borrow_step(b_walk, pair.D)
                        s_walk = s_numerator // 2
    checker.check(
        "C4 direct b_t equals independently iterated digit walk",
        not bad_b,
        f"first={bad_b[:1]}",
    )
    checker.check(
        "C4 independently iterated s_t equals Bezout quotient",
        not bad_s,
        f"first={bad_s[:1]}",
    )
    checker.check(
        "C4 displayed b_t Bezout ledger is exact",
        not bad_ledger,
        f"first={bad_ledger[:1]}",
    )
    checker.check(
        "C4 s_t lands on the same transported object for every beta",
        not bad_transport,
        f"first={bad_transport[:1]}",
    )
    print(f"  beta/sign/offset ledger cells={cells}")


def recompute_anchors(checker: Checker) -> dict[tuple[int, int], dict[str, object]]:
    """Check 5 and return freshly generated anchor data."""
    print_header(
        5,
        "offset anchors recomputed from recurrence, including mediant basis",
        "S1 section minima and S2 transported-carry basis (no pasted table)",
    )
    data: dict[tuple[int, int], dict[str, object]] = {}
    bad_walk: list[str] = []
    bad_mediant: list[str] = []
    index = {rung: i for i, rung in enumerate(ROUTE_LADDER)}
    for pair in pairs():
        for sigma in (1, -1):
            key = (pair.index, sigma)
            if pair.D == 1:
                data[key] = {
                    "calibration": True,
                    "minimum": 0,
                    "offsets": (0,),
                }
                print(
                    f"  anchor {pair.current} sign {sign_text(sigma)}: "
                    "D=1 residue-0 CALIBRATION"
                )
                continue
            values: list[int] = []
            y_walk = family_member(pair, sigma, 0)
            for t in range(OFFSET_CAP + 1):
                direct = family_member(pair, sigma, t)
                if direct != y_walk or direct is None:
                    bad_walk.append(f"{pair.current}/{sigma}/{t}")
                    direct = 0 if direct is None else direct
                values.append(direct)
                if t < OFFSET_CAP:
                    y_walk = 2 * y_walk % pair.D if y_walk is not None else None
            minimum = min(values)
            offsets = tuple(t for t, value in enumerate(values) if value == minimum)
            step = (pair.a, pair.c)
            anchor_kind = "external/non-rung"
            translate = -pair.Ap
            if step in index and index[step] < pair.index:
                anchor_kind = f"route rung {step}"
                if pair.Dp > 1:
                    for t in range(OFFSET_CAP + 1):
                        descent = descent_values(pair, sigma, t)
                        if descent is None:
                            bad_mediant.append(f"{pair.current}/{sigma}/{t}/none")
                            continue
                        S = descent[1]
                        tau = -sigma * sign(pair.e_prime)
                        inv_basis = inverse(abs(pair.e_prime), pair.Dp)
                        if inv_basis is None:
                            bad_mediant.append(f"{pair.current}/{sigma}/{t}/inv")
                            continue
                        predicted = (
                            tau * pow(2, t + translate, pair.Dp) * inv_basis
                        ) % pair.Dp
                        if S % pair.Dp != predicted:
                            bad_mediant.append(f"{pair.current}/{sigma}/{t}")
            data[key] = {
                "calibration": False,
                "minimum": minimum,
                "offsets": offsets,
                "translate": translate,
                "anchor_kind": anchor_kind,
            }
            print(
                f"  anchor {pair.previous}->{pair.current} sign {sign_text(sigma)}: "
                f"min_0..128={minimum} at {offsets}; transported basis="
                f"{anchor_kind}, translate t->{translate:+d}+t"
            )
    checker.check(
        "C5 direct doubling recurrence reproduces every anchor scan",
        not bad_walk,
        f"first={bad_walk[:1]}",
    )
    checker.check(
        "C5 from predecessor (19,12) onward mediant translates use earlier rungs",
        all(
            data[(pair.index, sigma)].get("anchor_kind", "").startswith("route rung")
            for pair in pairs()
            if pair.previous[0] >= 19
            for sigma in (1, -1)
        ),
    )
    checker.check(
        "C5 transported S agrees with derived eprime-basis translate",
        not bad_mediant,
        f"first={bad_mediant[:1]}",
    )
    checker.check("C5 exactly 18 pair/sign anchors were recomputed", len(data) == 18)
    return data


def check_6(checker: Checker) -> None:
    """Both anchored floors and degenerate/tight cells."""
    print_header(
        6,
        "anchored floors, vacuous RHS census, degenerate cell, tight cell",
        "S2 carry-size forcing at the S1 conductor",
    )
    bad_first: list[str] = []
    bad_second: list[str] = []
    bad_ledger: list[str] = []
    zero_cells: list[tuple[tuple[int, int], int, int, int]] = []
    degenerate_exceptions: list[tuple[str, int, int]] = []
    nonpositive_first = 0
    nonpositive_second = 0
    total = 0
    tight_ok = False
    for pair in pairs():
        if pair.D == 1:
            continue
        for sigma in (1, -1):
            for beta in range(pair.K + 1):
                q = 3 ** (pair.K - beta)
                for t in range(min(pair.A, OFFSET_CAP) + 1):
                    b = b_direct(pair, sigma, beta, t)
                    label = f"{pair.current}/{sigma}/beta={beta}/t={t}"
                    if b is None:
                        bad_ledger.append(label)
                        continue
                    lhs_first = b * (1 << t) * pair.Dp
                    lhs_second = b * q * pair.Dp
                    rhs_first = pair.D - 3**beta
                    rhs_second = pair.D - (1 << (pair.A - t))
                    if (lhs_first - sigma * 3**beta) % pair.D:
                        bad_ledger.append(label + "/first")
                    if (lhs_second - sigma * (1 << (pair.A - t))) % pair.D:
                        bad_ledger.append(label + "/second")
                    is_degenerate_window = pair.current == (8, 5) and sigma == 1
                    if lhs_first < rhs_first:
                        if is_degenerate_window:
                            degenerate_exceptions.append(("first", beta, t))
                        else:
                            bad_first.append(label)
                    if lhs_second < rhs_second:
                        if is_degenerate_window:
                            degenerate_exceptions.append(("second", beta, t))
                        else:
                            bad_second.append(label)
                    nonpositive_first += rhs_first <= 0
                    nonpositive_second += rhs_second <= 0
                    s_value = (lhs_second - sigma * (1 << (pair.A - t))) // pair.D
                    if s_value == 0:
                        zero_cells.append((pair.current, sigma, beta, t))
                    if (
                        pair.current == (19, 12)
                        and sigma == -1
                        and beta == 12
                        and t == 15
                    ):
                        tight_ok = (
                            b == 549
                            and s_value == 1
                            and 549 * 13 == 7153 - (1 << 4)
                            and lhs_second == rhs_second
                        )
                    total += 1
    expected_zero = [((8, 5), 1, 5, t) for t in (5, 6, 7, 8)]
    expected_exceptions = [
        ("first", 0, 0),
        ("first", 1, 0),
        ("second", 5, 6),
        ("second", 5, 7),
        ("second", 5, 8),
    ]
    checker.check(
        "C6 first anchored floor on both signs outside degenerate cell",
        not bad_first,
        f"first={bad_first[:1]}",
    )
    checker.check(
        "C6 second anchored floor on both signs outside degenerate cell",
        not bad_second,
        f"first={bad_second[:1]}",
    )
    checker.check(
        "C6 both Bezout anchor ledgers are exact",
        not bad_ledger,
        f"first={bad_ledger[:1]}",
    )
    checker.check(
        "C6 predicted singular carry-degenerate window cell recorded separately",
        zero_cells == expected_zero,
        f"actual={zero_cells}, expected={expected_zero}",
    )
    checker.check(
        "C6 degenerate rung/sign cell has exactly the five predicted exceptions",
        degenerate_exceptions == expected_exceptions,
        f"actual={degenerate_exceptions}, expected={expected_exceptions}",
    )
    checker.check(
        "C6 disclosed tight cell recomputed: 549=(7153-2^4)/13 at s=1",
        tight_ok,
    )
    print(
        f"  floor cells={total}; first-floor nonpositive RHS={nonpositive_first}; "
        f"second-floor nonpositive RHS={nonpositive_second}"
    )
    print(
        f"  predicted degenerate rung/sign cell: rung=(8,5), sign=+; "
        f"floor exceptions={degenerate_exceptions}; beta=5 has "
        f"s=0 at t={[cell[3] for cell in zero_cells]}"
    )
    print("  nonpositive RHS cells are reported as vacuous floors, not suppressed.")


def check_7(
    checker: Checker,
    anchors: dict[tuple[int, int], dict[str, object]],
) -> None:
    """Zone boundary and mediant translates."""
    print_header(
        7,
        "Zone I=[0,A] versus Zone II, with mediant translates",
        "S1 offsets in the conductor stream; S2 identifies transported anchors",
    )
    bad: list[str] = []
    translated_count = 0
    for pair in pairs():
        direct_i = sum(zone(t, pair.A) == "I" for t in range(OFFSET_CAP + 1))
        direct_ii = OFFSET_CAP + 1 - direct_i
        print(
            f"  {pair.current}: direct checked offsets [0,{OFFSET_CAP}], "
            f"Zone I=[0,{pair.A}] inclusive -> I={direct_i}, II={direct_ii}"
        )
        if zone(pair.A, pair.A) != "I" or zone(pair.A + 1, pair.A) == "I":
            bad.append(f"{pair.current}/boundary")
        if pair.previous[0] >= 19:
            lo, hi = -pair.Ap, OFFSET_CAP - pair.Ap
            i_lo = max(0, lo)
            i_hi = min(pair.A, hi)
            i_count = max(0, i_hi - i_lo + 1)
            ii_count = OFFSET_CAP + 1 - i_count
            translated_count += OFFSET_CAP + 1
            print(
                f"    mediant translate (step ({pair.a},{pair.c}) is earlier rung): "
                f"[0,{OFFSET_CAP}] -> [{lo},{hi}]; intersection with [0,{pair.A}] "
                f"is {f'[{i_lo},{i_hi}]' if i_count else 'empty'}; "
                f"I={i_count}, II={ii_count}"
            )
            for sigma in (1, -1):
                info = anchors.get((pair.index, sigma), {})
                if not str(info.get("anchor_kind", "")).startswith("route rung"):
                    bad.append(f"{pair.current}/{sigma}/basis")
                for t in info.get("offsets", ()):
                    translated = t - pair.Ap
                    if zone(translated, pair.A) not in ("I", "II/period bulk"):
                        bad.append(f"{pair.current}/{sigma}/{t}/zone")
    checker.check(
        "C7 exact inclusive boundary A in Zone I and A+1 in Zone II",
        not any("/boundary" in item for item in bad),
        f"bad={bad[:1]}",
    )
    checker.check(
        "C7 every recomputed anchor has a total Zone classification",
        len(anchors) == 18 and not bad,
        f"first={bad[:1]}",
    )
    checker.check(
        "C7 requested earlier-rung mediant translates were included",
        translated_count == 5 * (OFFSET_CAP + 1),
        f"translated_count={translated_count}",
    )


def check_8(checker: Checker) -> None:
    """Make-or-break collapse rung."""
    print_header(
        8,
        "(149,94) s-walk and beta-shift, step (65,41)",
        "S1 collapse conductor and S2 carry/digit recurrence (make-or-break)",
    )
    pair = next(p for p in pairs() if p.current == (149, 94))
    step_ok = (pair.a, pair.c) == (65, 41)
    basis_ok = pair.e_prime == error((65, 41))
    identity_bad: list[str] = []
    section_bad: list[str] = []
    walk_bad: list[str] = []
    beta_bad: list[str] = []
    transport_bad: list[str] = []
    cells = 0
    for sigma in (1, -1):
        canonical: list[int] = []
        for t in range(pair.A + 1):
            b = b_direct(pair, sigma, pair.K, t)
            if b is None:
                identity_bad.append(f"{sigma}/{t}/b")
                canonical.append(0)
                continue
            numerator = b * pair.Dp - sigma * (1 << (pair.A - t))
            if numerator % pair.D:
                identity_bad.append(f"{sigma}/{t}")
                canonical.append(0)
                continue
            s_value = numerator // pair.D
            canonical.append(s_value)
            if not 0 < s_value < pair.Dp:
                section_bad.append(f"{sigma}/{t}")
            descent = descent_values(pair, sigma, pair.A - t)
            if descent is None or descent[2] != s_value or descent[0] != b:
                transport_bad.append(f"{sigma}/{t}")
        for t in range(pair.A):
            if borrow_step(canonical[t], pair.Dp) != canonical[t + 1]:
                walk_bad.append(f"{sigma}/{t}")
        for beta in range(pair.K + 1):
            q = 3 ** (pair.K - beta)
            for t in range(pair.A + 1):
                b = b_direct(pair, sigma, beta, t)
                if b is None:
                    identity_bad.append(f"{sigma}/{beta}/{t}/b")
                    continue
                numerator = b * q * pair.Dp - sigma * (1 << (pair.A - t))
                if numerator % pair.D:
                    identity_bad.append(f"{sigma}/{beta}/{t}")
                    continue
                s_value = numerator // pair.D
                if s_value % pair.Dp != canonical[t]:
                    beta_bad.append(f"{sigma}/{beta}/{t}")
                cells += 1
    checker.check(
        "C8 collapse step is (65,41), itself the earlier basis rung",
        step_ok and basis_ok,
    )
    checker.check(
        "C8 every collapse Bezout identity is exact",
        not identity_bad,
        f"first={identity_bad[:1]}",
    )
    checker.check(
        "C8 beta=K quotient remains in (0,D_previous)",
        not section_bad,
        f"first={section_bad[:1]}",
    )
    checker.check(
        "C8 beta=K s-walk is exactly the D_previous digit recurrence",
        not walk_bad,
        f"first={walk_bad[:1]}",
    )
    checker.check(
        "C8 all beta shifts have the canonical residue mod D_previous",
        not beta_bad,
        f"first={beta_bad[:1]}",
    )
    checker.check(
        "C8 collapse s-walk equals the independently descended objects",
        not transport_bad,
        f"first={transport_bad[:1]}",
    )
    print(f"  collapse beta/sign/offset cells={cells}; full t range=0..149")


def build_predictions(checker: Checker) -> list[PredictionRow]:
    """Check 9: build and print the stable table."""
    print_header(
        9,
        "18 zero-parameter predictions, recomputed and compared",
        "S1 conductor minima predicted by the S2 exact carry identity",
    )
    rows: list[PredictionRow] = []
    for pair in pairs():
        for sigma in (1, -1):
            if pair.D == 1:
                rows.append(
                    PredictionRow(
                        pair=pair,
                        sigma=sigma,
                        T=0,
                        offset=0,
                        translated_offset=-pair.Ap,
                        predicted=Fraction(0),
                        computed=0,
                        transported_minimum=0,
                        zone="CALIBRATION: D=1 has no positive section",
                        ok=True,
                        calibration=True,
                    )
                )
                continue
            T = canonical_T(pair.D)
            ys: list[int] = []
            carries: list[int] = []
            row_ok = (1 << T) < pair.D
            for t in range(T + 1):
                values = descent_values(pair, sigma, t)
                if values is None:
                    row_ok = False
                    ys.append(0)
                    carries.append(0)
                    continue
                ys.append(values[0])
                carries.append(values[2])
            M = min(ys)
            Mp = min(carries)
            y_argmins = {t for t, value in enumerate(ys) if value == M}
            m_argmins = {t for t, value in enumerate(carries) if value == Mp}
            common = sorted(y_argmins & m_argmins)
            if common:
                t_star = common[0]
            else:
                t_star = min(y_argmins)
                row_ok = False
            predicted = Fraction(
                Mp * pair.D + sigma * (1 << t_star),
                pair.Dp,
            )
            lower = Fraction(Mp * pair.D - (1 << T), pair.Dp)
            carry_range_ok = (
                all(carry == (0 if sigma == 1 else 1) for carry in carries)
                if pair.Dp == 1
                else all(0 < carry < pair.Dp for carry in carries)
            )
            row_ok = (
                row_ok
                and predicted.denominator == 1
                and predicted == M
                and Fraction(M) >= lower
                and carry_range_ok
            )
            translated = t_star - pair.Ap
            row_zone = (
                f"{zone(t_star, pair.A)} direct; {zone(translated, pair.A)} translate"
            )
            rows.append(
                PredictionRow(
                    pair=pair,
                    sigma=sigma,
                    T=T,
                    offset=t_star,
                    translated_offset=translated,
                    predicted=predicted,
                    computed=M,
                    transported_minimum=Mp,
                    zone=row_zone,
                    ok=row_ok,
                )
            )
    print(
        "  ROW | RUNG(prev->current) | SIGN | WINDOW/OFFSET | "
        "PREDICTED | COMPUTED | ZONE | VERDICT"
    )
    for number, row in enumerate(rows, start=1):
        if row.calibration:
            window = "[0,0]@0 residue-0"
        else:
            window = f"[0,{row.T}]@{row.offset}; translated={row.translated_offset:+d}"
        verdict = "PASS" if row.ok else "FAIL"
        print(
            f"  {number:02d} | {row.pair.previous}->{row.pair.current} | "
            f"{sign_text(row.sigma)} | {window} | "
            f"{fmt_fraction(row.predicted)} | {row.computed} | "
            f"{row.zone} | {verdict}"
        )
    for number, row in enumerate(rows, start=1):
        checker.check(
            f"C9 row {number:02d} prediction verdict",
            row.ok,
            f"rung={row.pair.current}, sign={sign_text(row.sigma)}",
        )
    checker.check("C9 stable table has exactly 18 rows", len(rows) == 18)
    checker.check(
        "C9 every zero-parameter row matches its recomputation",
        all(row.ok for row in rows),
        f"failed rows={[i + 1 for i, row in enumerate(rows) if not row.ok]}",
    )
    tight_rows = [
        row for row in rows if row.pair.current == (19, 12) and row.sigma == -1
    ]
    checker.check(
        "C9 table independently contains tight prediction 549 at offset 4",
        len(tight_rows) == 1
        and tight_rows[0].computed == 549
        and tight_rows[0].predicted == 549
        and tight_rows[0].offset == 4,
    )
    return rows


def window_minimum(pair: Pair, sigma: int, T: int) -> int:
    """Direct standard-family minimum on [0,T]."""
    values = [family_member(pair, sigma, t) for t in range(T + 1)]
    return min(value for value in values if value is not None)


def check_10(
    checker: Checker,
    rows: list[PredictionRow],
) -> None:
    """Finite exact amplification/loss evaluation."""
    print_header(
        10,
        "telescoped amplification/loss expression against recomputed data",
        "S1 conductor ratios and S2 signed carry error; FINITE EVIDENCE ONLY",
    )
    identity_bad: list[int] = []
    inequality_bad: list[int] = []
    for number, row in enumerate(rows, start=1):
        if row.calibration:
            continue
        pair = row.pair
        exact_drift = Fraction(row.computed, pair.D) - Fraction(
            row.transported_minimum, pair.Dp
        )
        want_drift = Fraction(
            row.sigma * (1 << row.offset),
            pair.D * pair.Dp,
        )
        if exact_drift != want_drift:
            identity_bad.append(number)
        lower = Fraction(
            row.transported_minimum * pair.D - (1 << row.T),
            pair.Dp,
        )
        if Fraction(row.computed) < lower:
            inequality_bad.append(number)
    checker.check(
        "C10 exact signed normalized drift on every nonseed table row",
        not identity_bad,
        f"rows={identity_bad}",
    )
    checker.check(
        "C10 route induction inequality on every admissible table row",
        not inequality_bad,
        f"rows={inequality_bad}",
    )

    ds = [abs(error(rung)) for rung in ROUTE_LADDER]
    telescope_bad: list[int] = []
    evaluated_cells = 0
    print("  fixed-window finite telescope ledger:")
    for T in WINDOW_CAPS:
        base = next(i for i in range(1, len(ds)) if ds[i] > (1 << T) and ds[i - 1] > 1)
        amplification = Fraction(1)
        for i in range(base + 1, len(ds)):
            amplification *= Fraction(ds[i], ds[i - 1])
        product_ok = amplification == Fraction(ds[-1], ds[base])
        normalized_loss = sum(
            (Fraction(1 << T, ds[i] * ds[i - 1]) for i in range(base + 1, len(ds))),
            Fraction(0),
        )
        first_swallowed_bound = Fraction(
            1 << (T + 1),
            ds[base] * ds[base - 1],
        )
        loss_ok = normalized_loss < first_swallowed_bound
        step_ok = True
        for i in range(base, len(ROUTE_LADDER)):
            pair = Pair(i, ROUTE_LADDER[i - 1], ROUTE_LADDER[i])
            for sigma in (1, -1):
                ys: list[int] = []
                carries: list[int] = []
                for t in range(T + 1):
                    values = descent_values(pair, sigma, t)
                    if values is None:
                        step_ok = False
                        continue
                    ys.append(values[0])
                    carries.append(values[2])
                if ys and carries:
                    M, Mp = min(ys), min(carries)
                    step_ok &= M * pair.Dp >= Mp * pair.D - (1 << T)
                    evaluated_cells += 1
        if not (product_ok and loss_ok and step_ok):
            telescope_bad.append(T)
        checker.check(
            f"C10 telescope ledger at T={T}",
            product_ok and loss_ok and step_ok,
            f"product={product_ok}, loss={loss_ok}, steps={step_ok}",
        )

        # Deliberately disclosed calibration: replacing transported M' by the
        # standard same-sign predecessor table is not licensed.  Compare it
        # anyway to make the obstruction visible, never as a mechanism verdict.
        comparisons: list[str] = []
        for sigma in (1, -1):
            base_pair = Pair(
                base,
                ROUTE_LADDER[base - 1],
                ROUTE_LADDER[base],
            )
            terminal_pair = Pair(
                len(ROUTE_LADDER) - 1,
                ROUTE_LADDER[-2],
                ROUTE_LADDER[-1],
            )
            base_standard = window_minimum(base_pair, sigma, T)
            terminal_standard = window_minimum(terminal_pair, sigma, T)
            conditional = amplification * base_standard - ds[-1] * normalized_loss
            comparisons.append(
                f"{sign_text(sigma)}:conditional<="
                f"standard={'yes' if conditional <= terminal_standard else 'NO'}"
            )
        print(
            f"    T={T}: first swallowed rung={ROUTE_LADDER[base]}, "
            f"amplification={fmt_fraction(amplification)}, "
            f"normalized loss={fmt_fraction(normalized_loss)}, "
            f"loss bound={fmt_fraction(first_swallowed_bound)}, "
            f"one-step={'PASS' if step_ok else 'FAIL'}; "
            f"CALIBRATION only ({', '.join(comparisons)})"
        )
    checker.check(
        "C10 finite amplification products, losses, and all one-step cells pass",
        not telescope_bad and evaluated_cells > 0,
        f"bad T={telescope_bad}, cells={evaluated_cells}",
    )
    print(
        "  The conditional standard-family comparison is calibration, not a "
        "route verdict: Mprime is a transported/index-carrying family, so "
        "silently substituting the standard same-sign predecessor minimum is "
        "not licensed.  The finite loss ledger proves no generic telescope."
    )


def guarded(
    checker: Checker,
    name: str,
    function,
    default,
):
    """Run one family without preventing later mandatory families."""
    try:
        return function()
    except Exception as exc:  # all later checks, especially C8, must still run
        checker.check(f"{name} completed without harness exception", False, repr(exc))
        return default


def main() -> int:
    """Run all ten mandatory finite checks and return Checker status."""
    parser = evidence_parser(
        "Exact D6 transport-window route evidence on the prescribed ten-rung "
        "ladder; quick/default/full run the identical complete docket."
    )
    parser.add_argument(
        "--full",
        action="store_true",
        help="run the same complete docket as --quick/default (no wider sweep)",
    )
    args = parser.parse_args()
    mode = "full" if args.full else ("quick" if args.quick else "default")
    checker = Checker()
    print("# D6 transport_window_induction finite route probe")
    print(f"mode={mode}; quick/default/full identical")
    print(
        f"caps: 10 rungs, 9 pairs, 18 signs; descent t=0..{OFFSET_CAP}; "
        f"floors beta=0..K and t=0..min(A,{OFFSET_CAP}); "
        f"telescope T={WINDOW_CAPS}; largest D has "
        f"{len(str(abs(error(ROUTE_LADDER[-1]))))} decimal digits"
    )
    print(
        "SIGN-SITES: S1 D=|2^A-3^K| is the +1 shadow/conductor; "
        "S2 S and s_t are digit-recurrence carries."
    )
    print(
        "finite route evidence only: no generic descent lemma, generic "
        "induction inequality, asymptotic window bound, or L419 minimum bound."
    )

    guarded(checker, "C1", lambda: check_1(checker), None)
    guarded(checker, "C2", lambda: check_2(checker), None)
    guarded(checker, "C3", lambda: check_3(checker), None)
    guarded(checker, "C4", lambda: check_4(checker), None)
    anchors = guarded(
        checker,
        "C5",
        lambda: recompute_anchors(checker),
        {},
    )
    guarded(checker, "C6", lambda: check_6(checker), None)
    guarded(checker, "C7", lambda: check_7(checker, anchors), None)
    # C8 is deliberately unconditional even if any earlier Checker predicate failed.
    guarded(checker, "C8", lambda: check_8(checker), None)
    rows = guarded(
        checker,
        "C9",
        lambda: build_predictions(checker),
        [],
    )
    guarded(checker, "C10", lambda: check_10(checker, rows), None)

    print()
    print("## final scope statement")
    print(
        "Both +1 sites were exercised.  Any passing sign-blind item was labeled "
        "calibration.  Exit 0 is finite route evidence only; no claim, tier, "
        "route status, adoption, or ranking changes."
    )
    return checker.finish()


if __name__ == "__main__":
    sys.exit(main())
