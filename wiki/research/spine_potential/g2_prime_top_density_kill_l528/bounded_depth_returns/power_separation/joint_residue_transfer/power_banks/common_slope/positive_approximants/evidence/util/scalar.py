"""Exact scalar obstructions and literal controls; author evidence."""

from __future__ import annotations

import json
from math import gcd
from pathlib import Path

from .arithmetic import boxed_height, gauss, rho, words_of_time
from .checking import require

REPOSITORY = next(
    p
    for p in Path(__file__).resolve().parents
    if (p / 'pyproject.toml').is_file() and (p / 'wiki').is_dir()
)


def val(n, p=2):
    if n == 0:
        return None
    n = abs(n)
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v


def data(word, q=3, sign=1):
    t = o = e = 0
    for d in map(int, word):
        e = q**d * e + sign * 2 ** (t + d)
        t += d + 1
        o += d
    return t, o, e


def zres(n, bits):
    modulus = 22 * 2**bits
    a = pow(3, n, modulus) - 1
    require(a % 22 == 0, 'admissible source')
    return 7 * (a // 22) % 2**bits


def fixed_source_cylinders():
    n = 122420
    rows = []
    for word in ('23', '32'):
        t, o, e = data(word)
        z = zres(n, t + 12)
        rem = (3**o * z + e) % 2**t
        rows.append(
            dict(
                N=n,
                word=word,
                T=t,
                root_mod_128=z % 128,
                carry_modulus_remainder=rem,
                departure_valid=(rem == 0),
            )
        )
    require(
        rows[0]['carry_modulus_remainder'] == 36,
        'word 23 is excluded by the fixed source congruence',
    )
    require(rows[1]['departure_valid'], 'word 32 survives')
    return rows


def nonanalytic_repetition():
    # Exact source N=5334230 begins 223. After 2^n then 3 the full
    # centred Y-bank is 27*(9^n*(7*3^N+81)-72*8^n).
    N = 5334230
    bits = 256
    modulus = 2**bits
    A = (7 * pow(3, N, modulus) + 81) % modulus
    require(val(A) == 9, 'source run valuation')

    def bank(n):
        return 27 * (pow(9, n, modulus) * A - 72 * pow(8, n, modulus)) % modulus

    base = bank(2)
    rows = []
    for k in range(1, 13):
        n = 2 + 2**k
        difference = (bank(n) - base) % modulus
        require(val(difference) == 9, 'noncontinuous jump')
        rows.append(
            dict(
                N=N,
                base_run=2,
                comparison_run=n,
                input_difference_v2=k,
                output_difference_v2=9,
                comparison_is_claimed_actual=False,
            )
        )
    require(val(base) == 13, 'actual 223 bank has 13 bits')
    # At the auxiliary prime five all the exponential bases are units.
    # The endpoint equation is a graph in the free endpoint coordinate,
    # but its value for n=4 has negative two-valuation, so this graph is
    # not an ordinary-integer future.
    q2 = val(bank(4))
    require(q2 == 9, 'formal n=4 bank valuation')
    require(q2 - (3 * 4 + 4) == -7, 'auxiliary graph omits dyadic integrality')
    return dict(
        original_N=N,
        actual_word='223',
        actual_bank_v2=val(base),
        auxiliary_prime=5,
        formal_n4_endpoint_Y_v2=-7,
        auxiliary_endpoint_derivative_mod_5=(-pow(2, 16, 5)) % 5,
        rows=rows,
    )


def lift_log9(target, bits):
    """k mod 2^(bits-3) with 9^k=target mod 2^bits, bits >= 3."""
    require(target % 8 == 1, 'principal unit')
    k = 0
    for j in range(bits - 3):
        m = 2 ** (j + 4)
        if pow(9, k, m) != target % m:
            k += 2**j
        require(pow(9, k, m) == target % m, 'discrete log lifting')
    return k


def root_count_is_not_valuation_bound():
    rows = []
    # A single fixed negative rational target alpha=-81/7. The
    # function 9^k-alpha has exactly one root in Z_2; these are
    # different ordinary sources approaching it, not one infinite orbit.
    for bits in (12, 24, 48, 96):
        mod = 2**bits
        target = (-81 * pow(7, -1, mod)) % mod
        k = lift_log9(target, bits)
        period = 2 ** (bits - 3)
        k += period * ((10 - k) * pow(period, -1, 15) % 15)
        N = 2 * k
        if N < 20:
            N += 30 * period
        require(N % 30 == 20 and val(N) in (1, 2), 'source class')
        residue = (7 * pow(3, N, 2 ** (bits + 32)) + 81) % 2 ** (bits + 32)
        v = val(residue)
        require(v is not None and v >= bits, 'target approximation')
        blocks = (v - 4) // 3
        precision = v + 12
        z = zres(N, precision)
        for _ in range(blocks):
            require(val(z) == 2, 'root-near source actual depth')
            z = (9 * z + 4) // 8
            precision -= 3
            z %= 2**precision
            require(val(z) == 2, 'root-near source accepted endpoint')
        rows.append(
            dict(
                N=str(N),
                requested_bits=bits,
                obtained_bits=v,
                guaranteed_actual_time=3 * blocks,
                N_changes_between_rows=True,
            )
        )
    return rows


def realise_word(word, terminal=2):
    full = word + str(terminal)
    t, o, E = data(full)
    modulus = 2 ** (t + 1)
    r = -E * pow(3**o, -1, 2**t) % 2**t
    target = (1 + 22 * r * pow(7, -1, modulus)) % modulus
    k = lift_log9(target, t + 1)
    period = 2 ** (t - 2)
    k += period * ((10 - k) * pow(period, -1, 15) % 15)
    N = 2 * k
    if N < 20:
        N += 30 * period
    require(N % 30 == 20 and val(N) in (1, 2), 'ordinary representative')
    bits = t + 32
    z = zres(N, bits)
    for d in map(int, word):
        require(val(z) == d, 'literal generated departure')
        z = (3**d * z + 2**d) // 2 ** (d + 1)
        bits -= d + 1
        z %= 2**bits
    require(val(z) == terminal, 'literal generated endpoint')
    return N


def primitive_period_interpolation():
    # Independent first tests for different t/o slopes. Each row has one
    # ordinary source; only the formal repetition variable is perturbed.
    rows = []
    modulus = 2**256
    for u, v in (('23', '32'), ('223', '2'), ('233', '2')):
        t, o, e = data(u)
        s, p, f = data(v)
        Q = 3**o - 2**t
        R = 3**p - 2**s
        c = 22 * e - 7 * Q
        d = 22 * f - 7 * R
        delta = Q * d - R * c
        require(delta != 0, 'distinct centres')
        N = realise_word(u + v)
        A = R * (7 * Q * pow(3, N, modulus) + c) % modulus

        def bank(n):
            return (
                pow(3, p, modulus)
                * (A * pow(3, o * n, modulus) + delta * pow(2, t * n, modulus))
                % modulus
            )

        jump = val(delta) + t
        observations = []
        for k in (16, 24, 32):
            difference = (bank(1 + 2**k) - bank(1)) % modulus
            require(val(difference) == jump, 'mixed-period nonanalytic jump')
            observations.append((k, val(difference)))
        rows.append(
            dict(
                u=u,
                v=v,
                t=t,
                o=o,
                N=str(N),
                delta=delta,
                jump_v2=jump,
                input_and_output_valuations=observations,
            )
        )
    return rows


def exact_height_bruteforce(r, t, upper):
    # q may be restricted to positive odd numbers: negate p,q otherwise.
    m = 2**t
    best = upper
    witness = None
    for q in range(1, upper + 1, 2):
        if q > best:
            break
        p = (r * q) % m
        if p > m // 2:
            p -= m
        g = gcd(p, q)
        h = max(abs(p), q) // g
        if h < best:
            require((p - r * q) % m == 0, 'height witness cylinder')
            best = h
            witness = (p // g, q // g)
    return best, witness


def shortest_height_audit():
    # The bounded comparator only tests coefficients [-3,3]
    # in a Euclidean reduced basis; exhibit its failure to minimize.
    discrepancies = []
    checked = 0
    for t in range(6, 29):
        for word in words_of_time(t):
            r, _ = rho(word)
            upper = boxed_height(r, t)
            best, witness = exact_height_bruteforce(r, t, upper)
            checked += 1
            if best < upper:
                discrepancies.append(
                    dict(
                        word=word,
                        T=t,
                        residue=r,
                        reported_height=upper,
                        smaller_height=best,
                        witness=list(witness),
                        reduced_basis=gauss((2**t, 0), (r, 1)),
                    )
                )
                if len(discrepancies) == 5:
                    return dict(checked=checked, discrepancies=discrepancies)
    return dict(checked=checked, discrepancies=discrepancies)


def controls():
    # Literal signed cycle. It is POSITIVE and is not increasing.
    x = 5
    xs = [x]
    for _ in range(3):
        x = (3 * x - 1) // 2 if x % 2 else x // 2
        xs.append(x)
    require(xs == [5, 7, 10, 5], 'positive signed cycle')
    z = 14743768
    word = '332223'
    rows = []
    for d in map(int, word):
        require(z % 3 == 1 and val(z) == d, 'quinary literal guard')
        nxt, rem = divmod(5**d * z + 2**d, 2 ** (d + 1))
        require(rem == 0 and nxt % 3 == 1, 'quinary lattice')
        rows.append(
            dict(
                z=z,
                next=nxt,
                d=d,
                band=z.bit_length() - 1,
                next_band=nxt.bit_length() - 1,
            )
        )
        z = nxt
    require(z == 214550063188, 'quinary endpoint')
    require(
        any(r['next_band'] > r['band'] + 1 for r in rows),
        'quinary does not meet every dyadic band',
    )
    return dict(signed_cycle=xs, signed_z=4, quinary=rows)


def ordinary_height_repairs():
    cases = []
    folder = REPOSITORY / Path(
        'wiki/research/spine_potential/g2_prime_top_density_kill_l528/'
        'bounded_depth_returns/terminal_bank/evidence/assets'
    )
    for name in ('weak_fake', 'strong_fake'):
        obj = json.loads((folder / (name + '.json')).read_text())
        U = int(obj['U_hex'], 16)
        z, r = divmod(7 * (U - 1), 22)
        require(r == 0, 'ordinary nonpower source')
        require(U != 3 ** val(U, 3), 'nonpower control')
        cases.append((name, z, obj['word'][:128], 3, U.bit_length()))
    periodic = [
        ('23', 58, 68, ''),
        ('23', 59, 76, ''),
        ('223', 151, 268, '33'),
        ('223', 149, 352, '23'),
        ('223', 213, 940, '3'),
        ('233', 33, 2512, ''),
        ('233', 37, 2044, ''),
    ]
    for u, n, C, w in periodic:
        t, o, E = data(u)
        Q = 3**o - 2**t
        z, r = divmod(C * 3 ** (o * n) - E, Q)
        require(r == 0 and z > 0 and val(z) in (2, 3), 'periodic source')
        cases.append((f'{u}:n={n},C={C}', z, w, 3, None))
    cases.append(('quinary', 14743768, '332223', 5, None))
    rows = []
    for name, z0, word, q, source_bits in cases:
        z = z0
        T = O = 0
        pieces = 0
        for ch in word:
            d = int(ch)
            require(val(z) == d, 'height test actual departure')
            nxt, r = divmod(q**d * z + 2**d, 2 ** (d + 1))
            require(r == 0 and val(nxt) in (2, 3), 'height test actual endpoint')
            F = (q**d - 2 ** (d + 1)) * z + 2**d
            require(F > 0 and val(F) >= d + 3, 'integer centre precision')
            # This is the n=1 case of the arbitrary repeated-piece bound,
            # retaining the ORIGINAL root at every subsequent cut.
            require(2 ** (T + d + 3) < q ** (O + d) * (z0 + 8), 'paid ordinary height')
            z = nxt
            T += d + 1
            O += d
            pieces += 1
        rows.append(
            dict(
                case=name,
                q=q,
                source_bits=source_bits,
                checked_actual_blocks=pieces,
                total_time=T,
                original_root_retained=True,
            )
        )
    require((3**2 - 2**3) * 4 - 2**2 == 0, 'signed zero form blocks the bound')
    return rows
