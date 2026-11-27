"""Finite calibration of expanding readout and positive matrix estimates.

Run with uv run --no-sync python from the repository root. Quick mode has
the same coverage. This checks exact finite inequalities; the limiting
mean arguments are analytic, not consequences of these examples.
"""

from collections import defaultdict, deque
from fractions import Fraction as F
from pathlib import Path
from random import Random
import sys

from tools import Checker, evidence_parser

RADIX = Path(__file__).resolve().parents[2]/'L9490_base_six_cost_census/evidence'
sys.path.insert(0, str(RADIX))
from util.radix import product  # noqa: E402


def require(ok, message):
    if not ok:
        raise RuntimeError(message)


def digits(n):
    out = []
    while n:
        out.append(n % 6)
        n //= 6
    return out


def sequential_bounds():
    rr, cases = Random(37), 0
    for _ in range(12):
        dt = [[rr.randrange(4) for _ in range(6)] for _ in range(4)]
        lm = [[rr.randrange(2, 5) for _ in range(6)] for _ in range(4)]
        ws = [[rr.randrange(5) for _ in range(6)] for _ in range(4)]
        tau = [rr.randrange(1, 5) for _ in range(4)]
        lower = min(tau)
        upper = F(max(map(max, ws)), min(map(min, lm))-1)+max(tau)
        for n in range(1, 2049):
            q, x, p = 0, 0, 1
            for d in digits(n):
                x += p*ws[q][d]
                p *= lm[q][d]
                q = dt[q][d]
            h = x+p*tau[q]
            require(lower*p <= h <= upper*p, 'uniform expanding-register bounds')
            cases += 1
    return cases


def matrix_product(a, b):
    dim = len(a)
    return [[sum(a[i][k]*b[k][j] for k in range(dim)) for j in range(dim)]
            for i in range(dim)]


def read_product(word, mats):
    dim = len(mats[0])
    result = [[int(i == j) for j in range(dim)] for i in range(dim)]
    for letter in word:
        result = matrix_product(mats[letter], result)
    return result


def total(a):
    return sum(map(sum, a))


def positive_matrix_bounds():
    rr, cases = Random(43), 0
    for dim in (1, 2, 3):
        for _ in range(8):
            mats = [[[rr.randrange(1, 5) for _ in range(dim)] for _ in range(dim)]
                    for _ in range(6)]
            low = min(min(row) for m in mats for row in m)
            high = max(max(row) for m in mats for row in m)
            ratio = F(high, low)
            for _ in range(40):
                u = [rr.randrange(6) for _ in range(rr.randrange(9))]
                v = [rr.randrange(6) for _ in range(rr.randrange(9))]
                a, b = read_product(u, mats), read_product(v, mats)
                ab = read_product(u+v, mats)
                require(F(total(a)*total(b), dim)/ratio <= total(ab)
                        <= ratio*F(total(a)*total(b), dim), 'quasi-multiplicative norm')
                require(total(ab) >= dim**(len(u)+len(v)+1), 'positive integer growth')
                if u:
                    edit = u[:]
                    edit[rr.randrange(len(edit))] = rr.randrange(6)
                    aa = read_product(edit, mats)
                    require(F(total(a), 1)/ratio <= total(aa) <= ratio*total(a),
                            'single-letter logarithmic difference bound')
                cases += 1
    return cases


def halving_cone():
    states, edges, terms, _ = product([[0]*6], units=True)
    terminal = {s for s, _, strict in terms if not strict}
    pred = defaultdict(list)
    for s, t, *_ in edges:
        pred[t].append(s)
    good = set(terminal)
    todo = deque(terminal)
    while todo:
        for s in pred[todo.popleft()]:
            if s not in good:
                good.add(s)
                todo.append(s)
    used = [e for e in edges if e[0] in good and e[1] in good]
    for s, t, _, u, v in used:
        # The neutral triangular register (x,y,1) ->
        # (x+2*y+1,y+1,1) reads (length^2,length,1). The correlated cone
        # xs>=xt, ys>=yt>=0 is preserved on each halving edge: paired
        # digits add 2*(ys-yt) to the first difference; a source-only
        # digit adds 2*ys+1. A target-only digit is not productive.
        require(not (u == 6 and v != 6), 'halving has no target-only digit')
        u, v = (0 if u == 6 else u), (0 if v == 6 else v)
        ps, pt = -states[s][2], -states[t][2]
        require((u-v)+6*pt-ps == v and v >= 0, 'exact universal halving potential')
    require(all(states[s][2] == 0 for s in terminal), 'terminal carry')
    return len(good), len(used), len(terminal)


def literal_chains():
    cases = 0
    for r in range(1, 65):
        for z in (1, 7, 41, 110):
            n = 3*2**r*z-1
            for j in range(r):
                require(n == 3**(j+1)*2**(r-j)*z-1 and n > 1 and n & 1 and n % 3,
                        'one actual unit odd chain')
                n = (3*n+1)//2
            require(n == 3**(r+1)*z-1, 'chain endpoint')
            cases += 1
    return cases


def support_state_counterexample():
    # Same two-coordinate positive support; arbitrarily different projective
    # ratios defeat a uniform block estimate based on support alone.
    k, ell = 80, 8
    first = (2**k, 1)
    second = (1, 3**k)
    # A low block of ell zero letters uses diag(2,1).
    gain_first = F(2**ell*first[0]+first[1], sum(first))
    gain_second = F(2**ell*second[0]+second[1], sum(second))
    require(gain_first > 2**(ell-1) and gain_second < 2,
            'same support does not give uniformly comparable block gains')
    ratio = F(2*(2**k+3**k), (2**k+1)*(3**k+1))
    require(ratio < F(1, 2**(k-2)), 'no uniform quasi-multiplicative lower bound')
    def diagonal(n):
        word = digits(n)
        even = sum(d % 2 == 0 for d in word)
        odd = len(word)-even
        return 2**even+3**odd
    require(diagonal(5) == 4 and diagonal(8) == 5, 'diagonal repair fails a literal odd edge')
    return True


def main():
    evidence_parser(__doc__).parse_args()
    cc = Checker()
    cc.check('24576 exact expanding-register product bounds', sequential_bounds() == 24576)
    cc.check('960 positive-matrix norm and letter-replacement tests', positive_matrix_bounds() == 960)
    cc.check('all-input numerical halving cone: 7 states, 36 edges, 2 terminals',
             halving_cone() == (7, 36, 2))
    cc.check('proper neutral-register halving control still fails an odd edge',
             len(digits(5))**2-len(digits(8))**2 == -3)
    cc.check('256 literal unit odd chains', literal_chains() == 256)
    cc.check('a finite support state does not control an unbounded register ratio',
             support_state_counterexample())
    return cc.finish()


if __name__ == '__main__':
    raise SystemExit(main())
