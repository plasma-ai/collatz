"""Exact first tests of bounded-edit residue steering for finite group layers.

No enumeration here proves the general theorem; see the owning _proof.md.
Inputs, digit order, edits, ordinary inverse paths, and loss bounds are exact.
"""
from collections import defaultdict, deque, Counter
from itertools import product
from math import gcd
from pathlib import Path
import json
import random

def report_path():
    output = Path(__file__).resolve().parents[1] / 'output'
    output.mkdir(exist_ok=True)
    return output / (Path(__file__).stem + '.json')


def f12(w):
    cnt = [[0, 0], [0, 0]]
    z = o = total = 0
    for d in w:
        if d:
            total += 2 * cnt[z % 2][o % 2 ^ 1]
            o += 1
        else:
            cnt[z % 2][o % 2] += 1
            z += 1
    return total

def f8(w):
    parity = 0
    a = b = ab = ba = total = 0
    for d in w:
        if d:
            parity ^= 1
        elif parity == 0:
            total += ab
            ba += b
            a += 1
        else:
            total += ba
            ab += a
            b += 1
    return total

def matrices8():
    aa = []
    for d in (0, 1):
        m = [[0] * 8 for _ in range(8)]
        for layer in range(4):
            for p in (0, 1):
                m[2 * layer + p][2 * layer + (p ^ d)] = 1
        if d == 0:
            m[0][2] = m[3][5] = m[4][6] = 1
        aa.append(m)
    return aa

def matrix_f8(w):
    aa = matrices8()
    v = [1, 1] + [0] * 6
    for d in w:
        v = [sum((v[i] * aa[d][i][j] for i in range(8))) for j in range(8)]
    return v[6] + v[7]

def integer(w):
    return int(''.join(map(str, reversed(w))), 2)

def odd_map(n):
    t = 3 * n + 1
    return t // (t & -t)

def basis(modulus, steps):
    previous = {0: None}
    distance = {0: 0}
    todo = deque([0])
    while todo:
        r = todo.popleft()
        for s in steps:
            t = (r + s) % modulus
            if t not in previous:
                previous[t] = (r, s)
                distance[t] = distance[r] + 1
                todo.append(t)
    return (previous, distance)

def test_basis():
    cases = 0
    for mask in range(1 << 8):
        a = [0] + [i + 1 for i in range(8) if mask >> i & 1]
        _, ds = basis(9, a)
        g = gcd(9, *a)
        if not set(ds) == set(range(0, 9, g)):
            raise AssertionError('set(ds) == set(range(0, 9, g))')
        if not max(ds.values()) <= 2 * 9 // len(a) + 1:
            raise AssertionError('max(ds.values()) <= 2 * 9 // len(a) + 1')
        cases += 1
    rng = random.Random(318)
    for q in (27, 81, 243):
        for _ in range(60):
            a = [0] + [i for i in range(1, q) if rng.randrange(5) == 0]
            _, ds = basis(q, a)
            g = gcd(q, *a)
            if not set(ds) == set(range(0, q, g)):
                raise AssertionError('set(ds) == set(range(0, q, g))')
            if not max(ds.values()) <= 2 * q // len(a) + 1:
                raise AssertionError('max(ds.values()) <= 2 * q // len(a) + 1')
            cases += 1
    return cases

def test_noncommuting_group():
    ident = (0, 1, 2)
    generators = ((1, 0, 2), (1, 2, 0))

    def mul(a, b):
        return tuple((b[a[i]] for i in range(3)))

    def value(w):
        a = ident
        for d in w:
            a = mul(a, generators[d])
        return a
    order = 6
    words = {(ident, 0): ()}
    todo = deque(words)
    while todo:
        g, r = todo.popleft()
        for d in (0, 1):
            st = (mul(g, generators[d]), (r + 1) % order)
            if st not in words:
                words[st] = words[g, r] + (d,)
                todo.append(st)
    width = order * (6 + 1)
    rng = random.Random(31)
    for _ in range(200):
        u = tuple((rng.randrange(2) for _ in range(width)))
        v = words[value(u), width % order]
        missing = width - len(v)
        if not (missing >= order and missing % order == 0):
            raise AssertionError('missing >= order and missing % order == 0')
        v0 = v + (0,) * missing
        v1 = v + (1,) * order + (0,) * (missing - order)
        other = v0 if u != v0 else v1
        if not (len(other) == len(u) and other != u and (value(other) == value(u))):
            raise AssertionError('len(other) == len(u) and other != u and (value(other) == value(u))')
    reset = (0, 0, 0)
    cycle = generators[1]
    for width in range(1, 11):
        all_cycle = ident
        for _ in range(width):
            all_cycle = mul(all_cycle, cycle)
        count = 0
        for w in product((0, 1), repeat=width):
            a = ident
            for d in w:
                a = mul(a, cycle if d else reset)
            count += a == all_cycle
        if not count == 1:
            raise AssertionError('count == 1')
    fibers = defaultdict(list)
    for w in product((0, 1), repeat=4):
        a = ident
        for d in w:
            a = mul(a, cycle if d else reset)
        fibers[a].append(w)
    if not [ws[0] for ws in fibers.values() if len(ws) == 1] == [(1, 1, 1, 1)]:
        raise AssertionError('[ws[0] for ws in fibers.values() if len(ws) == 1] == [(1, 1, 1, 1)]')
    return {'group': 'S3', 'width': 42, 'words_checked': 200, 'reset_unique_products_lengths': list(range(1, 11))}

def candidate(kind, length, seed):
    rng = random.Random(seed)
    if kind == 'ones':
        w = [1] * length
    elif kind == 'alternating':
        w = [1 - i % 2 for i in range(length)]
    elif kind == 'runs':
        block = max(2, int(length ** (2 / 3)))
        w = [int(i % (block + 1) == 0) for i in range(length)]
    else:
        w = [rng.randrange(2) for _ in range(length)]
    w[0] = w[-1] = 1
    if integer(w) % 3 == 0:
        w[1] ^= 1
    if not integer(w) % 3:
        raise AssertionError('integer(w) % 3')
    return w

def steer(kind, e):
    h = 73
    q = 3 ** (e + 2)
    period = 3 ** (e + 1)
    blocks = h * 4 * period + 100
    w = candidate(kind, 2 * blocks + 3, 100 * e + 17)
    initial = integer(w)
    a = 1 if initial % 3 == 2 else 2
    desired = -2 * pow(2 ** a, -1, q) % q
    target = (desired - initial) % q
    if not target % 3 == 0:
        raise AssertionError('target % 3 == 0')
    locations = defaultdict(list)
    power = 2
    for j in range(blocks):
        pos = 1 + 2 * j
        old = w[pos] + 2 * w[pos + 1]
        delta = 3 - 2 * old
        locations[delta * power % q].append(pos)
        power = power * 4 % q
    available = sorted((s for s, loc in locations.items() if len(loc) >= h))
    if not len(available) * 36 >= q:
        raise AssertionError('len(available) * 36 >= q')
    previous, distances = basis(q, available)
    subgroup_index = gcd(q, *available)
    if not subgroup_index in (1, 3):
        raise AssertionError('subgroup_index in (1, 3)')
    if not set(previous) == set(range(0, q, subgroup_index)):
        raise AssertionError('set(previous) == set(range(0, q, subgroup_index))')
    if not max(distances.values()) <= h:
        raise AssertionError('max(distances.values()) <= h')
    if not target in previous:
        raise AssertionError('target in previous')
    needed = []
    r = target
    while r:
        r, s = previous[r]
        needed.append(s)
    if not len(needed) <= h:
        raise AssertionError('len(needed) <= h')
    modified = w[:]
    used = []
    for s in needed:
        pos = locations[s].pop()
        modified[pos] ^= 1
        modified[pos + 1] ^= 1
        used.append(pos)
    y = integer(modified)
    if not len(set(used)) == len(used):
        raise AssertionError('len(set(used)) == len(used)')
    if not y.bit_length() == initial.bit_length():
        raise AssertionError('y.bit_length() == initial.bit_length()')
    if not (y % 2 and y % 3 and (y % q == desired)):
        raise AssertionError('y % 2 and y % 3 and (y % q == desired)')
    m = (2 ** a * y - 1) // 3
    if not ((2 ** a * y - 1) % 3 == 0 and (m + 1) % (2 * 3 ** (e + 1)) == 0):
        raise AssertionError('(2 ** a * y - 1) % 3 == 0 and (m + 1) % (2 * 3 ** (e + 1)) == 0')
    n = 2 ** e * ((m + 1) // 3 ** e) - 1
    if not (n > 1 and n % 3 == 2):
        raise AssertionError('n > 1 and n % 3 == 2')
    z = n
    for _ in range(e):
        if not 3 * z + 1 & -(3 * z + 1) == 2:
            raise AssertionError('3 * z + 1 & -(3 * z + 1) == 2')
        z = odd_map(z)
        if not (z > 1 and z % 3):
            raise AssertionError('z > 1 and z % 3')
    if not (z == m and odd_map(m) == y):
        raise AssertionError('z == m and odd_map(m) == y')
    if not 3 * m + 1 & -(3 * m + 1) == 2 ** a:
        raise AssertionError('3 * m + 1 & -(3 * m + 1) == 2 ** a')
    rows = {}
    for label, fun, bound in (('C2xC2_quadratic', f12, 4 * len(w)), ('C2_cubic', f8, len(w) ** 2)):
        before, after = (fun(w), fun(modified))
        if not abs(after - before) <= len(needed) * bound:
            raise AssertionError('abs(after - before) <= len(needed) * bound')
        nw = list(map(int, bin(n)[:1:-1]))
        rows[label] = {'before': before, 'after': after, 'edit_loss': before - after, 'source': fun(nw), 'loss_bound': len(needed) * bound}
    return {'kind': kind, 'e': e, 'length': len(w), 'q': q, 'available_residues': len(available), 'subgroup_index': subgroup_index, 'basis_diameter': max(distances.values()), 'edit_positions': used, 'edits': len(needed), 'preparatory_valuation': a, 'source_bits': n.bit_length(), 'target_mod_q': y % q, 'readers': rows}

def main():
    rng = random.Random(331)
    for _ in range(400):
        w = [rng.randrange(2) for _ in range(rng.randrange(1, 50))]
        if not f8(w) == matrix_f8(w):
            raise AssertionError('f8(w) == matrix_f8(w)')
    local = 0
    for length in range(2, 11):
        for w in product((0, 1), repeat=length):
            for pos in range(length - 1):
                v = list(w)
                v[pos] ^= 1
                v[pos + 1] ^= 1
                if not abs(f12(v) - f12(w)) <= 4 * length:
                    raise AssertionError('abs(f12(v) - f12(w)) <= 4 * length')
                if not abs(f8(v) - f8(w)) <= length ** 2:
                    raise AssertionError('abs(f8(v) - f8(w)) <= length ** 2')
                local += 1
    rows = [steer(kind, e) for e in (1, 3, 5) for kind in ('ones', 'alternating', 'runs', 'random')]
    cubic = []
    for rr in (3, 9, 15, 21):
        run = rr ** 2
        w = [1] + ([0] * run + [1]) * rr
        if integer(w) % 3 == 0:
            w.append(1)
        n_active = rr * run
        expected = n_active ** 3 * (rr ** 2 - 1) // (24 * rr ** 2)
        if not (f8(w) == expected and integer(w) % 3):
            raise AssertionError('f8(w) == expected and integer(w) % 3')
        cubic.append({'R': rr, 'run': run, 'L': len(w), 'value': expected})
    preconditioning = []
    for depth in (1, 2, 3, 4):
        power3 = depth + 2
        shift = 1000
        y = 3 ** power3 * 2 ** shift - 1
        current = [(y, 0)]
        for _ in range(depth):
            nxt = []
            for z, length in current:
                for a in range(1, 5):
                    if (2 ** a * z - 1) % 3 == 0:
                        n = (2 ** a * z - 1) // 3
                        if n > 1 and n % 3:
                            if not odd_map(n) == z:
                                raise AssertionError('odd_map(n) == z')
                            nxt.append((n, length + 1))
            current = nxt
        if not current:
            raise AssertionError('current')
        zeros = max((n.bit_length() - n.bit_count() for n, _ in current))
        if not zeros < 50:
            raise AssertionError('zeros < 50')
        preconditioning.append({'depth': depth, 'R': power3, 'shift': shift, 'alive_endpoints': len(current), 'max_zeros': zeros})
    adaptive = []
    for rr in range(1, 9):
        shift = 1000 + (1 - rr - 1000) % 6
        y = 3 ** rr * 2 ** shift - 1
        x = 2 ** (rr + shift) - 1
        n = (4 * x - 1) // 3
        if not (x % 3 and n % 3 and (odd_map(n) == x)):
            raise AssertionError('x % 3 and n % 3 and (odd_map(n) == x)')
        z = x
        for _ in range(rr):
            if not 3 * z + 1 & -(3 * z + 1) == 2:
                raise AssertionError('3 * z + 1 & -(3 * z + 1) == 2')
            z = odd_map(z)
        if not z == y:
            raise AssertionError('z == y')
        zeros = n.bit_length() - n.bit_count()
        if not zeros * 3 > n.bit_length():
            raise AssertionError('zeros * 3 > n.bit_length()')
        adaptive.append({'R': rr, 'source_bits': n.bit_length(), 'target_bits': y.bit_length(), 'source_zeros': zeros})
    result = {'basis_cases': test_basis(), 'matrix8_checks': 400, 'local_edits': local, 'group_checks': test_noncommuting_group(), 'steering': rows, 'cubic_group_family': cubic, 'fixed_depth_failure': preconditioning, 'adaptive_first_test': adaptive}
    report_path().write_text(json.dumps(result, indent=2) + '\n')
    print('PASS', result['basis_cases'], 'additive sets;', local, 'local edits')
    for row in rows:
        print(row['kind'], row['e'], row['length'], 'edits', row['edits'], 'diameter', row['basis_diameter'], 'shrink', row['length'] - row['source_bits'], 'losses', [v['edit_loss'] for v in row['readers'].values()])
if __name__ == '__main__':
    main()
