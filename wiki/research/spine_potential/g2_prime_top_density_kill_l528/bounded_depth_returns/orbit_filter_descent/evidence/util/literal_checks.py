"""Literal finite histories for phase and original-prefix descents."""
import itertools
import json
import random
from fractions import Fraction as F
from pathlib import Path
from .exact import residue, bits, carry
from .exact import T, literal_x_chain
from .exact import coeffs, rounded_n
HERE = Path(__file__).resolve().parents[1] / 'assets'

def chain(depths, odd_mod=None):
    word = tuple((b for d in tuple(depths) + (2, 2) for b in [1] * d + [0]))
    mod = 1 << len(word)
    n = residue(word)
    if odd_mod is not None:
        r, q = odd_mod
        n += mod * ((r - n) * pow(mod, -1, q) % q)
    xs = [n]
    x = n
    for d in depths:
        for _ in range(d):
            if not x & 1:
                raise RuntimeError('x & 1')
            x = T(x)
        if not not x & 1:
            raise RuntimeError('not x & 1')
        x = T(x)
        xs.append(x)
    return xs

def iterate(x, L):
    w = []
    for _ in range(L):
        w.append(x & 1)
        x = T(x)
    return (x, bits(w))

def values(x, d, kind):
    if kind == 'A':
        a = F(13 * x - (15 if d == 2 else 11), 16)
        phase = x + iterate(x, 1)[0] - iterate(x, 4)[0]
    elif kind == 'B':
        a = F(17 * x - (75 if d == 2 else 55), 32)
        phase = x + iterate(x, 1)[0] + iterate(x, 2)[0] - iterate(x, 4)[0] - iterate(x, 5)[0]
    else:
        a = F(23 * x - (45 if d == 2 else 25), 32)
        phase = x + iterate(x, 2)[0] - iterate(x, 5)[0]
    if not (a.denominator == 1 and a == phase and (0 < a < x)):
        raise RuntimeError('a.denominator == 1 and a == phase and (0 < a < x)')
    return int(a)

def main():
    rng = random.Random(4509)
    alphabets = []
    for alphabet, kinds in (((2, 3), ('A', 'B')), ((2, 4), ('C',))):
        tapes = list(itertools.product(alphabet, repeat=8))
        tapes += [tuple((rng.choice(alphabet) for _ in range(64))) for _ in range(8)]
        code = {k: {} for k in kinds}
        checked = 0
        for tape in tapes:
            xs = chain(tape)
            for kind in kinds:
                ys = [values(x, d, kind) for x, d in zip(xs, tape)]
                for j in range(len(tape) - 1):
                    end, w = iterate(ys[j], tape[j] + 1)
                    if not end == ys[j + 1]:
                        raise RuntimeError('end == ys[j + 1]')
                    key = f'{tape[j]}{tape[j + 1]}'
                    if not (key not in code[kind] or code[kind][key] == w):
                        raise RuntimeError('key not in code[kind] or code[kind][key] == w')
                    code[kind][key] = w
                    checked += 1
        alphabets.append(dict(alphabet=alphabet, histories=len(tapes), blocks=checked, code=code))
    prefixes = []
    for D, forced, odd_mod, num, den, constant, outword in ((4, None, None, 51, 64, -93, None), (5, 3, None, 459, 512, -277, '11'), (5, 2, (601, 729), 544, 729, -1081, '1111111010100110'), (6, 3, (19, 81), 68, 81, -77, '11111101011001')):
        checks = 0
        for _ in range(64):
            tail = [rng.choice((2, 3)) for _ in range(20)]
            if forced is not None:
                tail[0] = forced
            tape = [D] + tail
            xs = chain(tape, odd_mod)
            n = xs[0]
            m = F(num * n + constant, den)
            if not (m.denominator == 1 and 0 < m < n):
                raise RuntimeError('m.denominator == 1 and 0 < m < n')
            b1 = values(xs[1], tail[0], 'B')
            w = outword if outword is not None else '1110' if tail[0] == 2 else '1011'
            actual, seen = iterate(int(m), len(w))
            if not (actual == b1 and seen == w):
                raise RuntimeError('actual == b1 and seen == w')
            ys = [values(x, d, 'B') for x, d in zip(xs[1:], tail)]
            for j in range(len(ys) - 1):
                if not iterate(ys[j], tail[j] + 1)[0] == ys[j + 1]:
                    raise RuntimeError('iterate(ys[j], tail[j] + 1)[0] == ys[j + 1]')
            checks += 1
        prefixes.append(dict(D=D, next_depth=forced, odd_mod=odd_mod, histories=checks, slope=str(F(num, den)), offset=str(F(constant, den)), word=outword))
    signed = []
    for x in (5, 7, 10):
        seq = [x]
        for _ in range(5):
            seq.append((3 * seq[-1] - 1) // 2 if seq[-1] & 1 else seq[-1] // 2)
        if not seq[0] + seq[2] - seq[5] == x:
            raise RuntimeError('seq[0] + seq[2] - seq[5] == x')
        signed.append([x, seq[0] + seq[2] - seq[5]])
    quinary_C = 1 + F(25, 4) - F(625, 32)
    if not quinary_C < 0:
        raise RuntimeError('quinary_C < 0')
    if not F(544, 729) != F(544, 5 ** 6):
        raise RuntimeError('F(544, 729) != F(544, 5 ** 6)')
    if not F(68, 81) != F(68, 5 ** 4):
        raise RuntimeError('F(68, 81) != F(68, 5 ** 4)')
    moving_controls = []
    for D in (8, 16, 45):
        co = coeffs(D, rounded_n(F(17, 32), D))
        v = sum((a * F(3125, 128) ** i for i, a in enumerate(co)))
        if not not 0 < v < 1:
            raise RuntimeError('not 0 < v < 1')
        cycle = (5, 7, 10)
        signed_values = [sum((a * cycle[(j + i) % 3] for i, a in enumerate(co))) for j in range(3)]
        if not (sum(signed_values) == 0 and min(signed_values) <= 0):
            raise RuntimeError('sum(signed_values) == 0 and min(signed_values) <= 0')
        moving_controls.append(dict(D=D, quinary_positive=v > 0, quinary_abs_gt_one=abs(v) > 1, signed_values=signed_values))
    for L in range(1, 21):
        x = literal_x_chain([0] * L)[0]
        if not ((115 * x + 251) % 128 ** L == 0 and 115 * x + 251 >= 128 ** L):
            raise RuntimeError('(115 * x + 251) % 128 ** L == 0 and 115 * x + 251 >= 128 ** L')
        x = chain((2,) * L)[0]
        if not ((x + 5) % 8 ** L == 0 and x + 5 >= 8 ** L):
            raise RuntimeError('(x + 5) % 8 ** L == 0 and x + 5 >= 8 ** L')
    out = dict(unpaired=alphabets, initial_repairs=prefixes, quinary_C=str(quinary_C), signed_cycle_C=signed, moving_controls=moving_controls, height_bound_cases=40)
    return out
