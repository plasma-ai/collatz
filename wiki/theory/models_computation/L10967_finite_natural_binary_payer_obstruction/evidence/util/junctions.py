"""Exact finite counterexample and construction checks for the finite binary payer obstruction.

These checks are author tests, not an asymptotic proof or independent review.
All paths below are literal paths from single ordinary positive integers.
"""
from collections import Counter, deque
from fractions import Fraction
from itertools import product
from math import ceil, gcd
import json
from pathlib import Path
import random
OUT = Path(__file__).resolve().parents[1] / 'output' / 'junctions.json'

def v3(x):
    x = Fraction(x)
    if not x:
        raise AssertionError('failed predicate: x')
    a, b, out = (abs(x.numerator), x.denominator, 0)
    while a % 3 == 0:
        a //= 3
        out += 1
    while b % 3 == 0:
        b //= 3
        out -= 1
    return out

def period(q):
    if not q % 2:
        raise AssertionError('failed predicate: q % 2')
    if q == 1:
        return 1
    r, p = (2 % q, 1)
    while r != 1:
        r = 2 * r % q
        p += 1
    return p

def unit(x):
    return x > 1 and x % 2 == 1 and (x % 3 != 0)

def odd_image(x):
    y = 3 * x + 1
    return y // (y & -y)

def alive_inverse(x, depth):
    chain, vals = ([x], [])
    for _ in range(depth):
        if not unit(chain[-1]):
            raise AssertionError('failed predicate: unit(chain[-1])')
        for e in range(1, 5):
            num = (chain[-1] << e) - 1
            if num % 3 == 0 and unit(num // 3):
                n = num // 3
                if not odd_image(n) == chain[-1]:
                    raise AssertionError('failed predicate: odd_image(n) == chain[-1]')
                chain.append(n)
                vals.append(e)
                break
        else:
            raise AssertionError('no alive inverse')
    return (chain, vals)

def compose(a, b):
    return tuple((b[i] for i in a))

class Morphism:

    def __init__(self, d0, d1):
        self.letters = (tuple(d0), tuple(d1))
        ident = tuple(range(len(d0)))
        self.elts = [ident]
        seen = {ident: 0}
        for x in self.elts:
            for y in self.letters:
                z = compose(x, y)
                if z not in seen:
                    seen[z] = len(self.elts)
                    self.elts.append(z)
        self.trans = [tuple((seen[compose(x, y)] for y in self.letters)) for x in self.elts]
        self.K = len(self.elts)

    def phi(self, word, width):
        q = 0
        for i in range(width):
            q = self.trans[q][word >> i & 1]
        return q

    def alternatives(self, width):
        reps = {0: [0]}
        for i in range(width):
            nxt = {}
            for q, ws in reps.items():
                for d in (0, 1):
                    a = nxt.setdefault(self.trans[q][d], [])
                    for w in ws:
                        if len(a) < 2:
                            a.append(w | d << i)
            reps = nxt
        return reps

    def rigid_dfa_size(self):
        start = (0, frozenset())
        seen = {start}
        queue = deque([start])
        while queue:
            m, ss = queue.popleft()
            for d in (0, 1):
                mm = self.trans[m][d]
                tt = {self.trans[m][1 - d]}
                for s in ss:
                    tt.update(self.trans[s])
                if mm in tt:
                    continue
                z = (mm, frozenset(tt))
                if z not in seen:
                    seen.add(z)
                    queue.append(z)
        return len(seen)

def runs(bits, max_period):
    result = []
    for p in range(1, max_period + 1):
        start = 0
        for j in range(p, len(bits)):
            if bits[j] != bits[j - p]:
                if j - start >= 2 * p:
                    result.append((start, j, p))
                start = j - p + 1
        if len(bits) - start >= 2 * p:
            result.append((start, len(bits), p))
    return result

def from_bits(bits):
    return int(''.join(map(str, reversed(bits))), 2)

def bits(n):
    return [int(c) for c in bin(n)[2:][::-1]]

def run_u(n, a, end, p):
    ell = (end - a) // p * p
    w = n >> a & (1 << p) - 1
    beta = Fraction(w, (1 << p) - 1)
    return (beta + (n >> a + ell), ell, beta)

def check_junctions():
    rng = random.Random(10967)
    transforms = list(product(range(2), repeat=2))
    specs = list(product(transforms, repeat=2))
    specs += [((0,) * d, tuple(((i + 1) % d for i in range(d)))) for d in (3, 4)]
    count, edits, details = (0, 0, [])
    for d0, d1 in specs:
        phi = Morphism(d0, d1)
        N = phi.rigid_dfa_size()
        C = 2 * N
        W = 8 * N + 4 * phi.K + 4
        b = 2 * W
        reps = phi.alternatives(b)
        local = 0
        for _ in range(12):
            p = rng.randint(1, phi.K)
            pat = [rng.randrange(2) for _ in range(p)]
            low = [1] + [rng.randrange(2) for _ in range(2 * W)]
            high = [rng.randrange(2) for _ in range(2 * W)] + [1]
            word = low + pat * ((5 * W + 100 + p - 1) // p) + high
            n = from_bits(word)
            for a, z, pp in runs(word, phi.K):
                if z - a < 4 * W or z + W >= len(word):
                    continue
                pos = z - W
                block = n >> pos & (1 << b) - 1
                rr = reps[phi.phi(block, b)]
                if not len(rr) == 2:
                    raise AssertionError((d0, d1, a, z, pp, 'rigid junction'))
                alt = next((x for x in rr if x != block))
                delta = alt - block
                if not phi.phi(alt, b) == phi.phi(block, b):
                    raise AssertionError('failed predicate: phi.phi(alt, b) == phi.phi(block, b)')
                u, ell, beta = run_u(n, a, pos, pp)
                edited = n + (delta << pos)
                up, lp, betap = run_u(edited, a, pos, pp)
                if not (ell == lp and beta == betap):
                    raise AssertionError('failed predicate: ell == lp and beta == betap')
                if not up - u == delta * 2 ** (pos - a - ell):
                    raise AssertionError('failed predicate: up - u == delta * 2 ** (pos - a - ell)')
                if v3(u) > v3(delta):
                    if not v3(up) == v3(delta):
                        raise AssertionError('failed predicate: v3(up) == v3(delta)')
                if not (edited.bit_length() == n.bit_length() and edited % 2 == 1):
                    raise AssertionError('failed predicate: edited.bit_length() == n.bit_length() and edited % 2 == 1')
                count += 1
                local += 1
                edits += v3(u) > v3(delta)
        details.append({'K': phi.K, 'rigid_states': N, 'W': W, 'junctions': local})
    return {'morphisms': len(specs), 'junctions': count, 'valuation_drops': edits, 'details': details}

def check_three_ancestors():
    phi = Morphism((0, 0, 0), (1, 2, 0))
    b, W = (32, 16)
    reps = phi.alternatives(b)
    checks = []
    for R in (20, 24, 40, 80):
        for den in (1, 7):
            mm = 1200
            while (3 ** R * 2 ** mm - 1) % den:
                mm += 1
            y = (3 ** R * 2 ** mm - 1) // den
            if not unit(y):
                raise AssertionError('failed predicate: unit(y)')
            e0 = 1 if y % 3 == 2 else 2
            ms = [((y << e0 + 2 * i) - 1) // 3 for i in range(3)]
            if not all((ms[i + 1] == 4 * ms[i] + 1 for i in range(2))):
                raise AssertionError('failed predicate: all((ms[i + 1] == 4 * ms[i] + 1 for i in range(2)))')
            rr = max(runs(bits(ms[0]), 6), key=lambda r: r[1] - r[0])
            a, end, p = rr
            if not (end - a > 1000 and end + W < ms[0].bit_length()):
                raise AssertionError('failed predicate: end - a > 1000 and end + W < ms[0].bit_length()')
            pos = end - W
            block = ms[0] >> pos & (1 << b) - 1
            alt = next((w for w in reps[phi.phi(block, b)] if w != block))
            delta = alt - block
            old_u, ell, _ = run_u(ms[0], a, pos, p)
            if not v3(old_u) == R - 1:
                raise AssertionError('failed predicate: v3(old_u) == R - 1')
            candidates = []
            for i, m in enumerate(ms):
                pp = pos + 2 * i
                if not m >> pp & (1 << b) - 1 == block:
                    raise AssertionError('failed predicate: m >> pp & (1 << b) - 1 == block')
                mp = m + (delta << pp)
                if unit(m) and unit(mp):
                    up, ll, _ = run_u(mp, a + 2 * i, pp, p)
                    if not ll == ell:
                        raise AssertionError('failed predicate: ll == ell')
                    if v3(old_u) > v3(delta):
                        if not v3(up) == v3(delta):
                            raise AssertionError('failed predicate: v3(up) == v3(delta)')
                    if not odd_image(m) == y:
                        raise AssertionError('failed predicate: odd_image(m) == y')
                    if not mp.bit_length() == m.bit_length():
                        raise AssertionError('failed predicate: mp.bit_length() == m.bit_length()')
                    D = max(1, v3(up) + 3)
                    chain, vals = alive_inverse(mp, D)
                    A = sum(vals)
                    denominator = (up / 3 ** D).denominator
                    P = period(denominator)
                    if not P > phi.K:
                        raise AssertionError('failed predicate: P > phi.K')
                    lo, hi = (A + a + 2 * i + 2 * P + 4, A + a + 2 * i + ell - 4)
                    zbits = bits(chain[-1])[lo:hi]
                    if not len(zbits) >= 2 * P:
                        raise AssertionError('failed predicate: len(zbits) >= 2 * P')
                    if not all((zbits[j] == zbits[j + P] for j in range(len(zbits) - P))):
                        raise AssertionError('failed predicate: all((zbits[j] == zbits[j + P] for j in range(len(zbits) - P)))')
                    for q in range(1, P):
                        if not any((zbits[j] != zbits[j + q] for j in range(len(zbits) - q))):
                            raise AssertionError('failed predicate: any((zbits[j] != zbits[j + q] for j in range(len(zbits) - q)))')
                    candidates.append({'e': e0 + 2 * i, 'edit_v3': v3(delta), 'D': D, 'period': P, 'overhead': chain[-1].bit_length() - y.bit_length()})
            if not candidates:
                raise AssertionError('failed predicate: candidates')
            checks.append({'R': R, 'denominator': den, 'valid_choices': candidates})
    return checks

def check_density_steering():
    out = []
    for stride, t in ((4, 3), (8, 3), (16, 3), (4, 4), (16, 4), (4, 5)):
        q = 3 ** t
        rho = Fraction(1, stride + 1)
        h = ceil(12 * 3 / rho) + 1
        M = ceil(8 * h * q / (rho * stride))
        body = ('0010' + '0' * (stride - 4)) * M
        raw = '1' + body + '1'
        y = int(raw[::-1], 2)
        if y % 3 == 0:
            raw += '1'
            y = int(raw[::-1], 2)
        if not unit(y):
            raise AssertionError('failed predicate: unit(y)')
        positions = range(1, 1 + stride * M, stride)
        freq, locs = (Counter(), {})
        residue = -3 * 2 % q
        factor = pow(2, stride, q)
        for p in positions:
            freq[residue] += 1
            rr = locs.setdefault(residue, [])
            if len(rr) < h:
                rr.append(p)
            residue = residue * factor % q
        S = {r for r, c in freq.items() if c >= h}
        if not h * (len(S) + 1) > 2 * q:
            raise AssertionError('frequent-residue additive diameter bound')
        if not 2 * sum((c for r, c in freq.items() if r in S)) >= M:
            raise AssertionError('at least half of the editable positions survive')
        prev = {0: None}
        queue = deque([0])
        while queue:
            x = queue.popleft()
            for s in S:
                z = (x + s) % q
                if z not in prev:
                    prev[z] = (x, s)
                    queue.append(z)
        if not set(prev) == set(range(0, q, 3)):
            raise AssertionError('failed predicate: set(prev) == set(range(0, q, 3))')
        e0 = 1 if y % 3 == 2 else 2
        target = -2 * pow(2 ** e0, -1, q) % q
        diff = (target - y) % q
        used = Counter()
        cursor = diff
        while cursor:
            cursor, s = prev[cursor]
            used[s] += 1
        if not sum(used.values()) <= h:
            raise AssertionError('failed predicate: sum(used.values()) <= h')
        edited = y
        for s, count in used.items():
            for p in locs[s][:count]:
                if not edited >> p & 15 == 4:
                    raise AssertionError('failed predicate: edited >> p & 15 == 4')
                edited -= 3 << p
                if not edited >> p & 15 == 1:
                    raise AssertionError('failed predicate: edited >> p & 15 == 1')
        if not (edited % q == target and unit(edited)):
            raise AssertionError('failed predicate: edited % q == target and unit(edited)')
        if not edited.bit_length() == y.bit_length():
            raise AssertionError('failed predicate: edited.bit_length() == y.bit_length()')
        m = ((edited << e0) - 1) // 3
        e = t - 2
        source = 2 ** e * ((m + 1) // 3 ** e) - 1
        cur = source
        for _ in range(e):
            if not unit(cur):
                raise AssertionError('failed predicate: unit(cur)')
            nxt = (3 * cur + 1) // 2
            if not (nxt % 2 == 1 and odd_image(cur) == nxt):
                raise AssertionError('failed predicate: nxt % 2 == 1 and odd_image(cur) == nxt')
            cur = nxt
        if not (cur == m and unit(m) and (odd_image(m) == edited)):
            raise AssertionError('failed predicate: cur == m and unit(m) and (odd_image(m) == edited)')
        out.append({'stride': stride, 'q': q, 'length': y.bit_length(), 'rho': str(rho), 'h_bound': h, 'actual_edits': sum(used.values()), 'frequent_residues': len(S), 'source_length_change': source.bit_length() - y.bit_length()})
    return out

def integer_region_counterexample():
    m = 40
    y = 9 * 2 ** m - 1
    n = (2 * y - 1) // 3
    if not (unit(y) and unit(n) and (odd_image(n) == y)):
        raise AssertionError('failed predicate: unit(y) and unit(n) and (odd_image(n) == y)')
    actual = n >> 1 & (1 << m) - 1
    if not actual == (1 << m) - 1:
        raise AssertionError('failed predicate: actual == (1 << m) - 1')
    return {'source_y': y, 'ancestor_n': n, 'U_over_3': 3, 'window_width': m, 'actual_all_ones': True, 'predicted_fractional_all_zero': True}

def main():
    report = {'integer_region_counterexample': integer_region_counterexample()}
    report['junctions'] = check_junctions()
    report['three_ancestor_unit_repair'] = check_three_ancestors()
    report['density_steering'] = check_density_steering()
    OUT.write_text(json.dumps(report, indent=2) + '\n')
    print(json.dumps({'junctions': report['junctions']['junctions'], 'guarded_families': len(report['three_ancestor_unit_repair']), 'steering_cases': len(report['density_steering']), 'all_checks': 'PASS'}))
if __name__ == '__main__':
    main()
