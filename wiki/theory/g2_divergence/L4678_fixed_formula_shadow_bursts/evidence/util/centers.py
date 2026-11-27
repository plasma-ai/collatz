"""Integer shadow transport and paid negative-center contact tests."""
from fractions import Fraction as F
from pathlib import Path
from math import ceil, log2
import json
import sys
from common import ASSETS, OUTPUT, require
from model import A, B0, next_state
from core import T, E, seed, word
from families import inverse_word, tq

def v2(n):
    require(n, 'centers.py: obligation 16')
    return (n & -n).bit_length() - 1

def negative_center(residue, bits):
    """A short negative center from upper semiconvergents; not an optimum claim."""
    modulus = 2 ** bits
    a, b = (residue, modulus)
    pp, qp, p, q = (0, 1, 1, 0)
    candidates = []
    while b:
        digit, rem = divmod(a, b)
        for k in {1, 2, digit - 1, digit}:
            if not 1 <= k <= digit:
                continue
            numer, denom = (pp + k * p, qp + k * q)
            if denom <= 0 or denom % 2 == 0:
                continue
            u = numer * modulus - residue * denom
            if u > 0:
                center = F(-u, denom)
                require(center.denominator % 2, 'centers.py: obligation 37')
                require((center.numerator - residue * center.denominator) % modulus == 0, 'centers.py: obligation 38')
                candidates.append(center)
        pp, qp, p, q = (p, q, pp + digit * p, qp + digit * q)
        a, b = (b, rem)
    fallback = F(-(modulus - residue), 1)
    candidates.append(fallback)
    return min(candidates, key=lambda z: abs(z.numerator) + z.denominator)

def native_cycle(start, p, sigma):
    x, seen, vals, bits = (start, set(), [], [])
    while x not in seen:
        seen.add(x)
        vals.append(x)
        bits.append(x % 2)
        x = (p * x + sigma) // 2 if x % 2 else x // 2
    require(x == start, 'centers.py: obligation 52')
    return (vals, bits)

def controls():
    out = []
    for p, sigma, inputs in ((3, -1, (1, 5, 17)), (5, 1, (1, 13, 17))):
        cycles = [native_cycle(x, p, sigma) for x in inputs]
        x, y = (5, 17) if p == 3 else (1, 13)
        a0, delta = (F(4096), 0)
        z = lambda t: (p - 2) * t + sigma
        count, odd_even = (0, [])
        for t in range(70):
            aa = a0 * F(p) ** delta
            carry = aa * z(x) - z(y)
            eps, eta = (x % 2, y % 2)
            xx = (p * x + sigma) // 2 if eps else x // 2
            yy = (p * y + sigma) // 2 if eta else y // 2
            dd = delta + eta - eps
            ap = a0 * F(p) ** dd
            cc = ap * z(xx) - z(yy)
            require(cc == (p ** eta * carry - sigma * (1 - eta) + sigma * ap * (1 - eps)) / 2, 'centers.py: obligation 73')
            if carry > 0 and cc > 0:
                W, WW = (F(z(y)) / carry, F(z(yy)) / cc)
                rat = (1 + F(sigma * (1 - eta), p ** eta * z(y))) / (1 + F(sigma) * (ap * (1 - eps) - (1 - eta)) / (p ** eta * carry))
                require(WW / W == rat, 'centers.py: obligation 77')
                count += 1
                if eta == 1 and eps == 0:
                    require((WW > W) == (sigma == -1), 'centers.py: obligation 80')
                    odd_even.append(t)
            x, y, delta = (xx, yy, dd)
        require(odd_even, 'centers.py: obligation 83')
        out.append(dict(p=p, sigma=sigma, cycles=[dict(start=s, values=cy[0], bits=''.join(map(str, cy[1]))) for s, cy in zip(inputs, cycles)], potential_checks=count, odd_output_even_input=odd_even, potential_increases_on_these_steps=sigma == -1))
    return out

def main():
    obj = json.loads((ASSETS / 'circuits.json').read_text())
    x, y = (int(obj['final']['n']), int(obj['final']['source']))
    es, hs = (list(map(int, obj['final']['input_bits'])), list(map(int, obj['final']['output_bits'])))
    de, b, states, count = (0, B0, [], 0)
    for t in range(len(es) + 1):
        aa = A * F(3) ** de
        states.append((de, b, -b / aa - 1))
        if t == len(es):
            break
        eps, dd, bb = next_state(de, b, hs[t])
        require(eps == es[t], 'centers.py: obligation 103')
        if de <= 0 and dd <= 0:
            h, hh = (-de, -dd)
            N, NN = (-64 * 3 ** h * b, -64 * 3 ** hh * bb)
            require(N.denominator == NN.denominator == 1, 'centers.py: obligation 107')
            N, NN = (int(N), int(NN))
            U = 3 * N // 2 if N % 2 == 0 else (N + 43) // 2
            require(hh == h + eps - hs[t], 'centers.py: obligation 110')
            require(NN == U - 32 * (1 - hs[t]) * 3 ** hh, 'centers.py: obligation 111')
            count += 1
        x, y, de, b = (T(x), T(y), dd, bb)
    rows = []
    for cir in obj['circuits']:
        K = cir['K']
        u = cir['return_time'] - cir['reset'] - K
        de, b, qx = states[u]
        require(qx > 0 and de < 0 and (qx.denominator in (1, 43)), 'centers.py: obligation 119')
        h, c = (-de, -b)
        residue = qx.numerator * pow(qx.denominator, -1, 2 ** K) % 2 ** K
        center = negative_center(residue, K)
        num, den = (-center.numerator, center.denominator)
        N = -64 * 3 ** h * b
        require(N.denominator == 1, 'centers.py: obligation 125')
        contact = den * (int(N) - 43) + 43 * num
        height = num + den
        B = ceil(c)
        require(contact > 0 and v2(contact) >= K, 'centers.py: obligation 129')
        require(2 ** K <= contact <= (64 * B + 43) * 3 ** h * height, 'centers.py: obligation 130')
        require(word(residue, K) == es[u:u + K], 'centers.py: obligation 131')
        rows.append(dict(clock=u, K=K, h=h, carry=str(b), center=str(center), primitive_height=height, height_bits=log2(height), contact_precision=v2(contact), coefficient_bound=64 * B + 43, total_budget_bits=log2(64 * B + 43) + h * log2(3) + log2(height)))
    v = list(map(int, '101101010'))
    period = [1] * 8 + [0]
    fixed = F(E(period), 2 ** len(period) - 3 ** sum(period)) - 1
    center = inverse_word(fixed, v)
    require(center < 0 and center.denominator % 2, 'centers.py: obligation 140')
    height = abs(center.numerator) + center.denominator
    uniform_constant = 19 + height.bit_length()
    require(2112 * 3 ** 5 + 301 < 2 ** 19, 'centers.py: obligation 143')
    require(3 * uniform_constant < 60 * 148, 'centers.py: obligation 144')
    preload = json.loads((OUTPUT / 'preload.json').read_text())
    require(preload['rows'][0]['least_j'] == 148 and preload['rows'][0]['period'] == 1024, 'centers.py: obligation 146')
    for row in preload['rows']:
        K, j = (row['burst_length'], row['chosen_j'])
        require(j % 1024 == 148 and K < 2 * j + uniform_constant, 'centers.py: obligation 152')
        modulus = 2 ** K
        qres = (-7 + 2112 * pow(3, 5 + j, modulus) * pow(43, -1, modulus)) % modulus
        require((center.numerator - center.denominator * qres) % modulus == 0, 'centers.py: obligation 155')
        require(3 * K - 66 * j < 0, 'centers.py: obligation 156')
    require(count == 768 and len(es) - count == 17, 'complete declared integer-chart domain')
    require(center == F(-2053975, 489969) and height == 2543944 and uniform_constant == 41,
            'fixed-center all-parameter constants')
    require([r['center'] for r in rows] == ['-63901/29789', '-3747/67099',
            '-15460223/9534607', '-2288755481/1432945793',
            '-17866216978659137/18441220605734145', '-608466874877/16201203709'],
            'six displayed negative centers')
    result = dict(integer_transport_checks=count, circuit_centers=rows, preload_center=str(center), preload_center_height=height, preload_uniform_constant=uniform_constant, controls=controls())
    require([(r['potential_checks'], len(r['odd_output_even_input'])) for r in result['controls']]
            == [(70, 15), (70, 18)], 'signed and quinary control coverage')
    (OUTPUT / 'centers.json').write_text(json.dumps(result, indent=2) + '\n')
    print('transport', count, 'center', center, 'height', height, 'C', uniform_constant, flush=True)
    for row in rows:
        print(row, flush=True)
    print('controls', [(z['p'], z['sigma'], z['potential_checks'], len(z['odd_output_even_input'])) for z in result['controls']], flush=True)
if __name__ == '__main__':
    main()
