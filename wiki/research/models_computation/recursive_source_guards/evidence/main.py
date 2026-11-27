"""Finite exact evidence for recursive source guards and conditional cut decisions.

Run from the repository root with uv run --no-sync python and this path.
Reads only the retained assets. An unresolved positive orbit, a negative
cut or a different positive cycle is undecided, never an absence result.
Also checks complete retained relative graphs, literal return families and
the fixed-source fractional-exit refutation, using only exact arithmetic.
The owning index specifies input domains and the limits of each finite panel.
"""

import json
from fractions import Fraction as F
from pathlib import Path

from tools import Checker, evidence_parser
from util.burst_switch import run as burst_switch_checks
from util.coverage import run as coverage_checks
from util.guard_returns import run as guard_return_checks
from util.pair_terminal import run as pair_terminal_checks
from util.reentry_guards import run as reentry_guard_checks
from util.terminal_macros import run as terminal_macro_checks
from util.window import run as window_checks
from util.steering_evidence import run as steering_checks

CHECKER = Checker(quiet=True)
ASSETS = Path(__file__).parent/'assets'


def check(ok, name):
    if not CHECKER.check(name, bool(ok)):
        raise RuntimeError(name)


def step(x):
    return (3*x+1)//2 if x % 2 else x//2


def orbit(x, length):
    word = ''
    values = [x]
    for _ in range(length):
        word += 'O' if x % 2 else 'E'
        x = step(x)
        values.append(x)
    return word, values


def affine(w):
    q = B = 0
    for i, ch in enumerate(w):
        if ch == 'O':
            B = 3*B+2**i
            q += 1
        elif ch != 'E':
            raise ValueError('word must use E and O')
    return q, len(w), B


def coefficients(w, u):
    q, t, B = affine(w)
    delta, beta = F(3**q, 2**t), F(B, 2**t)
    for ch in u:
        if ch == 'E':
            delta *= 2
            beta *= 2
        else:
            delta *= F(2, 3)
            beta = (2*beta-1)/3
    return delta, beta


def positive_index(limit, orbit_cap):
    index = {}
    for m in range(1, limit+1):
        x, k, r, word = m, 0, 0, ''
        seen = set()
        while x not in seen:
            if r >= orbit_cap:
                return None
            seen.add(x)
            slope = F(3**k, 2**r)
            if x not in index or index[x][0] < slope:
                index[x] = (slope, m, word)
            word += 'O' if x % 2 else 'E'
            k += x % 2
            r += 1
            x = step(x)
        if x not in (1, 2):
            return None
    return index


def decide(w, a, orbit_cap=10000):
    """Return a guarded pair, absence at all inverse clocks, or undecided.

    The cut tree itself is finite and uncapped. Callers must choose modest
    word lengths; this helper makes no complexity or global coverage claim.
    """
    if not isinstance(a, int) or a < 0:
        raise ValueError('anchor must be a nonnegative integer')
    q, t, B = affine(w)
    if 3**q < 2**t:
        return {'status': 'found', 'inverse': ''}
    rows = [(3**q*a+B, 0, '')]
    p3 = [3**i for i in range(q+1)]
    for r in range(1, t+1):
        den = 2**(t-r)
        following = []
        for num, k, path in rows:
            children = [(num, k, path+'E')]
            if (num-den) % 3 == 0:
                children.append(((num-den)//3, k+1, path+'O'))
            for x, kk, pp in children:
                if kk > q or p3[q-kk] < den or (p3[q-kk] == den and x < den*a):
                    return {'status': 'found', 'inverse': pp}
                following.append((x, kk, pp))
        rows = following
    if any(x < 0 for x, _, _ in rows):
        return {'status': 'undecided', 'reason': 'negative cut'}
    limit = (a*3**q+B-1)//3**q
    index = positive_index(limit, orbit_cap)
    if index is None:
        return {'status': 'undecided', 'reason': 'positive endpoint orbit not resolved'}
    for x, k, path in rows:
        if x and x in index and index[x][0] > p3[q-k]:
            return {'status': 'found', 'inverse': path+index[x][2][::-1]}
    return {'status': 'absent_all_clocks'}


def merger(n, m, w, u):
    nw, nx = orbit(n, len(w))
    mw, mx = orbit(m, len(u))
    check(nw == w and mw == u[::-1], 'literal forward words')
    check(nx[-1] == mx[-1] and 0 < m < n, 'positive smaller merger')
    x = nx[-1]
    inverse = [x]
    for ch in u:
        if ch == 'E':
            x *= 2
        else:
            check(x % 3 == 2, 'literal inverse odd guard')
            x = (2*x-1)//3
        check(x > 0, 'positive inverse node')
        inverse.append(x)
    check(x == m, 'literal inverse endpoint')
    return inverse


def instantiate(w, u, a):
    q, t, B = affine(w)
    delta, beta = coefficients(w, u)
    check(delta < 1 or (delta == 1 and beta < 0), 'asymptotic contraction')
    x = F(3**q*a+B, 2**t)
    for ch in u:
        x = 2*x if ch == 'E' else (2*x-1)/3
        check(x.denominator % 3 != 0, 'anchor inverse integrality')
    binary = 2**t
    residue = -B*pow(3**q, -1, binary) % binary
    ternary = 3**max(0, u.count('O')-q)
    n = residue+binary*((a-residue)*pow(binary, -1, ternary) % ternary)
    modulus = binary*ternary
    threshold = max(F(0), -beta/delta)
    if delta < 1:
        threshold = max(threshold, beta/(1-delta))
    if n <= threshold:
        n += modulus*((threshold-n)//modulus+1)
    for z in range(3):
        N = n+z*modulus
        m = delta*N+beta
        check(m.denominator == 1, 'CRT endpoint is integral')
        merger(int(N), int(m), w, u)


def first_one(x):
    for r in range(1000):
        if x == 1:
            return r
        x = step(x)
    raise RuntimeError('declared finite stopping-time witness not resolved')


def canonical_rank(x):
    while x % 2 == 0:
        x //= 2
    rank = x+1
    while rank % 3 == 0:
        rank = rank//3*2
    return rank


def critical_compiler():
    for H in range(1, 33):
        for K in (1, 2, 3, 7, 31):
            n = 2**(3*H+3)*K-5
            Z = 3**(2*H+2)*K-5
            X = 2**H*(Z+5)-1
            m = (3*n+11)//4
            w, nx = orbit(n, 3*H+3)
            u, mx = orbit(m, 2*H+1)
            check(w == 'OOE'*(H+1) and nx[-1] == Z, 'literal compiler packet')
            check(u == 'O'*(2*H+1) and mx[-1] == X, 'literal compiler companion')
            check(0 < m < n and m == F(3*n+11, 4), 'positive-carry value payment')
            if n % 3 == 0:
                check(canonical_rank(m) < F(2, 3)*canonical_rank(n),
                      'compiler rank payment under original 3-divisibility')
            h, c = H, F(5*2**H-1)
            for _ in range(H):
                for g in (2, 1):
                    hh = h+1-g
                    cc = (2*c+F(2)**hh-1)/3
                    check(cc.denominator == 1, 'integral critical carry transition')
                    h, c = hh, cc
            check((h, c) == (0, 4), 'critical tail reaches its paying phase')
    seed = json.loads((ASSETS/'critical_seed.json').read_text())
    w, u = seed['forward'], seed['companion']
    check((len(w), len(u), w.count('O'), u.count('O')) == (59, 57, 40, 39),
          'one-EOE seed clocks and counts')
    check('EE' not in w and sum(w[i:i+3] == 'EOE' for i in range(len(w)-2)) == 1,
          'exactly one EOE exit')
    q = 0
    for t, ch in enumerate(w, 1):
        q += ch == 'O'
        check(3**q > 2**t, 'one-EOE word has expanding prefixes')
    for z in (0, 1, 2, 1000):
        n = seed['n']+2**59*z
        m = (3*n+11)//4
        merger(n, m, w, u[::-1])
        nw, nx = orbit(n, len(w))
        mw, mx = orbit(m, len(u))
        check(nx[-1] == mx[-1] == seed['meeting']+3**40*z, 'exact seed lift')
        H = seed['H']
        Z, X = nx[3*H+3], mx[2*H+1]
        check(X == 2**H*(Z+5)-1, 'actual head supplies the critical seed')
        hw, hu = w[3*H+3:], u[2*H+1:]
        check(len(hu)-len(hw) == H and hw.count('O') == hu.count('O'),
              'head clocks and common odd count')
        if z == 0:
            check((canonical_rank(n), canonical_rank(m)) ==
                  (92488258097192048, 104049290359341056), 'base source is not rank-paying')
        if z == 2:
            check(n == 1361020085325529083 and n % 3 == 0, 'same canonical paying original')
            check(canonical_rank(m) == 680510042662764544 < canonical_rank(n),
                  'retained canonical rank payment')
            check(all(canonical_rank(x) >= canonical_rank(n) for x in nx),
                  'no earlier original rank decrease through the meeting')
    print('160 compiler parameter pairs and four literal lifts of the one-EOE seed')


def main():
    parser = evidence_parser(__doc__, quick=False)
    selection = parser.add_mutually_exclusive_group()
    selection.add_argument('--steering-only', action='store_true',
                           help='check finite corridors, terminal clauses and native obstructions')
    selection.add_argument('--pair-terminal-only', action='store_true',
                           help='check only the scaled-pair and terminal-switch module')
    selection.add_argument('--terminal-macros-only', action='store_true',
                           help='check only variable terminal guards and signed forward macros')
    selection.add_argument('--window-only', action='store_true',
                           help='check only terminal windows and periodic return certificates')
    args = parser.parse_args()
    if args.steering_only:
        return steering_checks()
    if args.window_only:
        return window_checks()
    if not args.pair_terminal_only:
        terminal_macro_checks(check)
    if args.terminal_macros_only:
        return CHECKER.finish()
    pair_terminal_checks(check)
    if args.pair_terminal_only:
        return CHECKER.finish()
    check(steering_checks() == 0, "finite corridors and native obstructions")
    guard_return_checks(check)
    reentry_guard_checks(check)
    critical_compiler()
    inputs = json.loads((ASSETS/'residual_words.json').read_text())
    check(len(inputs) == 28 and sum(r['l'] == 3 for r in inputs) == 12,
          'declared residual input panel')
    for row in inputs:
        w = row['word']
        q, t, B = affine(w)
        residue = -B*pow(3**q, -1, 2**t) % 2**t
        check(residue == row['binary_residue'], 'retained binary residue recomputed')
        for a in (0, 3, 9, 27, 81):
            result = decide(w, a)
            expected = a in ((27, 81) if row['l'] == 3 else (81,))
            check(result['status'] == ('found' if expected else 'absent_all_clocks'),
                  'finite anchor classification with complete cut resolution')
            if expected:
                instantiate(w, result['inverse'], a)
    # A resource boundary is explicit undecided, not a successful or absent pair.
    check(decide(inputs[0]['word'], 81, orbit_cap=0)['status'] == 'undecided',
          'unresolved positive orbit cannot produce an absence answer')
    w, u = 'OOEOOE', 'EOEEOOOEOOOO'
    check(w.count('O') == 4 and u.count('O') == 8, 'counterexample odd counts')
    for z in range(1000):
        n, m = 1275+5184*z, 1007+4096*z
        merger(n, m, w, u)
        check(m == F(64*n-33, 81), 'counterexample affine family')
    inverse = merger(11643, 9199, w, u)
    check(inverse[0] == 14737 and 11643 not in inverse, 'post-cut non-retracing witness')
    n = 711675
    companions = [n-2, (n-5)//2, (n-9)//2, (n-15)//2]
    times = [first_one(x) for x in [n]+companions]
    check(times == [99, 118, 109, 109, 109], 'four-companion stopping times')
    check((times[0]-times[1]) % 2 != 0, 'same-clock companion excluded')
    check(all((times[0]-t) % 2 != 1 for t in times[2:]), 'offset-one companions excluded')
    nw, nx = orbit(267, 8)
    check(nw == 'OOEOEEOE' and nx[5] == 226 and nx[-1] == 85,
          'literal blocked-head witness')
    check((85-1)//2 == 42 and 42 % 3 == 0, 'half companion cannot use an odd inverse')
    certificates = json.loads((ASSETS/'fractional_witnesses.json').read_text())
    check(len(certificates) == 4, 'four retained fractional witnesses')
    meetings = {}
    for row in certificates:
        w, u = row['forward'], row['inverse']
        merger(row['n'], row['m'], w, u)
        check(coefficients(w, u) == (F(row['delta']), F(row['beta'])),
              'retained fractional affine map')
        while w and u and w[-1] == u[0]:
            w, u = w[:-1], u[1:]
        merger(row['n'], row['m'], w, u)
        meetings[row['n']] = w
    check(meetings[297688059] == meetings[1654873083] == 'OOEOOEOOEOEOOEO',
          'two genuinely later meetings survive trimming')
    check(meetings[2295062523] == meetings[5935815675] == 'OOEO',
          'two nominally later meetings retract to an earlier prefix')
    print('140 complete anchor decisions, 1000 affine examples, exact failed heads and four trimmed certificates')
    burst_switch_checks(check)
    check(coverage_checks("obstructions") == 0, "complete changed-companion counterexamples")
    check(window_checks() == 0, "terminal windows and periodic returns")
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
