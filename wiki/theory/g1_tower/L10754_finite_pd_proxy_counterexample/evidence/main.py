"""Replay the two finite-pd proxy counterexamples using exact arithmetic.

Input: seed 63728127, n=5 and 6. No external data, scratch imports or cached
results. Dependency: repository tools. Runtime: less than a second.
Run from the repository root:
uv run --no-sync python -O wiki/theory/g1_tower/L10754_finite_pd_proxy_counterexample/evidence/main.py
"""
from fractions import Fraction as F
from pathlib import Path
import json
import sys

HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p/'pyproject.toml').is_file())
sys.path.insert(0, str(ROOT))
from tools import Checker, evidence_parser

CHECKER = Checker(quiet=True)


def require(condition, message):
    if not CHECKER.check(message, bool(condition)):
        raise ArithmeticError(message)


def v2(x):
    return (x & -x).bit_length()-1


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    seed = 63728127
    x, m, even_count = seed, 0, 0
    states, odd_times = [], []
    f, clock = [0]*15, [0]*15
    while m < 14:
        states.append(x)
        if x % 2:
            odd_times.append(len(states)-1)
            clock[m] = even_count
            m += 1
            x = (3*x+1)//2
        else:
            f[m] += 1 << even_count
            even_count += 1
            x //= 2
    rows = []
    for n, expected_L, selected_expected, basis, expected_square in [
        (5, 11, [2, 3, 4, 5], [(-2, 0), (19683, 512)], 3**18),
        (6, 13, [3, 4, 5], [(-8, 0), (-19683, -512)], 3**17),
    ]:
        N, L = 2*n, odd_times[2*n]
        require(L == expected_L, 'exact odd cut time')
        depths = [v2(y+1) for y in states[:L+1]]
        scores = [3*d-2*t for t, d in enumerate(depths)]
        pd = [t for t in range(L+1) if scores[t] == max(scores[t:])]
        selected = [t for t in pd if L//4 <= t <= L//2]
        require(selected == selected_expected, 'finite present-dominated times')
        require(min(depths[t] for t in selected) == 4, 'required depth')
        require(3**N > 2**L, 'density condition')
        require(f[:N] == [int(j == 9) for j in range(N)], 'whole source prefix')
        require(clock[0] == 0, 'initial even price')
        partial, value = [], F(0)
        for j in range(N):
            value += f[j]*F(2, 3)**j
            partial.append(value)
        S = sum(abs(f[j])*F(2, 3)**j for j in range(N))
        require(S == F(512, 19683) and S <= 100*N, 'source mass condition')
        D11, D12, D22 = N, sum(partial), sum(z*z for z in partial)
        det = D11*D22-D12*D12
        require(det > 0, 'positive quotient metric')
        Q = ((D22/det, -D12/det), (-D12/det, D11/det))
        def inner(u, v):
            return sum(u[i]*Q[i][j]*v[j] for i in range(2) for j in range(2))
        u, v = basis
        require(abs(u[0]*v[1]-u[1]*v[0]) == 2**N, 'complete lattice index')
        for z in basis:
            require(((seed+1)*z[0]+z[1]) % (1 << N) == 0, 'original bank congruence')
        require(inner(u, v) == 0, 'orthogonal full basis')
        require(inner(u, u) < inner(v, v), 'successive order')
        require((seed+1)*u[0]+u[1] != 0, 'shortest direction is an actual-bank nonroot')
        square = inner(v, v)
        require(square == expected_square, 'exact second minimum')
        base = 3**n*2**clock[0]
        require(square**5 > base**10*2**(4*n), 'paid rate exceeds two fifths')
        require(all(f[j] == 0 for j in range(1, n+1)), 'zero first Hankel row')
        rows.append(dict(n=n, L=L, selected=selected, depths=[depths[t] for t in selected],
                         S=str(S), second_square=str(square), normal=False))
    output = HERE/'output'
    output.mkdir(exist_ok=True)
    (output/'counterexamples.json').write_text(json.dumps(rows, indent=2)+'\n')
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
