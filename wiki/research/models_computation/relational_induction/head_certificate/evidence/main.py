"""Exact finite checks for the original-head certificate construction.

uv run --no-sync python wiki/research/models_computation/relational_induction/head_certificate/evidence/main.py

Full native recharges and 420 price comparisons; nine local backward
certificates without earlier r,t provenance; 44 finite block words;
counterexample and disjoint-cycle controls. No infinite coverage inference.
Standard-library integers, tools.Checker, and the retained paired_refill
words.json. Below a minute on one CPU, below 1 GiB. --quick is the full
domain. No output files. Checks remain active under python -O.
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


def step(n, a=3, c=1):
    return (a * n + c) // 2 if n % 2 else n // 2


def native(n, word):
    require(n > 0, 'ordinary positive native start')
    for bit in word:
        require((n % 2 == 1) == (bit == 'O'), 'actual native letter')
        n = step(n)
    return n


def source(word):
    a, c, d = affine(word)
    residue = -c * pow(a, -1, d) % d
    n = residue + d * (-residue * pow(d, -1, 9) % 9)
    require(n > 0 and n % 9 == 0, 'full native source congruence')
    return n


def full_pair(n, r, bank):
    h, rem = divmod(8 * n + 27, 9)
    require(rem == 0 and 0 < h < n, 'unchanged original smaller head')
    k = native(n, 'OOE' + V * r + B * 7 + P)
    head = native(h, 'OOEO' + V * r + bank + Q)
    require(head == 3 * k - 1 and k > n and k % 9 == 2,
            'full unpaid return, original price and orientation')
    return k, head


def recharges(bank):
    for r, s, next_s in ((37, 10, 100), (80, 20, 200), (150, 100, 500)):
        word = 'OOE' + V * r + B * 7 + P
        flip = 'O' * s + 'EOEE'
        force = 'EE' + 'O' * (next_s - 2) + 'E'
        n = source(word + flip + force)
        k, h_end = full_pair(n, r, bank)
        w, rem = divmod(k + 1, 2 ** s)
        require(rem == 0 and w % 2 == 1, 'maximal first odd run')
        x, rem = divmod(3 ** s * w + 5, 16)
        require(rem == 0 and x > k > n and x % 9 == 2, 'expanding guarded flip')
        require(native(k, flip) == 3 * x - 1, 'source role after flip')
        require(native(h_end, 'EE' + 'O' * (s - 2) + 'EEEO') == x,
                'original head role after flip')
        native(3 * x - 1, force)
        require((x + 1) % 2 ** next_s == 0 and ((x + 1) // 2 ** next_s) % 2 == 1,
                'exact recharged valuation')


def fuel(bank):
    tested, longest = 0, 0
    for r in (37, 38, 80, 150):
        word = 'OOE' + V * r + B * 7 + P
        modulus = affine(word)[2]
        starts = [source(word) + 9 * modulus * lift for lift in range(100)]
        starts += [source(word + 'O' * s + 'EO') for s in (2, 3, 10, 100, 1000)]
        for n in starts:
            x, y = full_pair(n, r, bank)
            clock = 0
            while x >= n and y not in (1, 2) and clock < 100000:
                x, y = step(x), step(y)
                clock += 1
            require(clock < 100000 and x < n, 'finite full-native price comparison')
            longest = max(longest, clock)
            tested += 1
    require(tested == 420 and longest == 4090, 'declared full-native comparison domain')


def predecessor(k, s):
    w, rem = divmod(16 * k - 5, 3 ** s)
    require(rem == 0 and w > 0 and w % 2 == 1 and w % 3 == 0 and w % 9 != 0,
            'exact predecessor ternary reserve')
    prev = 2 ** s * w - 1
    require(prev % 9 == k % 9 == 2, 'predecessor local guard')
    return prev


def backward_terminals():
    for s in (2, 4, 6, 8):
        j = (3 ** (s + 1) - 9) // 2
        k1 = (2 ** (2 * j + 5) + 1) // 3
        k0 = predecessor(k1, s)
        require(native(k0, 'O' * s + 'EOEE') == 3 * k1 - 1, 'first flip lower role')
        require(native(3 * k0 - 1, 'EE' + 'O' * (s - 2) + 'EEEO') == k1,
                'first flip upper role')
        z = 2 * 3 ** (j + 2) + 2
        require(native(k1, 'OOEO' + 'EO' * j) == z, 'terminal large endpoint')
        require(native(3 * k1 - 1, 'EEEE' + 'EE' * j) == 2, 'terminal cycle endpoint')
        require(z < k0, 'local predecessor price, without original r,t provenance')
        if s == 8:
            require(k1 > k0, 'expanding predecessor calibration')
    for j, s, r in ((90, 3, 2), (576, 2, 2), (684, 5, 3), (1089, 2, 6), (1305, 2, 2)):
        k1 = (2 ** (2 * j + 5) + 1) // 3
        k0 = predecessor(k1, r)
        km = predecessor(k0, s)
        low = 'O' * s + 'EOEE' + 'EE' + 'O' * (r - 2) + 'EEEO' + 'OOEO' + 'EO' * j
        high = 'EE' + 'O' * (s - 2) + 'EEEO' + 'O' * r + 'EOEE' + 'EEEE' + 'EE' * j
        z = 2 * 3 ** (j + 2) + 2
        require(native(km, low) == z and native(3 * km - 1, high) == 2,
                'two flips restore original local orientation')
        require(z < km, 'two-flip local price, no original r,t assertion')


def blocks():
    families = (
        (('OOE', 'OEO'), ((9, 5, 8), (9, 7, 8))),
        (('OOOOEOOOEEE', 'OOOOEOOEOEE'), ((2187, 2363, 2048), (2187, 2491, 2048))),
    )
    total = 0
    for alphabet, maps in families:
        require(tuple(affine(word) for word in alphabet) == maps, 'exact block affine maps')
        require(all(a > d and c > 0 for a, c, d in maps), 'positive block growth')
        tested = 0
        for count in (1, 2, 4, 8, 16, 32):
            choices = dict.fromkeys(('0' * count, '1' * count,
                                     ('01' * count)[:count], ('10' * count)[:count]))
            for choice in choices:
                word = ''.join(alphabet[int(bit)] for bit in choice)
                a, c, d = affine(word)
                n = -c * pow(a, -1, d) % d
                if n <= 1:
                    n += d
                h = (n + 1) // 2
                require(n % 2 == 1 and 0 < h < n and native(n, word) > n,
                        'least native n greater than one and actual smaller head')
                x, y, clock = n, h, 0
                while x >= n and y not in (1, 2) and clock < 100000:
                    x, y = step(x), step(y)
                    clock += 1
                require(clock < 100000, 'bounded block comparison completes')
                require(x < n or (n == 3 and h == 2 and clock == 0),
                        'finite comparison or explicit unpaid base exception')
                tested += 1
        require(tested == 22, 'block family domain')
        total += tested
    require(total == 44, 'both finite block domains')


def controls():
    x, y = 27, 5
    for _ in range(3):
        x, y = step(x), step(y)
    require(x == 31 and y == 2 and x > 27, 'generic terminal price counterexample')
    for a, c, upper in ((3, -1, 7), (5, 1, 13)):
        cycles = []
        for n in (3, upper):
            seen, values = {}, []
            while n not in seen:
                require(len(values) < 200, 'control orbit bound')
                seen[n] = len(values)
                values.append(n)
                n = step(n, a, c)
            cycles.append(set(values[seen[n]:]))
        require(cycles[0].isdisjoint(cycles[1]), 'control relation remains unresolved')


def main():
    evidence_parser(__doc__).parse_args()
    bank = ''.join(json.loads(ASSET.read_text())['first_blocks'])
    require(len(bank) == 399, 'complete companion bank')
    recharges(bank)
    fuel(bank)
    backward_terminals()
    blocks()
    controls()
    return CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
