#!/usr/bin/env python3
"""Checks for L13523 (a power saving for the count and the run slope).

T is the shortcut map: x/2 for even x and (3x + 1)/2 for odd x. For an odd
start y, the odd terms of its orbit are y_0 = y, y_1, ..., with
e_i = v_2(3 y_i + 1) and G_i the number of k < i with e_k > 1. The count
E_(A,L)(H) is the number of odd y < 2^H for which some q with
L b(y) <= q <= L (b(y) + 1) has its first q odd terms consumed before any
repeat and q - i > A (G_(q-1) - G_i) for every i < q; b is the bit length.

Checks:

1. The constants of clause (d), in ball arithmetic: kappa, a_c(9/4, 32)
   to twelve digits, a_c(9/4, 32) < 23/10 < 7/3, the threshold
   a_c(9/4, L) < 7/3 exactly for L >= 11 (L up to 200), the positive
   denominator of a_c, and the margin 0.342095855 at slope 23/10. And
   the plane of slope and horizon: 9 kappa/8 = 2.71059... and
   9 kappa/2 = 10.84239...; for A = 2.01, ..., 2.32, a_c(A, L) < 7/3
   exactly for real L above kappa A/(14 - 6A), which is above kappa A/2;
   and on that edge the quantitative form of clause (b),
   L > (1 - delta) kappa (1 + (A/2 - 1)/(1 - A/a)), holds for some
   a < 7/3 at delta = 1/100 and 1/10.
2. The definition, two ways. For every odd start below 4000 and every q
   up to its number of odd terms: the test "q - A G_(q-1) exceeds every
   i - A G_i" agrees with a direct count, on the orbit itself, of the odd
   terms and the gaps of every suffix. A = 9/4 and A = 2.
3. The start 63,728,127: it has 26 bits and 358 odd terms before a
   repeat; the largest q passing every suffix test at A = 9/4 is 322; it
   is counted at L = 11 and at L = 12, and not at L = 10, 13 or 32.
4. A census at A = 9/4 of every odd start below 2^17: no start is counted
   at L = 10, 11, 12, 13 or 32; 6,605 are counted at L = 3 and 9,273 at
   L = 2; the largest ratio of odd terms to bit length is 42/5, at 27.
5. Section 5 of the proof page on real orbits. For every start below
   3000: at every pd run start c whose exit e is not pd, the first
   maximizer of the score from e on is a pd run start c'; with d' its
   depth, G = c' - e and Q = 3d' - 2G: Q > 0; the pd time of least depth
   in the run of c has depth ceil(Q/5); the stretch has
   G >= o + r + 1 >= 2r + 1; and from e to the next exit
   O - A N grows by at least d' - A - (A - 1)(G - 1)/2 for A = 1, 2, 9/4,
   23/10 and 7/3, which at 7/3 is (Q - 5)/3.
6. The padding and the parents of section 3. For every odd v prime to 3
   below 3000 and every h from b(v) + 12 to b(v) + 30 there is an exponent
   3 <= e <= 8 such that u = (2^s v - 2^(s-e) - 3)/9, with
   s = h - 1 - floor(log2(v/9)), is an odd integer of exactly h bits whose
   second accelerated image is v. And every odd y prime to 3 below 3000
   has at least two distinct parents (2^e y - 1)/3, e <= 12, that are
   prime to 3, each with at most b(y) + 12 bits.
7. The Lean file of clause (a). The nine definitions that
   assets/Slope.lean copies from the corpus's Lean tree (the shortcut map,
   the divergent orbit, and the seven definitions of the statement file of
   L527) are, from the `def` line to the next blank line, the same text as
   in the tree; and the file has no `sorry`.
8. The Lean file of clauses (a), (b) and (d). In assets/Joined.lean the
   same nine definitions are the text of the tree; assets/Slope.lean,
   after its import line and its head comment and without its closing
   commands, is a prefix of the file after its own; the definitions of
   assets/CountStatement.lean are in the file verbatim and its two
   theorems have the same signatures there; no line uses, outside a
   comment, `sorry`, `admit`, `axiom`, `native_decide`, `unsafe`,
   `implemented_by`, `extern`, `opaque`, `#eval`, `open Lean`, `elab` or
   `macro`; and the only options set are two limits on the number of
   elaboration steps, each on one theorem, and two printing options for
   the closing `#print` commands.

What the run cannot show: the power saving, which is open, and the
asymptotic statements of the theorem. The census of the full reading, over
every odd start below 2^35, is not rerun. The program does not run Lean:
checks 7 and 8 compare text only. It reads the Lean files named in those
checks and writes no file. Exit status 0 means every check passed.

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/spine_potential/L13523_power_saving_run_slope_reduction/evidence/main.py

Runtime: about ten seconds; about two with --quick.
"""

from __future__ import annotations

import sys
from fractions import Fraction
from pathlib import Path

from flint import arb, ctx
from util import lean_text

from tools import Checker, evidence_parser

SLOPES = (Fraction(1), Fraction(2), Fraction(9, 4), Fraction(23, 10), Fraction(7, 3))


def shortcut(x: int) -> int:
    """Return T(x)."""
    return x // 2 if x % 2 == 0 else (3 * x + 1) // 2


def accel(x: int) -> int:
    """Return the accelerated map at x."""
    y = 3 * x + 1
    return y >> ((y & -y).bit_length() - 1)


def consumed(n: int) -> list[int]:
    """Return x_0, ..., x_(rho - 1): the terms before the first repeat."""
    seen = set()
    out = []
    x = n
    while x not in seen:
        seen.add(x)
        out.append(x)
        x = shortcut(x)
    return out


def exponents(states: list[int]) -> list[int]:
    """Return e_i for the odd terms of a list of consumed terms that starts at an odd term.

    The exponent of the last odd term counts only the even terms consumed
    after it, plus one; it is used only to say whether a gap follows.
    """
    exps = []
    for x in states:
        if x % 2:
            exps.append(1)
        else:
            exps[-1] += 1
    return exps


def passing(exps: list[int], slope: Fraction) -> list[int]:
    """Return the q at which every suffix of the first q odd terms passes its test."""
    gaps = [0]
    for e in exps:
        gaps.append(gaps[-1] + (1 if e > 1 else 0))
    out = []
    best = None
    for q in range(1, len(exps) + 1):
        value = (q - 1) - slope * gaps[q - 1]
        best = value if best is None else max(best, value)
        if q - slope * gaps[q - 1] > best:
            out.append(q)
    return out


def passing_direct(states: list[int], q: int, slope: Fraction) -> bool:
    """Return whether every suffix of the first q odd terms passes, counted on the orbit."""
    positions = [s for s, x in enumerate(states) if x % 2][:q]
    for first in positions:
        odd = 0
        gaps = 0
        previous = None
        for s in positions:
            if s < first:
                continue
            odd += 1
            if previous is not None and s != previous + 1:
                gaps += 1
            previous = s
        if not odd > slope * gaps:
            return False
    return True


def check_constants(checker: Checker) -> None:
    """Check the numbers of clause (d) in ball arithmetic."""
    ctx.prec = 200
    kappa = 1 / (2 - arb(3).log() / arb(2).log())

    def critical(slope: Fraction, horizon: int) -> arb:
        a = arb(slope.numerator) / slope.denominator
        d = a / 2 - 1
        d = d if bool(d > 0) else arb(0)
        return a * (horizon - kappa) / (horizon - kappa - kappa * d)

    a_c = critical(Fraction(9, 4), 32)
    checker.check(
        'kappa = 2.409420839653... and a_c(9/4, 32) = 2.273136341992...',
        bool(abs(kappa - arb('2.409420839653')) < arb('1e-12'))
        and bool(abs(a_c - arb('2.273136341992')) < arb('1e-12')),
    )
    checker.check('a_c(9/4, 32) < 23/10 < 7/3', bool(a_c < arb(23) / 10))
    threshold = all(
        bool(critical(Fraction(9, 4), horizon) < arb(7) / 3) == (horizon >= 11)
        and bool(critical(Fraction(9, 4), horizon) > arb(7) / 3) == (horizon < 11)
        for horizon in range(3, 201)
    )
    checker.check(
        'a_c(9/4, L) < 7/3 exactly for L >= 11, and 9 kappa / 2 = 10.84...', threshold
    )
    checker.check(
        '(7/6) kappa < 3, so the denominator of a_c is positive',
        bool(7 * kappa / 6 < 3),
    )
    gamma = 1 - (arb(9) / 4) / (arb(23) / 10)
    margin = gamma * (32 - kappa) - kappa / 8
    checker.check(
        'at A = 9/4, L = 32, a = 23/10: gamma = 1/46 and the margin is 0.342095855...',
        bool(abs(gamma - arb(1) / 46) < arb('1e-40'))
        and bool(abs(margin - arb('0.342095855')) < arb('1e-9')),
    )
    checker.check(
        'at A = 9/4 the two bounds of the plane are 9 kappa/8 = 2.71059... and 9 kappa/2 = 10.84239...',
        bool(abs(9 * kappa / 8 - arb('2.710598')) < arb('1e-6'))
        and bool(abs(9 * kappa / 2 - arb('10.842393')) < arb('1e-6')),
    )
    plane = True
    for numerator in range(201, 233):
        slope = arb(numerator) / 100
        proved = kappa * slope / 2
        useful = kappa * slope / (14 - 6 * slope)
        plane = plane and bool(useful > proved)
        for step in (-2, -1, 1, 2):
            horizon = useful * (1 + arb(step) / 100)
            value = slope * (horizon - kappa) / (horizon - kappa * slope / 2)
            plane = plane and bool(value < arb(7) / 3) == (step > 0) and bool(value > arb(7) / 3) == (step < 0)
    checker.check(
        'for A = 2.01, ..., 2.32: a_c(A, L) < 7/3 exactly for L > kappa A/(14 - 6A), which is above kappa A/2',
        plane,
    )
    edge = True
    for numerator in range(201, 233):
        slope = arb(numerator) / 100
        deficit = slope / 2 - 1
        horizon = kappa * slope / (14 - 6 * slope)
        for saving in (arb(1) / 100, arb(1) / 10):
            # a slope a with 1 + d/gamma = (1 + d/gamma_0)/(1 - saving/2), gamma_0 = 1 - 3A/7
            ratio = (1 + deficit / (1 - 3 * slope / 7)) / (1 - saving / 2)
            gamma = deficit / (ratio - 1)
            target = slope / (1 - gamma)
            edge = edge and bool(target > slope) and bool(target < arb(7) / 3)
            edge = edge and bool(horizon > (1 - saving) * kappa * (1 + deficit / (1 - slope / target)))
    checker.check(
        'on the edge L = kappa A/(14 - 6A), A = 2.01, ..., 2.32, a saving 1/100 or 1/10 gives a slope below 7/3'
        ' by the quantitative form',
        edge,
    )


def check_definition(checker: Checker, bound: int) -> None:
    """Check the suffix test against a direct count on the orbit."""
    good = True
    cases = 0
    for y in range(1, bound, 2):
        states = consumed(y)
        exps = exponents(states)
        for slope in (Fraction(9, 4), Fraction(2)):
            fast = set(passing(exps, slope))
            for q in range(1, len(exps) + 1):
                good = good and (q in fast) == passing_direct(states, q, slope)
                cases += 1
    checker.check(f'{cases} endpoints: the two forms of the suffix test agree', good)


def counted(exps: list[int], bits: int, horizon: int, ok: set[int]) -> bool:
    """Return whether a start with these passing endpoints is counted at this horizon."""
    return any(q in ok for q in range(horizon * bits, horizon * (bits + 1) + 1))


def check_seed(checker: Checker) -> None:
    """Check the start 63,728,127."""
    y = 63728127
    exps = exponents(consumed(y))
    ok = set(passing(exps, Fraction(9, 4)))
    bits = y.bit_length()
    checker.check(
        '63,728,127 has 26 bits, 358 odd terms before a repeat, largest passing q = 322',
        bits == 26 and len(exps) == 358 and max(ok) == 322,
    )
    membership = {
        horizon: counted(exps, bits, horizon, ok) for horizon in (10, 11, 12, 13, 32)
    }
    checker.check(
        'it is counted at L = 11 and L = 12, and not at L = 10, 13 or 32',
        membership == {10: False, 11: True, 12: True, 13: False, 32: False},
    )


def check_census(checker: Checker, quick: bool) -> None:
    """Count the starts below a bound at several horizons."""
    log_bound = 13 if quick else 17
    horizons = (2, 3, 10, 11, 12, 13, 32)
    counts = dict.fromkeys(horizons, 0)
    most = (Fraction(0), 0)
    for y in range(1, 2**log_bound, 2):
        exps = exponents(consumed(y))
        bits = y.bit_length()
        most = max(most, (Fraction(len(exps), bits), y))
        if len(exps) < 2 * bits:
            continue
        ok = set(passing(exps, Fraction(9, 4)))
        for horizon in horizons:
            if counted(exps, bits, horizon, ok):
                counts[horizon] += 1
    none = all(counts[horizon] == 0 for horizon in (10, 11, 12, 13, 32))
    checker.check(
        f'below 2^{log_bound}: no start is counted at L = 10, 11, 12, 13 or 32', none
    )
    if not quick:
        checker.check(
            'below 2^17: 9,273 starts counted at L = 2 and 6,605 at L = 3',
            counts[2] == 9273 and counts[3] == 6605,
        )
        checker.check(
            'below 2^17: the largest ratio of odd terms to bit length is 42/5, at 27',
            most == (Fraction(42, 5), 27),
        )


def check_scores(checker: Checker, bound: int) -> None:
    """Check section 5 of the proof page on real orbits."""
    structure = True
    clearance = True
    least_depth = True
    stretch = True
    increments = True
    cases = 0
    for n in range(1, bound):
        states = consumed(n)
        horizon = len(states) + 60
        xs = [n]
        for _ in range(horizon + 400):
            xs.append(shortcut(xs[-1]))
        depth = [((x + 1) & -(x + 1)).bit_length() - 1 for x in xs]
        score = [3 * depth[t] - 2 * t for t in range(len(xs))]
        # tail maxima; the tail beyond the list scores below every listed time kept
        tail = [0] * len(xs)
        running = score[-1]
        for t in range(len(xs) - 1, -1, -1):
            running = max(running, score[t])
            tail[t] = running
        starts = [
            t for t in range(horizon) if xs[t] % 2 and (t == 0 or xs[t - 1] % 2 == 0)
        ]
        for c in starts:
            if score[c] < tail[c]:
                continue
            e = c + depth[c]
            if score[e] >= tail[e]:
                continue
            first = next(u for u in range(e, len(xs)) if score[u] == tail[e])
            if first >= horizon:
                continue
            cases += 1
            is_start = xs[first] % 2 == 1 and xs[first - 1] % 2 == 0
            structure = structure and is_start and score[first] >= tail[first]
            d_new = depth[first]
            gap = first - e
            q = 3 * d_new - 2 * gap
            clearance = clearance and q > 0
            pd_depths = [depth[t] for t in range(c, e) if score[t] >= tail[t]]
            least_depth = least_depth and min(pd_depths) == -(-q // 5)
            between = xs[e:first]
            odd = sum(1 for x in between if x % 2)
            runs = sum(
                1
                for k, x in enumerate(between)
                if x % 2 and (k == 0 or between[k - 1] % 2 == 0)
            )
            stretch = stretch and gap >= odd + runs + 1 >= 2 * runs + 1
            for slope in SLOPES:
                growth = (odd + d_new) - slope * (runs + 1)
                floor = d_new - slope - (slope - 1) * Fraction(gap - 1, 2)
                increments = increments and growth >= floor
                if slope == Fraction(7, 3):
                    increments = increments and floor == Fraction(q - 5, 3)
    checker.check(
        f'{cases} stretches: the first maximizer after an exit is a pd run start',
        structure,
    )
    checker.check("Q = 3d' - 2G > 0 on every stretch", clearance)
    checker.check(
        'the pd time of least depth in the run of c has depth ceil(Q/5)', least_depth
    )
    checker.check('G >= o + r + 1 >= 2r + 1 on every stretch', stretch)
    checker.check(
        "O - A N grows by at least d' - A - (A - 1)(G - 1)/2, which is (Q - 5)/3 at A = 7/3",
        increments,
    )


def check_padding(checker: Checker, bound: int) -> None:
    """Check the padding and the parents of section 3."""
    padding = True
    parents = True
    pads = 0
    for v in range(1, bound, 2):
        if v % 3 == 0:
            continue
        bits = v.bit_length()
        # k = floor(log2(v/9)); for v < 9 the values are those of v = 1, 5, 7
        k = (v // 9).bit_length() - 1 if v >= 9 else {1: -4, 5: -1, 7: -1}[v]
        for h in range(bits + 12, bits + 31):
            s = h - 1 - k
            found = False
            for e in range(3, 9):
                numerator = 2**s * v - 2 ** (s - e) - 3
                if numerator % 9:
                    continue
                u = numerator // 9
                if u % 2 and u.bit_length() == h and accel(accel(u)) == v:
                    found = True
                    break
            padding = padding and found
            pads += 1
        units = set()
        for e in range(1, 13):
            if (2**e * v - 1) % 3 == 0:
                parent = (2**e * v - 1) // 3
                if (
                    parent % 3
                    and parent.bit_length() <= bits + 12
                    and accel(parent) == v
                ):
                    units.add(parent)
        parents = parents and len(units) >= 2
    checker.check(
        f'{pads} pads: an odd u of exactly h bits with second image v exists', padding
    )
    checker.check(
        'every odd y prime to 3 has two parents prime to 3 within 12 more bits', parents
    )


COPIED = (
    ('collatzT', 'Collatz/Core/Maps.lean'),
    ('DivergentOrbit', 'Collatz/SpinePotential/L529_NoDivergentOrbit/Statement.lean'),
    ('pdVal', 'Collatz/SpinePotential/L527_G1TowerKill/Statement.lean'),
    ('d3Term', 'Collatz/SpinePotential/L527_G1TowerKill/Statement.lean'),
    ('d3TermSet', 'Collatz/SpinePotential/L527_G1TowerKill/Statement.lean'),
    ('d3', 'Collatz/SpinePotential/L527_G1TowerKill/Statement.lean'),
    ('IsPd', 'Collatz/SpinePotential/L527_G1TowerKill/Statement.lean'),
    (
        'PdDepthsTendToInfinity',
        'Collatz/SpinePotential/L527_G1TowerKill/Statement.lean',
    ),
    ('statement', 'Collatz/SpinePotential/L527_G1TowerKill/Statement.lean'),
)


def definition(path: Path, name: str) -> str | None:
    """Return the text of a definition, from its `def` line to the next blank line."""
    lines = path.read_text(encoding='utf-8').split('\n')
    starts = [
        i
        for i, line in enumerate(lines)
        if line.startswith((f'def {name} ', f'noncomputable def {name} '))
    ]
    if len(starts) != 1:
        return None
    end = starts[0]
    while end < len(lines) and lines[end].strip():
        end += 1
    return '\n'.join(lines[starts[0] : end])


def check_copies(checker: Checker) -> None:
    """Check that the Lean file of clause (a) copies the corpus's definitions verbatim."""
    here = Path(__file__).resolve().parent
    copy = here / 'assets' / 'Slope.lean'
    tree = here.parents[4] / 'lean'
    same = True
    for name, source in COPIED:
        ours = definition(copy, name)
        theirs = definition(tree / source, name)
        same = same and ours is not None and ours == theirs
    checker.check(
        'the nine definitions copied into assets/Slope.lean are the text of the Lean tree',
        same,
    )
    checker.check(
        'assets/Slope.lean has no sorry',
        'sorry' not in copy.read_text(encoding='utf-8'),
    )


OPTIONS = (
    'set_option maxHeartbeats 1600000 in',
    'set_option maxHeartbeats 6400000 in',
    'set_option pp.numericTypes true',
    'set_option pp.coercions.types true',
)


def check_joined(checker: Checker) -> None:
    """Check the text of the Lean file of clauses (a), (b) and (d)."""
    here = Path(__file__).resolve().parent
    path = here / 'assets' / 'Joined.lean'
    joined = path.read_text(encoding='utf-8')
    tree = here.parents[4] / 'lean'
    same = True
    for name, source in COPIED:
        ours = definition(path, name)
        theirs = definition(tree / source, name)
        same = same and ours is not None and ours == theirs
    checker.check(
        'the nine definitions copied into assets/Joined.lean are the text of the Lean tree',
        same,
    )
    slope = (here / 'assets' / 'Slope.lean').read_text(encoding='utf-8')
    checker.check(
        'assets/Slope.lean is a prefix of assets/Joined.lean',
        lean_text.prefix_difference(slope, joined) is None,
    )
    statement = (here / 'assets' / 'CountStatement.lean').read_text(encoding='utf-8')
    checker.check(
        'the definitions and the two signatures of assets/CountStatement.lean are in '
        'assets/Joined.lean',
        lean_text.statement_differences(statement, joined) == [],
    )
    checker.check(
        'assets/Joined.lean uses no sorry, axiom, native_decide or other forbidden word '
        'outside a comment',
        lean_text.forbidden_lines(joined) == {},
    )
    checker.check(
        'the only options set in assets/Joined.lean are two step limits and two '
        'printing options',
        tuple(lean_text.option_lines(joined)) == OPTIONS,
    )


def main() -> int:
    """Run every check and return the exit status."""
    args = evidence_parser(__doc__.split('\n')[0]).parse_args()
    checker = Checker()
    check_constants(checker)
    check_definition(checker, 600 if args.quick else 4000)
    check_seed(checker)
    check_census(checker, args.quick)
    check_scores(checker, 400 if args.quick else 3000)
    check_padding(checker, 400 if args.quick else 3000)
    check_copies(checker)
    check_joined(checker)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
