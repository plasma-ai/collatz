"""Exact finite checks of the fair-pair absorption formulas.

Checks d=-24,...,24 and I=-256,...,256, plus the declared large-valuation
fixtures, under both signs. Tests literal endpoint transitions, the clock
Poisson equation, absorbing words for the stated subgrid, and rational drift
constants. Integer/rational arithmetic only; Python -O does not remove checks.
Run from the repository root with uv run --no-sync python and this script path.
Runtime is a few seconds, memory below 1 GiB. Quick mode runs the same complete
finite scope. The infinite theorem rests on ../_proof.md, not this sample.
"""
from fractions import Fraction
import importlib.util
import json
from pathlib import Path

from tools import Checker, evidence_parser

ROOT = Path(__file__).resolve().parents[5]
spec = importlib.util.spec_from_file_location(
    'pair_state', ROOT / 'wiki/research/spine_potential/adjacent_pair_trace/evidence/util/state.py')
state = importlib.util.module_from_spec(spec)
spec.loader.exec_module(state)
COUNTS = {}


def check(kind, condition, detail=None):
    if not condition:
        raise ArithmeticError((kind, detail))
    COUNTS[kind] = COUNTS.get(kind, 0) + 1


def valuation(n):
    n = abs(n)
    if not n:
        raise ValueError('zero valuation')
    return (n & -n).bit_length() - 1


def clock(s):
    d, i = s
    if i % 2 or s == (0, 0):
        return 0
    if d == 0:
        return valuation(i)
    nu = 1 if d % 2 else 2 + valuation(d)
    if not i:
        return nu + 1
    vi = valuation(i)
    return vi if vi < nu else nu + 1


def absorption_word(s, sign=1):
    # Reflect c=-1 to c=1, keeping the same q word.
    if sign == -1:
        return absorption_word((s[0], -s[1]), 1)
    word = []
    original = s

    def move(q):
        nonlocal s
        word.append(q)
        s = state.transition(s, q)

    while s[0]:
        if s[1] == 0:
            move(1)
        while s[1] % 2 == 0:
            if s[1] == 0:
                raise ArithmeticError(('unexpected zero in holding reduction', s))
            move(0)
        move(0 if s[0] > 0 else 1)
    while abs(s[1]) > 1:
        if s[1] % 2 == 0:
            move(0)
        else:
            before = abs(s[1])
            for q in ((0, 1) if s[1] % 4 == 1 else (1, 0)):
                move(q)
            check('integer strict reduction', s[0] == 0 and abs(s[1]) < before)
    if s[1] == 1:
        for q in (1, 0, 0):
            move(q)
    elif s[1] == -1:
        for q in (0, 0, 1):
            move(q)
    check('constructed word ends at origin', s == (0, 0), original)
    # A declared loose length bound on these finite fixtures only.
    length_bound = 10 * (1 + abs(original[1])).bit_length() + 50 * (original[0] ** 2 + 1)
    check('controlled word length', len(word) <= length_bound, (original, len(word), length_bound))
    return word


def exact_checks():
    max_length = 0
    states = [(d, i) for d in range(-24, 25) for i in range(-256, 257)]
    states += [(d, sign * ((1 << k) + delta))
               for d in (-64, -32, -8, -1, 0, 1, 8, 32, 64)
               for k in (1, 2, 7, 32, 65, 66, 128, 256)
               for delta in (-1, 0, 1) for sign in (-1, 1)]
    for s in states:
        d, i = s
        if d:
            check('valuation formula', valuation(3 ** abs(d) - 1) == (1 if d % 2 else 2 + valuation(d)))
        for sign in (1, -1):
            children = [state.transition(s, q, offset=sign) for q in (0, 1)]
            if i % 2 == 0 and s != (0, 0):
                check('exact clock Poisson identity', sum(map(clock, children)) == 2 * clock(s) - 2, (s, sign))
            for q, target in enumerate(children):
                check('sign conjugacy', state.transition((d, -i), q, offset=-sign) == (target[0], -target[1]))
                # Independently realize the state by large positive integer endpoints.
                base = 2 * (abs(i) + 3 ** abs(d) + 3)
                if d >= 0:
                    y = base + ((q - i) % 2)
                    x = 3 ** d * y + i
                else:
                    x = base + q
                    y = 3 ** (-d) * x - i
                check('positive realization', x > 0 and y > 0 and x % 2 == q)
                xx, yy = state.step(x, offset=sign), state.step(y, offset=sign)
                direct = state.state(xx, yy, max(d, 0) + x % 2, max(-d, 0) + y % 2)
                check('transition versus endpoints', direct == target, (s, q, sign))
        if (abs(d) <= 12 and abs(i) <= 128) or abs(i) > 256:
            word = absorption_word(s)
            max_length = max(max_length, len(word))
            reflected = (d, -i)
            for q in word:
                reflected = state.transition(reflected, q, offset=-1)
            check('minus control accessibility', reflected == (0, 0))

    ratio = Fraction(257, 256) ** 3
    check('rational effective contraction margin', Fraction(31, 32) * ratio < Fraction(63, 64))
    check('radical kappa upper bound', 449 ** 2 > 3 * 256 ** 2)
    check('far drift constants', Fraction(1, 1024) * 2 * (Fraction(1, 3) + 6) < Fraction(1, 64))
    check('near cutoff negative margin', Fraction(2 ** 32, 1024 * 26214 * 128) > Fraction(9, 8))
    check('cutoff logarithm budget', 30 + 8 * 32 < Fraction(2 ** 32, 128))
    return max_length


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    try:
        max_length = exact_checks()
        checker.check('all declared exact state, clock, accessibility and constant obligations', True)
    except (ArithmeticError, ValueError) as error:
        checker.check('all declared exact state, clock, accessibility and constant obligations', False, str(error))
        return checker.finish()
    result = {'counts': COUNTS, 'max_accessibility_word_length': max_length,
              'scope': 'finite exact identities; the unbounded absorption and tail theorem use the analytic proof'}
    output = Path(__file__).resolve().parent / 'output'
    output.mkdir(exist_ok=True)
    (output / 'results.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result, indent=2))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
