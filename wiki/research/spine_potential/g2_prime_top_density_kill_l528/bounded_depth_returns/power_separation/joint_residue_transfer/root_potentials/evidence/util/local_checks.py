"""Exact root and potential checks on ordinary starting integers.

Replays the potential obstructions independently, checks exit conventions,
fixed power and periodic fixtures and both nonpowers; no asymptotic inference.
"""
from fractions import Fraction
import importlib.util
import json
from pathlib import Path
import random
import sys
HERE = Path(__file__).resolve().parents[1] / 'assets'
BASE = Path(__file__).resolve().parents[5]
from .common import require

def v2(z):
    require(z, 'z')
    return (z & -z).bit_length() - 1

def in_d(z):
    return z >= 4 and v2(z) in (2, 3)

def forward(z, base=3, sign=1):
    d = v2(z)
    require(d in (2, 3), 'd in (2, 3)')
    y, rem = divmod(base ** d * z + sign * 2 ** d, 2 ** (d + 1))
    require(not rem, 'not rem')
    return (y, d + 1)

def replay(z):
    start = z
    accepted = 0
    word = []
    while in_d(z):
        y, cost = forward(z)
        if not in_d(y):
            return (accepted, accepted + cost, ''.join(word), v2(y))
        accepted += cost
        word.append(str(v2(z)))
        z = y
        require(accepted < 1000000, 'accepted < 1000000')
    return (0, 0, '', v2(z))

def greedy(z):
    reverse = []
    while True:
        found = False
        for d in (3, 2):
            if (2 * z - 1) % 3 ** d == 0:
                u = 2 ** d * ((2 * z - 1) // 3 ** d)
                if u >= 4:
                    require(in_d(u) and forward(u)[0] == z, 'in_d(u) and forward(u)[0] == z')
                    z = u
                    reverse.append(d)
                    found = True
                    break
        if not found:
            return (z, tuple(reversed(reverse)))

def data(word, base=3, sign=1):
    t = o = e = 0
    for d in word:
        e = base ** d * e + sign * 2 ** (t + d)
        t += d + 1
        o += d
    return (t, o, e)

def K(z):
    cap = 1 << z.bit_length()
    k, p = (0, 1)
    while p <= cap:
        p *= 3
        k += 1
    return k

def counts(z, width):
    answer = [0] * (1 << width)
    shifted = z << width - 1
    mask = (1 << width) - 1
    for _ in range(z.bit_length() + width - 1):
        answer[shifted & mask] += 1
        shifted >>= 1
    return answer

def check_potentials():
    total = late = 0
    for filename in ('digit_edges.json', 'late_digit_edges.json', 'amortized_digit_edges.json'):
        for row in json.loads((HERE / filename).read_text()):
            w = row['width']
            witnesses = row.get('exact_positive_dependence')
            nonpositive = False
            if witnesses is None:
                if 'nonnegative_weight_obstruction' in row:
                    witnesses = row['nonnegative_weight_obstruction']
                    nonpositive = True
                else:
                    witnesses = [dict(row['equal_counts'], weight='1')]
            combined = [Fraction(0) for _ in range(1 << w)]
            charge = Fraction(0)
            for r in witnesses:
                z, y = (r['z'], r['y'])
                require(in_d(z) and in_d(y), 'in_d(z) and in_d(y)')
                nxt = z
                time = 0
                for _ in range(row.get('blocks', 1)):
                    nxt, dt = forward(nxt)
                    time += dt
                    require(in_d(nxt), 'in_d(nxt)')
                require(nxt == y and time == r['time'], "nxt == y and time == r['time']")
                weight = Fraction(r['weight'])
                require(weight > 0, 'weight > 0')
                a, b = (counts(z, w), counts(y, w))
                combined = [x + weight * (i - j) for x, i, j in zip(combined, a, b)]
                charge += weight * r['time']
                if 'root' in r:
                    p = r['root']
                    t = 0
                    for d in map(int, r['prefix_word']):
                        require(in_d(p) and v2(p) == d, 'in_d(p) and v2(p) == d')
                        p, cost = forward(p)
                        t += cost
                        require(in_d(p), 'in_d(p)')
                    require(p == z and t == r['prefix_time'] and (t >= r['root'].bit_length()), "p == z and t == r['prefix_time'] and (t >= r['root'].bit_length())")
                    literal_root, pastword = greedy(z)
                    require(sum((d + 1 for d in pastword)) >= literal_root.bit_length(), 'sum((d + 1 for d in pastword)) >= literal_root.bit_length()')
                    late += 1
                total += 1
            require((all((x <= 0 for x in combined)) if nonpositive else not any(combined)) and charge > 0, '(all((x <= 0 for x in combined)) if nonpositive else not any(combined)) and charge > 0')
    print(json.dumps(dict(potential_witness_edges=total, late_witness_edges=late, exact_positive_dependences_verified=True)), flush=True)

def theorem_r():
    rng = random.Random(4761)
    checked = boundaries = 0
    for _ in range(4000):
        word = tuple((rng.choice((2, 3)) for _ in range(rng.randrange(3, 45))))
        t, o, e = data(word)
        z = e * pow(2, -t, 3 ** o) % 3 ** o
        if not in_d(z):
            continue
        r, v = greedy(z)
        t, o, e = data(v)
        if o < K(z):
            continue
        require((1 << t) * z == 3 ** o * r + e, '(1 << t) * z == 3 ** o * r + e')
        require(z == e * pow(2, -t, 3 ** o) % 3 ** o, 'z == e * pow(2, -t, 3 ** o) % 3 ** o')
        require(r == -e * pow(3, -o, 1 << t) % (1 << t), 'r == -e * pow(3, -o, 1 << t) % (1 << t)')
        require(4 <= r < z and r < 1 << t, '4 <= r < z and r < 1 << t')
        require(e < 4 * 3 ** o, 'e < 4 * 3 ** o')
        sf, pf, _, _ = replay(z)
        sr, pr, _, _ = replay(r)
        require(sr == t + sf and pr == t + pf, 'sr == t + sf and pr == t + pf')
        pred, _ = forward(r) if len(v) == 1 else (None, None)
        if v:
            d = v[-1]
            pred = 2 ** d * ((2 * z - 1) // 3 ** d)
            _, preword = greedy(pred)
            if sum(preword) < K(pred):
                s = o - K(z)
                require(s in (0, 1, 2), 's in (0, 1, 2)')
                require(6 * 3 ** s * (r + 4) > 1 << t, '6 * 3 ** s * (r + 4) > 1 << t')
                boundaries += 1
        checked += 1
    print(json.dumps(dict(root_theorem_checks=checked, literal_boundaries=boundaries, strict_and_permissive_composition=True)), flush=True)

def controls():
    out = []
    for name in ('weak_fake.json', 'strong_fake.json'):
        obj = json.loads((BASE / 'terminal_bank/evidence/assets' / name).read_text())
        u = int(obj['U_hex'], 16)
        z, rem = divmod(7 * (u - 1), 22)
        require(not rem, 'not rem')
        r, v = greedy(z)
        accepted, permissive, word, exitdepth = replay(z)
        out.append(dict(name=name, bits=z.bit_length(), root_same=r == z, past=sum(v), accepted=accepted, permissive=permissive, blocks=len(word), exit_depth=exitdepth))
    for a in (40806, 1778076):
        power = 3 ** (3 * a + 2)
        z, rem = divmod(7 * (power - 1), 22)
        require(not rem, 'not rem')
        r, rem = divmod((28 << 4 * a) - 8, 11)
        require(not rem and r.bit_length() == 4 * a + 2, 'not rem and r.bit_length() == 4 * a + 2')
        accepted, permissive, word, exitdepth = replay(z)
        t = o = e = 0
        y = z
        for d in map(int, word):
            y, cost = forward(y)
            e = 3 ** d * e + 2 ** (t + d)
            t += cost
            o += d
            require(22 * (1 << t) * y - (22 * e - 7 * 3 ** o) == 7 * 3 ** o * power, '22 * (1 << t) * y - (22 * e - 7 * 3 ** o) == 7 * 3 ** o * power')
        out.append(dict(a=a, accepted=accepted, permissive=permissive, word=word, root_bits=r.bit_length(), strict_root_run=4 * a + 3 + accepted, permissive_root_run=4 * a + 3 + permissive, exit_depth=exitdepth))
    y, cost = forward(4, 3, -1)
    require(y == 4 and cost == 3, 'y == 4 and cost == 3')
    r = 14743768
    y = r
    word = (3, 3, 2, 2, 2, 3)
    t, o, e = data(word, 5, 1)
    for d in word:
        require(in_d(y) and y % 3 == 1 and (v2(y) == d), 'in_d(y) and y % 3 == 1 and (v2(y) == d)')
        y, _ = forward(y, 5, 1)
    require(y == 214550063188 and in_d(y) and (y % 3 == 1), 'y == 214550063188 and in_d(y) and (y % 3 == 1)')
    require((1 << t) * y == 5 ** o * r + e, '(1 << t) * y == 5 ** o * r + e')
    require(y >= 5 ** o and r >= 1 << t, 'y >= 5 ** o and r >= 1 << t')
    out.append(dict(quinary_start=r, end=y, T=t, O=o, failed_boundary_height=True))
    print(json.dumps(dict(controls=out)), flush=True)

def periodic():
    path = BASE / 'power_separation/joint_residue_transfer/evidence/util/cuts.py'
    sp = importlib.util.spec_from_file_location('cuts4', path)
    module = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(module)
    out = []
    for word, n, c in (((2, 3), 58, 68), ((2, 3), 59, 76), ((2, 2, 3), 151, 268), ((2, 2, 3), 149, 352), ((2, 2, 3), 213, 940), ((2, 3, 3), 33, 2512), ((2, 3, 3), 37, 2044)):
        fixture = module.periodic_fixture(word, n, c)
        require(fixture is not None, 'fixture is not None')
        info, y = fixture
        t, o, e = data(word)
        q = 3 ** o - (1 << t)
        r, rem = divmod(c * (1 << n * t) - e, q)
        require(not rem, 'not rem')
        require(q * y + e == c * 3 ** (n * o), 'q * y + e == c * 3 ** (n * o)')
        actual, pastword = greedy(y)
        require(actual == r and pastword == word * n and (r < 1 << n * t), 'actual == r and pastword == word * n and (r < 1 << n * t)')
        require(c == e * pow(2, -n * t, q) % q, 'c == e * pow(2, -n * t, q) % q')
        sf, pf, w, ed = replay(y)
        sr, pr, _, _ = replay(r)
        require(sr == n * t + sf and pr == n * t + pf, 'sr == n * t + sf and pr == n * t + pf')
        out.append(dict(period=''.join(map(str, word)), n=n, C=c, t=t, o=o, guard=[info[k] for k in ('s', 'd', 'kappa', 'delta', 'e')], accepted=sf, permissive=pf, word=w, exit_depth=ed))
    print(json.dumps(dict(periodic=out)), flush=True)

def local_families():
    residues = []
    for j in range(1, 7):
        q = 1 << j
        z = 64 * q * 101 - 4
        y, cost = forward(z)
        require(in_d(z) and in_d(y) and ((y - z) % q == 0) and (y > z), 'in_d(z) and in_d(y) and ((y - z) % q == 0) and (y > z)')
        residues.append(dict(j=j, z=z, y=y))
    jumps = []

    def v3(x):
        k = 0
        while x % 3 == 0:
            x //= 3
            k += 1
        return k
    for m in (7, 15, 31, 63):
        u = 4 * (3 ** m - 1)
        z, cost = forward(u)
        require(v2(u) == 3 and in_d(z), 'v2(u) == 3 and in_d(z)')
        require(greedy(z)[1][-1] == 3, 'greedy(z)[1][-1] == 3')
        jumps.append(dict(kind='three_to_two', m=m, z=z, u=u, before=[v3(z + 4), v3(11 * z + 8)], after=[v3(u + 4), v3(11 * u + 8)]))
    for m in (8, 28, 48, 68):
        u, rem = divmod(28 * 3 ** m - 8, 11)
        require(not rem, 'not rem')
        z, cost = forward(u)
        require(v2(u) == 2 and in_d(z) and (2 * z - 1) % 27, 'v2(u) == 2 and in_d(z) and (2 * z - 1) % 27')
        jumps.append(dict(kind='two_to_three', m=m, z=z, u=u, before=[v3(z + 4), v3(11 * z + 8)], after=[v3(u + 4), v3(11 * u + 8)]))
    chains = []
    for m in (1, 2, 4, 16, 64):
        z = 12 * 9 ** m - 4
        r, word = greedy(z)
        require(word == (2,) * m and r == 12 * 8 ** m - 4, 'word == (2,) * m and r == 12 * 8 ** m - 4')
        require(v3(z + 4) - v3(r + 4) == 2 * m, 'v3(z + 4) - v3(r + 4) == 2 * m')
        require(v3(11 * z + 8) - v3(11 * r + 8) == 1, 'v3(11 * z + 8) - v3(11 * r + 8) == 1')
        chains.append(dict(m=m, z=z, root=r, past_time=3 * m, before=[v3(z + 4), v3(11 * z + 8)], after=[v3(r + 4), v3(11 * r + 8)]))
    r = 906522348200680
    word = tuple(map(int, '3333333332233'))
    z = r
    t = o = 0
    for d in word:
        require(v2(z) == d, 'v2(z) == d')
        z, cost = forward(z)
        t += cost
        o += d
    y, cost = forward(z)
    require(z == 362547701837884220 and y == 407866164567619748, 'z == 362547701837884220 and y == 407866164567619748')
    require(t == 50 and t >= r.bit_length() and (cost == 3), 't == 50 and t >= r.bit_length() and (cost == 3)')
    carry = []
    for j in range(1, 7):
        before = 3 ** o * r % (1 << j)
        after = 3 ** (o + 2) * r % (1 << j)
        require(before == after, 'before == after')
        carry.append(before)
    print(json.dumps(dict(residue_loops=residues, valuation_jumps=jumps, inverse_two_chains=chains, late_carry_loop=dict(root=r, prefix_time=t, odd_count=o, z=z, y=y, states_mod_2_through_64=carry))), flush=True)
