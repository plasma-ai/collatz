"""Complete K27 transition checks, literal histories and the unbounded A loop."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json
import random
from .words import info, source, follow, word_of

def bits(macro):
    return ''.join(('110' if c == 'A' else '101' for c in macro))

def state(macro):
    if macro == 'AB':
        return -7369
    if macro == 'ABB':
        return -8009
    return -6649 if macro == 'AAB' else -7033

def allowed(u, v):
    if u == 'ABB':
        return v == 'AB'
    if v == 'AB':
        return u == 'AB'
    return True

def main():
    p = F(27, 1024)
    alphabet = ['A' * a + 'B' for a in range(1, 9)] + ['ABB']
    rows = []
    fail = []
    for u, v in product(alphabet, repeat=2):
        W = bits(u + v) + '1101'
        n = source(W)
        y = F(27 * n + state(u), 1024)
        good = False
        H = None
        hp = None
        if y.denominator == 1 and y > 0:
            H = word_of(int(y), len(bits(u)))
            N, O, C = info(bits(u))
            _, j, ch = info(H)
            hp = F(3 ** j * state(u) + 1024 * ch - 27 * C, 2 ** N)
            good = j == O and hp == state(v)
            if good:
                if not p * F(3 ** O, 2 ** N) == p * F(3 ** j, 2 ** N):
                    raise ValueError('evidence obligation failed')
                for shift in (0, 1, 7):
                    nn = n + shift * 2 ** len(W)
                    yy = F(27 * nn + state(u), 1024)
                    if not (yy.denominator == 1 and yy > 0):
                        raise ValueError('evidence obligation failed')
                    xx = follow(nn, bits(u))
                    out = follow(int(yy), H)
                    if not F(27 * xx + state(v), 1024) == out:
                        raise ValueError('evidence obligation failed')
        if not good == allowed(u, v):
            raise ValueError((u, v, y, H, hp, allowed(u, v)))
        row = dict(input=u, next=v, head=H, start=state(u), end=str(hp), allowed=good)
        (rows if good else fail).append(row)
    N, O, C = info('110')
    _, j, ch = info('101')
    if not (O == j and p * C + (2 ** N - 3 ** O) * F(-7033, 1024) == ch):
        raise ValueError('evidence obligation failed')
    rng = random.Random(27029)
    literal = 0
    for trial in range(200):
        macros = ['AAAB', 'AAAB', 'AAB', 'ABB', 'AB']
        for _ in range(25):
            cand = ['A' * a + 'B' for a in range(1, 26)] + ['ABB']
            macros.append(rng.choice([v for v in cand if allowed(macros[-1], v)]))
        guard = 'AB' if macros[-1] == 'ABB' else 'AAAB'
        W = bits(''.join(macros) + guard) + '1101'
        n = source(W)
        x = n
        y = F(27 * n + state(macros[0]), 1024)
        if not (n >= 1019 and y.denominator == 1 and (0 < y < n)):
            raise ValueError('evidence obligation failed')
        y = int(y)
        for i, u in enumerate(macros):
            v = macros[i + 1] if i + 1 < len(macros) else guard
            H = word_of(y, len(bits(u)))
            if not H.count('1') == 2 * len(u):
                raise ValueError('evidence obligation failed')
            x = follow(x, bits(u))
            y = follow(y, H)
            if not F(27 * x + state(v), 1024) == y:
                raise ValueError('evidence obligation failed')
            literal += 1
    if not p * F(9, 8) ** 30 < 1 < p * F(9, 8) ** 31:
        raise ValueError('evidence obligation failed')
    out = dict(scope='K27 only; ten lookahead bits, no coverage inference', transitions=rows, forbidden=fail, integer_walks=200, literal_macro_steps=literal, loop_input='A', loop_output='B', loop_offset='-7033/1024', price=str(p), last_paid_block=30)
    print('K27:', len(rows), 'allowed rows,', len(fail), 'forbidden pairs,', literal, 'literal macro steps, A-run loop and original prices passed.')
