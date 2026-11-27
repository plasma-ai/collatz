"""Exact first tests for finite nonlinear registers and their moving completion.

The all-parameter arguments are on the owning claim pages. Finite tests do not certify the
proposed 7/10 global growth bound. All routines keep ordinary source integers.
"""
from fractions import Fraction
from functools import lru_cache
import importlib.util
import json
from pathlib import Path
from .local_checks import forward, in_d, v2, data, greedy, BASE
HERE = Path(__file__).resolve().parents[1] / 'assets'
from .common import require

def vp(n, q=3):
    n = abs(n)
    require(n, 'n')
    if n % q:
        return 0
    powers = [q]
    while n % (powers[-1] * powers[-1]) == 0:
        powers.append(powers[-1] * powers[-1])
    out = 0
    for j in range(len(powers) - 1, -1, -1):
        if n % powers[j] == 0:
            n //= powers[j]
            out += 1 << j
    require(n % q, 'n % q')
    return out

def center_step(c, d, q=3):
    return (q ** d * c + 2 ** d) / 2 ** (d + 1)

def center_val(z, c, q=3):
    require(c.denominator % q, 'c.denominator % q')
    return vp(c.denominator * z - c.numerator, q)

@lru_cache(maxsize=200000)
def weighted(z, q=3):
    """Return A, 5*H_(3/5), and complete greedy odd count."""
    a = vp((q * q - 8) * z + 4, q)
    r = vp(2 * z - 1, q)
    if r < 2:
        return (a, 5 * a, 0)
    d = 3 if r >= 3 else 2
    u = 2 ** d * ((2 * z - 1) // q ** d)
    require(4 <= u < z, '4 <= u < z')
    _, old, odd = weighted(u, q)
    return (a, max(5 * a, old + 5 * d - 3 * (d + 1)), odd + d)

def bound(z, u):
    if 2 * u <= 7 * (z.bit_length() - 1):
        return True
    return 1 << 2 * u <= z ** 7

def finite_registers():
    orbit = [Fraction(-4)]
    for _ in range(5):
        orbit.append(center_step(orbit[-1], 3))
    centers = orbit[:-1] + [Fraction(-8, 11), Fraction(-7, 22)]
    k = 5
    require(orbit[k] not in centers, 'orbit[k] not in centers')
    base_m = 1
    root0 = 12 * 8 ** base_m - 4
    rootvals = [center_val(root0, c) for c in centers]
    modulus = 2 * 3 ** (max(rootvals) + 2)
    fixed_output = [vp((orbit[k] - c).numerator) - vp((orbit[k] - c).denominator) for c in centers]
    results = []
    for j in (1, 2, 3):
        m = base_m + j * modulus
        root, z = (12 * 8 ** m - 4, 12 * 9 ** m - 4)
        require([center_val(root, c) for c in centers] == rootvals, '[center_val(root, c) for c in centers] == rootvals')
        got_root, word = greedy(z)
        require(got_root == root and word == (2,) * m, 'got_root == root and word == (2,) * m')
        vals = [center_val(z, c) for c in centers]
        precision = max(vals) + 1
        ternary = 3 ** precision
        dyadic = 1 << 4 * k + 4
        target = -8 * pow(11, -1, dyadic) % dyadic
        u = z + ternary * ((target - z) * pow(ternary, -1, dyadic) % dyadic)
        require(u >= 4 and [center_val(u, c) for c in centers] == vals, 'u >= 4 and [center_val(u, c) for c in centers] == vals')
        y = u
        for _ in range(k):
            require(in_d(y) and v2(y) == 3, 'in_d(y) and v2(y) == 3')
            old = y
            y, _ = forward(y)
            require(8 * ((2 * y - 1) // 27) == old, '8 * ((2 * y - 1) // 27) == old')
        require(in_d(y) and v2(y) == 3, 'in_d(y) and v2(y) == 3')
        require([center_val(y, c) for c in centers] == fixed_output, '[center_val(y, c) for c in centers] == fixed_output')
        results.append(dict(m=m, precision=precision, u_bits=u.bit_length(), root_valuations=rootvals, input_valuations=vals, output_valuations=fixed_output))
    return dict(centers=[str(c) for c in centers], escape_steps=k, escape_center=str(orbit[k]), examples=results)

def completion():
    centers = {Fraction(-4): 0}
    frontier = [(Fraction(-4), 0)]
    for _ in range(8):
        new = []
        for c, t in frontier:
            for d in (2, 3):
                y = center_step(c, d)
                nt = t + d + 1
                if y not in centers or nt < centers[y]:
                    centers[y] = nt
                new.append((y, nt))
        frontier = new
    equal = 0
    for z in range(4, 1 << 10, 4):
        if not in_d(z):
            continue
        a, u, odd = weighted(z)
        root, word = greedy(z)
        epsilon = vp(2 * root - 1)
        require(epsilon in (0, 1) and a == vp(z + 4), 'epsilon in (0, 1) and a == vp(z + 4)')
        full = odd + epsilon
        direct = max((center_val(z, c) for c in centers))
        direct_weighted = max((5 * center_val(z, c) - 3 * t for c, t in centers.items()))
        require(direct <= full and direct_weighted <= u, 'direct <= full and direct_weighted <= u')
        if len(word) <= 8:
            require((direct, direct_weighted) == (full, u), '(direct, direct_weighted) == (full, u)')
            equal += 1
    return dict(distinct_centers=len(centers), depth=8, exact_matches=equal)

def power_run_lifts():
    examples = []
    for n in range(1, 13):
        precision = 4 * n + 2
        m = 1
        for j in range(4, precision + 1):
            modulus = 1 << j
            target = 9 * pow(11, -1, modulus) % modulus
            if pow(3, m, modulus) != target:
                m += 1 << j - 3
            require(pow(3, m, modulus) == target, 'pow(3, m, modulus) == target')
        require(m % 2, 'm % 2')
        rec = dict(blocks=n, exponent=m, exponent_bits=m.bit_length(), dyadic_precision=precision)
        if n <= 4:
            root = 4 * (3 ** m - 1)
            z = root
            for _ in range(n):
                require(in_d(z) and v2(z) == 3, 'in_d(z) and v2(z) == 3')
                z, _ = forward(z)
                require(in_d(z), 'in_d(z)')
            require((1 << 4 * n) * z < 4 * 3 ** (m + 3 * n), '(1 << 4 * n) * z < 4 * 3 ** (m + 3 * n)')
            ancestor = 12 * (1 << 3 * ((m - 1) // 2)) - 4
            require(vp(2 * ancestor - 1) == 1, 'vp(2 * ancestor - 1) == 1')
            require(vp(root + 4) == m, 'vp(root + 4) == m')
            require(vp(z + 4) == 2, 'vp(z + 4) == 2')
            rec.update(source_bits=root.bit_length(), end_bits=z.bit_length(), weighted_lower_numerator=5 * m + 3 * n)
        examples.append(rec)
    return examples

def growth_first_tests():
    checked = 0
    for z in range(4, 1 << 18, 4):
        if in_d(z):
            require(bound(z, weighted(z)[1]), 'bound(z, weighted(z)[1])')
            checked += 1
    records = []
    for row in json.loads((HERE / 'ordinary_roots.json').read_text()):
        z = row['root']
        cuts = 0
        while in_d(z):
            require(bound(z, weighted(z)[1]), 'bound(z, weighted(z)[1])')
            cuts += 1
            z, _ = forward(z)
        records.append(cuts)
    powers = []
    for a in (40806, 1778076):
        z = 7 * (3 ** (3 * a + 2) - 1) // 22
        aval, u = (4, 3 * a + 8)
        cuts = 0
        maxu = u
        while in_d(z):
            require(bound(z, u), 'bound(z, u)')
            cuts += 1
            maxu = max(maxu, u)
            d = v2(z)
            z, _ = forward(z)
            aval = aval + 2 if d == 2 else 2
            u = max(5 * aval, u + 5 * d - 3 * (d + 1))
        powers.append(dict(a=a, cuts=cuts, max_weighted_numerator=maxu))
    nonpowers = []
    for name in ('weak_fake', 'strong_fake'):
        obj = json.loads((BASE / 'terminal_bank/evidence/assets' / f'{name}.json').read_text())
        z = 7 * (int(obj['U_hex'], 16) - 1) // 22
        aval, u, odd = weighted(z)
        require(odd == 0, 'odd == 0')
        cuts = 0
        maxu = u
        while in_d(z):
            require(bound(z, u), 'bound(z, u)')
            cuts += 1
            maxu = max(maxu, u)
            old = z
            d = v2(z)
            z, _ = forward(z)
            if cuts == 1 and d == 2 and (old % 3 == 0):
                aval, u, _ = weighted(z)
            else:
                aval = aval + 2 if d == 2 else 2
                u = max(5 * aval, u + 5 * d - 3 * (d + 1))
        nonpowers.append(dict(name=name, cuts=cuts, max_weighted_numerator=maxu))
    path = BASE / 'power_separation/joint_residue_transfer/evidence/util/cuts.py'
    spec = importlib.util.spec_from_file_location('literal_periodic_cuts', path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    periods = []
    for word, n, c in (((2, 3), 58, 68), ((2, 3), 59, 76), ((2, 2, 3), 151, 268), ((2, 2, 3), 149, 352), ((2, 2, 3), 213, 940), ((2, 3, 3), 33, 2512), ((2, 3, 3), 37, 2044)):
        fixture = module.periodic_fixture(word, n, c)
        require(fixture, 'fixture')
        info, z = fixture
        root, past = greedy(z)
        aval = vp(root + 4)
        u = 5 * aval
        for d in past:
            aval = aval + 2 if d == 2 else 2
            u = max(5 * aval, u + 5 * d - 3 * (d + 1))
        endpoint_u = u
        cuts = 0
        while in_d(z):
            require(bound(z, u), 'bound(z, u)')
            cuts += 1
            d = v2(z)
            z, _ = forward(z)
            aval = aval + 2 if d == 2 else 2
            u = max(5 * aval, u + 5 * d - 3 * (d + 1))
        periods.append(dict(period=info['period'], n=n, C=c, U=endpoint_u, future_cuts=cuts, guard=[info[k] for k in ('s', 'd', 'kappa', 'delta', 'e')]))
    return dict(small_integers=checked, record_roots=len(records), record_cuts=sum(records), powers=powers, nonpowers=nonpowers, periodic=periods)

def controls():
    y, cost = forward(4, 3, -1)
    require(y == 4 and cost == 3, 'y == 4 and cost == 3')
    z = 14743768
    start = z
    t = o = 0
    values = []
    for d in (3, 3, 2, 2, 2, 3):
        require(z % 3 == 1 and in_d(z) and (v2(z) == d), 'z % 3 == 1 and in_d(z) and (v2(z) == d)')
        values.append(weighted(z, 5)[1])
        z, dt = forward(z, 5, 1)
        t += dt
        o += d
    require(z == 214550063188 and z % 3 == 1 and in_d(z), 'z == 214550063188 and z % 3 == 1 and in_d(z)')
    values.append(weighted(z, 5)[1])
    require((5 ** o) ** 7 > 1 << 7 * t + 10 * o - 6 * t, '(5 ** o) ** 7 > 1 << 7 * t + 10 * o - 6 * t')
    return dict(signed_fixed_center=4, signed_potential='infinite', quinary_start=start, quinary_end=z, T=t, O=o, quinary_weighted_values=values, quinary_consumer_does_not_exclude=True)

def targeted_tests():
    two_run_cuts = 0
    for m in range(1, 602, 2):
        root = 4 * (3 ** m - 1)
        z = root
        n = 0
        while in_d(z):
            u = 5 * m + 3 * n
            require((11 * 3 ** m - 9) % (1 << 4 * n) == 0, '(11 * 3 ** m - 9) % (1 << 4 * n) == 0')
            require(5 * n < 5 + 2 * m, '5 * n < 5 + 2 * m')
            require(bound(z, u), 'bound(z, u)')
            two_run_cuts += 1
            if v2(z) != 3:
                break
            z, _ = forward(z)
            n += 1
    cuts = 0
    sources = 0
    failures = []
    for m in range(1, 65):
        for h in range(4, 257, 4):
            if h % 3 == 0:
                continue
            z = h * 3 ** m - 4
            if not in_d(z):
                continue
            sources += 1
            cut = 0
            while in_d(z):
                u = weighted(z)[1]
                if not bound(z, u):
                    failures.append(dict(m=m, h=h, cut=cut, z=z, U=u))
                cuts += 1
                cut += 1
                z, _ = forward(z)
    return dict(two_run_sources=301, two_run_cuts=two_run_cuts, targeted_sources=sources, targeted_cuts=cuts, failures=failures)
