"""Exact author tests for the count audit and common-slope bank repair.

Run through evidence/main.py from the repository root. No census is
offered as evidence for W6. Large original powers are evaluated modulo
an explicitly sufficient power of two, never substituted by new sources.
"""

from __future__ import annotations

import json
import math
from itertools import product
from pathlib import Path

from .checking import need

ROOT = next(
    p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').is_file()
)

OUT = {}


def v(x, p=2):
    need((x), 'bank_checks: x')
    x = abs(x)
    n = 0
    while x % p == 0:
        x //= p
        n += 1
    return n


def core(x, primes=(2, 3, 11)):
    x = abs(x)
    need((x), 'bank_checks: x')
    for p in primes:
        while x % p == 0:
            x //= p
    return x


def data(w, base=3, sign=1):
    T = O = E = 0
    for d in w:
        E = base**d * E + sign * 2 ** (T + d)
        T += d + 1
        O += d
    return T, O, E


def replay(z, w, base=3, sign=1):
    cuts = [z]
    for d in w:
        need((v(z) == d), 'bank_checks: v(z) == d')
        z, r = divmod(base**d * z + sign * 2**d, 2 ** (d + 1))
        need((r == 0 and z > 0), 'bank_checks: r == 0 and z > 0')
        cuts.append(z)
    return cuts


def future(z, precision=None, limit=256, base=3, sign=1):
    w = []
    for _ in range(limit):
        if z == 0 or v(z) not in (2, 3):
            return w, z
        d = v(z)
        y = (base**d * z + sign * 2**d) // 2 ** (d + 1)
        if precision is not None:
            precision -= d + 1
            need((precision >= 5), 'bank_checks: precision >= 5')
            y %= 2**precision
        if y == 0 or v(y) not in (2, 3):
            return w, y
        w.append(d)
        z = y
    return w, z


def zres(N, k):
    return ((7 * (pow(3, N, 2 ** (k + 1)) - 1) // 2) * pow(11, -1, 2**k)) % 2**k


def has_future(z, precision, T):
    t = 0
    while z and v(z) in (2, 3):
        if t >= T:
            return True
        d = v(z)
        precision -= d + 1
        need((precision >= 4), 'bank_checks: precision >= 4')
        z = ((3**d * z + 2**d) >> (d + 1)) % 2**precision
        t += d + 1
    return False


def first_crossings(T):
    stack = [((), 0)]
    while stack:
        w, t = stack.pop()
        if t >= T:
            yield w
        else:
            for d in (2, 3):
                stack.append((w + (d,), t + d + 1))


def class_audit():
    rows = []
    for T in range(3, 11):
        k = T + 7
        mod = 2**k
        # Construct guarded source cylinders by reversing each terminal
        # residue, independently of the direct forward calculation.
        classes = set()
        for w in first_crossings(T):
            t, o, E = data(w)
            for terminal in range(2 ** (k - t)):
                if terminal and v(terminal) in (2, 3):
                    classes.add(((2**t * terminal - E) * pow(3**o, -1, mod)) % mod)
        jmod = 2 ** (k - 2)
        values = set()
        actual = set()
        power = 1
        inv = pow(11, -1, mod)
        for j in range(jmod):
            zz = (7 * ((power - 1) // 2) * inv) % mod
            need((zz not in values), 'bank_checks: zz not in values')
            values.add(zz)
            if has_future(zz, k, T):
                actual.add(zz)
            power = (9 * power) % (2 * mod)
        need((actual == classes), 'bank_checks: actual == classes')
        a = [0] * (T + 4)
        a[0] = 1
        for t in range(1, len(a)):
            a[t] = (a[t - 3] if t >= 3 else 0) + (a[t - 4] if t >= 4 else 0)
        bound = 24 * sum(a[T : T + 4])
        need((len(classes) <= bound), 'bank_checks: len(classes) <= bound')
        rows.append(
            dict(
                T=T,
                actual_classes=len(classes),
                bound=bound,
                all_z_classes=mod,
                exponent_classes=jmod,
            )
        )
    # v2(o) and coefficient valuation really change the fibre period.
    periodic = []
    for word, C in [
        ('23', 68),
        ('23', 76),
        ('223', 268),
        ('223', 352),
        ('223', 940),
        ('233', 2512),
        ('233', 2044),
    ]:
        w = tuple(map(int, word))
        t, o, E = data(w)
        Q = 3**o - 2**t
        k = 16
        q = k - v(C)
        need((q >= 4), 'bank_checks: q >= 4')
        per = 2 ** (q - 2 - v(o))
        vals = [
            ((C * pow(3, o * n, 2**k) - E) * pow(Q, -1, 2**k)) % 2**k
            for n in range(per)
        ]
        need((len(set(vals)) == per), 'bank_checks: len(set(vals)) == per')
        need(
            (((C * pow(3, o * per, 2**k) - E) * pow(Q, -1, 2**k)) % 2**k == vals[0]),
            'bank_checks: (C * pow(3, o * per, 2 ** k) - E) * pow(Q, -1, 2 ** k) % 2 ** k == vals[0]',
        )
        periodic.append(
            dict(
                u=word,
                C=C,
                v2_C=v(C),
                v2_o=v(o),
                modulus_bits=k,
                exact_fibre_period=per,
            )
        )
    OUT['class_audit'] = rows
    OUT['fixed_period_fibres'] = periodic


def joint_tests():
    specs = [
        (56, 1239718501984936, '322223233222332', '2322', 82633942544761436),
        (
            83,
            15769285956287090538216,
            '3323222333222322333222',
            '2222323',
            12136127013995074894872572,
        ),
    ]
    rows = []
    for b, rho, vs, ws, z in specs:
        vv, ww = tuple(map(int, vs)), tuple(map(int, ws))
        # Canonical witnesses are restated explicitly, not trusted from output.
        past_cuts = replay(rho, vv)
        need((past_cuts[-1] == z), 'bank_checks: past_cuts[-1] == z')
        fcuts = replay(z, ww)
        need((v(fcuts[-1]) in (2, 3)), 'bank_checks: v(fcuts[-1]) in (2, 3)')
        t, o, E = data(vv)
        tt, oo, EE = data(ww)
        need(
            (rho == (-E * pow(3**o, -1, 2**t)) % 2**t),
            'bank_checks: rho == -E * pow(3 ** o, -1, 2 ** t) % 2 ** t',
        )
        need(
            (z == (E * pow(2**t, -1, 3**o)) % 3**o),
            'bank_checks: z == E * pow(2 ** t, -1, 3 ** o) % 3 ** o',
        )
        left = 2 ** (t + tt) * fcuts[-1] - 3 ** (o + oo) * rho
        right = 2**t * EE + 3**oo * E
        need(
            (left == right == data(vv + ww)[2]),
            'bank_checks: left == right == data(vv + ww)[2]',
        )
        # Every intermediate integrality condition follows from the final
        # cylinder; enumerate the same nested solutions at a small instance.
        g = math.gcd(2 ** (t + tt), math.gcd(3 ** (o + oo), right))
        need((g == 1), 'bank_checks: g == 1')
        rshort = rho % 2**t
        rfull = (-right * pow(3 ** (o + oo), -1, 2 ** (t + tt))) % 2 ** (t + tt)
        need((rshort == rfull == rho), 'bank_checks: rshort == rfull == rho')
        # The root charge in a general paid bank is real, not a free power.
        rootcore = core(22 * rho + 7)
        rows.append(
            dict(
                b=b,
                rho=rho,
                z=z,
                end=fcuts[-1],
                past=vs,
                future=ws,
                past_T=t,
                past_O=o,
                future_T=tt,
                future_O=oo,
                rho_bits=rho.bit_length(),
                endpoint_bits=fcuts[-1].bit_length(),
                Ev_bits=E.bit_length(),
                Ew_bits=EE.bit_length(),
                combined_E_bits=right.bit_length(),
                gcd_removed=g,
                source_core=str(rootcore),
                source_charge_bits=math.log2(rootcore),
            )
        )
    OUT['joint_same_root'] = rows


def switch_terms(w):
    runs = []
    for d in w:
        if runs and runs[-1][0] == d:
            runs[-1][1] += 1
        else:
            runs.append([d, 1])
    T, O, E = data(w)
    t = o = 0
    terms = []
    cent = {2: 81, 3: 9}
    for j, (d, n) in enumerate(runs[:-1]):
        t += (d + 1) * n
        o += d * n
        terms.append((cent[runs[j + 1][0]] - cent[d]) * 2**t * 3 ** (O - o))
    return runs, terms


def partition(terms, lengths=(1, 2)):
    # Exact global cost for every allowed contiguous interval; no primes
    # are absorbed for free. Comparing integer products avoids rounding.
    dp = [(1, [])]
    for end in range(1, len(terms) + 1):
        choices = []
        for length in range(1, end + 1) if lengths is None else lengths:
            if length <= end:
                start = end - length
                c = core(sum(terms[start:end]))
                choices.append(
                    (64 * c * dp[start][0], dp[start][1] + [(start, end, c)])
                )
        dp.append(min(choices))
    return dp[-1]


def macro_data(u):
    t, o, E = data(u)
    Q = 3**o - 2**t
    return dict(t=t, o=o, E=E, Q=Q, centre_num=22 * E - 7 * Q)


def equal_slope_tests():
    # Common denominators hold for *all* permutations, not just repeats.
    cases = []
    for a, b in [(1, 1), (2, 1), (1, 2), (2, 2), (3, 2)]:
        words = [w for w in product((2, 3), repeat=a + b) if w.count(2) == a]
        ds = [macro_data(w) for w in words]
        need(
            (len({x['Q'] for x in ds}) == 1),
            "bank_checks: len({x['Q'] for x in ds}) == 1",
        )
        Q = ds[0]['Q']
        for w in words:
            for j in range(len(w) - 1):
                if w[j : j + 2] == (2, 3):
                    other = w[:j] + (3, 2) + w[j + 2 :]
                    tp = data(w[:j])[0]
                    os = data(w[j + 2 :])[1]
                    need(
                        (data(w)[2] - data(other)[2] == 36 * 2**tp * 3**os),
                        'bank_checks: data(w)[2] - data(other)[2] == 36 * 2 ** tp * 3 ** os',
                    )
        cases.append(
            dict(
                n2=a,
                n3=b,
                Q=Q,
                outside_Q=core(Q),
                alphabet=len(words),
                centres=[x['centre_num'] for x in ds],
            )
        )
    # Arbitrary switching among 23 and 32 retains one original source.
    identity_tests = 0
    for length in range(1, 9):
        for code in product((0, 1), repeat=length):
            blocks = [(2, 3) if bit else (3, 2) for bit in code]
            w = sum(blocks, ())
            T, O, E = data(w)
            cs = [macro_data(u)['centre_num'] for u in blocks]
            bank = cs[0] * 3**O
            for j in range(1, length):
                bank += (cs[j] - cs[j - 1]) * 2 ** (7 * j) * 3 ** (O - 5 * j)
            need(
                (bank == 115 * (22 * E - 7 * 3**O) + (7 * 115 + cs[-1]) * 2**T),
                'bank_checks: bank == 115 * (22 * E - 7 * 3 ** O) + (7 * 115 + cs[-1]) * 2 ** T',
            )
            identity_tests += 1
    OUT['equal_slope'] = dict(
        classes=cases,
        arbitrary_switch_identities=identity_tests,
        centre_difference_23_32=792,
        source_coefficient=805,
        initial_coefficients=[2187, 2979],
    )


def control_tests():
    powers = []
    for N, expected in [
        (122420, '3232'),
        (5334230, '2232232'),
        (1215047510, '2223322223222'),
    ]:
        w, _ = future(zres(N, 512), 512)
        need(
            (''.join(map(str, w)) == expected),
            "bank_checks: ''.join(map(str, w)) == expected",
        )
        rr, terms = switch_terms(w)
        local, lp = partition(terms)
        global_, gp = partition(terms, None)
        powers.append(
            dict(
                N=N,
                word=expected,
                T=data(w)[0],
                adjacent_fee_bits=math.log2(local),
                all_intervals_fee_bits=math.log2(global_),
                adjacent_partition=lp,
                global_partition=gp,
            )
        )
    # Native signed and quinary controls retain their literal coordinates.
    signed = replay(4, (2, 2, 2), 3, -1)
    quinary = replay(14743768, (3, 3, 2, 2, 2, 3), 5, 1)
    need(
        (signed == [4] * 4 and quinary[-1] == 214550063188),
        'bank_checks: signed == [4] * 4 and quinary[-1] == 214550063188',
    )
    # Same-multiset commutator is not ternary separation by itself.
    commutators = []
    for base, sign in [(3, 1), (3, -1), (5, 1)]:
        delta = data((2, 3), base, sign)[2] - data((3, 2), base, sign)[2]
        need(
            (delta == sign * 4 * base**2 * (base - 2)),
            'bank_checks: delta == sign * 4 * base ** 2 * (base - 2)',
        )
        commutators.append(dict(base=base, sign=sign, carry_difference=delta))
    path = (
        ROOT
        / 'wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/terminal_bank/evidence/assets'
    )
    nonpowers = []
    for name in ['weak_fake.json', 'strong_fake.json']:
        rec = json.loads((path / name).read_text())
        U = int(rec['U_hex'], 16)
        z, rem = divmod(7 * (U - 1), 22)
        need((not rem), 'bank_checks: not rem')
        w, _ = future(z, limit=128)
        need((len(w) == 128), 'bank_checks: len(w) == 128')
        _, terms = switch_terms(w)
        local, _ = partition(terms)
        global_, _ = partition(terms, None)
        nonpowers.append(
            dict(
                name=name,
                tested_blocks=len(w),
                original_source_core_bits=core(7 * U).bit_length(),
                adjacent_fee_bits=math.log2(local),
                all_intervals_fee_bits=math.log2(global_),
            )
        )
    OUT['power_interval_mergers'] = powers
    OUT['native_controls'] = dict(
        signed=signed, quinary_endpoint=quinary[-1], commutators=commutators
    )
    OUT['nonpowers'] = nonpowers
