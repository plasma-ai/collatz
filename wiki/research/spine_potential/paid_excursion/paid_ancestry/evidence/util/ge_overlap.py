"""Unchanged-source collision prices on finite GE_bin paths.

Also first-test the proved low-complexity consumer and its missing
full-language hypothesis.  Different finite words use moving realizers.
"""
from fractions import Fraction as F
from pathlib import Path
from locations import OUT
import json
P, Q = (243, 128)
RHO = F(P, Q)

def realize(bits):
    p, q, s = (1, 1, 0)
    for bit in bits:
        p, q, s = (P * p, Q * q, P * s + (8 + bit) * q)
    v = s * pow(p, -1, q) % q or q
    xs = [v]
    for bit in bits:
        if not (P * xs[-1] - (8 + bit)) % Q == 0:
            raise AssertionError('Exact obligation failed: (P * xs[-1] - (8 + bit)) % Q == 0')
        nxt = (P * xs[-1] - (8 + bit)) // Q
        if not nxt > xs[-1]:
            raise AssertionError('Exact obligation failed: nxt > xs[-1]')
        shifted, shifted_next = xs[-1] - 1, nxt - 1
        if not (shifted > 0 and shifted_next == (P * shifted + Q - 1) // Q
                and Q * shifted_next - P * shifted == 115 - (8 + bit)):
            raise AssertionError('GE positive ceiling-map embedding')
        xs.append(nxt)
    return xs

def price(bits, xs):
    best = F(0)
    pair = None
    for i in range(len(bits)):
        for j in range(i + 1, len(bits)):
            k = 0
            while j + k < len(bits) and bits[i + k] == bits[j + k]:
                k += 1
            if not k:
                continue
            if not (xs[j] - xs[i]) % Q ** k == 0:
                raise AssertionError('Exact obligation failed: (xs[j] - xs[i]) % Q ** k == 0')
            if not Q ** k <= xs[j] - xs[i] < xs[0] * RHO ** j:
                raise AssertionError('Exact obligation failed: Q ** k <= xs[j] - xs[i] < xs[0] * RHO ** j')
            bound = F(Q ** k) / RHO ** j
            if bound > best:
                best, pair = (bound, (i, j, k))
    return (best, pair)

def debruijn(n):
    a = [0] * (2 * n)
    seq = []

    def db(t, p):
        if t > n:
            if n % p == 0:
                seq.extend(a[1:p + 1])
        else:
            a[t] = a[t - p]
            db(t + 1, p)
            for j in range(a[t - p] + 1, 2):
                a[t] = j
                db(t + 1, t)
    db(1, 1)
    return seq + seq[:n - 1]
rows = []
for n in (16, 32, 64, 128):
    bits = [i.bit_count() % 2 for i in range(n)]
    xs = realize(bits)
    bound, pair = price(bits, xs)
    rows.append({'kind': 'Thue-Morse', 'N': n, 'source': str(xs[0]), 'source_bits': xs[0].bit_length(), 'source_lower': str(bound), 'pair': pair})
    print('TM', n, 'pair', pair, 'lower_bits', bound.numerator.bit_length() - bound.denominator.bit_length())
if not Q ** 7 > P ** 6:
    raise AssertionError('Exact obligation failed: Q ** 7 > P ** 6')
bits = debruijn(6)
if not len(set((tuple(bits[j:j + 6]) for j in range(len(bits) - 5)))) == 64:
    raise AssertionError('Exact obligation failed: len(set((tuple(bits[j:j + 6]) for j in range(len(bits) - 5)))) == 64')
xs = realize(bits)
bound, pair = price(bits, xs)
rows.append({'kind': 'deBruijn6', 'N': len(bits), 'choices': ''.join(map(str, bits)), 'source': str(xs[0]), 'source_bits': xs[0].bit_length(), 'p6': 64, 'source_lower': str(bound), 'pair': pair})
print('deBruijn', len(bits), 'p(6)=64 > 6*6', 'source_bits', xs[0].bit_length())
(OUT / 'ge_overlap.json').write_text(json.dumps(rows, indent=2) + '\n')
