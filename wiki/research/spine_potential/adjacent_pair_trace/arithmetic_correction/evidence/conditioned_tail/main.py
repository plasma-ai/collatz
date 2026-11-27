"""Exact finite tests for conditional binary projections and a survivor model.

Embedded annuli and horizons; integer and rational arithmetic only. The full
check compiles the retained C census with a local cc supporting __uint128_t.
The census checks overflow before every odd step. Disposable compiler output
goes to output/ beside this file, or to --work-dir. No cached result is read.
The identities have written proofs; these finite checks prove no uniform
survivor estimate. Run with uv run --no-sync python -O from the repository root.
"""

from collections import Counter
from fractions import Fraction
from pathlib import Path
import shutil
import subprocess

from tools import Checker, evidence_parser


def admissible(t, odds, annulus):
    power = annulus.bit_length()-1
    if annulus != 2**power:
        raise ValueError("dyadic annulus required")
    return t == 0 or (3*annulus+1)**odds > 2**(t+power*odds)


def residues(horizon, annulus):
    """Enumerate whole admissible words and their positive affine residues."""
    frontier = [(0, 1, 0, 0)]
    for t in range(horizon):
        new = []
        for old_residue, power, intercept, odds in frontier:
            for bit in (0, 1):
                next_odds = odds+bit
                if not admissible(t+1, next_odds, annulus):
                    continue
                next_power = power*(3 if bit else 1)
                next_intercept = 3*intercept+2**t if bit else intercept
                residue = -next_intercept*pow(next_power, -1, 2**(t+1)) % 2**(t+1)
                endpoint = (power*old_residue+intercept)//2**t
                lift_bit = (bit-endpoint) % 2
                if residue != old_residue+lift_bit*2**t:
                    raise ValueError("literal binary-lift transport disagrees with affine residue")
                new.append((residue, next_power, next_intercept, next_odds))
        frontier = new
    return {row[0] for row in frontier}


def conditioned(horizon, annulus):
    """Suffix DP conditioned on each actual plus/minus integer prefix."""
    rows = [None]*(horizon+1)
    rows[horizon] = [int(admissible(horizon, a, annulus))
                     for a in range(horizon+1)]
    for t in range(horizon-1, -1, -1):
        rows[t] = [(rows[t+1][a]+rows[t+1][a+1])
                   if admissible(t, a, annulus) else 0 for a in range(t+1)]
    answers = []
    for sign in (1, -1):
        out = [Fraction(0) for _ in range(horizon+1)]
        for start in range(annulus+1, 2*annulus+1):
            x, odds, active = start, 0, True
            for t in range(horizon+1):
                if active:
                    out[t] += Fraction(rows[t][odds], 2**(horizon-t))
                if t < horizon:
                    odds += x & 1
                    x = (3*x+sign)//2 if x & 1 else x//2
                    active = active and admissible(t+1, odds, annulus)
        answers.append(out)
    return answers


def projection_checks(check):
    for annulus in (4, 16):
        for horizon in (12, 16, 20):
            rset = residues(horizon, annulus)
            values, signed, weights = [], [], []
            for depth in range(horizon+1):
                modulus = 2**depth
                g = Counter(m % modulus for m in range(annulus+1, 2*annulus+1))
                s = Counter(r % modulus for r in rset)
                s.subtract(Counter(-r % modulus for r in rset))
                raw = sum(value*g[r] for r, value in s.items())
                values.append(Fraction(raw, 2**(horizon-depth)))
                signed.append(s)
                weights.append(g)
            plus, minus = conditioned(horizon, annulus)
            check.check(f"independent projection DP N={annulus} H={horizon}",
                        values == [a-b for a, b in zip(plus, minus)])
            for depth in range(horizon):
                modulus = 2**depth
                s, g = signed[depth+1], weights[depth+1]
                parents = {r % modulus for r in g}
                raw = sum((s[r]-s[r+modulus])*(g[r]-g[r+modulus])
                          for r in parents)
                check.check(f"binary transport N={annulus} H={horizon} j={depth}",
                            values[depth+1]-values[depth]
                            == Fraction(raw, 2**(horizon-depth)))
            if annulus == 4 and horizon == 16:
                check.check("positive then negative depth increments",
                            values[2] == 0 and values[3] == Fraction(2037, 8192)
                            and values[4] == 0 and values[-1] == -1)
                check.check("negative control full-depth census", len(rset) == 3815
                            and plus[-1] == 0 and minus[-1] == 1)
            if annulus == 16 and horizon == 12:
                check.check("signed depth overshoot",
                            values[9:13] == [Fraction(1, 2), Fraction(5, 4),
                                             Fraction(3, 2), Fraction(1)])

    plus, minus = conditioned(60, 16)
    check.check("majorant rises after actual descents",
                plus[56] == Fraction(15, 16) and plus[58] == Fraction(3, 2)
                and plus[60] == 2 and minus[60] == 1)
    for start, expected in ((27, (59, 65)), (31, (56, 62))):
        x, odds, descent, rejection = start, 0, None, None
        for t in range(1, 101):
            odds += x & 1
            x = (3*x+1)//2 if x & 1 else x//2
            if x < start and descent is None:
                descent = t
            if not admissible(t, odds, 16):
                rejection = t
                break
        check.check(f"descent versus majorant rejection {start}",
                    (descent, rejection) == expected)
    plus80, minus80 = conditioned(80, 16)
    check.check("later exact majorant count", plus80[-1] == 0 and minus80[-1] == 1)


def model_probabilities(horizon):
    counts, probabilities = {0: 1}, [Fraction(1)]
    for t in range(1, horizon+1):
        new = {}
        for odds, count in counts.items():
            for bit in (0, 1):
                if 3**(odds+bit) > 2**t:
                    new[odds+bit] = new.get(odds+bit, 0)+count
        counts = new
        probabilities.append(Fraction(sum(counts.values()), 2**t))
    return probabilities


def literal_height_checks(check):
    """The complete affine intercept gives an exact positive survival ceiling."""
    for start in range(17, 33):
        x, power, two, intercept = start, 1, 1, 0
        ceiling, surviving = None, True
        first_drop = None
        for t in range(1, 81):
            odd = x & 1
            if odd:
                power *= 3
                intercept = 3*intercept+two
            two *= 2
            x = (3*x+1)//2 if odd else x//2
            if power < two:
                bound = intercept//(two-power)
                ceiling = bound if ceiling is None else min(ceiling, bound)
            surviving = surviving and x >= start
            check.check(f"literal ceiling {start} at {t}",
                        (ceiling is None or start <= ceiling) == surviving
                        and two*x == power*start+intercept)
            if not surviving and first_drop is None:
                first_drop = (t, ceiling)
        if start in (27, 31):
            check.check(f"ceiling detects first descent {start}",
                        first_drop[0] == (59 if start == 27 else 56)
                        and first_drop[1] < start)
            print("Exact positive ceiling at first descent:", start, first_drop)

    x, power, two, intercept, floor = 5, 1, 1, 0, 1
    for t in range(1, 81):
        odd = x & 1
        if odd:
            power *= 3
            intercept = 3*intercept+two
        two *= 2
        x = (3*x-1)//2 if odd else x//2
        check.check(f"negative control has expanding prefixes {t}", power > two)
        if power <= two:
            raise ValueError("negative control unexpectedly has a contracting prefix")
        gap = power-two
        floor = max(floor, (intercept+gap-1)//gap)
        check.check(f"negative control lower cutoff {t}",
                    floor <= 5 and x >= 5 and two*x == 5*power-intercept)


def survivor_check(check, work_dir):
    compiler = shutil.which("cc")
    if compiler is None:
        raise RuntimeError("a local C compiler named cc with __uint128_t is required")
    work_dir.mkdir(parents=True, exist_ok=True)
    source = Path(__file__).resolve().parent / "assets" / "survivor_count.c"
    binary = work_dir.resolve() / "survivor_count"
    subprocess.run([compiler, "-O3", "-std=c11", "-Wall", "-Wextra", "-Werror",
                    str(source), "-o", str(binary)], check=True, timeout=30)
    result = subprocess.run([str(binary)], check=True, capture_output=True,
                            text=True, timeout=120)
    counts = tuple(map(int, result.stdout.split()))
    check.check("actual survivor counts N=2^27", counts == (2**27, 115, 57))
    probabilities = model_probabilities(259)
    mean = 115*probabilities[259]/probabilities[231]
    check.check("coefficient three fails at original horizon 231",
                57 > mean and (57-mean)**2 > 9*mean)
    print("Exact survivors: N=134217728, S(231)=115, S(259)=57.")
    print("The model bound with C=3 fails; larger C and other models remain open.")


def main():
    parser = evidence_parser(__doc__, quick=False)
    parser.add_argument("--work-dir", type=Path,
                        default=Path(__file__).resolve().parent / "output")
    args = parser.parse_args()
    check = Checker(quiet=True)
    projection_checks(check)
    literal_height_checks(check)
    survivor_check(check, args.work_dir)
    print("The original positive survivor estimate remains open.")
    return check.finish()


if __name__ == "__main__":
    raise SystemExit(main())
