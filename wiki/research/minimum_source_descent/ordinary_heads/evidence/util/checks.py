"""Exact small cross-checks and native controls for the attack deductions."""
import json
from fractions import Fraction as F
from itertools import product
from pathlib import Path
from .scale_graph import delta, decode, graph, run
from .words import D1, info, source, follow
from .kernels import exact_table

def collapse(R, depths):
    o = R.count('1')
    z = R.count('0')
    alpha = F(2 ** o * (2 ** z - 1), D1(R))
    if not 0 < alpha < 1:
        raise ValueError('Exact obligation: 0 < alpha < 1')
    q = alpha.denominator
    if not q % 3:
        raise ValueError('Exact obligation: q % 3')
    bits = ''.join(('1' * d + R for d in depths)) + '1' * (max(depths) + 4)
    n = source(bits)
    period = 2 ** len(bits)
    n += period * ((-1 - n) * pow(period, -1, q) % q)
    if (n + 1) % 3 == 0:
        n += period * q
    b = alpha * (n + 1) - 1
    if not (b.denominator == 1 and 0 < b < n and (n + 1) % 3):
        raise ValueError('Exact obligation: b.denominator == 1 and 0 < b < n and (n + 1) % 3')
    x, y = (n, int(b))
    ax = ay = F(1)
    for d in depths:
        wi = '1' * d + R
        wo = '1' * (d + o) + '0' * z
        x, y = (follow(x, wi), follow(y, wo))
        nx, ox, _ = info(wi)
        ny, oy, _ = info(wo)
        ax *= F(3 ** ox, 2 ** nx)
        ay *= F(3 ** oy, 2 ** ny)
        if not (y + 1 == alpha * (x + 1) and ax == ay):
            raise ValueError('Exact obligation: y + 1 == alpha * (x + 1) and ax == ay')
    return dict(word=R, deposit=D1(R), price=str(alpha), native_denominator=q, output='0' * z, odd_run_extension=o, depths=depths, source=str(n), donor=str(b))

def native_cycle(n, m, c):
    x = n
    states = []
    bits = ''
    while x not in states:
        states.append(x)
        bit = x % 2
        bits += str(bit)
        x = (m * x + c) // 2 if bit else x // 2
    if not x == n:
        raise ValueError('Exact obligation: x == n')
    clock = F(m ** bits.count('1'), 2 ** len(bits))

    def dep(w):
        D = 0
        for j, bit in enumerate(w):
            D = m * D if bit == '1' else D + 2 ** j
        return D
    prices = {R: str(F(2 ** R.count('1') * (2 ** R.count('0') - 1), dep(R))) for R in ('010', '0110110', '01110110', '01011110')}
    return dict(multiplier=m, constant=c, states=states, word=bits, clock=str(clock), completion='zero' if clock > 1 else 'infinite', native_collapse_prices=prices)

def main():
    index = {}
    checked = 0
    for length in range(1, 15):
        ws = ['0'] if length == 1 else ['0' + ''.join(s) + '0' for s in product('01', repeat=length - 2)]
        for w in ws:
            d = delta(w)
            if not 1 <= d <= 2 ** w.count('0') - 1:
                raise ValueError("Exact obligation: 1 <= d <= 2 ** w.count('0') - 1")
            out, status = decode(d, w.count('0'))
            if not (out == w and status == 'decoded'):
                raise ValueError("Exact obligation: out == w and status == 'decoded'")
            if not d not in index:
                raise ValueError('Exact obligation: d not in index')
            index[d] = w
            checked += 1
    rows = [run(['010', '0110110']), run(['01110110', '01011110'])]
    state_checks = 0
    for row in rows:
        for g in row['graphs']:
            u = F(g['p'], g['q'])
            for phi, edges in g['edges'].items():
                for R, edge in edges.items():
                    k = u * F(3) ** phi * delta(R)
                    budget = phi + R.count('0') - g['lower']
                    known = index.get(k)
                    if known is not None and known.count('0') <= budget:
                        if not edge.get('output') == known:
                            raise ValueError("Exact obligation: edge.get('output') == known")
                    if edge.get('output'):
                        if not delta(edge['output']) == k:
                            raise ValueError("Exact obligation: delta(edge['output']) == k")
                    state_checks += 1
    tables = [[F(1)]]
    for j in range(1, 7):
        tables.append(exact_table(j, tables[-1]))
    kernel_checks = 0
    for j in range(1, 7):
        for y in range(1, 121):
            if not tables[j][y % 3 ** j] <= F(5, 4) * y * y:
                raise ValueError('Exact obligation: tables[j][y % 3 ** j] <= F(5, 4) * y * y')
            kernel_checks += 1
    positive = [collapse('010', [8, 9, 10, 11, 12, 13, 14, 15]), collapse('010' + '1' * 9 + '0110110', [8, 12, 16, 20, 24, 28, 32, 36]), collapse('01110110' + '1' * 9 + '01011110', [8, 12, 16, 20, 24, 28, 32, 36])]
    for row in positive:
        R = row['word']
        z = R.count('0')
        o = R.count('1')
        a = F(row['price'])
        if not a * D1(R) != F(2 ** o * (2 ** z - 1) + 1):
            raise ValueError('Exact obligation: a * D1(R) != F(2 ** o * (2 ** z - 1) + 1)')
        if not (a * (int(row['source']) + 2) - 1).denominator != 1:
            raise ValueError("Exact obligation: (a * (int(row['source']) + 2) - 1).denominator != 1")
    controls = [native_cycle(n, 3, -1) for n in (1, 5, 17)] + [native_cycle(n, 5, 1) for n in (1, 13, 17)]
    out = dict(direct_core_word_checks=checked, state_cross_checks=state_checks, ordinary_kernel_checks=kernel_checks, positive_classes=positive, controls=controls, scope='Author checks of stated identities; no ordinary infinite tape or target proof')
    Path(__file__).resolve().parents[1].joinpath('output', 'checks.json').write_text(json.dumps(out, indent=2) + '\n')
    print(json.dumps({k: v for k, v in out.items() if k not in ('positive_classes', 'controls')}))
    print(json.dumps([dict(word=r['word'], price=r['price'], q=r['native_denominator']) for r in positive]))
    print(json.dumps([dict(mult=r['multiplier'], constant=r['constant'], clock=r['clock']) for r in controls]))
if __name__ == '__main__':
    main()
