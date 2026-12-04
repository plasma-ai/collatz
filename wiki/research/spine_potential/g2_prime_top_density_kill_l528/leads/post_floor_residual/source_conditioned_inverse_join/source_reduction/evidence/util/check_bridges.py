"""Author checks of conditioned head laws, ceiling coordinates and finite inverse pruning."""
from support import require
from pathlib import Path
from fractions import Fraction as F
import importlib.util
import itertools
import json
import sys
HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('adelic', HERE / 'adelic_checks.py')
adelic = importlib.util.module_from_spec(spec)
spec.loader.exec_module(adelic)
sys.path.insert(0, str(HERE))
from surplus_cover import gain

def aff(w):
    o = c = 0
    for j, b in enumerate(w):
        if b == '1':
            o += 1
            c = 3 * c + 2 ** j
    return (len(w), o, c)

def main():
    identities = adelic.check_a(8)
    require("all((row['failures'] == 0 for row in identities))", all((row['failures'] == 0 for row in identities)))
    windows = adelic.check_b()
    require("windows['at_most_one_child']", windows['at_most_one_child'])
    blocks = 0
    for k in range(1, 9):
        for w in itertools.product((0, 1), repeat=k):
            n, _ = adelic.realizer(w)
            ys = adelic.follow(n, w)
            z = n + 2
            for i, y in zip(w, ys):
                require('z == y + 2', z == y + 2)
                d = -243 * z % 128
                require('d == (57 if i == 0 else 21)', d == (57 if i == 0 else 21))
                require('z % 128 == (93 if i == 0 else 41)', z % 128 == (93 if i == 0 else 41))
                z = (243 * z + 127) // 128
                require('z == (243 * y + adelic.CB[i]) // 128 + 2', z == (243 * y + adelic.CB[i]) // 128 + 2)
                blocks += 1
            mod = 128 ** k
            n += (2 - n) * pow(mod, -1, 3) % 3 * mod
            m = (2 * n - 1) // 3
            require('(3 * m + 1) // 2 == n and m > 0 and (m % 2 == 1)', (3 * m + 1) // 2 == n and m > 0 and (m % 2 == 1))
            source_word = ''.join((adelic.BLOCKS[i] for i in w))
            j, O, C = aff(source_word)
            M, P, Cu = aff('1' + source_word)
            x = adelic.follow(n, w)[-1]
            require('2 ** M * x - Cu == 3 ** P * m', 2 ** M * x - Cu == 3 ** P * m)
            require('F(3 ** P, 2 ** M) / F(3 ** O, 2 ** j) == F(3, 2)', F(3 ** P, 2 ** M) / F(3 ** O, 2 ** j) == F(3, 2))
    for r in range(128):
        d = -243 * r % 128
        require('(d in (21, 57)) == (r in (41, 93))', (d in (21, 57)) == (r in (41, 93)))
    reduced = 0
    for k in range(2, 7):
        for w in itertools.product((0, 1), repeat=k):
            n, _ = adelic.realizer(w)
            ys = adelic.follow(n, w)
            for i in range(1, k - 1):
                y = ys[i]
                require('(y - 31) % 36 == 0', (y - 31) % 36 == 0)
                h = (y - 31) // 36
                hh = (ys[i + 1] - 31) // 36
                d = 107 if w[i] == 0 else 106
                require('h > 0 and hh == (243 * h + d) // 128', h > 0 and hh == (243 * h + d) // 128)
                require('-243 * h % 128 == d', -243 * h % 128 == d)
                reduced += 1
    small = 0
    for j in range(4):
        for O in range(j + 1):
            for S in range(3):
                cap = O + S
                max_len = 0
                while 3 ** cap * 2 ** j > 3 ** O * 2 ** max_len:
                    max_len += 1
                records = []
                for M in range(max_len):
                    for bits in itertools.product('01', repeat=M):
                        u = ''.join(bits)
                        _, P, C = aff(u)
                        if P <= cap and 3 ** P * 2 ** j > 3 ** O * 2 ** M:
                            records.append((M, P, C))
                for z in range(3 ** cap):
                    direct = any(((2 ** M * z - C) % 3 ** P == 0 for M, P, C in records))
                    answer, _ = gain(z, O, j, S)
                    require('direct == (answer is not None)', direct == (answer is not None), (z, j, O, S))
                    small += 1
    out = {'series_identities': identities, 'windows': windows, 'ceiling_blocks_replayed': blocks, 'reduced_digit_transitions': reduced, 'small_inverse_oracles_compared': small, 'propagated_head': '1 followed by w; source class 2 mod 3; Theta=3/2'}
    return out
