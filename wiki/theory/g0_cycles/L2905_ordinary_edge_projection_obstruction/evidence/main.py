"""Exact positive edge certificates for L2905, with no optimizer or search."""

from collections import Counter
import json
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent


def factor(n):
    result = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            result[p] = result.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        result[n] = result.get(n, 0) + 1
    return result


def edge(n, multiplier=3, forcing=1):
    value, exponent = multiplier * n + forcing, 0
    if value == 0:
        raise ValueError('zero has no finite valuation')
    while value % 2 == 0:
        value //= 2
        exponent += 1
    return value, exponent


def verify(record, checker, name):
    rows = [r + [1] if len(r) == 3 else r for r in record['rows']]
    boundary, primes, residues, tagged = (Counter() for _ in range(4))
    moments = [0, 0]
    modulus = record.get('modulus', 1)
    for x, y, exponent, weight in rows:
        checker.check(name + ': positive integer weight', isinstance(weight, int) and weight > 0)
        checker.check(name + ': ordinary domain', x >= 5 and x % 2 == 1 and x % 3 != 0 and y > 1)
        checker.check(name + ': literal edge', edge(x) == (y, exponent))
        for value, sign in ((x, -1), (y, 1)):
            boundary[value] += sign * weight
            residues[value % modulus] += sign * weight
            for prime, power in factor(value).items():
                primes[prime] += sign * weight * power
                tagged[prime, value % modulus] += sign * weight * power
        for power in (1, 2):
            moments[power - 1] += weight * (y ** power - x ** power)
    checker.check(name + ': distinct inputs', len({r[0] for r in rows}) == len(rows))
    checker.check(name + ': prime balance', not any(primes.values()))
    checker.check(name + ': first and second moments', moments == [0, 0])
    checker.check(name + ': nonzero full boundary', any(boundary.values()))
    if record.get('unit_weights'):
        checker.check(name + ': 22 unit edges', len(rows) == 22 and all(r[3] == 1 for r in rows))
        checker.check(name + ': distinct outputs', len({r[1] for r in rows}) == len(rows))
        checker.check(name + ': explicit boundary', boundary[17] == 1)
    if record.get('tagged'):
        checker.check(name + ': 51 edges and weight sum',
                      len(rows) == 51 and sum(r[3] for r in rows) == 2099311)
        checker.check(name + ': modulus twelve', modulus == 12)
        checker.check(name + ': residue counts', not any(residues.values()))
        checker.check(name + ': residue-tagged valuations', not any(tagged.values()))
        checker.check(name + ': explicit boundary', boundary[7] == -52922)
        checker.check(name + ': largest input', max(r[0] for r in rows) == 1885)
    print(name, 'edges', len(rows), 'weight', sum(r[3] for r in rows),
          'nonzero boundary entries', sum(v != 0 for v in boundary.values()))


def controls(checker):
    for multiplier, forcing, start in ((3, 1, 1), (3, -1, 5), (3, -1, 17),
                                       (3, 1, -1), (3, 1, -5), (3, 1, -17),
                                       (5, 1, 13), (5, 1, 17)):
        value, closed = start, False
        for _ in range(100):
            value, exponent = edge(value, multiplier, forcing)
            checker.check('control exact odd successor', exponent >= 1 and value % 2 == 1)
            if value == start:
                closed = True
                break
        checker.check('accepted control closes', closed)


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker(quiet=True)
    for name in ('simple22', 'tagged51'):
        record = json.loads((HERE / 'assets' / (name + '.json')).read_text())
        verify(record, checker, name)
    controls(checker)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
