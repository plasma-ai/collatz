"""Complete bounded small-word queries, independent periodic batching,
and finite source exclusions through the standard length 665.
"""

from itertools import product
from random import Random

from tools import Checker, evidence_parser
from util.bounded import (A, B, Bounded, Exhausted, PairIndex, classes,
                          join, pair_reference, power, replay, require, standards)


def small_words(pair, quick):
    checked = 0
    limit = 4 if quick else 6
    for k in range(1, limit+1):
        for letters in product([A, B], repeat=k):
            w = letters[0]
            for c in letters[1:]:
                w = join(w, c)
            # Independent direct native replay over the complete source period.
            native = []
            for x in range(w.q):
                try:
                    native.append((x, replay(w.word, x)))
                except ValueError:
                    pass
            p, q, base = classes(w.word)
            require(sorted(base) == native, (w.word, 'period table'))
            rows = native+[(a+q, b+p) for a, b in native]
            oracle = Bounded(pair, cap=2000000)
            for mode, period, ix in [('source', q, 0), ('image', p, 1)]:
                for lo in range(period):
                    expected = next(row for row in rows if row[ix] >= lo)
                    for hi in [lo, expected[ix]-1, expected[ix], min(2*period-1, lo+17)]:
                        got = oracle.seek(w, mode, lo, hi)
                        require(got == (expected if expected[ix] <= hi else None),
                                (w.word, mode, lo, hi, got, expected))
                        checked += 1
    if not quick:
        require(checked == 447888)
    print(f'complete words through {limit}, bounded interval queries={checked}')


def periodic_pair(pair):
    rng = Random(8731)
    for mode, period in [('source', pair.u.q*pair.v.q), ('image', pair.u.p*pair.v.p)]:
        for x in [0, 1, period-1, period, period+1]+[rng.randrange(4*period) for _ in range(80)]:
            ans = pair.ask(mode, x)
            require(ans == pair_reference(pair, mode, x), (mode, x, ans))
            require(replay(pair.u.word+pair.v.word, ans[0]) == ans[1])
    require(len(pair.left) == len(pair.right) == 2187)
    print('170 independent paired periodic successor checks; 2187 rows per child')


def characteristic(pair, quick):
    ss = standards()
    require([len(ss[n].word) for n in range(4, 9)] == [12, 41, 53, 306, 665])
    cases = [(ss[5], 90842732, None),
             (ss[5], 90842733, (90842733, 91890045)),
             (ss[6], 90842733, (90842733, 90653238))]
    if not quick:
        cases.extend((w, 2**30, None) for w in [
            power(ss[5], 2), power(ss[6], 2), ss[7], ss[8], join(B, ss[8], 'B_then_S8')])
    for w, bound, expected in cases:
        oracle = Bounded(pair, cap=100000, jumpcap=1000000)
        answer = oracle.seek(w, 'source', 1, bound)
        require(answer == expected, (w.name, bound, answer, expected))
        if answer is not None:
            require(replay(w.word, answer[0]) == answer[1])
        print(f'{w.name}, bound={bound}, answer={answer}, calls={oracle.calls}, jumps={oracle.jumps}')
    # Execution exhaustion must remain different from an empty certificate.
    try:
        Bounded(pair, cap=0).seek(ss[5], 'source', 1, 90842733)
    except Exhausted:
        pass
    else:
        raise ValueError('query cap was not reported as exhaustion')


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    ss = standards()
    pair = PairIndex(ss[4], ss[4])
    for name, function in [
        ('native complete small-word bounded source/image intervals', lambda: small_words(pair, args.quick)),
        ('periodic batching versus independent rowwise modular successor', lambda: periodic_pair(pair)),
        ('characteristic finite exclusions and honest execution limits', lambda: characteristic(pair, args.quick)),
    ]:
        try:
            function()
        except Exception as error:
            checker.check(name, False, repr(error))
        else:
            checker.check(name, True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
