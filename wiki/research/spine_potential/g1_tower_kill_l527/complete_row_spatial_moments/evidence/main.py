"""Author checks of complete-row spatial moments and ordered reset budgets.

Checks polynomial identities, three moment balances, moving right boundaries,
whole-word integrality, cut flux through every reset, and a certified interval
for the irregular word's discounted low-strip current. Uses integer/Fraction
arithmetic. Infinite deductions are in the owning page, not inferred from a
finite orbit sample. No network, Lean, or external inputs. Typical runtime is
under a minute. Full coverage is the default and only mode.

Run from the repository root:
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/complete_row_spatial_moments/evidence/main.py
"""

from fractions import Fraction as F
import json
from pathlib import Path

from tools import Checker, evidence_parser

checker = Checker(quiet=True)


def check(ok, message):
    if not checker.check(message, bool(ok)):
        raise RuntimeError(message)


def trim(a):
    a = list(a)
    while a and a[-1] == 0:
        a.pop()
    return a


def add(a, b, scale=1):
    z = a[:] + [0] * max(0, len(b) - len(a))
    for i, v in enumerate(b):
        z[i] += scale * v
    return trim(z)


def shift(a, n):
    return [0] * n + a if a else []


def mul_linear(a, p):
    return add([p * x for x in a], shift(a, 1), -2)


def value(a, s):
    z = F(0)
    for x in reversed(a):
        z = z * s + x
    return z


def moments(a):
    return [sum(i**j * x for i, x in enumerate(a)) for j in range(3)]


def expansion(n, p=3):
    a = []
    while n:
        digit = 2 * n % p
        a.append(digit)
        n = (2 * n - digit) // p
    return a


def integrality(a, p):
    L = len(a)
    P = sum(x * p**i * 2 ** (L - 1 - i) for i, x in enumerate(a))
    check(P % 2**L == 0, 'whole-word integrality')
    return P // 2**L


def right_moments(a):
    L = len(a)
    return [sum((L - 1 - i) ** j * x for i, x in enumerate(a)) for j in range(3)]


def moving_boundary(a, b):
    ma, mb = moments(a), moments(b)
    dm = [y - x for x, y in zip(ma, mb)]
    la, lb = len(a), len(b)
    delta, old, new = lb - la, la - 1, lb - 1
    expected = [
        dm[0],
        new * dm[0] - dm[1] + delta * ma[0],
        new**2 * dm[0]
        - 2 * new * dm[1]
        + dm[2]
        + delta * (2 * old + delta) * ma[0]
        - 2 * delta * ma[1],
    ]
    ra, rb = right_moments(a), right_moments(b)
    check(
        [y - x for x, y in zip(ra, rb)] == expected, 'moving support boundary moments'
    )


def half(a, p, start=0):
    b, carries = [], []
    z = start
    for digit in a:
        out = (digit - 2 * z) * pow(2, -1, p) % p
        nz = (2 * z + 2 * out - digit) // p
        check(0 <= nz <= 2, 'carry range')
        b.append(out)
        carries.append(nz)
        z = nz
    rhs = add(mul_linear(carries, p), [-2 * start])
    rhs = add(rhs, [0] * len(a) + [2 * z])
    check(add([2 * x for x in b], a, -1) == rhs, 'row polynomial')
    ma, mb, mc = moments(a), moments(b), moments(carries)
    L = len(a)
    expected = [
        (p - 2) * mc[0] - 2 * start + 2 * z,
        (p - 2) * mc[1] - 2 * mc[0] + 2 * L * z,
        (p - 2) * mc[2] - 4 * mc[1] - 2 * mc[0] + 2 * L**2 * z,
    ]
    check([2 * y - x for x, y in zip(ma, mb)] == expected, 'row moments')
    return trim(b), trim(carries), z


def minus_append(a, p):
    raw = [-1] + a
    z, out, debt = 0, [], []
    for digit in raw:
        nz, b = divmod(2 * z + digit, p)
        out.append(b)
        debt.append(-nz)
        z = nz
    check(z == 0, 'signed normalization right boundary')
    check(all(x >= 0 for x in debt), 'signed carries nonnegative after negation')
    check(trim(out) == add(raw, mul_linear(debt, p)), 'signed append polynomial')
    return trim(out), trim(debt)


def steps(seed, count, p=3, c=1):
    n, a = seed, expansion(seed, p)
    rows = []
    for t in range(count):
        check(integrality(a, p) == n, 'fixed-seed row value')
        parity = n % 2
        if parity:
            b, carry = ([1] + a, []) if c == 1 else minus_append(a, p)
            nn = (p * n + c) // 2
        else:
            b, carry, z = half(a, p)
            check(z == 0, 'complete row terminal zero')
            nn = n // 2
        check(nn > 0, 'positive row domain')
        check(b == expansion(nn, p), 'independent division expansion')
        check(integrality(b, p) == nn, 'next-row integrality')
        moving_boundary(a, b)
        rows.append(dict(t=t, n=n, a=a, b=b, bit=parity, carry=carry))
        n, a = nn, b
    return rows


def temporal(rows, p, c, sample):
    E = O = 0
    # Nonnegative-power ordered identity, updated without reordering resets.
    initial = rows[0]['a']
    source, current = [], []
    fvals = {s: F(0) for s in sample}
    qvals = {s: F(0) for s in sample}
    telescope_moments = [F(0), F(0), F(0)]
    for row in rows:
        a, b, bit, C = (row[k] for k in ['a', 'b', 'bit', 'carry'])
        ma, mb, mc = moments(a), moments(b), moments(C)
        if bit:
            expected = [ma[0] + c, ma[1] + ma[0], ma[2] + 2 * ma[1] + ma[0]]
            expected = [
                x + y
                for x, y in zip(
                    expected,
                    [
                        (p - 2) * mc[0],
                        (p - 2) * mc[1] - 2 * mc[0],
                        (p - 2) * mc[2] - 4 * mc[1] - 2 * mc[0],
                    ],
                )
            ]
            check(mb == expected, 'odd moments including signed correction')
            increment = [c, ma[0], 2 * ma[1] + ma[0]]
            increment = [
                x + y
                for x, y in zip(
                    increment,
                    [
                        (p - 2) * mc[0],
                        (p - 2) * mc[1] - 2 * mc[0],
                        (p - 2) * mc[2] - 4 * mc[1] - 2 * mc[0],
                    ],
                )
            ]
            source = add(shift(source, 1), [c * 2**E])
            current = add(shift(current, 1), [2**E * x for x in C])
        else:
            increment = [
                F((p - 2) * mc[0] - ma[0], 2),
                F((p - 2) * mc[1] - 2 * mc[0] - ma[1], 2),
                F((p - 2) * mc[2] - 4 * mc[1] - 2 * mc[0] - ma[2], 2),
            ]
            current = add(current, [2**E * x for x in C])
        telescope_moments = [x + y for x, y in zip(telescope_moments, increment)]
        for s in sample:
            factor = F(2**E) / s ** (O + bit)
            fvals[s] += c * factor if bit else 0
            qvals[s] += factor * value(C, s)
        O += bit
        E += 1 - bit
        lhs = [2**E * x for x in b]
        rhs = add(add(shift(initial, O), source), mul_linear(current, p))
        check(trim(lhs) == rhs, 'complete ordered polynomial telescope')
        check(
            telescope_moments == [y - x for x, y in zip(moments(initial), mb)],
            'summed spatial moment balances',
        )
        for s in sample:
            end = F(2**E) / s**O * value(b, s)
            check(
                end == value(initial, s) + fvals[s] + (p - 2 * s) * qvals[s],
                'weighted energy telescope',
            )
    return {
        'steps': len(rows),
        'odd': O,
        'even': E,
        'start_length': len(initial),
        'end_length': len(rows[-1]['b']),
        'min_length': min(len(row['a']) for row in rows),
        'max_length': max(len(row['a']) for row in rows),
        'initial_moments': moments(initial),
        'end_moments': moments(rows[-1]['b']),
        'energy': [
            {
                's': str(s),
                'initial': str(value(initial, s)),
                'injection': str(fvals[s]),
                'current': str(qvals[s]),
                'end': str(F(2**E) / s**O * value(rows[-1]['b'], s)),
            }
            for s in sample
        ],
    }


def schedule(blocks):
    return [
        (v := 4 + (i + 1).bit_length() - 1 + i.bit_count() % 2, v // 2)
        for i in range(1, blocks + 1)
    ]


def realizer(word, p=3, c=1):
    A, B = 1, 0
    for t, bit in enumerate(word):
        if bit:
            A *= p
            B = p * B + c * 2**t
    return -B * pow(A, -1, 2 ** len(word)) % 2 ** len(word)


def block_cut(rows, d, e, p=3, s=F(2)):
    check(all(row['bit'] for row in rows[:d]), 'odd block')
    check(all(not row['bit'] for row in rows[d : d + e]), 'even block')
    first = rows[d]
    check(first['a'][:d] == [1] * d, 'appended prefix')
    check(first['carry'][:d] == [1] * d, 'complete first carry strip')
    check(
        first['b']
        == trim(
            [(p + 1) // 2]
            + [(p - 1) // 2] * (d - 1)
            + expansion((rows[0]['n'] - 1) // 2, p)
        ),
        'exact first-reset suffix identity',
    )
    Hlow, Htail, Z = [], [], 0
    for j, row in enumerate(rows[d : d + e]):
        prefix = row['a'][:d] + [0] * max(0, d - len(row['a']))
        low, C, z = half(prefix, p)
        check(low == trim(row['b'][:d]), 'cropped output')
        Hlow = add(Hlow, [2**j * x for x in C])
        Htail = add(Htail, [2**j * x for x in row['carry'][d:]])
        Z += 2**j * z
    V = rows[d + e - 1]['b'][:d]
    suffix = rows[d + e - 1]['b'][d:]
    suffix_integer = integrality(suffix, p)
    check(
        2**e * suffix_integer == rows[0]['n'] - Z,
        'full boundary flux equals exact integer suffix subtraction',
    )
    check(suffix == expansion(suffix_integer, p), 'canonical boundary suffix')
    if e <= d:
        check(
            (1 + (p - 2) * Z) % 2**e == 0, 'transported boundary integrality congruence'
        )
        if p == 3:
            check(Z == 2**e - 1, 'exact boundary flux in long odd-run rectangle')
    rhs = add(add([1] * d, mul_linear(Hlow, p)), [0] * d + [2 * Z])
    check(trim([2**e * x for x in V]) == rhs, 'all-reset cut flux')
    strip = value([1] * d, s) / s**d
    injection = sum((1 / s**j for j in range(1, d + 1)), F(0))
    check(strip == injection, 'first-strip current equals odd injection')
    full = (
        sum(
            (2**j * value(row['carry'], s) for j, row in enumerate(rows[d : d + e])),
            F(0),
        )
        / s**d
    )
    return {
        'd': d,
        'e': e,
        'Z': Z,
        'suffix_integer': str(suffix_integer),
        'first_strip': str(strip),
        'odd_injection': str(injection),
        'low_all_resets': str(value(Hlow, s) / s**d),
        'tail_all_resets': str(value(Htail, s)),
        'full_current': str(full),
        'net_spend': str((2 * s - p) * full - injection),
        'start_potential': str(value(rows[0]['a'], s)),
        'end_potential': str(F(2**e) / s**d * value(rows[d + e - 1]['b'], s)),
        'prefix_moments': moments([1] * d),
        'low_carry_moments': moments(Hlow),
    }


def low_prefix(d, e, p=3):
    a, H, Z = [1] * d, [], 0
    for j in range(e):
        b, C, z = half(a + [0] * (d - len(a)), p)
        H = add(H, [2**j * x for x in C])
        Z += 2**j * z
        a = b
    check(
        trim([2**e * x for x in a])
        == add(add([1] * d, mul_linear(H, p)), [0] * d + [2 * Z]),
        'intrinsic all-reset cut identity',
    )
    return H, Z, a


def low_current_interval():
    total, weight = F(0), F(1)
    blocks = schedule(33)
    for d, e in blocks[:32]:
        H, _, _ = low_prefix(d, e)
        total += weight * value(H, F(2)) / 2**d
        weight *= F(2**e, 2**d)
    # In prose: R_i 2^e_i has successive ratio at most 1/4, since
    # d_i>=6 and e_(i+1)-e_i<=1. Each low current <=2 R_i 2^e_i.
    tail = F(8, 3) * weight * 2 ** blocks[32][1]
    lo, hi = F(7695763597586, 10**12), F(7695763597587, 10**12)
    check(lo < total and total + tail < hi, 'certified all-reset low-current interval')
    return {
        'partial': str(total),
        'tail_bound': str(tail),
        'lower': str(lo),
        'upper': str(hi),
    }


def run():
    out = {}
    out['fixed_orbits'] = []
    for p, c, n, N, s in [
        (3, 1, 27, 180, F(2)),
        (3, -1, 5, 30, F(2)),
        (5, 1, 1, 50, F(3)),
        (5, 1, 7, 256, F(3)),
    ]:
        rows = steps(n, N, p, c)
        res = temporal(rows, p, c, [F(1), F(p, 2), s])
        out['fixed_orbits'].append({'p': p, 'c': c, 'seed': n, **res})
    out['long_carry'] = []
    for d in [2, 4, 8, 16, 32, 64, 128]:
        e = (3**d - 1 & -(3**d - 1)).bit_length() - 1
        rows = steps(2**d - 1, d + e)
        temporal(rows, 3, 1, [F(2)])
        out['long_carry'].append(block_cut(rows, d, e))
    out['five_long_carry'] = []
    for d in [2, 4, 8, 16, 32, 64]:
        seed = (2**d - 1) // 3
        end = (5**d - 1) // 3
        e = (end & -end).bit_length() - 1
        rows = steps(seed, d + e, 5, 1)
        temporal(rows, 5, 1, [F(3)])
        out['five_long_carry'].append(block_cut(rows, d, e, 5, F(3)))
    out['irregular'] = []
    for p, c in [(3, 1), (3, -1), (5, 1)]:
        for blocks in [4, 8, 16, 32]:
            spec = schedule(blocks)
            word = [b for d, e in spec for b in [1] * d + [0] * e]
            seed = realizer(word, p, c)
            rows = steps(seed, len(word), p, c)
            check([r['bit'] for r in rows] == word, 'realized parity prefix')
            k = 0
            for d, e in spec:
                clock = (p - 2) * rows[k]['n'] + c
                check(
                    clock != 0 and (abs(clock) & -abs(clock)).bit_length() - 1 == d,
                    'transported exact run depth',
                )
                k += d + e
            result = temporal(rows, p, c, [F(p + 1, 2)])
            result = {
                'p': p,
                'c': c,
                'blocks': blocks,
                'seed': str(seed),
                'seed_bits': seed.bit_length(),
                **result,
            }
            if c == 1:
                cuts = []
                k = O = E = 0
                total_low = F(0)
                for d, e in spec:
                    cut = block_cut(rows[k : k + d + e], d, e, p, F(p + 1, 2))
                    H, flux, _ = low_prefix(d, e, p)
                    check(
                        F(cut['low_all_resets'])
                        == value(H, F(p + 1, 2)) / F(p + 1, 2) ** d,
                        'changing finite realizer has intrinsic low-strip current',
                    )
                    check(cut['Z'] == flux, 'intrinsic reset flux')
                    total_low += F(2**E) / F(p + 1, 2) ** O * F(cut['low_all_resets'])
                    cuts.append(cut)
                    k += d + e
                    O += d
                    E += e
                result['last_block'] = cuts[-1]
                result['complete_low_current'] = str(total_low)
            out['irregular'].append(result)
    out['low_current_interval'] = low_current_interval()
    for p, c in [(3, 1), (3, -1), (5, 1)]:
        samples = [r for r in out['irregular'] if (r['p'], r['c']) == (p, c)]
        for first, second in zip(samples, samples[1:]):
            check(
                int(second['seed']) % 2 ** first['steps'] == int(first['seed']),
                'compatible but changing prefix residues',
            )
    out['short_cycles'] = []
    for p, c, n, period, s in [
        (3, 1, 1, 2, F(2)),
        (3, -1, 5, 3, F(2)),
        (5, 1, 1, 5, F(3)),
    ]:
        rows = steps(n, period, p, c)
        check(rows[-1]['b'] == rows[0]['a'], 'control cycle closes')
        depths = []
        for row in rows:
            clock = (p - 2) * row['n'] + c
            check(clock != 0, 'nonzero transported clock')
            depths.append((abs(clock) & -abs(clock)).bit_length() - 1)
        out['short_cycles'].append(
            {'p': p, 'c': c, 'seed': n, 'depths': depths, **temporal(rows, p, c, [s])}
        )
    a, b = [0, 1, 2, 1, 1, 0, 1, 2], [1, 0, 1, 2, 0, 1, 2, 1]
    check(moments(a) == moments(b) == [8, 32, 168], 'equal three moments')
    check(a == expansion(30), 'integer member of equal-moment pair')
    check(
        value(b, F(3, 2)) / 2 == F(7355, 256), 'noninteger member of equal-moment pair'
    )
    out['equal_moments_different_integrality'] = {
        'a': a,
        'b': b,
        'moments': moments(a),
        'values': ['30', '7355/256'],
    }
    out['cut_example'] = {
        'd': 6,
        'e': 3,
        'carry_polynomial': low_prefix(6, 3)[0],
        'flux': low_prefix(6, 3)[1],
        'output': low_prefix(6, 3)[2],
    }
    return out


def main():
    parser = evidence_parser(__doc__, quick=False)
    parser.add_argument('--outdir', type=Path, default=Path(__file__).parent / 'output')
    args = parser.parse_args()
    result = run()
    args.outdir.mkdir(parents=True, exist_ok=True)
    (args.outdir / 'diagnostics.json').write_text(json.dumps(result, indent=2) + '\n')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
