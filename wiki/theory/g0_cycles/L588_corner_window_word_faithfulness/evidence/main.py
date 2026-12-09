#!/usr/bin/env python3
"""Exact evidence for the L588 word-faithfulness candidate.

What this checks, using only Python's standard library and exact integers /
Fractions on every deciding path:

1. certified series enclosures for ln(2), ln(3/2), and alpha = log_2(3);
2. the certified continued fraction of alpha through the corner convergent;
3. the complete upper best-approximation ladder below
   J_STAR = 137528045312 and its unimodular lower partners;
4. the per-stretch descent-threshold envelope, including the carry multiplier,
   with a global maximum strictly below X_WORD = 8.32e21, and its sharpened
   form from the refined lattice lemma, below X_SHARP = 4.4e21;
5. a one-million-denominator exhaustive anchor for the upper ladder, and the
   refined lemma delta(j) >= ceil(j/q_t) d_t on every index below 10^6;
6. a certified exact integer floor for the corner threshold T', hence explicit
   integer bounds for the odd corner window;
7. exact orbit/identity/faithfulness semantic anchors, the x=1 boundary case,
   the 3x-1 sign control, an executable witness showing why the frame may not be
   deleted from the unrestricted statement together with the certificate that it
   does not lift above the floor, and the above-floor and word-level frame
   bounds.

The default run is the full check (normally a few seconds).  ``--quick`` lowers
only the non-proof semantic and brute-force anchors; all claim-bearing
continued-fraction and corner-window certifications still run.
``--deep-anchor LIMIT`` additionally pushes the running-minimum anchor to LIMIT;
it is off by default because it costs minutes to hours rather than seconds.  The
default scan leaves 8 of the 44 stretches without a finite anchor;
``--deep-anchor 6586818670`` (about ten minutes on one worker) leaves 2, and
``--deep-anchor 137528045311`` — every j below the horizon — leaves none, at a
cost of a few core-hours, split across ``--anchor-workers`` processes.  The scan
is chunked and exactly merged, so its result is independent of the worker count,
and it aborts on any proxy comparison inside its certified error margin instead
of guessing.

Output is printed and also written to ``--output``.  Its default is
``output/summary.txt`` beside this script, so an independent verifier can
redirect a rerun without overwriting the supplied artifact.

Exit 0 means every printed assertion passed.  The computation is a certificate
check, not an independent adversarial audit of the accompanying proof.
"""

from __future__ import annotations

import argparse
import multiprocessing
import sys
from dataclasses import dataclass
from decimal import Decimal, localcontext
from fractions import Fraction as F
from pathlib import Path

sys.set_int_max_str_digits(0)


# ---------------------------------------------------------------------------
# Constants fixed in the statement

J_STAR = 137_528_045_312
X_WORD = 8_320_000_000_000_000_000_000
K_CORNER = 205_632_218_873_398_596_256
A_CORNER = 325_919_355_854_421_968_365
X_STAR = 17_233_559_145_553_948_757_361
EXPECTED_FLOOR_T_PRIME = 11_235_001_691_093_021_257_301
EXPECTED_WINDOW_MIN = 11_235_001_691_093_021_257_303

# This rational is exactly 1 + 6e-12.
CARRY_FACTOR = F(1) + F(6, 10**12)

# The sharpened frame floor supported by the refined lattice lemma.
X_SHARP = 4_400_000_000_000_000_000_000


# ---------------------------------------------------------------------------
# Small exact helpers


def floor_f(x: F) -> int:
    """Compute floor f."""
    return x.numerator // x.denominator


def ceil_f(x: F) -> int:
    """Compute ceil f."""
    return -((-x.numerator) // x.denominator)


def sci(x: F, digits: int = 13) -> str:
    """Reader-only decimal display.  No decision depends on this string."""
    with localcontext() as ctx:
        ctx.prec = digits + 8
        value = Decimal(x.numerator) / Decimal(x.denominator)
        return f'{value:.{digits - 1}E}'


class Report:
    """Define Report."""

    def __init__(self) -> None:
        """Initialize the instance."""
        self.lines: list[str] = []
        self.checks = 0

    def line(self, text: str = '') -> None:
        """Compute line."""
        self.lines.append(text)

    def check(self, text: str, condition: bool) -> None:
        """Compute check."""
        if not condition:
            raise AssertionError(text)
        self.checks += 1
        self.lines.append(f'[ok] {text}')

    def render(self) -> str:
        """Compute render."""
        return '\n'.join(self.lines) + '\n'


# ---------------------------------------------------------------------------
# Certified logarithms and continued fractions


def log_one_minus_reciprocal_bounds(base: int, terms: int) -> tuple[F, F]:
    """Bounds for -ln(1-1/base) = sum_{k>=1} 1/(k base^k).

    After N terms,

      0 < tail <= 1/(N+1) sum_{k>N} base^{-k}
               = 1 / ((N+1)(base-1)base^N).

    The endpoints are exact Fractions.
    """
    if not (base >= 2 and terms >= 1):
        raise AssertionError('check failed: base >= 2 and terms >= 1')
    total = F(0)
    power = 1
    for k in range(1, terms + 1):
        power *= base
        total += F(1, k * power)
    tail = F(1, (terms + 1) * (base - 1) * power)
    return total, total + tail


def alpha_bounds(terms: int = 700) -> tuple[tuple[F, F], tuple[F, F], tuple[F, F]]:
    """Return certified intervals for ln2, ln(3/2), and log2(3)."""
    ln2 = log_one_minus_reciprocal_bounds(2, terms)
    ln15 = log_one_minus_reciprocal_bounds(3, terms)
    # log_2 3 = 1 + ln(3/2)/ln 2; all endpoints are positive.
    alpha = (F(1) + ln15[0] / ln2[1], F(1) + ln15[1] / ln2[0])
    return ln2, ln15, alpha


def interval_cf(
    interval: tuple[F, F], count: int
) -> tuple[list[int], list[int], list[int]]:
    """Certified common continued-fraction prefix of every x in interval."""
    lo, hi = interval
    terms: list[int] = []
    ps: list[int] = []
    qs: list[int] = []
    pm2, pm1 = 0, 1
    qm2, qm1 = 1, 0
    for index in range(count):
        a_lo, a_hi = floor_f(lo), floor_f(hi)
        if a_lo != a_hi:
            raise ArithmeticError(f'CF floor straddles at index {index}')
        a = a_lo
        p = a * pm1 + pm2
        q = a * qm1 + qm2
        terms.append(a)
        ps.append(p)
        qs.append(q)
        pm2, pm1 = pm1, p
        qm2, qm1 = qm1, q
        lo, hi = lo - a, hi - a
        if not (0 < lo <= hi):
            raise ArithmeticError(f'CF remainder not positive at index {index}')
        lo, hi = 1 / hi, 1 / lo
    return terms, ps, qs


@dataclass(frozen=True)
class Rung:
    """Define Rung."""

    q: int
    p: int
    lower_q: int
    lower_p: int
    next_q: int
    next_p: int
    error_lo: F
    error_hi: F
    envelope: F


def upper_ladder(
    terms: list[int],
    ps: list[int],
    qs: list[int],
    alpha: tuple[F, F],
    ln2_lo: F,
) -> list[Rung]:
    """Build every upper record rung whose next rung is at most J_STAR.

    For odd n, p_n/q_n is upper and p_{n+1}/q_{n+1} is lower.  The
    upper intermediate rungs leading to n+2 are

      (p_n + k p_{n+1}) / (q_n + k q_{n+1}),
      k = 0, ..., a_{n+2}.

    Each stored rung U has lower partner L and next rung U+L.  The
    determinant of (U,L) is +/-1, which is the finite certificate behind
    the best-one-sided-approximation lemma used in the proof.
    """
    rows: list[Rung] = []
    n = 1
    while True:
        if n + 2 >= len(terms):
            raise ArithmeticError('CF prefix ended before the horizon')
        lq, lp = qs[n + 1], ps[n + 1]
        lower_error_lo = lq * alpha[0] - lp
        lower_error_hi = lq * alpha[1] - lp
        if not (0 < lower_error_lo <= lower_error_hi):
            raise ArithmeticError(f'index {n + 1} is not certified lower')
        for k in range(terms[n + 2]):
            q = qs[n] + k * lq
            p = ps[n] + k * lp
            next_q, next_p = q + lq, p + lp
            if q >= J_STAR:
                return rows
            if next_q > J_STAR:
                raise ArithmeticError(
                    f'horizon {J_STAR} falls strictly inside a ladder stretch'
                )
            determinant = p * lq - lp * q
            if abs(determinant) != 1:
                raise ArithmeticError(f'non-unimodular rung q={q}')
            error_lo = p - q * alpha[1]
            error_hi = p - q * alpha[0]
            next_error_lo = next_p - next_q * alpha[1]
            if not (0 < error_lo <= error_hi and next_error_lo > 0):
                raise ArithmeticError(f'rung q={q} is not certified upper')
            j_max = next_q - 1
            envelope = F(j_max, 3) * CARRY_FACTOR / (error_lo * ln2_lo)
            rows.append(
                Rung(
                    q=q,
                    p=p,
                    lower_q=lq,
                    lower_p=lp,
                    next_q=next_q,
                    next_p=next_p,
                    error_lo=error_lo,
                    error_hi=error_hi,
                    envelope=envelope,
                )
            )
            if next_q == J_STAR:
                return rows
        n += 2


# ---------------------------------------------------------------------------
# Independent finite anchors


def brute_running_minima(alpha: tuple[F, F], limit: int) -> list[int]:
    """Exhaust the running minima of ceil(j alpha)-j alpha to ``limit``.

    A 170-decimal fixed-point enclosure is derived outward from the exact
    Fraction interval.  Every ceil and every comparison must separate at
    that scale; ambiguity aborts rather than guesses.
    """
    scale = 10**170
    alo = floor_f(alpha[0] * scale)
    ahi = ceil_f(alpha[1] * scale)
    if not alo < ahi:
        raise ArithmeticError('bad scaled alpha enclosure')
    records: list[int] = []
    best_lo: int | None = None
    best_hi: int | None = None
    for j in range(1, limit + 1):
        p_lo = (j * alo + scale - 1) // scale
        p_hi = (j * ahi + scale - 1) // scale
        if p_lo != p_hi:
            raise ArithmeticError(f'ceil(j alpha) straddles at j={j}')
        p = p_lo
        error_lo = p * scale - j * ahi
        error_hi = p * scale - j * alo
        if error_lo <= 0:
            raise ArithmeticError(f'nonpositive scaled upper error at j={j}')
        if best_lo is None or error_hi < best_lo:
            records.append(j)
            best_lo, best_hi = error_lo, error_hi
        elif not error_lo > best_hi:
            raise ArithmeticError(f'running-minimum comparison straddles at j={j}')
    return records


def refined_lemma_anchor(
    report: Report, ladder: list[Rung], alpha: tuple[F, F], limit: int
) -> None:
    """Check delta(j) >= ceil(j/q_t) d_t for every j below ``limit``.

    This is the refined lattice lemma, exhausted on every index of every
    stretch it reaches.  Scaled integers are derived outward from the certified
    alpha interval; at j = k q_t the two sides are equal as reals, so that case
    is decided by the exact integer comparison ceil(j alpha) >= k p_t instead.
    """
    scale = 10**60
    alo = alpha[0].numerator * scale // alpha[0].denominator
    ahi = -((-alpha[1].numerator * scale) // alpha[1].denominator)
    if not alo < ahi:
        raise ArithmeticError('bad scaled alpha enclosure')
    tested = exact = tight = 0
    for row in ladder:
        if row.next_q > limit:
            break
        d_lo = row.p * scale - row.q * ahi
        d_hi = row.p * scale - row.q * alo
        for j in range(row.q, row.next_q):
            m_lo = (j * alo + scale - 1) // scale
            m_hi = (j * ahi + scale - 1) // scale
            if m_lo != m_hi:
                raise ArithmeticError(f'ceil(j alpha) straddles at j={j}')
            k = -(-j // row.q)
            if k * d_lo >= scale:
                raise ArithmeticError(f'k d_t >= 1 at q={row.q}, j={j}')
            if j == k * row.q:
                if m_lo < k * row.p:
                    raise AssertionError(f'refined lemma failed at j={j}')
                exact += 1
            elif m_lo * scale - j * ahi < k * d_hi:
                raise AssertionError(f'refined lemma failed at j={j}')
            if m_lo * scale - j * alo < (k + 1) * d_lo:
                tight += 1
            tested += 1
    report.check(
        f'refined lemma delta(j) >= ceil(j/q_t) d_t holds for all {tested} indices '
        f'below {limit} ({exact} at j = k q_t decided by integer comparison, where '
        f'the two sides are equal; {tight} tight, so the step is not slack)',
        tested > 0,
    )


def _anchor_chunk(
    task: tuple[int, int, int, int, int],
) -> tuple[int, int, list[tuple[int, int]]]:
    """Scan j in [lo, hi) and report every proxy value near a chunk record.

    Reports (j, s_j) whenever s_j exceeds the chunk-local running maximum minus
    the margin.  The chunk-local running maximum never exceeds the global one,
    so this list is a superset of everything the exact sequential merge needs:
    every global record and every position close enough to one to be ambiguous.
    The hot path is one add, one wrap test, and one compare per denominator.
    """
    lo, hi, step, scale, margin = task
    s = (lo * step) % scale
    best = s
    near = s - margin
    reported = [(lo, s)]
    for j in range(lo + 1, hi):
        s += step
        if s >= scale:
            s -= scale
        if s > near:
            reported.append((j, s))
            if len(reported) > 1_000_000:
                raise ArithmeticError(
                    'anchor chunk reported implausibly many positions'
                )
            if s > best:
                best = s
                near = s - margin
    return lo, hi, reported


def deep_anchor(
    report: Report, ladder: list[Rung], alpha: tuple[F, F], limit: int, workers: int
) -> None:
    """Running-minimum anchor pushed far past the default scan's reach.

    Same predicate as ``brute_running_minima`` in a form fast enough to reach
    the horizon: with P/Q <= alpha (Q = 2^96) and s_j = (j P) mod Q, one has
    Q delta(j) in (Q - s_j - (j+1), Q - s_j], because
    0 < Q j (alpha - P/Q) < j + 1.  Minimizing delta(j) is therefore maximizing
    s_j, and two positions whose s-values differ by more than 2(limit+1) are
    strictly ordered in true delta.  Every comparison the classification rests
    on is required to clear that margin — a new record must beat the old best
    by more than the margin, and a non-record must fall more than the margin
    below it — and any proxy value inside the margin aborts the run rather
    than guessing (the same discipline as the default scan's straddle aborts).
    The scan is chunked over ``workers`` processes and merged sequentially and
    exactly, so the result is independent of the worker count: an unreported
    position is certified non-record against its chunk's running maximum, which
    never exceeds the global one.  Off the default path: roughly a core-minute
    per 10^9 denominators.
    """
    scale = 1 << 96
    p_lo = alpha[0].numerator * scale // alpha[0].denominator
    if not F(p_lo, scale) <= alpha[0]:
        raise ArithmeticError('bad scaled alpha lower endpoint')
    step = p_lo % scale
    margin = 2 * (limit + 1)
    workers = max(1, workers)
    chunk = max(1, -(-limit // (4 * workers)))
    tasks = [
        (lo, min(lo + chunk, limit + 1), step, scale, margin)
        for lo in range(1, limit + 1, chunk)
    ]
    if workers == 1:
        results = [_anchor_chunk(task) for task in tasks]
    else:
        with multiprocessing.get_context('spawn').Pool(workers) as pool:
            results = pool.map(_anchor_chunk, tasks)
    results.sort()
    if (
        results[0][0] != 1
        or results[-1][1] != limit + 1
        or any(results[i][1] != results[i + 1][0] for i in range(len(results) - 1))
    ):
        raise ArithmeticError('anchor chunks do not tile [1, limit]')
    best = -(margin + 1)
    records: list[tuple[int, int]] = []
    for _lo, _hi, reported in results:
        for j, s in reported:
            if s > best:
                if s - best <= margin:
                    raise ArithmeticError(
                        f'ambiguous record at j={j}: improvement inside the error margin'
                    )
                best = s
                records.append((j, s))
            elif best - s <= margin:
                raise ArithmeticError(
                    f'ambiguous near-record at j={j}: proxy inside the error margin'
                )
    positions = [j for j, _ in records]
    predicted = [row.q for row in ladder if row.q <= limit]
    report.check(
        f'deep anchor: strict running minima of delta(j) for 1<=j<={limit} occur '
        f"exactly at the ladder's first {len(predicted)} rungs (every proxy "
        f'comparison certified outside the margin 2(limit+1)/2^96)',
        positions == predicted,
    )
    by_q = {row.q: row for row in ladder}
    for j, s in records:
        row = by_q[j]
        if not (
            row.error_lo * scale <= scale - s
            and F(scale - s - (j + 1)) <= row.error_hi * scale
        ):
            raise AssertionError(
                f'proxy value at rung {j} disagrees with the certified rung error'
            )
    report.check(
        "each recorded proxy value agrees with its rung's certified error "
        "interval to within the scan's additive slack (limit+1)/2^96",
        len(records) == len(predicted),
    )
    anchored = sum(1 for row in ladder if row.next_q - 1 <= limit)
    report.check(
        f'deep anchor leaves {len(ladder) - anchored} of {len(ladder)} stretches '
        'without a finite anchor',
        anchored > 0,
    )


def v2(n: int) -> int:
    """Compute v2."""
    if not (n > 0):
        raise AssertionError('check failed: n > 0')
    return (n & -n).bit_length() - 1


def semantic_anchors(report: Report, odd_limit: int, step_cap: int) -> None:
    """Tie the paper's rho/word predicates to direct integer dynamics."""
    samples = [
        1,
        3,
        5,
        27,
        165,
        EXPECTED_WINDOW_MIN,
        X_STAR,
    ]
    for x in samples:
        y, c, rho, pow3 = x, 0, 0, 1
        for _j in range(1, 201):
            old_c = c
            z = 3 * y + 1
            a = v2(z)
            y = z >> a
            rho = 3 * rho + (1 << old_c)
            c += a
            pow3 *= 3
            if (1 << c) * y != pow3 * x + rho:
                raise AssertionError(f'crossing identity failed at x={x}')
    report.check(
        f'crossing identity holds on {len(samples)} deterministic orbits through 200 steps',
        True,
    )

    checked = 0
    threshold_success = 0
    for x in range(1, odd_limit + 1, 2):
        y, c, rho, pow3 = x, 0, 0, 1
        first_integer_descent: int | None = None
        found_word_descent = False
        for j in range(1, step_cap + 1):
            old_c = c
            z = 3 * y + 1
            a = v2(z)
            y = z >> a
            rho = 3 * rho + (1 << old_c)
            c += a
            pow3 *= 3
            if first_integer_descent is None and y < x:
                first_integer_descent = j
            two_c = 1 << c
            if two_c < pow3:
                if not y > x:
                    raise AssertionError(f'ascent faithfulness failed at x={x}, j={j}')
                continue
            if two_c == pow3:
                raise AssertionError('distinct powers of 2 and 3 became equal')
            found_word_descent = True
            threshold = F(rho, two_c - pow3)
            if (y < x) != (F(x) > threshold):
                raise AssertionError(f'threshold identity failed at x={x}, j={j}')
            if F(x) > threshold:
                if first_integer_descent != j:
                    raise AssertionError(f'first-descent indices differ at x={x}')
                threshold_success += 1
            checked += 1
            break
        if not found_word_descent:
            raise AssertionError(f'no word descent found below cap for x={x}')
    report.check(
        f'first-word-descent threshold semantics for all {checked} odd x <= {odd_limit}'
        f' ({threshold_success} strict-threshold successes)',
        checked == (odd_limit + 1) // 2,
    )

    # Sharp boundary: Syr(1)=1, c_1=2, rho_1=1, and threshold=1.
    report.check(
        'sharp boundary x=1,j=1: word descent but integer equality at threshold 1',
        (3 * 1 + 1) // 4 == 1 and F(1, 4 - 3) == 1,
    )

    # Sign control.  Under 3x-1, x=1 is fixed with letter 1.  Thus 2<3 is
    # word ascent but integer ascent fails; the carry is -1, not +1.
    twin_y = (3 * 1 - 1) // 2
    report.check(
        '3x-1 twin control: x=1 has word ascent 2<3 but x_1=x (negative carry)',
        twin_y == 1 and 2 < 3 and not twin_y > 1 and 2 * twin_y == 3 * 1 - 1,
    )

    # Exact witness that the frame is essential rather than decorative.
    x = 165
    y, c = x, 0
    first_descent: int | None = None
    for j in range(1, 18):
        z = 3 * y + 1
        a = v2(z)
        y = z >> a
        c += a
        if first_descent is None and y < x:
            first_descent = j
    report.check(
        'frame-deletion counterexample: x=165 descends at 1, but at j=17 '
        'has x_17=167>x with word descent 2^27>3^17',
        first_descent == 1 and y == 167 and c == 27 and (1 << c) > 3**17,
    )


def stretch_error(ladder: list[Rung], j: int) -> F:
    """The certified lower bound on delta(j): the error of j's ladder rung."""
    for row in ladder:
        if row.q <= j < row.next_q:
            return row.error_lo
    raise ArithmeticError(f'j={j} lies in no ladder stretch')


def relaxed_frame_anchors(
    report: Report,
    ladder: list[Rung],
    ln2_lo: F,
    odd_limit: int,
    j_cap: int,
) -> None:
    """Anchor the above-floor frame, which replaces the pre-descent frame.

    With mu = min_{i<j} x_i the frame bound generalizes from mu = x to any mu:

      2^{eps_i} = (x + r_i)/x_i <= (x + r_i)/mu,
      r_{i+1} <= r_i (1 + 1/(3 mu)) + x/(3 mu),
      r_j <= (x j / (3 mu)) (1 + 1/(3 mu))^{j-1},

    and therefore, at a word-descent index in the stretch [q_t, next_q_t),

      rho_j/(2^{c_j} - 3^j) <= (x/mu) (j/3)(1+1/(3 mu))^{j-1}/(d_t ln 2).

    Both inequalities are checked exactly on complete orbit prefixes, with mu
    taken as the running prefix minimum and NO hypothesis that the prefix stays
    at or above x.
    """
    carry_pairs = 0
    threshold_pairs = 0
    for x in [
        *list(range(1, odd_limit + 1, 2)),
        X_WORD + 1,
        EXPECTED_WINDOW_MIN,
        X_STAR,
    ]:
        prefix_min = x
        y, c, rho, pow3 = x, 0, 0, 1
        for j in range(1, j_cap + 1):
            old_c = c
            z = 3 * y + 1
            a = v2(z)
            rho = 3 * rho + (1 << old_c)
            c += a
            y = z >> a
            pow3 *= 3
            multiplier = (1 + F(1, 3 * prefix_min)) ** (j - 1)
            carry_bound = F(x * j, 3 * prefix_min) * multiplier
            if F(rho, pow3) > carry_bound:
                raise AssertionError(f'relaxed carry bound failed at x={x}, j={j}')
            carry_pairs += 1
            two_c = 1 << c
            if two_c > pow3:
                threshold = F(rho, two_c - pow3)
                bound = (
                    F(x, prefix_min)
                    * F(j, 3)
                    * multiplier
                    / (stretch_error(ladder, j) * ln2_lo)
                )
                if threshold > bound:
                    raise AssertionError(
                        f'relaxed threshold envelope failed at x={x}, j={j}'
                    )
                threshold_pairs += 1
            prefix_min = min(prefix_min, y)
    report.check(
        f'above-floor frame: relaxed carry bound holds on {carry_pairs} '
        f'(orbit, j) pairs and the relaxed threshold envelope on '
        f'{threshold_pairs} word-descent indices, using only '
        'mu = min_{i<j} x_i',
        True,
    )

    # Word-level form of the frame: rho_i > 0 gives x_i > x 2^{-eps_i}, so the
    # integer condition x 3^i > floor * 2^{c_i} on the word alone implies the
    # orbit condition x_i > floor.  Checked exactly against real prefix minima
    # at several floors, including one above the corner-window floor.
    word_level_pairs = 0
    for x in [*list(range(1, 2001, 2)), EXPECTED_WINDOW_MIN, X_STAR]:
        for floor in (1, 7, 1000, x // 2 + 1, X_WORD):
            y, c, prefix_min, pow3 = x, 0, x, 1
            word_ok = True
            for _j in range(1, 41):
                # Cumulative hypothesis: x 3^i > floor 2^{c_i} at every index
                # 0..i so far.  prefix_min is then min(x_0, ..., x_i).
                word_ok = word_ok and x * pow3 > floor * (1 << c)
                if word_ok:
                    if not prefix_min > floor:
                        raise AssertionError(
                            f'word-level frame test unsound at x={x}, floor={floor}'
                        )
                    word_level_pairs += 1
                z = 3 * y + 1
                a = v2(z)
                c += a
                y = z >> a
                pow3 *= 3
                prefix_min = min(prefix_min, y)
    report.check(
        'word-level frame: x 3^i > floor 2^{c_i} over the proper prefix implies '
        f'min_{{i<j}} x_i > floor, confirmed on {word_level_pairs} cases across '
        'five floors (no orbit value used in the hypothesis)',
        word_level_pairs > 0,
    )

    # With mu > X_WORD the relaxed multiplier is the same 1+6e-12, so the
    # relaxed envelope is the same Theta*: descent faithfulness needs only the
    # prefix to stay above X_WORD, never to stay at or above x.
    report.check(
        'relaxed multiplier at mu > X_WORD is still below 1+6e-12, so the '
        'above-floor frame carries the same certified envelope',
        1 / (1 - F(J_STAR - 2, 3 * X_WORD)) < CARRY_FACTOR,
    )

    # Why the frame is needed only below the floor: the x=165 witness has
    # threshold 217.86..., so it does not survive lifting.  The first j letters
    # are pinned by x mod 2^{c_j+1}.
    witness_rho, witness_c = 0, 0
    y = 165
    for _j in range(17):
        old_c = witness_c
        z = 3 * y + 1
        a = v2(z)
        witness_rho = 3 * witness_rho + (1 << old_c)
        witness_c += a
        y = z >> a
    lifted = 165 + 2 ** (witness_c + 1) * ((X_WORD // 2 ** (witness_c + 1)) + 1)
    lift_y, lift_c = lifted, 0
    lift_dipped = False
    for _j in range(17):
        z = 3 * lift_y + 1
        a = v2(z)
        lift_c += a
        lift_y = z >> a
        lift_dipped = lift_dipped or lift_y < lifted
    report.check(
        'the x=165 frame-deletion witness has threshold '
        f'{F(witness_rho, (1 << witness_c) - 3**17)} and does not lift: '
        'x = 165 + 2^28 t above X_WORD keeps the same 17 letters but descends '
        'at j=17, so the frame is essential only below the floor',
        witness_c == 27
        and 217 < F(witness_rho, (1 << witness_c) - 3**17) < 218
        and lift_c == 27
        and lift_dipped
        and lift_y < lifted
        and lifted > X_WORD,
    )


def frame_free_subhorizon(report: Report, quick: bool) -> None:
    """Certify statement item 4 / proof section 8: the frame-free sub-horizon.

    The realizable-word envelope

      RHO(j, c) = 3^{j-1} + SUM_{i=1}^{j-1} 3^{j-1-i} min(2^{c-(j-i)}, 4^i X*)

    dominates rho_j over every length-j word of total weight c realized by an
    odd x <= X_STAR (chain cap c_i <= c-(j-i); realizability cap
    2^{c_i} <= 4^i x).  When RHO(j, c) < EXPECTED_WINDOW_MIN * (2^c - 3^j) at
    every admissible c (3^j < 2^c <= 4^j X_STAR), every corner-window input
    integer-descends at every word-descent index j, with no hypothesis on the
    prefix.  All deciding comparisons are exact integers or Fractions.
    """

    def rho_envelope(j: int, c: int) -> int:
        total = 3 ** (j - 1)
        pow3 = 3 ** (j - 2) if j >= 2 else 0
        for i in range(1, j):
            front = 1 << (c - (j - i))
            cap = (1 << (2 * i)) * X_STAR
            total += pow3 * (front if front < cap else cap)
            pow3 //= 3
        return total

    def index_worst(j: int) -> tuple[bool, int, F]:
        """Whether every admissible c passes at index j, plus the worst case."""
        pow3_j = 3**j
        c = pow3_j.bit_length()  # smallest c with 2^c > 3^j (3^j is no 2-power)
        worst_c, worst = c, F(0)
        all_pass = True
        cap_val = (1 << (2 * j)) * X_STAR
        while (1 << c) <= cap_val:
            bound = F(rho_envelope(j, c), (1 << c) - pow3_j)
            if bound > worst:
                worst_c, worst = c, bound
            if bound >= EXPECTED_WINDOW_MIN:
                all_pass = False
            c += 1
        return all_pass, worst_c, worst

    sub_horizon = 122
    worst_by_index: dict[int, tuple[int, F]] = {}
    for j in range(1, sub_horizon + 1):
        all_pass, worst_c, worst = index_worst(j)
        if not all_pass:
            raise AssertionError(f'frame-free envelope failed at j={j}')
        worst_by_index[j] = (worst_c, worst)
    report.check(
        "frame-free sub-horizon: RHO(j,c) < T'_odd (2^c - 3^j) at every "
        f'1 <= j <= {sub_horizon} and every admissible c',
        len(worst_by_index) == sub_horizon,
    )
    ratio_121 = EXPECTED_WINDOW_MIN / worst_by_index[121][1]
    report.check(
        'sub-horizon worst cases land as recorded: j=41 at c=65, j=121 at '
        'c=192 clearing the floor by under 20 percent, j=122 at c=194',
        worst_by_index[41][0] == 65
        and worst_by_index[121][0] == 192
        and 1 < ratio_121 < F(12, 10)
        and worst_by_index[122][0] == 194,
    )

    fail_pass, fail_c, fail_worst = index_worst(123)
    report.check(
        'first failure is exactly (j,c) = (123,195): the smallest admissible '
        'c at j=123, with the envelope above 8e22 there',
        not fail_pass
        and fail_c == 195
        and (3**123).bit_length() == 195
        and fail_worst > 8 * 10**22,
    )

    # The ceiling is the method's: the extremal cap-feasible assignment
    # (c-j+1, 1, ..., 1) at (123, 195) has exact carry
    # 3^122 + 2^195 ((3/2)^122 - 1) = 3^122 (1 + 2^73) - 2^195, and it already
    # meets the floor, so every envelope dominating the caps fails at j=123.
    chain_carry = 3**122 * (1 + 2**73) - 2**195
    report.check(
        'cap ceiling at (123,195): the extremal chain assignment is '
        'cap-feasible (2^73 <= 4 X*) and its exact carry meets the floor, so '
        'every cap-derived envelope fails at j=123',
        4 * X_STAR >= 2**73
        and chain_carry >= EXPECTED_WINDOW_MIN * (2**195 - 3**123)
        and chain_carry <= rho_envelope(123, 195),
    )
    report.check(
        "(3/2)^125 < T'_odd <= (3/2)^126, the chain-carry scale bracket",
        F(3, 2) ** 125 < EXPECTED_WINDOW_MIN <= F(3, 2) ** 126,
    )

    width = X_STAR - EXPECTED_WINDOW_MIN
    report.check(
        'word descent at j >= 123 forces c_j >= 195 (2^194 < 3^123), so the '
        'realizing class modulus 2^{c_j+1} >= 2^196 exceeds the window width '
        'by a factor of at least 2^123',
        2**194 < 3**123 and width < 2**73 and width * 2**123 <= 2**196,
    )

    def prefix_word(x: int, j: int) -> tuple[int, ...]:
        letters = []
        for _ in range(j):
            y = 3 * x + 1
            a = v2(y)
            letters.append(a)
            x = y >> a
        return tuple(letters)

    w165 = prefix_word(165, 17)
    w7 = prefix_word(7, 6)
    report.check(
        'residue-class modulus is 2^{c_j+1}: the length-17 word of x=165 '
        '(c_17=27) is invariant under +k 2^28 and broken under some +k 2^27, '
        'and the length-6 word of x=7 (c_6=13) likewise under 2^14 versus '
        '2^13',
        sum(w165) == 27
        and all(prefix_word(165 + k * 2**28, 17) == w165 for k in range(1, 40))
        and any(prefix_word(165 + k * 2**27, 17) != w165 for k in range(1, 40))
        and sum(w7) == 13
        and all(prefix_word(7 + k * 2**14, 6) == w7 for k in range(1, 40))
        and any(prefix_word(7 + k * 2**13, 6) != w7 for k in range(1, 40)),
    )

    band = 300 if quick else 1_500
    j_cap = 40 if quick else sub_horizon
    inputs = [EXPECTED_WINDOW_MIN + 2 * t for t in range(band)]
    inputs += [X_STAR - 2 * t for t in range(band)]
    agreements = 0
    for x0 in inputs:
        y, c, pow3 = x0, 0, 1
        for j in range(1, j_cap + 1):
            z = 3 * y + 1
            a = v2(z)
            c += a
            y = z >> a
            pow3 *= 3
            if (y < x0) != ((1 << c) > pow3):
                raise AssertionError(f'clause (iv) brute force failed at x={x0}, j={j}')
            agreements += 1
    control = None
    y, c, pow3 = 165, 0, 1
    for j in range(1, 21):
        z = 3 * y + 1
        a = v2(z)
        c += a
        y = z >> a
        pow3 *= 3
        if (y < 165) != ((1 << c) > pow3):
            control = (j, y, c)
            break
    report.check(
        f'clause (iv) brute force: {2 * band} window inputs agree frame-free '
        f'at every index through {j_cap} ({agreements} comparisons), and the '
        'off-window control x=165 first disagrees exactly at j=17',
        agreements == 2 * band * j_cap and control == (17, 167, 27),
    )

    report.line(
        'frame-free sub-horizon: worst envelope '
        f'{sci(worst_by_index[121][1])} at (121,192); first failure at '
        f'(123,195) with envelope {sci(fail_worst)}'
    )


# ---------------------------------------------------------------------------
# Main certificate


def run(quick: bool, deep_anchor_limit: int, anchor_workers: int) -> Report:
    """Compute run."""
    report = Report()
    report.line('L588 exact word-faithfulness certificate')
    report.line('=' * 46)

    ln2, ln15, alpha = alpha_bounds()
    report.check(
        'certified log-series widths are below 1e-200',
        ln2[1] - ln2[0] < F(1, 10**200)
        and ln15[1] - ln15[0] < F(1, 10**200)
        and alpha[1] - alpha[0] < F(1, 10**200),
    )
    report.line(f'alpha = log_2(3) in [{sci(alpha[0])}, {sci(alpha[1])}]')

    terms, ps, qs = interval_cf(alpha, 50)
    report.check(
        'continued-fraction recurrences are unimodular through index 49',
        all(
            ps[i] * qs[i - 1] - ps[i - 1] * qs[i] == (-1) ** (i - 1)
            for i in range(1, len(ps))
        ),
    )
    report.check(
        f'horizon is the upper convergent denominator q_23={J_STAR}',
        qs[23] == J_STAR and ps[23] - qs[23] * alpha[1] > 0,
    )
    report.check(
        'corner exponents are the upper convergent (q_43,p_43)',
        qs[43] == K_CORNER and ps[43] == A_CORNER and ps[43] - qs[43] * alpha[1] > 0,
    )

    # Uniform carry multiplier:
    # (1+1/(3x))^(j-1) <= exp((j-1)/(3x))
    # < exp((J-2)/(3 X_WORD)) <= 1/(1-u).
    u = F(J_STAR - 2, 3 * X_WORD)
    exp_upper = 1 / (1 - u)
    report.check(
        'uniform frame carry multiplier is < 1+6e-12',
        0 < u < 1 and exp_upper < CARRY_FACTOR,
    )

    ladder = upper_ladder(terms, ps, qs, alpha, ln2[0])
    report.check(
        'upper ladder terminates exactly at the excluded horizon',
        ladder[-1].next_q == J_STAR and all(row.next_q <= J_STAR for row in ladder),
    )
    # The completeness step of the proof: the half-open stretches [q_t, next_q_t)
    # must start at 1 and tile without a gap, or some j < J_STAR would carry no
    # certified lower bound on delta(j).
    report.check(
        'ladder stretches partition [1, J_STAR): first rung is q=1 and each '
        'stretch ends where the next begins',
        ladder[0].q == 1
        and all(ladder[i].next_q == ladder[i + 1].q for i in range(len(ladder) - 1)),
    )
    report.check(
        'every upper rung/lower partner is unimodular and sign-separated',
        all(
            abs(row.p * row.lower_q - row.lower_p * row.q) == 1
            and row.error_lo > 0
            and row.lower_q * alpha[0] - row.lower_p > 0
            for row in ladder
        ),
    )

    worst = max(ladder, key=lambda row: row.envelope)
    report.check(
        f'complete proper-prefix envelope is < X_WORD={X_WORD}',
        worst.envelope < X_WORD,
    )
    report.line(
        'worst envelope: '
        f'{sci(worst.envelope)} on [{worst.q}, {worst.next_q}); '
        f'certified margin X_WORD-max = {sci(F(X_WORD) - worst.envelope)}'
    )
    # Refined lemma: delta(j) >= ceil(j/q_t) d_t on the stretch [q_t, next_q_t),
    # so j/ceil(j/q_t) <= q_t replaces the stretch's largest index by its
    # smallest, and the envelope drops by nearly a factor 2.  The floor may then
    # be lowered to X_SHARP, which must still dominate the refined maximum
    # computed with X_SHARP's own carry multiplier (self-consistency).
    carry_sharp = 1 / (1 - F(J_STAR - 2, 3 * X_SHARP))
    refined = max(F(row.q, 3) * carry_sharp / (row.error_lo * ln2[0]) for row in ladder)
    report.check(
        f'refined envelope is self-consistently below the sharpened floor '
        f'X_SHARP={X_SHARP}',
        refined < X_SHARP and carry_sharp < 1 + F(11, 10**12),
    )
    report.check(
        'the refined envelope improves on the original by a factor above 1.9, and '
        'still meets the recorded bar of 8.32e21',
        worst.envelope / refined > F(19, 10) and refined < X_WORD,
    )
    # Robustness of the central inequality at the RECORDED floor.  The original
    # envelope clears X_WORD by only 0.017 percent; the refined one clears it by
    # 91 percent.  This is the audit-relevant consequence of the refinement:
    # the deciding comparison stops being razor-thin.
    refined_at_x_word = max(
        F(row.q, 3) * CARRY_FACTOR / (row.error_lo * ln2[0]) for row in ladder
    )
    report.check(
        'at the recorded floor the original envelope clears X_WORD by a factor of '
        'only 1.00017, while the refined envelope clears it by more than 1.9',
        F(X_WORD) / worst.envelope < F(100018, 100000)
        and F(X_WORD) / refined_at_x_word > F(19, 10),
    )
    report.line(
        f'headroom at X_WORD: original {sci(F(X_WORD) / worst.envelope, 8)}x, '
        f'refined {sci(F(X_WORD) / refined_at_x_word, 8)}x'
    )
    report.line(
        f'refined envelope: {sci(refined)} (improvement factor '
        f'{sci(worst.envelope / refined, 8)}); sharpened dip factor for the '
        f'corner window = {sci(F(EXPECTED_FLOOR_T_PRIME, X_SHARP), 8)}'
    )

    report.line('upper ladder (q -> next_q, upper-error interval, envelope):')
    for row in ladder:
        report.line(
            f'  {row.q:>12} -> {row.next_q:<12} '
            f'd in [{sci(row.error_lo, 9)}, {sci(row.error_hi, 9)}], '
            f'B <= {sci(row.envelope, 10)}'
        )

    brute_limit = 100_000 if quick else 1_000_000
    records = brute_running_minima(alpha, brute_limit)
    predicted = [row.q for row in ladder if row.q <= brute_limit]
    report.check(
        f'exhaustive upper-error running minima through {brute_limit} '
        'equal the predicted ladder',
        records == predicted,
    )
    report.line(f'brute-anchor record denominators: {records}')
    refined_lemma_anchor(report, ladder, alpha, limit=100_000 if quick else 1_000_000)
    if deep_anchor_limit:
        deep_anchor(report, ladder, alpha, deep_anchor_limit, anchor_workers)

    # Corner threshold.  Lambda = A ln2 - K ln3
    # = (A-K)ln2 - K ln(3/2).  This form preserves correlations.
    lam_lo = (A_CORNER - K_CORNER) * ln2[0] - K_CORNER * ln15[1]
    lam_hi = (A_CORNER - K_CORNER) * ln2[1] - K_CORNER * ln15[0]
    report.check(
        'corner linear form Lambda is certified positive', 0 < lam_lo <= lam_hi < 1
    )

    # exp(Lambda)-1: retain terms 1 and 2.  For 0<L<1,
    # sum_{n>=3} L^n/n! <= L^3/(6(1-L)).
    denom_lo = lam_lo + lam_lo**2 / 2
    denom_hi = lam_hi + lam_hi**2 / 2 + lam_hi**3 / (6 * (1 - lam_hi))
    t_lo, t_hi = 1 / denom_hi, 1 / denom_lo

    # (2/3)^K < 2^-1000 because (2/3)^3 < 1/2 and floor(K/3)>1000.
    correction_bound = F(1, 2**1000)
    report.check(
        '(2/3)^K corner-tail bound is certified by (2/3)^3<1/2',
        F(2, 3) ** 3 < F(1, 2) and K_CORNER // 3 > 1000,
    )
    t_prime_lo = t_lo * (1 - correction_bound)
    t_prime_hi = t_hi
    floor_t_prime_lo = floor_f(t_prime_lo)
    floor_t_prime_hi = floor_f(t_prime_hi)
    report.check(
        f"floor(T') is exactly {EXPECTED_FLOOR_T_PRIME}",
        floor_t_prime_lo == floor_t_prime_hi == EXPECTED_FLOOR_T_PRIME,
    )
    report.check(
        f"T' is strictly above the word-envelope cutoff {X_WORD}",
        t_prime_lo > X_WORD,
    )
    # Slack for the above-floor frame: a corner-window x may dip by a factor
    # 1.35 and its prefix minimum still clears X_WORD.
    report.check(
        "T' > 1.35 * X_WORD, so a corner-window prefix may dip by a factor 1.35 "
        'and stay inside the above-floor frame',
        t_prime_lo > F(135, 100) * X_WORD
        and F(EXPECTED_WINDOW_MIN, 1) / F(135, 100) > X_WORD,
    )
    window_min = EXPECTED_FLOOR_T_PRIME + 2
    report.check(
        f'explicit odd corner window is [{EXPECTED_WINDOW_MIN}, {X_STAR}]',
        EXPECTED_FLOOR_T_PRIME % 2 == 1
        and window_min == EXPECTED_WINDOW_MIN
        and window_min <= X_STAR
        and X_STAR % 2 == 1,
    )
    report.check('corner ceiling X_STAR is below 2^74', X_STAR < 2**74)
    report.line(
        f'Lambda in [{sci(lam_lo)}, {sci(lam_hi)}]; '
        f"T' in [{sci(t_prime_lo)}, {sci(t_prime_hi)}]"
    )
    # Cross-check, not a dependency: L370's record carries the same certified
    # integer floor for the window and the same odd population.  Agreement to
    # the last digit is a consistency check on this independent derivation.
    report.check(
        'odd corner-window population is 2999278727230463750030, the figure '
        "L370's record carries, and the floor agrees to the last digit",
        (X_STAR - EXPECTED_FLOOR_T_PRIME) // 2 == 2_999_278_727_230_463_750_030
        and EXPECTED_FLOOR_T_PRIME == 11_235_001_691_093_021_257_301,
    )

    # At j=J itself a new upper convergent becomes available.  Its much
    # smaller error makes this proof's one-sided upper bound too large for
    # the corner window.  This is an obstruction to this mechanism, not a
    # counterexample to faithfulness at the excluded endpoint.
    horizon_error_lo = ps[23] - J_STAR * alpha[1]
    horizon_error_hi = ps[23] - J_STAR * alpha[0]
    horizon_envelope = F(J_STAR, 3) * CARRY_FACTOR / (horizon_error_lo * ln2[0])
    report.check(
        'strict-horizon obstruction: the j=J envelope exceeds the corner floor',
        0 < horizon_error_lo <= horizon_error_hi < 1 and horizon_envelope > t_prime_hi,
    )
    report.line(
        f'at-horizon error in [{sci(horizon_error_lo)}, '
        f'{sci(horizon_error_hi)}], envelope {sci(horizon_envelope)}'
    )

    semantic_anchors(
        report,
        odd_limit=2_000 if quick else 20_000,
        step_cap=500,
    )
    relaxed_frame_anchors(
        report,
        ladder,
        ln2[0],
        odd_limit=1_000 if quick else 4_000,
        j_cap=20 if quick else 40,
    )

    frame_free_subhorizon(report, quick)

    report.line()
    report.line(f'ALL {report.checks} CHECKS PASSED')
    report.line(
        'Claim-bearing arithmetic: exact int/Fraction only; decimal displays are non-deciding.'
    )
    return report


def main() -> None:
    """Run the evidence verification suite."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        '--quick',
        action='store_true',
        help='reduce only the brute-force and semantic anchors',
    )
    parser.add_argument(
        '--deep-anchor',
        type=int,
        default=0,
        metavar='LIMIT',
        help=(
            'also run the running-minimum anchor up to LIMIT (off by default; '
            'LIMIT=6586818670 reaches ladder rung 43 of 44 in about ten '
            'core-minutes, LIMIT=137528045311 anchors all 44 stretches in a '
            'few core-hours)'
        ),
    )
    parser.add_argument(
        '--anchor-workers',
        type=int,
        default=1,
        metavar='N',
        help=(
            'worker processes for the deep anchor (default 1; the chunked scan '
            'is merged exactly, so the result is independent of N)'
        ),
    )
    parser.add_argument(
        '--output',
        type=Path,
        default=Path(__file__).resolve().parent / 'output' / 'summary.txt',
        help='write the human-readable certificate summary here',
    )
    args = parser.parse_args()
    report = run(args.quick, args.deep_anchor, args.anchor_workers)
    text = report.render()
    print(text, end='')
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(text, encoding='utf-8')


if __name__ == '__main__':
    main()
