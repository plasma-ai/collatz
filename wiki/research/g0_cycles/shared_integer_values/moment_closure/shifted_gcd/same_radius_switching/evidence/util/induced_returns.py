"""Exact cyclic valuations, narrow ordering and induced-offset witnesses."""
from util.checks import require
from fractions import Fraction as F
from itertools import product
from math import gcd
from pathlib import Path
import json
from util.future_lifts import A, B, K, data, twoclass
from util.lift_checks import pastclass, v2

def orbit(word, offset):
    p, q, S = data(word)
    require(q > p, 'exact obligation: q > p')
    z = F(offset * S, q - p)
    start = z
    values = []
    for x in word:
        values.append(z)
        z = F(A * 3 ** x, B * 2 ** x) * z + offset
    require(z == start, 'exact obligation: z == start')
    return values

def affine(word):
    p, q, S = data(word)
    return (F(p, q), F(S, q))

def check_all():
    result = {}
    automatic = narrow = primitive = 0
    for m in range(1, 11):
        for w in product((0, 1), repeat=m):
            p, q, S = data(w)
            if p >= q:
                continue
            D = q - p
            d = D // gcd(D, S)
            values = orbit(w, d)
            for i, (x, z) in enumerate(zip(w, values)):
                require(z.denominator == 1, 'exact obligation: z.denominator == 1')
                z = int(z)
                require(v2(z) == 422 + x, 'exact obligation: v2(z) == 422 + x')
                core = z // (B * 2 ** x)
                require(gcd(core, 6) == 1, 'exact obligation: gcd(core, 6) == 1')
                xn = w[(i + 1) % m]
                zn = int(values[(i + 1) % m])
                nextcore = zn // (B * 2 ** xn)
                require(B * 2 ** xn * nextcore - A * 3 ** x * core == d, 'exact obligation: B * 2 ** xn * nextcore - A * 3 ** x * core == d')
            automatic += 1
            if len(set(values)) < m:
                continue
            primitive += 1
            lo, hi = (min(values), max(values))
            if 2 * (hi - d) > 3 * (lo - d):
                continue
            narrow += 1
            n = sum(w)
            ordered = sorted(range(m), key=lambda i: values[i])
            require([w[i] for i in ordered] == [1] * n + [0] * (m - n), 'exact obligation: [w[i] for i in ordered] == [1] * n + [0] * (m - n)')
            rank = {i: j for j, i in enumerate(ordered)}
            for i in range(m):
                require(rank[(i + 1) % m] == (rank[i] - n) % m, 'exact obligation: rank[(i + 1) % m] == (rank[i] - n) % m')
            require(gcd(m, n) == 1 and gcd(D, S) == 1, 'exact obligation: gcd(m, n) == 1 and gcd(D, S) == 1')
    result['cyclic_rows'] = dict(all_words_through=10, positive_closing=automatic, primitive=primitive, narrow=narrow)
    w = (0, 1, 1)
    values = orbit(w, 1)
    minimum = min((z / (B * 2 ** x) for x, z in zip(w, values)))
    require(minimum * (B - A) > 1, 'exact obligation: minimum * (B - A) > 1')
    result['minimum_core_control'] = dict(word='011', offset=1, ordinary=False, threshold='1/(b-a)', minimum_exceeds_threshold=True, full_denominator=str((data(w)[1] - data(w)[0]) // gcd(data(w)[1] - data(w)[0], data(w)[2])))
    a = 35563441810040345098324859208294800478537
    b = 1 << 135
    d = 2 * b * b - 3 * a * a
    require(0 < d < b - a and a % 81 == 0 and (a % 243 != 0), 'exact obligation: 0 < d < b - a and a % 81 == 0 and (a % 243 != 0)')
    z0 = b * (2 * b + 3 * a)
    z1 = a * (z0 // b) + d
    require(v2(z0) == 135 and v2(z1) == 136, 'exact obligation: v2(z0) == 135 and v2(z1) == 136')
    require(gcd(z0 // b * (z1 // (2 * b)), 6) == 1, 'exact obligation: gcd(z0 // b * (z1 // (2 * b)), 6) == 1')
    require(3 * a * (z1 // (2 * b)) + d == z0, 'exact obligation: 3 * a * (z1 // (2 * b)) + d == z0')
    result['unit_core_control'] = dict(a=str(a), b=str(b), d=str(d), word='01', v3_a=4, phases=[str(z0), str(z1)], caveat='a is not a pure power of three; a/b exceeds 4/5')
    blocks = [(1,) * 4 + (0,), (1,) * 2 + (0,), (1,) * 5 + (0, 0)]
    w = sum(blocks, ())
    future = w + (0,)
    beta, e = twoclass(future)
    alpha, r = pastclass((0,))
    modulus = (1 << e) * 3 ** r
    z0 = beta + (1 << e) * ((alpha - beta) * pow(2, -e, 3 ** r) % 3 ** r)
    z0 += modulus * (-z0 * pow(modulus, -1, 5) % 5)
    require(0 < z0 < 5 * modulus and z0 % 5 == 0, 'exact obligation: 0 < z0 < 5 * modulus and z0 % 5 == 0')
    pred, rem = divmod(B * (z0 - K), A)
    require(rem == 0 and pred > 0 and (v2(pred) == 422) and ((pred - K) % A == 0), 'exact obligation: rem == 0 and pred > 0 and (v2(pred) == 422) and ((pred - K) % A == 0)')
    N = 11839660693375499763094865902530833059878748532867040171455559530
    u, rem = divmod((z0 >> 17) - N, 3 ** 82)
    require(rem == 0 and u > 0 and (u % 243 == 2) and (u % 5 == 0), 'exact obligation: rem == 0 and u > 0 and (u % 243 == 2) and (u % 5 == 0)')
    values = [z0]
    for x in future:
        z = values[-1]
        require(v2(z) == 422 + x and z % 5 == 0 and ((z - K) % A == 0), 'exact obligation: v2(z) == 422 + x and z % 5 == 0 and ((z - K) % A == 0)')
        values.append(A * 3 ** x * (z // (B * 2 ** x)) + K)
    require(min(values) == z0, 'exact obligation: min(values) == z0')
    positions = [0, 5, 8, 15]
    for i in positions:
        require(2 * (values[i] - K) <= 3 * (z0 - K), 'exact obligation: 2 * (values[i] - K) <= 3 * (z0 - K)')
    for i, x in enumerate(w):
        if x == 0:
            inside = 2 * (values[i + 1] - K) <= 3 * (z0 - K)
            require(inside == (i + 1 in positions), 'exact obligation: inside == (i + 1 in positions)')
    pairs = [affine(v) for v in blocks]
    for i, ((p, q), start, end) in enumerate(zip(pairs, positions, positions[1:])):
        require(p * values[start] + q * K == values[end], 'exact obligation: p * values[start] + q * K == values[end]')
    p1, q1 = pairs[0]
    p2, q2 = pairs[1]
    p3, q3 = pairs[2]
    area = (p1 - p2) * (q3 - q2) - (p3 - p2) * (q1 - q2)
    require(area != 0, 'exact obligation: area != 0')
    alpha_s, beta_s = (F(A, B), F(3 * A, 2 * B))
    c = F(1, 1) / (beta_s - 1)
    kappa = (beta_s - alpha_s) / (beta_s - 1)
    for k in (2, 4):
        p, q = affine((1,) * k + (0,))
        require(q + (1 - p) * c == kappa, 'exact obligation: q + (1 - p) * c == kappa')
    require(q3 + (1 - p3) * c == kappa * (1 + alpha_s), 'exact obligation: q3 + (1 - p3) * c == kappa * (1 + alpha_s)')
    require(kappa * (1 + alpha_s) != kappa, 'exact obligation: kappa * (1 + alpha_s) != kappa')
    require(v2(values[15]) == 422, 'exact obligation: v2(values[15]) == 422')
    omitted_debt = alpha_s * kappa * K
    replaced_endpoint = F(values[15]) - omitted_debt
    require(replaced_endpoint.numerator % 2 == 1, 'exact obligation: replaced_endpoint.numerator % 2 == 1')
    require(v2(replaced_endpoint.denominator) == 422, 'exact obligation: v2(replaced_endpoint.denominator) == 422')
    result['actual_source_first_returns'] = dict(future=''.join(map(str, future)), past='0', source=str(z0), u=str(u), source_bits=z0.bit_length(), positions=positions, phase_ratios=[str(F(values[i], z0)) for i in positions], common_offset_after_translation=False, determinant_sign=1 if area > 0 else -1, valid_next_input=422, replaced_endpoint_v2=-422, is_cycle=False, zero_source_claim=False)
    asset_path=Path(__file__).resolve().parents[1]/'assets/induced_return_source.json'
    witness=json.loads(asset_path.read_text())
    require(all(result['actual_source_first_returns'][key]==value
                for key,value in witness.items()), 'retained ordinary return source')
    return result
