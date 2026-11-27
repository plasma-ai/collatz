from tools import Checker

CHECKER = Checker(quiet=True)


def ck(condition, label):
    if not CHECKER.check(label, bool(condition)):
        raise ArithmeticError(label)


"""Exact author checks: parity-cylinder counting and long-run entropy.

The asymptotic conclusions rest on the owning written proof, not on samples.
"""
import json
from fractions import Fraction as F
from itertools import product
from math import comb
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent / 'output'
HERE.mkdir(exist_ok=True)


def accepted(bits, depth):
    if not bits or bits[0] != 1:
        return False
    run = 0
    for bit in bits:
        if bit:
            run += 1
        elif run:
            if run < depth:
                return False
            run = 0
    return True


def counts(depth, length):
    state = [0] * (depth + 1)
    state[1] = 1
    out = [1]
    for _ in range(1, length):
        nxt = [0] * (depth + 1)
        nxt[0] += state[0] + state[depth]
        nxt[1] += state[0]
        for run in range(1, depth):
            nxt[run + 1] += state[run]
        nxt[depth] += state[depth]
        state = nxt
        out.append(sum(state))
    return out


def word(n, length, multiplier=3, offset=1):
    out = []
    for _ in range(length):
        out.append(n % 2)
        n = (multiplier * n + offset) // 2 if n % 2 else n // 2
    return tuple(out)


def main():
    records = []
    for depth in range(1, 9):
        cs = counts(depth, 100)
        for length in range(1, 15):
            brute = sum(
                (accepted(bits, depth) for bits in product((0, 1), repeat=length))
            )
            ck(cs[length - 1] == brute, 'cs[length - 1] == brute')
            bound = sum(
                (
                    comb(length - 1, k)
                    for k in range(min(length - 1, 2 * (length // depth) + 1) + 1)
                )
            )
            ck(brute <= bound, 'brute <= bound')
        records.append(dict(depth=depth, counts_1_to_24=cs[:24]))
    certificates = []
    for lam, depth in [
        (F(7, 4), 3),
        (F(3, 2), 5),
        (F(5, 4), 14),
        (F(9, 8), 37),
        (F(17, 16), 94),
    ]:
        ck(
            (lam - 1) ** 2 * lam ** (depth - 1) >= 1,
            '(lam - 1) ** 2 * lam ** (depth - 1) >= 1',
        )
        weights = [F(1)] + [(lam - 1) * lam**r for r in range(depth)]
        ck(
            weights[0] + weights[1] <= lam * weights[0],
            'weights[0] + weights[1] <= lam * weights[0]',
        )
        for run in range(1, depth):
            ck(
                weights[run + 1] <= lam * weights[run],
                'weights[run + 1] <= lam * weights[run]',
            )
        ck(
            weights[depth] + weights[0] <= lam * weights[depth],
            'weights[depth] + weights[0] <= lam * weights[depth]',
        )
        for length, count in enumerate(counts(depth, 512), 1):
            ck(count <= lam ** (length - 1), 'count <= lam ** (length - 1)')
        certificates.append(
            dict(lambda_fraction=[lam.numerator, lam.denominator], depth=depth)
        )
    cylinders = []
    for multiplier, offset in [(3, 1), (3, -1), (5, 1)]:
        for length in range(1, 13):
            words = {word(n, length, multiplier, offset) for n in range(2**length)}
            ck(len(words) == 2**length, 'len(words) == 2 ** length')
            cylinders.append(dict(multiplier=multiplier, offset=offset, length=length))
    avoidance = []
    for m in range(1, 5):
        for banned in product((0, 1), repeat=m):
            for length in range(m, 11):
                exact = sum(
                    (
                        all((bits[j : j + m] != banned for j in range(length - m + 1)))
                        for bits in product((0, 1), repeat=length)
                    )
                )
                bound = (2**m - 1) ** (length // m) * 2 ** (length % m)
                ck(exact <= bound, 'exact <= bound')
            avoidance.append(dict(word=list(banned), maximum_test_length=10))
    ck(word(1, 20) == (1, 0) * 10, 'word(1, 20) == (1, 0) * 10')
    output = dict(
        automata=records,
        growth_certificates=certificates,
        parity_bijections=cylinders,
        forbidden_word_bounds=avoidance,
    )
    (HERE / 'depth_count.json').write_text(json.dumps(output, indent=2) + '\n')
    print(
        'Eight automata exhaustively checked through length 14; five exact growth certificates; 36 parity bijections.'
    )
