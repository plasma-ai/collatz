"""Exact tests of quarter-horizon adaptive revelation, with original starts.

From the repository root:
uv run --no-sync python -O wiki/research/spine_potential/adjacent_pair_trace/arithmetic_correction/adaptive_revelation/evidence/main.py

Full mode reruns the existing guarded 2^27 census from its retained C source,
compares its complete rows, and checks the new cuts and reference masses.
Quick mode replays the retained 115 rows but omits census completeness.
Both modes check unequal-cut identities, fair stopping versus actual selection,
zero revelation, first-descent killing, the 27/31 enclosure, and both controls.
All decisive arithmetic is integral or rational. Dependencies: standard library,
tools harness, and (full mode) cc with __uint128_t. Runtime normally seconds to
a minute. Compiler products stay in ignored output/. Infinite decay and the
supplier equivalence are analytic arguments, not conclusions of a finite test.
"""

from collections import Counter
from fractions import Fraction as F
from pathlib import Path
import shutil
import subprocess
import sys

from tools import Checker, evidence_parser
from util.model import cut, fair_cut_mean, reference, trajectory, word_bounds

HERE = Path(__file__).resolve().parent
INHERITED = HERE.parent.parent / "evidence" / "literal_survival"


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def identity_case(N, t, H, multiplier=3, offset=1):
    initial = F(0)
    adaptive = F(0)
    fair_stopped = F(0)
    prefix = F(0)
    tail = F(0)
    survivors = 0
    cuts = []
    for m in range(N + 1, 2 * N + 1):
        xs, tau = trajectory(m, H, multiplier, offset)
        if tau <= t:
            continue
        j = cut(xs, t, H)
        q = t + j
        cuts.append((m, j, xs[q], tau > q))
        initial += reference(F(xs[t]), m, H - t, multiplier, offset)
        fair_stopped += fair_cut_mean(F(xs[t]), m, H - t, (H - t) // 4,
                                      multiplier, offset)
        if tau > q:
            adaptive += reference(F(xs[q]), m, H - q, multiplier, offset)
        survivors += tau > H
        for u in range(t, min(tau, H)):
            x = xs[u]
            advantage = (
                reference(F(multiplier * x + offset, 2), m, H - u - 1,
                          multiplier, offset)
                - reference(F(x, 2), m, H - u - 1, multiplier, offset)
            )
            require(0 <= advantage <= 1, "ordered live branch advantage")
            delta = (F(x & 1) - F(1, 2)) * advantage
            if u < q:
                prefix += delta
            else:
                tail += delta
    require(adaptive - initial == prefix, "selected prefix telescope")
    require(survivors - adaptive == tail, "selected tail telescope")
    require(fair_stopped == initial, "fair stopping preserves original mean")
    reference.cache_clear()
    return survivors, initial, adaptive, prefix, tail, cuts


def census(check, quick):
    retained = (INHERITED / "assets" / "survivors231.txt").read_text()
    if quick:
        print("QUICK: retained rows replayed; complete annular census omitted.")
    else:
        compiler = shutil.which("cc")
        require(compiler is not None, "full census needs cc with __uint128_t")
        output = HERE / "output"
        output.mkdir(exist_ok=True)
        executable = output / "census"
        subprocess.run([compiler, "-O3", "-std=c11",
                        str(INHERITED / "assets" / "census.c"),
                        "-o", str(executable)], check=True)
        fresh = subprocess.run([str(executable)], check=True, text=True,
                               capture_output=True).stdout
        check.check("complete original 115/57 census", fresh == retained)

    rows = []
    total_rows = []
    for line in retained.splitlines():
        fields = line.split()
        if fields[0] == "T":
            total_rows.append(fields)
            continue
        require(len(fields) == 4 and fields[0] == "S", "census row schema")
        m, at231, flag = map(int, fields[1:])
        require(2**27 < m <= 2**28 and flag in (0, 1), "original census domain")
        xs, tau = trajectory(m, 259)
        require(tau > 231 and xs[231] == at231, "original alive height at 231")
        require(int(tau > 259) == flag, "original terminal survival flag")
        rows.append((m, xs, tau))
    require(total_rows == [["T", "115", "57"]], "one census total row")
    require(len(rows) == len({row[0] for row in rows}) == 115, "distinct starts")

    initial_lo = initial_hi = lo = hi = F(0)
    classes = Counter()
    for m, xs, tau in rows:
        a, b = word_bounds(xs[231], m, 28)
        require(a == b, "each inherited reference enclosure is exact")
        initial_lo += a
        initial_hi += b
        j = cut(xs, 231, 259)
        alive = tau > 231 + j
        classes[(j, alive)] += 1
        if alive:
            a, b = word_bounds(xs[231 + j], m, 28 - j)
            require(a == b, "each adaptive reference enclosure is exact")
            lo += a
            hi += b
    check.check("original and adaptive exact reference masses",
                initial_lo == initial_hi == F(1645913899, 33554432)
                and lo == hi == F(6906937107, 134217728))
    check.check("all selected classes and killed cuts retained",
                classes == {(1, True): 47, (1, False): 5, (2, True): 24,
                            (2, False): 4, (4, True): 9, (5, True): 4,
                            (7, True): 22})
    check.check("adaptive defect and constant-three finite test",
                sum(tau > 259 for _, _, tau in rows) == 57
                and 57 - lo == F(743473389, 134217728)
                and (57 - lo)**2 <= 9 * lo)
    print("115/57 adaptive mass:", lo, "; cut classes:", sorted(classes.items()))


def main():
    args = evidence_parser("Verify adaptive reference finite tests.").parse_args()
    check = Checker()
    cases = [
        ((16, 6, 9), (2, F(3, 2), F(3, 2), F(0), F(1, 2))),
        ((16, 6, 17), (2, F(79, 128), F(237, 256), F(79, 256), F(275, 256))),
        ((16, 6, 22), (2, F(6841, 16384), F(5199, 8192),
                       F(3557, 16384), F(11185, 8192))),
        ((2, 3, 7), (0, F(1, 4), F(0), -F(1, 4), F(0))),
        ((4, 4, 14, 3, -1), (1, F(49, 512), F(19, 256),
                             -F(11, 512), F(237, 256))),
        ((8, 5, 14, 5, 1), (2, F(203, 128), F(375, 256),
                            -F(31, 256), F(137, 256))),
    ]
    for inputs, expected in cases:
        result = identity_case(*inputs)
        check.check(f"exact asynchronous identity and fair comparison {inputs}",
                    result[:5] == expected)
        if inputs == (16, 6, 22):
            check.check("unequal cuts have their own heights and horizons",
                        result[5] == [(27, 4, 182, True), (31, 2, 91, True)])
        if inputs == (2, 3, 7):
            check.check("first descent at the cut contributes zero",
                        result[5] == [(3, 1, 2, False)])
    xs, tau = trajectory(7, 14)
    check.check("actual killing survives a later return above threshold",
                tau == 7 and xs[8] == 8 and identity_case(4, 6, 14)[0] == 0)

    enclosure_cases = 0
    for multiplier, offset in ((3, 1), (3, -1), (5, 1)):
        for m in (3, 5, 13, 27):
            for x in (m, (3 * m) // 2, 4 * m):
                for length in range(8):
                    lower, upper = word_bounds(x, m, length, multiplier, offset)
                    exact = reference(F(x), m, length, multiplier, offset)
                    require(lower <= exact <= upper, "word enclosure versus exact branches")
                    enclosure_cases += 1
    check.check("enclosures compared with exact rational branches on the full grid",
                enclosure_cases == 288)
    reference.cache_clear()

    lo = hi = F(0)
    cuts = []
    terminal = 0
    for m in range(17, 33):
        xs, tau = trajectory(m, 80)
        terminal += tau > 55
        if tau <= 6:
            continue
        j = cut(xs, 6, 55)
        cuts.append((m, j, xs[6 + j], tau))
        require(tau > 6 + j, "named small-window retained cut")
        lower, upper = word_bounds(xs[6 + j], m, 49 - j)
        lo += lower
        hi += upper
    check.check("27/31 cuts, first descents, and terminal count",
                cuts == [(27, 5, 91, 59), (31, 2, 91, 56)] and terminal == 2)
    check.check("adaptive reference enclosure at H=55",
                lo == F(3119424725415, 70368744177664)
                and hi == F(3604559451585, 70368744177664))
    check.check("17/2 still fails with original count normalization",
                2 > hi and (2 - hi)**2 > F(17, 2)**2 * hi)
    check.check("equivalent original-weight obstruction",
                (F(2, 16) - hi / 16)**2 > F(17, 8)**2 * (hi / 16))
    print("27/31 adaptive mass enclosure:", lo, hi)

    census(check, args.quick)
    check.check("strict analytic decay margins",
                3**5 < 2**8 and 3**11 * 193**16 < 2**139)
    minus, _ = trajectory(5, 40, 3, -1)
    five, _ = trajectory(13, 40, 5, 1)
    check.check("both exact periodic controls and retained cuts",
                minus[:4] == [5, 7, 10, 5]
                and all(minus[i] == minus[i % 3] for i in range(41))
                and cut(minus, 4, 40) == 2 and minus[6] == 5
                and five[:8] == [13, 33, 83, 208, 104, 52, 26, 13]
                and all(five[i] == five[i % 7] for i in range(41))
                and cut(five, 5, 40) == 1 and five[6] == 26)
    check.check("5x+1 inverse fourth-root moment has strict contraction",
                F(6, 5)**4 > 2 and F(4, 5)**4 > F(2, 5))
    return check.finish()


if __name__ == "__main__":
    sys.exit(main())
