"""Exact author evidence for L8263: no unbounded conclusion comes from sampling.

uv run --no-sync python wiki/theory/models_computation/relational_induction/L8263_mixed_cycle_supplier_price/evidence/main.py

Reconstructs five full native sources with odd-run lengths through 300,
replays both original trajectories, and exhausts every phase of the
inverse cycle chains at every displayed endpoint. Uses exact integers,
tools.Checker and the paired-refill words.json resolved from this file.
Below a minute, one CPU, below 1 GiB. --quick has identical coverage.
No output cache. Failed checks remain nonzero under python -O.
"""

import json
from pathlib import Path

from tools import Checker, evidence_parser

CHECK = Checker(quiet=True)
ROOT = Path(__file__).resolve().parents[6]
ASSET = ROOT / 'wiki/research/models_computation/relational_induction/paired_refill/evidence/assets/words.json'
V = 'OOOOEOOOEEE'
B = 'EO' + V * 5
P = 'OOEOOEEEOOEOEEEO'
Q = 'OOOOOOOOEOEEEEEOEE'


def require(ok, label):
    if not CHECK.check(label, bool(ok)):
        raise ValueError(label)


def affine(word):
    a, c, d = 1, 0, 1
    for bit in word:
        if bit == 'O':
            a, c = 3 * a, 3 * c + d
        d *= 2
    return a, c, d


def native(n, word):
    require(n > 0, 'positive native start')
    for bit in word:
        require((n % 2 == 1) == (bit == 'O'), 'native physical letter')
        n = (3 * n + 1) // 2 if bit == 'O' else n // 2
    return n


def source(word):
    a, c, d = affine(word)
    residue = -c * pow(a, -1, d) % d
    return residue + d * (-residue * pow(d, -1, 9) % 9)


def inverse_cycle(y, phase):
    values, word = [y], 'OEO'
    for _ in range(10000):
        previous = (phase - 1) % 3
        if word[previous] == 'E':
            x = 2 * y
        else:
            if (2 * y - 1) % 3:
                return values
            x = (2 * y - 1) // 3
            require(x > 0 and x % 2 == 1, 'positive native odd inverse')
        require(native(x, word[previous]) == y, 'actual inverse edge')
        y, phase = x, previous
        values.append(y)
    raise ValueError('inverse-chain bound exhausted without a mathematical stopping condition')


def cycle(n, a, c):
    seen, values = {}, []
    while n not in seen:
        require(len(values) < 200, 'control search bound')
        seen[n] = len(values)
        values.append(n)
        n = (a * n + c) // 2 if n % 2 else n // 2
    return set(values[seen[n]:])


def main():
    evidence_parser(__doc__).parse_args()
    bank = ''.join(json.loads(ASSET.read_text())['first_blocks'])
    fixtures = ((37, 1, 2, 1), (37, 1, 3, 30), (38, 2, 10, 300),
                (80, 1, 2, 33), (150, 2, 5, 100))
    for r, t, s, b in fixtures:
        lower = 'OOE' + V * r + B * (7 * t) + P
        upper = 'OOEO' + V * r + bank * t + Q
        cyc = ('OEO' * ((b + 2) // 3))[:b]
        exit_bit = 'E' if 'OEO'[b % 3] == 'O' else 'O'
        n = source(lower + 'O' * s + 'EO' + cyc + exit_bit)
        h = (8 * n + 27) // 9
        k = native(n, lower)
        require(9 * h == 8 * n + 27 and 0 < h < n < k, 'unchanged original integer price')
        require(native(h, upper) == 3 * k - 1, 'actual paired head prefix')
        w = (k + 1) // 2 ** s
        require(k + 1 == 2 ** s * w and w % 2 and k % 9 == 2, 'native odd run and ternary guard')
        u = (3 ** (s - 1) * w - 1) // 4
        require(4 * u + 1 == 3 ** (s - 1) * w, 'complementary integer parameter')
        require((u + 1) % 3 == 0 and (u + 1) % 9 != 0, 'exact ternary reserve')
        require((u + 1) % 2 ** b == 0 and ((u + 1) // 2 ** b) % 2 == 1,
                'exact head odd-run length')
        require(native(k, 'O' * s + 'EO') == 9 * u + 2, 'source mixed endpoint')
        require(native(3 * k - 1, 'EE' + 'O' * (s - 2) + 'EE') == u,
                'head mixed endpoint')
        require(native(u, 'O' * b) == 3 ** b * ((u + 1) // 2 ** b) - 1,
                'actual companion odd run')
        best = (16 * u + 1) // 3
        require(3 * best == 16 * u + 1 and best == 4 * 3 ** (s - 2) * w - 1,
                'exact candidate minimum')
        require(best >= k > n and (best == k) == (s == 2), 'cycle minimum cannot pay original price')
        y = 9 * u + 2
        for i in range(b + 1):
            minima = [min(inverse_cycle(y, phase)) for phase in range(3)]
            require(min(minima) == best, 'complete all-phase inverse minimum')
            if i < b:
                y = native(y, 'OEO'[i % 3])
    for a, c, upper in ((3, -1, 7), (5, 1, 13)):
        require(cycle(3, a, c).isdisjoint(cycle(upper, a, c)), 'native control stays unresolved')
    return CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
