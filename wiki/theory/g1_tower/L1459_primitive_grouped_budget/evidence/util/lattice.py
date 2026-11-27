"""Exact checks for primitive grouping and its integer-root lattice.

All arithmetic decisions are exact. The written proofs supply the limits.
"""

from math import gcd, isqrt
import random

from .base import banks, ck, compose, finite_chain, orbit_prefix, outside, vp
from .grouping import pair_record


def crt_coprime(constraints):
    residue, modulus = 0, 1
    for target, new_modulus in constraints:
        ck(gcd(modulus, new_modulus) == 1)
        residue += modulus * (((target - residue) * pow(modulus, -1, new_modulus)) % new_modulus)
        modulus *= new_modulus
    ck(all(residue % m == target % m for target, m in constraints))
    return residue


def interleaved_family(theta):
    a, b = 3 ** theta, 2 ** (theta + 1)
    I, J, T = a * a + b * b, a + b, a * a + a * b + b * b
    modulus = 2 * b ** 3
    odd_residue = ((b ** 3 - T) * pow(a ** 3, -1, modulus)) % modulus
    M = crt_coprime([
        (odd_residue, modulus), (1, 3),
        (pow(b, -1, I), I),
        ((b - 1) * pow(a, -1, J) % J, J), (1, T),
    ])
    ds = [theta] * 4
    ms = banks(ds, [1] * 3, M)
    orbit_prefix(ds, [1] * 3, M)
    terms = [a ** 3 * M, a * a, a * b, b * b]
    ck(sum(terms) == b ** 3 * ms[-1])
    u = (a * a * M + b) // I
    ck(a * a * M + b == I * u and 0 < u < M)
    rec = pair_record(terms, 5)  # carry 0+2; bank+carry 1
    ck(rec['gcd'] == I and rec['budget'] == u and rec['height'] == a * u)
    prefixes = [pair_record(terms, mask) for mask in (7, 6, 4)]
    ck([r['gcd'] for r in prefixes] == [1, b, b * b])
    ck([r['budget'] for r in prefixes] == [M * T, b * ms[1] * J, b * b * ms[2]])
    for p in prefixes:
        ck(rec['budget'] < p['budget'])
        ck(rec['height'] < p['height'])
    ck(gcd(I, a * a * M + b) == gcd(I, b * M - 1))
    return dict(theta=theta, M=M, banks=ms, I=I, primitive_pair=[a * u, 1],
                budget=u, height=a * u,
                prefix_budgets=[p['budget'] for p in prefixes],
                prefix_heights=[p['height'] for p in prefixes])


def lattice_check(I, R, M):
    G = gcd(I, M - R)
    q, c = I // G, M * M + 1
    kernel = (q, -M * q)
    ck((kernel[0] * R + kernel[1]) % I == 0)
    ck(kernel[0] * M + kernel[1] == 0)
    u = 0 if q == 1 else pow((M - R) // G, -1, q)
    v = G - M * u
    ck((u * R + v) % I == 0 and M * u + v == G)
    ck(kernel[0] * v - kernel[1] * u == I)
    # An exact basis with the second vector reduced along the root line.
    norm0 = q * q * c
    dot = q * u - M * q * v
    shift = (2 * dot + norm0) // (2 * norm0)
    u1, v1 = u - shift * q, v + shift * M * q
    norm1 = u1 * u1 + v1 * v1
    ck(M * u1 + v1 == G)
    ck(4 * c * norm1 <= 4 * G * G + c * norm0)
    if G * G >= M * I:
        ck(u >= 0 and v >= 0 and u * u + v * v <= G * G)
    if G * G > c * I:
        ck(norm0 * c < G * G)
        # Every vector evaluating nontrivially has norm^2 >= G^2/c.
        ck(c * norm1 >= G * G and norm1 > norm0)
    return dict(I=I, R=R, M=M, G=G, kernel=list(kernel),
                second_vector=[u1, v1], kernel_norm2=norm0,
                second_norm2=norm1, root_dominates=G * G > c * I)


def group_lattice(ds, M, carry_indices, q=3, sign=1, gaps=None):
    if gaps is None:
        gaps = [1] * (len(ds) - 1)
    terms, K = compose(ds, gaps, q=q, sign=sign)
    A = terms[0]
    terms[0] *= M
    y = sum(terms[j + 1] for j in carry_indices)
    B = sum(terms[j + 1] for j in range(len(ds) - 1) if j not in carry_indices)
    z = A * M + B
    I = outside(y, q)
    R = (-B * pow(A, -1, I)) % I if I > 1 else 0
    result = lattice_check(I, R, M)
    G = outside(gcd(y, z), q)
    ck(result['G'] == G and G == gcd(I, A * M + B))
    ck(sum(terms) % 2 ** K == 0)
    if q == 3 and sign == 1 and all(g == 1 for g in gaps):
        primitive_budget = 2 ** vp(gcd(y, z), 2) * outside(y // gcd(y, z)) * outside(z // gcd(y, z))
        bank_last = max((j for j in range(len(ds) - 1) if j not in carry_indices), default=-1)
        if bank_last >= 0:
            alpha_b = sum(ds[bank_last + 1:-1])
            ck(primitive_budget * G ** 2 * 3 ** alpha_b == z * I)
            ck(primitive_budget * G ** 2 >= I * 3 ** sum(ds[:bank_last + 1]) * M)
        if bank_last == len(ds) - 2:
            ck(primitive_budget * G * G == z * I)
            if primitive_budget <= 2 ** K:
                ck(G * G * 2 ** K >= I * 3 ** sum(ds[:-1]) * M)
    return result


def random_checks():
    rng = random.Random(2403)
    instances = 0
    for k in range(2, 7):
        for _ in range(12):
            ds = [rng.randrange(2, 9)]
            for _ in range(k):
                ds.append(ds[-1] + rng.randrange(3))
            terms, K, ms = finite_chain(ds, shift=rng.randrange(3))
            for mask in range(1, 2 ** k):
                inds = [j for j in range(k) if mask >> j & 1]
                group_lattice(ds, ms[0], inds)
                # Carry span upper bound, independent of the integer bank.
                I = outside(sum(terms[j + 1] for j in inds))
                span = sum(ds[min(inds) + 1:max(inds) + 1])
                ck(I <= 9 * 3 ** span)
                instances += 1
    for _ in range(1500):
        I = rng.randrange(1, 5000)
        R = rng.randrange(I)
        M = rng.randrange(1, 101)
        lattice_check(I, R, M)
    return instances


def actual_root_witness():
    ds = [17, 1, 1, 5, 2]
    ms = banks(ds, [1] * 4, 1)
    orbit_prefix(ds, [1] * 4, 1)
    rec = group_lattice(ds, 1, [1, 2, 3])
    ck(rec['I'] == 1957 and rec['R'] == 928 and rec['G'] == 103)
    ck(rec['kernel'] == [19, -19] and rec['kernel_norm2'] == 722)
    ck(rec['root_dominates'])
    # This enumerates all vectors that could beat the exhibited next vector.
    limit = isqrt(rec['second_norm2'])
    nonroots = []
    for u in range(-limit, limit + 1):
        for v in range(-limit, limit + 1):
            if (u or v) and (u * rec['R'] + v) % rec['I'] == 0 and u + v != 0:
                nonroots.append((u * u + v * v, u, v))
    ck(min(t[0] for t in nonroots) == 5417)
    # One more actual g=1 reset destroys 103 for every possible new partition.
    z = 3 ** ds[-1] * ms[-1] + 1
    dn = vp(z, 2) - 1
    ds.append(dn)
    ms.append(z // 2 ** (dn + 1))
    ck(ds == [17, 1, 1, 5, 2, 4])
    ck(ms[-1] == 9696449 and gcd(ms[-2], ms[-1]) == 1)
    orbit_prefix(ds, [1] * 5, 1)
    terms, K = compose(ds, [1] * 5)
    for mask in range(1, 2 ** 5):
        p = pair_record(terms, mask)
        ck(p['outside_gcd'] % 103 != 0)
    next_rec = group_lattice(ds, 1, [0, 1])
    ck(next_rec['I'] == 7 and next_rec['R'] == 1 and next_rec['G'] == 7)
    ck(gcd(rec['I'], next_rec['I']) == 1)
    combined_I = rec['I'] * next_rec['I']
    combined_R = crt_coprime([(rec['R'], rec['I']), (next_rec['R'], next_rec['I'])])
    combined = lattice_check(combined_I, combined_R, 1)
    ck(combined['I'] == 13699 and combined['R'] == 2885 and combined['G'] == 721)
    ck(combined['kernel'] == rec['kernel'])
    ck(combined['second_vector'] == [356, 365] and combined['second_norm2'] == 259961)
    ck(combined['root_dominates'])
    ck((combined['G'] - combined['second_vector'][1]) == combined['second_vector'][0])
    rec.update(next_bank=ms[-1], next_depth=dn, least_nonroot_norm2=5417,
               next_lattice=next_rec, combined_lattice=combined)
    return rec


def paired_transport():
    for d in range(1, 81):
        I = 3 ** d + 2 ** (d + 1)
        for delta in range(1, 11):
            J = 3 ** (d + delta) + 2 ** (d + delta + 1)
            g = gcd(I, J)
            ck((3 ** delta - 2 ** delta) % g == 0)
            if delta <= 2:
                ck(g == 1)
    # A same-bank, six-reset example: a factor CAN persist at every second
    # endpoint when the middle depths do not change. Do not overstate the
    # consecutive-endpoint coprimality obstruction.
    theta, k = 4, 6
    ds = [theta] * (k + 1)
    coeffs, K = compose(ds, [1] * k)
    I = 3 ** theta + 2 ** (theta + 1)
    modulus = 2 ** (K + 1)
    u = ((2 ** K - sum(coeffs[1:])) * pow(coeffs[0] * I, -1, modulus)) % modulus
    M = I * u
    ms = banks(ds, [1] * k, M)
    orbit_prefix(ds, [1] * k, M)
    end_gcds = []
    for length in (2, 4, 6):
        terms, _ = compose(ds[:length + 1], [1] * length)
        terms[0] *= M
        g = outside(gcd(terms[0], sum(terms[1:])))
        ck(g % I == 0 and ms[length] % I == 0)
        end_gcds.append(g)
    return dict(theta=theta, M=M, banks=ms, repeated_factor=I, endpoint_gcds=end_gcds)


def controls():
    result = []
    for q, sign, d, g, M in ((3, 1, 1, 1, 1), (3, -1, 2, 1, 1), (5, 1, 2, 3, 1)):
        ds = [d] * 4
        banks(ds, [g] * 3, M, q=q, sign=sign)
        orbit_prefix(ds, [g] * 3, M, q=q, sign=sign)
        result.append(dict(q=q, sign=sign, gap=g, lattice=group_lattice(ds, M, [0, 2], q=q, sign=sign, gaps=[g] * 3)))
    return result


def run_checks():
    family = [interleaved_family(theta) for theta in (1, 2, 4, 8, 16)]
    instances = random_checks()
    witness = actual_root_witness()
    paired = paired_transport()
    control_data = controls()
    return dict(group_instances=instances, interleaved_family=family,
                actual_root_witness=witness, paired_transport=paired,
                controls=control_data)
