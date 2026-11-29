#!/usr/bin/env python3
"""Exact and certified checks for the proof of L13494.

The claim is proved from L13493 by a selection of height scales on one
orbit. This run does not rerun the evidence of that claim or any
published theorem. It checks the exit structure the proof uses on actual
orbits, the inequalities of the selection of scales, those of the
section that proves the fallback with the 2002 count, and the controls
of the proof page. Integer arithmetic is exact; real comparisons use ball
arithmetic (python-flint arb, 256 bits) and count only when they are
certain for every real number in the balls.

Checks, by part (the proof page's sections are named in brackets):

D. Present-dominated (pd) structure on actual orbits [section 2]:
   every odd start 3..20001 and 1500 random odd starts of 40 to 400 bits
   (3..2001 and 150 with --quick), each followed to 1 and eight steps
   into the cycle {1, 2}, ending at a 1; every score after a time at 1
   is below the score there, so the future maxima are exact. For every
   anchor, a pd time inside its run makes the anchor pd. For every pd
   anchor c before the first 1 whose exit e is not pd: the first time
   after e at which the score reaches its future maximum is the next
   pd anchor c'; 2 (c' - e) < 3 d'; the height step
   2^(d+G) (x_c' + 1) <= 3^(d+G) (x_c + 1); and x_c' + 1 < (x_c + 1)^16,
   that is h_c' < 16 h_c. These orbits reach 1 and do not satisfy H1;
   the checks test the mechanism of the exit rule, not H1.
S. The selection of scales [sections 2, 4, 5 and 6], for k = 1..2000 (1..200
   with --quick): (1 + b)/(1 - 3b/2) < 16 with b = log2 3 - 1; the lower
   bound 10^7/2000 = 5000 on k K_i / U and 5000 > 100 * 16; the scale
   ratio 5000 * 16^(k+2) > (5/2) 16^(k+1); the third window condition
   5000 k^3 >= 1000 (k+1) log2(2k+2); the count of scales
   (e^(2000k) - 3k) / ln(k 16^(k+2)) >= e^(1000k), with the proof's
   estimates ln(k 16^(k+2)) <= 10k and e^(1000k) > 13k; and, for the
   remark on the constant, 3.2 * 10^6 / 2000 = 1600, 3.2 * 10^6 > 312.5
   and 1600 k^3 >= 1000 (k+1) log2(2k+2) from k = 2 on.
F. The fallback with the 2002 count [section 7]: the count
   2^(3(n+8)^2) 200^(n+4) ln(4(n+1)) ln ln(4(n+1)) <= e^(3(n+8)^2) for
   n = 2..4000 (2..400 with --quick); ln k + 48(k+1) + 3(k+9)^2 <=
   4(k+30)^2; sqrt(8) (k+30) <= 88 k; 150000/88 > 1600; the third
   condition 1704 k^3 >= 1000 (k+1) log2(2k+2) from k = 2 on; and the
   count of scales with beta = 4(k+30)^2, for k in the range of part S.
X. Controls [section 8]: the affine-by-residue map modulo 9 from y = 3
   (x = 2) for 800 steps: y_(2j) = 3 * 2^j and y_(2j+1) = 9 * 2^j, scores
   -j and -j-2, pd exactly at the even times, depth over height above
   99/100 at the last even time; the coordinate y = 3x + 1 conjugates the
   5x+1 map to 5y/2 and (y+1)/2, and 5^3 > 2^5; the coordinate y = x - 1
   conjugates the 3x-1 map to 3y/2 and (y-1)/2, and 5 -> 7 -> 10 -> 5 is
   a cycle of it.

The finite checks accompany the proof; they do not replace it. The
selection of scales is an argument about all sufficiently large k on one
hypothetical orbit, which no computation can exhibit.

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g1_tower/L13494_pd_depth_lnln_rate/evidence/main.py

Runtime: a few seconds full, under 2 s with --quick.
"""

import random
import sys

from flint import arb, ctx, fmpq

from tools import Checker, evidence_parser

# starts of the orbits in part D
FULL_SMALL = 20001
QUICK_SMALL = 2001
FULL_RANDOM = 1500
QUICK_RANDOM = 150
# extra steps followed into the cycle {1, 2}
TAIL = 8
# ranges of k in parts S and F, and of n in part F
FULL_K = 2000
QUICK_K = 200
FULL_N = 4000
QUICK_N = 400
# steps of the control map in part X
CONTROL_STEPS = 800
SEED = 13494


def v2(n: int) -> int:
    """Return the 2-adic valuation of a nonzero integer."""
    return (n & -n).bit_length() - 1


def step(x: int) -> int:
    """Return T(x) for the shortcut map."""
    return (3 * x + 1) // 2 if x & 1 else x // 2


def log2(value: arb | int) -> arb:
    """Return the base-2 logarithm as a ball."""
    return arb(value).log() / arb(2).log()


def pd_data(x: int) -> tuple[list[int], list[int], list[int], list[int]]:
    """Return the orbit, depths, scores and future score maxima from x.

    The orbit is followed to 1 and TAIL steps further. In the cycle {1, 2}
    the score 3 a_t - 2t is 3 - 2t at the times at 1 and -2t at the
    times at 2, so every score after a time at 1 is below its score.
    TAIL is even, so the last computed time is a time at 1, and a
    maximum over the computed times is the maximum over all later times.
    """
    xs = [x]
    while xs[-1] != 1:
        xs.append(step(xs[-1]))
    for _ in range(TAIL):
        xs.append(step(xs[-1]))
    depths = [v2(t + 1) for t in xs]
    scores = [3 * depths[t] - 2 * t for t in range(len(xs))]
    future = scores[:]
    for t in range(len(xs) - 2, -1, -1):
        future[t] = max(scores[t], future[t + 1])
    return xs, depths, scores, future


def part_d(checker: Checker, rng: random.Random, small: int, count: int) -> None:
    """Check the exit structure of pd anchors on actual orbits."""
    starts = list(range(3, small + 1, 2)) + [
        rng.getrandbits(rng.randint(40, 400)) | 1 for _ in range(count)]
    inside_bad = exits = exit_pd = first_bad = gap_bad = step_bad = ratio_bad = 0
    worst = 0.0
    for x in starts:
        xs, depths, scores, future = pd_data(x)
        last = len(xs) - TAIL
        pd = [scores[t] == future[t] for t in range(len(xs))]
        anchors = [t for t in range(last)
                   if xs[t] & 1 and (t == 0 or xs[t - 1] % 2 == 0)]
        for c in anchors:
            if any(pd[c + j] for j in range(depths[c])) and not pd[c]:
                inside_bad += 1
        pd_anchors = [c for c in anchors if pd[c]]
        for c, nxt in zip(pd_anchors, pd_anchors[1:]):
            d = depths[c]
            e = c + d
            if pd[e]:
                exit_pd += 1
                continue
            exits += 1
            first = next(t for t in range(e, len(xs)) if scores[t] == future[e])
            first_bad += first != nxt
            g = nxt - e
            gap_bad += not (2 * g < 3 * depths[nxt])
            step_bad += not ((xs[nxt] + 1) << (d + g)) <= 3 ** (d + g) * (xs[c] + 1)
            ratio_bad += not (xs[nxt] + 1 < (xs[c] + 1) ** 16)
            worst = max(worst, (xs[nxt] + 1).bit_length() / (xs[c] + 1).bit_length())
    scope = f"{len(starts)} orbits, {exits} pd exits that are not pd"
    checker.check(f"D a pd time inside a run makes its anchor pd ({len(starts)} orbits)",
                  inside_bad == 0, f"{inside_bad} anchors failed")
    checker.check(f"D first maximiser after the exit is the next pd anchor ({scope})",
                  exits > 0 and first_bad == 0, f"{first_bad} failed")
    checker.check(f"D exit rule 2 G < 3 d' ({scope})", gap_bad == 0, f"{gap_bad} failed")
    checker.check(f"D height step 2^(d+G) y' <= 3^(d+G) y ({scope})", step_bad == 0,
                  f"{step_bad} failed")
    checker.check(f"D height ratio h' < 16 h ({scope})", ratio_bad == 0,
                  f"{ratio_bad} failed")
    print(f"  pd exits that are themselves pd (skipped): {exit_pd};"
          f" largest bit-length ratio seen: {worst:.3f}")


def scale_count(beta: arb, k: int) -> bool:
    """Return whether (e^(2 beta) - 3k) / ln(k 16^(k+2)) >= e^beta."""
    ratio = arb(k).log() + (k + 2) * arb(16).log()
    return bool((2 * beta).exp() - 3 * k >= beta.exp() * ratio)


def third_condition(constant: int, k: int) -> bool:
    """Return whether constant k^3 >= 1000 (k+1) log2(2k+2)."""
    return bool(constant * k**3 >= 1000 * (k + 1) * log2(2 * k + 2))


def part_s(checker: Checker, top: int) -> None:
    """Check the inequalities of the selection of scales for k = 1..top."""
    b = log2(3) - 1
    checker.check("S (1 + b)/(1 - 3b/2) < 16 and 1 - 3b/2 > 0, b = log2 3 - 1",
                  bool((1 + b) / (1 - 3 * b / 2) < 16) and bool(1 - 3 * b / 2 > 0))
    checker.check("S hop bounds: 10^7 / 2000 = 5000, 5000 > 100 * 16, and"
                  " 5000 * 16^(k+2) > (5/2) 16^(k+1)",
                  10**7 // 2000 == 5000 and 10**7 % 2000 == 0 and 5000 > 1600
                  and 2 * 5000 * 16 > 5)
    bad = {"third": 0, "count": 0, "ratio": 0, "growth": 0, "power": 0}
    remark_from = None
    for k in range(1, top + 1):
        bad["third"] += not third_condition(5000, k)
        bad["count"] += not scale_count(arb(1000 * k), k)
        bad["ratio"] += not bool(arb(k).log() + (k + 2) * arb(16).log() <= 10 * k)
        bad["growth"] += not bool(arb(1000 * k).exp() > 13 * k)
        bad["power"] += not (2 * k + 2 <= 2 ** (k + 1))
        if remark_from is None and all(third_condition(1600, j) for j in range(k, k + 3)):
            remark_from = k
    scope = f"k = 1..{top}"
    checker.check(f"S third condition 5000 k^3 >= 1000 (k+1) log2(2k+2), {scope}",
                  bad["third"] == 0, f"{bad['third']} failed")
    checker.check(f"S count of scales (e^(2000k) - 3k)/ln(k 16^(k+2)) >= e^(1000k), {scope}",
                  bad["count"] == 0, f"{bad['count']} failed")
    checker.check(f"S estimates ln(k 16^(k+2)) <= 10k, e^(1000k) > 13k,"
                  f" 2k + 2 <= 2^(k+1), {scope}",
                  bad["ratio"] + bad["growth"] + bad["power"] == 0, str(bad))
    remark_all = all(third_condition(1600, k) for k in range(2, top + 1))
    checker.check(f"S remark: 3.2e6/2000 = 1600, 3.2e6 > 312.5, and 1600 k^3 >="
                  f" 1000 (k+1) log2(2k+2) for k = 2..{top} but not k = 1",
                  3_200_000 // 2000 == 1600 and 3_200_000 > 312.5 and remark_all
                  and not third_condition(1600, 1) and remark_from == 2)


def part_f(checker: Checker, top_n: int, top_k: int) -> None:
    """Check the inequalities of the fallback with the 2002 count."""
    bad_count = 0
    for n in range(2, top_n + 1):
        inner = arb(4 * (n + 1)).log()
        ln_count = (3 * (n + 8) ** 2 * arb(2).log() + (n + 4) * arb(200).log()
                    + inner.log() + inner.log().log())
        bad_count += not bool(ln_count <= 3 * (n + 8) ** 2)
    checker.check(f"F 2002 count <= e^(3(n+8)^2), n = 2..{top_n}", bad_count == 0,
                  f"{bad_count} failed")
    bad = {"window": 0, "root": 0, "third": 0, "count": 0}
    for k in range(1, top_k + 1):
        beta = 4 * (k + 30) ** 2
        bad["window"] += not bool(
            arb(k).log() + 48 * (k + 1) + 3 * (k + 9) ** 2 <= beta)
        bad["root"] += not bool(arb(8).sqrt() * (k + 30) <= 88 * k)
        if k >= 2:
            bad["third"] += not third_condition(1704, k)
        bad["count"] += not scale_count(arb(beta), k)
    checker.check(f"F window bound and sqrt(8)(k+30) <= 88k, k = 1..{top_k}",
                  bad["window"] + bad["root"] == 0, str(bad))
    checker.check(f"F 150000/88 > 1704 > 1600 and 1704 > (5/2)/16; third condition"
                  f" 1704 k^3 >= 1000 (k+1) log2(2k+2), k = 2..{top_k}",
                  fmpq(150000, 88) > 1704 and 1704 > 1600
                  and 1704 * 16 > fmpq(5, 2) and bad["third"] == 0,
                  str(bad))
    checker.check(f"F count of scales with beta = 4(k+30)^2, k = 1..{top_k}",
                  bad["count"] == 0, str(bad))


def residue_map(x: int) -> int:
    """Return the control map: y -> 3y if 3 | y, 9 does not; 2y/3 if 9 | y; else y."""
    y = x + 1
    if y % 9 == 0:
        return 2 * y // 3 - 1
    if y % 3 == 0:
        return 3 * y - 1
    return x


def part_x(checker: Checker) -> None:
    """Check the three controls of the proof page."""
    xs = [2]
    for _ in range(CONTROL_STEPS):
        xs.append(residue_map(xs[-1]))
    ys = [x + 1 for x in xs]
    closed = all(ys[2 * j] == 3 << j for j in range(CONTROL_STEPS // 2 + 1)) and all(
        ys[2 * j + 1] == 9 << j for j in range(CONTROL_STEPS // 2))
    scores = [3 * v2(y) - 2 * t for t, y in enumerate(ys)]
    values = all(scores[2 * j] == -j for j in range(CONTROL_STEPS // 2 + 1)) and all(
        scores[2 * j + 1] == -j - 2 for j in range(CONTROL_STEPS // 2))
    # by the closed form every later score is below -(last even index), so a
    # time t of the computed range is pd when its score beats the rest of it
    horizon = CONTROL_STEPS - 2
    pd = [all(scores[t] >= scores[s] for s in range(t, CONTROL_STEPS + 1))
          for t in range(horizon)]
    parity = all(pd[t] == (t % 2 == 0) for t in range(horizon))
    j = CONTROL_STEPS // 2
    ratio = bool(arb(j) / log2(ys[2 * j]) > fmpq(99, 100))
    checker.check(f"X residue map: y_(2j) = 3 2^j, y_(2j+1) = 9 2^j, scores -j and -j-2,"
                  f" pd exactly at even times, a/h > 99/100 at j = {j}",
                  closed and values and parity and ratio,
                  f"closed {closed}, scores {values}, parity {parity}, ratio {ratio}")
    five = all(
        3 * ((5 * x + 1) // 2) + 1 == 5 * (3 * x + 1) // 2 if x & 1
        else 3 * (x // 2) + 1 == (3 * x + 1 + 1) // 2 for x in range(1, 10001))
    checker.check("X 5x+1: y = 3x+1 gives 5y/2 and (y+1)/2 (x = 1..10000), 5^3 > 2^5",
                  five and 5**3 > 2**5)
    minus = all(
        (3 * x - 1) // 2 - 1 == 3 * (x - 1) // 2 if x & 1
        else x // 2 - 1 == (x - 1 - 1) // 2 for x in range(1, 10001))
    cycle = (3 * 5 - 1) // 2 == 7 and (3 * 7 - 1) // 2 == 10 and 10 // 2 == 5
    checker.check("X 3x-1: y = x-1 gives 3y/2 and (y-1)/2 (x = 1..10000);"
                  " 5 -> 7 -> 10 -> 5 is a cycle", minus and cycle)


def main() -> int:
    """Run every check and return the exit status."""
    args = evidence_parser(__doc__.split("\n")[0]).parse_args()
    ctx.prec = 256
    checker = Checker()
    rng = random.Random(SEED)
    if args.quick:
        part_d(checker, rng, QUICK_SMALL, QUICK_RANDOM)
        part_s(checker, QUICK_K)
        part_f(checker, QUICK_N, QUICK_K)
    else:
        part_d(checker, rng, FULL_SMALL, FULL_RANDOM)
        part_s(checker, FULL_K)
        part_f(checker, FULL_N, FULL_K)
    part_x(checker)
    return checker.finish()


if __name__ == "__main__":
    sys.exit(main())
