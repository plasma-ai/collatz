"""Exact finite evidence for phase-sensitive cycle transfer.

The universal statements are proved on their owning pages. This module
recomputes certificates, finite calibrations and literal counterexamples.
"""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations
from math import comb, gcd, lcm
from pathlib import Path
import importlib.util
import json

from tools import Checker

CHECKER = Checker(quiet=True)
WIKI = Path(__file__).resolve().parents[5]


def check(condition, label):
    if not CHECKER.check(label, bool(condition)):
        raise ValueError(label)


def rho(w, multiplier=3):
    answer = 0
    for i, bit in enumerate(w):
        answer = (multiplier if bit else 1) * answer + bit * 2**i
    return answer


def rotate(w, i=1):
    return w[i:] + w[:i]


def period(w):
    if not w:
        return 0
    prefix, k = [0] * len(w), 0
    for i in range(1, len(w)):
        while k and w[i] != w[k]:
            k = prefix[k - 1]
        if w[i] == w[k]:
            k += 1
        prefix[i] = k
    p = len(w) - prefix[-1]
    return p if len(w) % p == 0 else len(w)


def words(n, k):
    for chosen in combinations(range(n), k):
        picked = set(chosen)
        yield tuple(int(i in picked) for i in range(n))


def path(a, n, multiplier=3, forcing=1):
    states, bits = [a], []
    for _ in range(n):
        bit = a & 1
        bits.append(bit)
        a = (multiplier * a + forcing) // 2 if bit else a // 2
        states.append(a)
    return states, tuple(bits)


def literal_controls():
    rows = []
    for m, c, start, n, k in (
        (3, 1, 1, 2, 1), (3, -1, 5, 3, 2), (3, -1, 17, 11, 7),
        (5, 1, 13, 7, 3), (5, 1, 17, 7, 3), (3, 1, -17, 11, 7),
    ):
        states, w = path(start, n, m, c)
        D = 2**n - m**k
        check(states[-1] == start and len(set(states[:-1])) == n, 'literal primitive control')
        check(sum(w) == k and D * start == c * rho(w, m), 'signed control closure')
        B = abs(c) * (2**(n-k) * (m**k - 2**k) // (m-2)) // abs(D) + 1
        check(max(map(abs, states)) < B, 'control lies in its correct height window')
        rows.append(dict(multiplier=m, forcing=c, start=start, N=n, K=k, B=B))
    return rows


def carries():
    total = 0
    for n in range(1, 13):
        for mask in range(1, 2**n):
            w = tuple((mask >> i) & 1 for i in range(n))
            k = sum(w)
            D = 2**n - 3**k
            if D <= 0:
                continue
            nums = [rho(rotate(w, i)) for i in range(n)]
            c = list(w)
            for h in range(n+2):
                M = 2**h
                residues = [r * pow(D, -1, M) % M for r in nums]
                direct = [(w[i] - 2*residues[(i+1) % n] + 3**w[i]*residues[i]) // M
                          for i in range(n)]
                check(c == direct, 'carry vector equals rational-tail formula')
                check(all(M*c[i] == w[i]-2*residues[(i+1) % n]+3**w[i]*residues[i]
                          for i in range(n)), 'carry numerator divisibility')
                check(all(c[i] in ((-1, 0, 1, 2) if w[i] else (-1, 0)) for i in range(n)),
                      'finite carry alphabet')
                next_residues = [r * pow(D, -1, 2*M) % (2*M) for r in nums]
                check(all(c[i] % 2 == next_residues[i] // M for i in range(n)),
                      'carry parity reads the next bit')
                integral_small = all(r % D == 0 and 0 <= r // D < M for r in nums)
                check((not any(c)) == integral_small, 'extinction equals bounded integer closure')
                c = [(c[i]+3**w[i]*(c[i] % 2)-2*(c[(i+1) % n] % 2)) // 2 for i in range(n)]
            total += 1
    check(total == 6411, 'complete positive-conductor word coverage through length 12')
    return dict(words=total, levels='0 through N+1')


def gap_word(gaps):
    return tuple(bit for e in gaps for bit in (1,) + (0,) * (e-1))


def decorated(a, b, p, s, gaps):
    X, Y, d = 2**a, 3**b, 2*p*s
    check(len(gaps) == b and sum(gaps) == a and min(gaps) >= 1 and gaps[-1] >= 2,
          'permitted base gaps')
    check(X > Y and gcd(p, s) == 1 and min(p, s) >= 2, 'permitted decoration parameters')
    beta = [int((j % 2 == 0 and (j//2) % p == 0) or
                (j % 2 == 1 and (j//2) % s == 0)) for j in range(d)]
    full_gaps = []
    for j in range(d):
        full_gaps.extend(gaps[:-1] + [gaps[-1] + beta[(j+1) % d] - beta[j]])
    w, u = gap_word(full_gaps), gap_word(gaps)
    c, num = rho(u), rho(w)
    Fp, Fs, F2, D = X**(2*p)-Y**(2*p), X**(2*s)-Y**(2*s), X*X-Y*Y, X**d-Y**d
    L = lcm(Fp, Fs)
    check(D % L == 0, 'decorated denominator lcm divides full conductor')
    G = D // L
    q = D // gcd(D, num)
    closed = Fraction(c, 2) * (Fraction(1, X-Y) + Fraction(Y**(2*p-1), Fp)
                                + Fraction(X*Y**(2*s-2), Fs))
    check(Fraction(num, D) == closed, 'decorated geometric closed form')
    check(gcd(Fp, Fs) == F2 and q > 1 and L % q == 0, 'decorated denominator bounds')
    check(num % G == 0 and G*X**(2*p+2*s) > D, 'large proper divisor')
    check(G > X**(d-2*p-2*s), 'secondary divisor bound')
    check(c < X*X < Fp//F2 and c*q % (Fp//F2) == 0, 'nonintegrality obstruction')
    check(period(w) == len(w) == a*d and sum(w) == b*d, 'primitive decorated word')
    return dict(a=a, b=b, p=p, s=s, N=len(w), K=sum(w), denominator_bits=q.bit_length())


def family():
    total = 0
    for a in range(2, 10):
        for b in range(1, a):
            if 2**a <= 3**b:
                continue
            for inner in combinations(range(1, a-1), b-1):
                pos = (0,) + inner
                gaps = [pos[i+1]-pos[i] for i in range(b-1)] + [a-pos[-1]]
                for p, s in ((2, 3), (3, 2), (3, 4), (4, 3)):
                    decorated(a, b, p, s, gaps)
                    total += 1
    check(total == 820, 'complete small-base decoration coverage')
    samples = []
    for a, b in ((5, 3), (8, 5), (65, 41), (485, 306)):
        pos = [i*a//b for i in range(b)]
        gaps = [pos[i+1]-pos[i] for i in range(b-1)] + [a-pos[-1]]
        samples.append(decorated(a, b, 2, 3, gaps))
    return dict(small_checks=total, samples=samples)


def polynomial(n, k, modulus=None):
    layers = [Counter() for _ in range(k+1)]
    layers[0][0] = 1
    for j in range(n):
        nxt = [Counter(p) for p in layers]
        for l in range(k):
            for r, count in layers[l].items():
                exponent = 3*r + 2**j
                if modulus is not None:
                    exponent %= modulus
                nxt[l+1][exponent] += count
        layers = nxt
    check(sum(layers[k].values()) == comb(n, k), 'short polynomial mass')
    return layers[k]


def block_transfer(nmax, ones, blocks, modulus, multiplier=3, forcing=1):
    current = Counter({(0, 0, 0, 0, 0): 1, (1, 0, 1, 1, forcing % modulus): 1})
    for n in range(1, nmax):
        nxt = Counter()
        for (k, m, first, last, r), count in current.items():
            if m+last <= blocks and k+nmax-n-1 >= ones:
                nxt[k, m+last, first, 0, r] += count
            if k < ones and k+nmax-n >= ones:
                nxt[k+1, m, first, 1, (multiplier*r+forcing*2**n) % modulus] += count
        current = nxt
    result = Counter()
    for (k, m, first, last, r), count in current.items():
        if k == ones and m+int(last == 1 and first == 0) == blocks:
            result[r] += count
    return result


def splits():
    asset = WIKI/'theory/g0_cycles/L1144_balanced_phase_split_certificates/evidence/assets/split_certificates.json'
    data = json.loads(asset.read_text())
    short = polynomial(8, 5, 499)
    check(sorted(short) == data['support_8_5_mod499'], 'retained short support regenerated')
    check(len(short) == 56 and set(short.values()) == {1}, 'balanced short support injective')
    left, right = polynomial(13, 8), polynomial(14, 9)
    A, Z, D, G = 8192, 19683, 5077565, 1015513
    mapped = defaultdict(list)
    for r, count in right.items():
        mapped[A*r % G].append((r, count))
    lift = [0]*5
    for r, cr in left.items():
        for s, cs in mapped[-Z*r % G]:
            exponent = Z*r+A*s
            check(exponent % G == 0, 'mixed phase coupling')
            lift[(exponent//G) % 5] += cr*cs
    check(lift == data['mixed_lift_mod5'] == [0, 4, 6, 3, 4], 'mixed zero-fiber lift')
    check(D == 5*G and len(left) == 1287 and len(right) == 2002, 'mixed split exact domain')
    rows = []
    for g, zero, energy in ((13, 144, 284616), (499, 0, 9692), (6487, 0, 2496)):
        h = block_transfer(16, 10, 3, g)
        check(sum(h.values()) == 1920 and h[0] == zero and sum(v*v for v in h.values()) == energy,
              'complete three-block phase transfer')
        rows.append(dict(modulus=g, mass=sum(h.values()), zero=h[0], energy=energy))
    for m, c, a, zero in ((3, 1, 1, 2), (3, -1, 5, 3), (3, -1, 17, 11),
                           (5, 1, 13, 7), (5, 1, 17, 7), (3, 1, -17, 11)):
        x, w = a, []
        for _ in range(100):
            bit = x & 1
            w.append(bit)
            x = (m*x+c)//2 if bit else x//2
            if x == a:
                break
        else:
            raise ValueError('literal control did not return')
        n, k = len(w), sum(w)
        blocks = sum(w[i] and not w[(i+1) % n] for i in range(n))
        h = block_transfer(n, k, blocks, abs(2**n-m**k), m, c)
        check(h[0] == zero, 'signed block-transfer control zero count')
    return dict(short_terms=len(short), mixed_lift=lift, three_block=rows, controls=literal_controls())


def cylinder(w, k, B):
    v = w+w[:k-1]
    r, Y, ceiling = 0, 1, B
    for j, bit in enumerate(v):
        if j < k:
            ceiling = min(ceiling, (2**j*B-r+Y-1)//Y)
        r = (3 if bit else 1)*r + bit*2**j
        Y *= 3 if bit else 1
    M = 2**len(v)
    residue = -r*pow(Y, -1, M) % M
    return int(residue < max(0, ceiling))


def correlations():
    import numpy as np

    n, k, B, chunk = 27, 17, 2**25, 2**19
    totals = Counter()
    for begin in range(0, B, chunk):
        x = np.arange(begin, begin+chunk, dtype=np.int64)
        parity = np.zeros(chunk, dtype=np.int64)
        weight = np.zeros(chunk, dtype=np.int16)
        small = []
        for j in range(n+6):
            if j < 7:
                small.append(x < B)
            bit = x & 1
            parity |= bit << j
            if j < n:
                weight += bit.astype(np.int16)
            x = np.where(bit == 1, (3*x+1) >> 1, x >> 1)
        selected = weight == k
        even = (parity & 1) == 0
        consistency = ((parity >> n) & 1) == (parity & 1)
        totals['even'] += int((selected & even).sum())
        totals['odd'] += int((selected & ~even).sum())
        totals['even_size'] += int((selected & even & small[1]).sum())
        totals['odd_size'] += int((selected & ~even & small[1]).sum())
        totals['even_consistency'] += int((selected & even & small[1] & consistency).sum())
        totals['odd_consistency'] += int((selected & ~even & small[1] & consistency).sum())
        current, size = selected.copy(), selected.copy()
        for j in range(7):
            if j:
                current &= ((parity >> (n+j-1)) & 1) == ((parity >> (j-1)) & 1)
            current &= small[j]
            size &= small[j]
            totals[f'run{j+1}'] += int(current.sum())
            totals[f'size{j+1}'] += int(size.sum())
    expected = dict(even=780718, odd=1327792, even_size=780718, odd_size=884917,
                    even_consistency=390325, odd_consistency=442182)
    expected.update({f'run{i}': v for i, v in enumerate(
        (2108510, 832507, 370959, 171937, 79465, 37537, 17678), 1)})
    expected.update({f'size{i}': v for i, v in enumerate(
        (2108510, 1665635, 1484115, 1375480, 1271925, 1205971, 1143997), 1)})
    check(dict(totals) == expected, 'complete quarter-window correlation coverage')
    check(totals['run4']*8 > totals['size4'], 'fair-bit volume is not an upper bound')
    return dict(totals)


def windows(quick=False):
    total = 0
    for n in range(3, 13):
        B = 2**(n-2)
        for a in range(B):
            states, bits = path(a, 2*n)
            w = bits[:n]
            for k in (1, 2, n//2, n):
                expected = int(max(states[:k]) < B and bits[n:n+k-1] == w[:k-1])
                check(cylinder(w, k, B) == expected, 'interval cylinder versus literal path')
                total += 1
    check(total == 8184, 'small cylinder coverage')
    if quick:
        return dict(cylinders=total, omitted='complete (27,17) correlation check')
    return dict(cylinders=total, correlations=correlations())


def divisors(n):
    return [d for d in range(1, n+1) if n % d == 0]


def mobius(n):
    answer, p = 1, 2
    while p*p <= n:
        if n % p == 0:
            n //= p
            answer = -answer
            if n % p == 0:
                return 0
        p += 1
    return -answer if n > 1 else answer


def collisions():
    total = 0
    for n in range(2, 11):
        for k in range(1, n):
            D = 2**n-3**k
            if D <= 0:
                continue
            for w in words(n, k):
                if period(w) != n:
                    continue
                rr = [rho(rotate(w, i)) for i in range(n)]
                q = D//gcd(D, rr[0])
                for i in range(n):
                    for s in range(1, n):
                        t = sum(w[(i+j) % n] for j in range(s))
                        check(((rr[i]-rr[(i+s) % n]) % D == 0) == ((2**s-3**t) % q == 0),
                              'arc-conductor equivalence')
                total += 1
    check(total > 0, 'nonempty arc coverage')
    groups, necklaces = defaultdict(list), {}
    D = 6487
    for w in words(16, 10):
        if sum(w[i] and not w[(i+1) % 16] for i in range(16)) != 3:
            continue
        check(period(w) == 16, 'primitive three-block word')
        r = rho(w)
        groups[r % D].append(w)
        necklaces[min(rotate(w, i) for i in range(16))] = D//gcd(D, r)
    check(sum(map(len, groups.values())) == 1920 and len(necklaces) == 120, 'complete three-block family')
    for r, group in groups.items():
        if r == 0:
            continue
        for u, v in combinations(group, 2):
            check((rho(rotate(u)) % D == rho(rotate(v)) % D) == (u[0] == v[0]),
                  'collision first-bit propagation')
            check((rho(rotate(u, 15)) % D == rho(rotate(v, 15)) % D) == (u[-1] == v[-1]),
                  'collision last-bit propagation')
    order_totals = []
    for e in (1, 13, 499, 6487):
        value = 0
        for q in necklaces.values():
            common = gcd(e, D//q)
            value += 16*sum(d*mobius(e//d) for d in divisors(common))
        order_totals.append(value)
    check(order_totals == [1920, -48, -1920, 48], 'signed exact-order character totals')
    check(sum(order_totals) == 0 and not groups[0], 'zero-fiber character sum')
    return dict(arc_words=total, three_block_mass=1920, order_totals=order_totals, controls=literal_controls())


def adic():
    total = 0
    for n in range(1, 13):
        M = 2**n
        for mask in range(1, M):
            w = tuple((mask >> i) & 1 for i in range(n))
            Y, num = 3**sum(w), rho(w)
            r = -num*pow(Y, -1, M) % M
            s = num*pow(M, -1, Y) % Y
            check(num == M*s-Y*r, 'two-adic residue identity')
            states, actual = path(r-M, n)
            check(actual == w and max(states) < 0 and states[-1] == s-Y,
                  'negative cone and branch replay')
            total += 1
    check(total == 8178, 'all nonzero words through length twelve')
    return dict(words=total)


def height_profile(n, k):
    M, Y = 2**n, 3**k
    D = M-Y
    B = 2**(n-k)*(Y-2**k)//D+1
    R = Y//2**k-1
    J = R.bit_length()
    counts = [0]*(J+1)
    bounded = [0]*(J+1)
    hist = Counter()
    for a in range(1, B):
        states, w = path(a, n)
        if sum(w) != k:
            continue
        delta = states[-1]-a
        check(abs(delta) <= R and 0 < states[-1] < B, 'compact return band')
        q = D//gcd(D, rho(w))
        check(q == D//gcd(D, delta), 'return denominator formula')
        check(q == 1 or q*B > M, 'nonintegral denominator-height cutoff')
        inside = max(states) < B
        for j in range(J+1):
            if delta % 2**j == 0:
                counts[j] += 1
                bounded[j] += int(inside)
        check((delta % 2**J == 0) == (delta == 0), 'sufficient return bits')
        if inside:
            hist[delta] += 1
    return dict(N=n, K=k, B=B, R=R, J=J, endpoints=counts, bounded=bounded,
                collisions=sum(v*(v-1) for v in hist.values()))


def compact():
    specs = ((2, 1), (8, 5), (13, 8), (16, 10), (21, 13), (24, 15), (27, 17))
    rows = [height_profile(n, k) for n, k in specs]
    check([r['J'] for r in rows] == [0, 3, 5, 6, 8, 9, 10], 'compact-bit domains')
    check([r['endpoints'][-1] for r in rows] == [2, 0, 0, 0, 0, 0, 0], 'retained closure counts')
    check([r['collisions'] for r in rows[1:]] == [18, 0, 32, 6, 48, 652], 'bounded-path collisions')
    check(rows[-1]['bounded'] == [482, 235, 111, 48, 17, 7, 3, 1, 0, 0, 0],
          'bounded (27,17) joint profile')
    family_rows = []
    for a, b in ((5, 3), (8, 5), (65, 41), (485, 306)):
        for r in (2, 3, 4, 8):
            p, s, X, Y = r, r+1, 2**a, 3**b
            n, k = 2*a*p*s, 2*b*p*s
            D = 2**n-3**k
            B = 2**(n-k)*(3**k-2**k)//D+1
            L = lcm(X**(2*p)-Y**(2*p), X**(2*s)-Y**(2*s))
            check(B <= 2**(n-k+a) and L < 2**(2*a*(p+s)), 'family height upper bounds')
            if r >= 4:
                check(k >= a*(2*p+2*s+1) and L*B < 2**n, 'uniform family cutoff range')
            family_rows.append(dict(base=[a, b], r=r, upper_bound_certifies_cutoff=L*B < 2**n))
    states, w = path(171, 27)
    check(sum(w) == 17 and states[-1] == 175 and max(states) == 386, 'bounded nonintegral path')
    check(rho(w) == 1405134527 and gcd(rho(w), 5077565) == 1, 'bounded full-denominator witness')
    return dict(profiles=rows, family=family_rows, controls=literal_controls())


def bounded_collision():
    asset = WIKI/'theory/g0_cycles/L1149_bounded_path_collision_bound/evidence/assets/collision_witness.json'
    data = json.loads(asset.read_text())
    n, k, D, B = data['N'], data['K'], data['D'], data['B']
    check((n, k, D, B) == (46, 29, 1738366812781, 5174657), 'literal counterexample cell')
    check(D == 2**n-3**k and B == 2**(n-k)*(3**k-2**k)//D+1, 'counterexample height formula')
    seen, total = set(), 0
    for key, starts in data['witnesses'].items():
        delta = int(key)
        check(delta != 0 and len(starts) >= 2, 'nonzero nonsingleton group')
        for a in starts:
            check(type(a) is int and a not in seen and 1 <= a <= 78372, 'distinct literal witness start')
            seen.add(a)
            states, w = path(a, n)
            check(sum(w) == k and min(states) > 0 and max(states) < B, 'bounded path domain')
            check(states[-1]-a == delta, 'retained displacement')
            check(rho(w) == D*a+2**n*delta and gcd(D, rho(w)) == 1, 'full denominator affine identity')
            check(period(w) == n, 'witness word primitive')
        total += len(starts)*(len(starts)-1)
    check(len(seen) == 1198 and len(data['witnesses']) == 486, 'witness domain coverage')
    check(total == 2070 == n*(n-1), 'strict collision bound refuted')
    check(max(map(len, data['witnesses'].values())) == 6, 'subset maximum multiplicity')
    return dict(starts=len(seen), groups=len(data['witnesses']), ordered_collisions=total)


def calibration():
    target = WIKI/'research/g0_cycles/integer_root_arithmetic/evidence/util/exact.py'
    spec = importlib.util.spec_from_file_location('integer_root_calibration', target)
    check(spec is not None and spec.loader is not None, 'retained calibration source exists')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    grid = module.block_calibration()
    check(grid['1']['words_tested'] == 3 and grid['2']['words_tested'] == 1596,
          'source-qualified finite remainder coverage')
    rows = []
    for n, k in grid['2']['surviving_cells']:
        H, D = n-k, 2**n-3**k
        for a in range(1, k//2+1):
            b = k-a
            residues = Counter()
            for z in range(1, H):
                if a == b and 2*z >= H:
                    continue
                w = (1,)*a+(0,)*z+(1,)*b+(0,)*(H-z)
                num = 3**b*(3**a-2**a)+2**(a+z)*(3**b-2**b)
                check(num == rho(w) and period(w) == n, 'two-block numerator and primitive coverage')
                for i in range(n):
                    residues[rho(rotate(w, i)) % D] += 1
            if not residues:
                continue
            off = sum(v*(v-1) for v in residues.values())
            check(not residues[0] and off < n*(n-1), 'finite two-block class certificate')
            rows.append((n, k, a, b, off))
    check(len(rows) == 109, 'all nonempty primitive two-block classes in the remainder')
    return dict(one_block_words=3, two_block_words=1596, two_block_classes=len(rows),
                source_qualification='L328 uses a claims-checked, proof-unverified published Rhin proposition')


def failures():
    u = tuple(map(int, '1111110100010'))
    v = tuple(map(int, '0111110001101'))
    Q, D = 14753, 24062143
    check((rho(u), rho(v)) == (8417, 23170) and (rho(u)-rho(v)) % Q == 0,
          'uniform plus-factor injectivity counterexample')
    check(period(u+v) == 26 and D//gcd(D, rho(u+v)) == 1631, 'plus-factor witness is not integer closure')
    left, u = path(432, 27)
    right, v = path(444, 27)
    M, Y = 2**27, 3**17
    check(sum(u) == sum(v) == 17 and (left[-1], right[-1]) == (445, 433),
          'actual positive unit-forcing drift paths')
    check(rho(u)-rho(v) == 12*(M+Y), 'coupled reflection phase relation')
    check(period(u+v) == 54 and Fraction(rho(u+v), M*M-Y*Y) == 432+Fraction(M, M-Y),
          'positive drift does not assert integer closure')
    row = height_profile(21, 13)
    check(row['endpoints'][3] == 6 and row['endpoints'][7] == 1,
          'joint dyadic prefactor-two counterexample counts')
    check(16*row['endpoints'][7] > 2*row['endpoints'][3], 'joint dyadic prefactor two fails')
    counts = row['endpoints']
    prefactor = max(Fraction(2**(j-i)*counts[j], counts[i])
                    for i in range(len(counts)) if counts[i]
                    for j in range(i+1, len(counts)))
    check(prefactor == Fraction(8, 3), 'exact prefactor needed by the retained finite profile')
    states, w = path(573, 21)
    check(states[-1] == 445 and sum(w) == 13, 'literal high-valuation singleton')
    check(max(states) >= row['B'], 'stronger bounded-path filter removes singleton')
    return dict(plus_factor_denominator=1631, reflection_drift=1,
                joint_prefactor_needed=str(prefactor))
