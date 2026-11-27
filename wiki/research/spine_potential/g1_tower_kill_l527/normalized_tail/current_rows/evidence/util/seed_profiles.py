"""Exact finite greedy seed and approximation probes; no infinite claim."""

from fractions import Fraction as F
from math import gcd, log2
from flint import nmod_mat
from checks import check
from words import critical_entropic
from kernel import c


def normal_cuts(word, bank):
    f, J, _ = c.source_data(word, 402)
    seq = [z % 65521 for z in f[1:401]]
    C, B, L, m, b = ([1], [1], 0, 1, 1)
    jumps = []
    for i, s in enumerate(seq):
        discrepancy = (s + sum((C[k] * seq[i - k] for k in range(1, L + 1)))) % 65521
        if discrepancy:
            old = C[:]
            coeff = discrepancy * pow(b, -1, 65521) % 65521
            C += [0] * max(0, len(B) + m - len(C))
            for k in range(len(B)):
                C[k + m] = (C[k + m] - coeff * B[k]) % 65521
            if 2 * L <= i:
                L, B, b, m = (i + 1 - L, old, discrepancy, 1)
                jumps.append(L)
            else:
                m += 1
        else:
            m += 1
    rows = []
    for n in sorted(set(jumps)):
        if n > 200:
            continue
        H = nmod_mat([[seq[i + j] for j in range(n)] for i in range(n)], 65521)
        check(H.rank() == n, 'H.rank() == n')
        M = 2 * n + J[n - 1]
        least = bank % 2**M
        near = least if least <= 2 ** (M - 1) else least - 2**M
        price = abs(near) + sum((F(abs(f[i]) * 2**i, 3**i) for i in range(n + 1)))
        lower = M - c.bitlog(price) - log2(n + 1) / 2 - n * log2(3)
        rows.append(
            dict(
                n=n,
                M=M,
                nearest_bits=abs(near).bit_length(),
                residue_gain=M - c.bitlog(abs(near)),
                normalized_minimum_lower_bound=lower,
                normalized_minimum_lower_square=str(
                    F(2 ** (2 * M), 1) / (price**2 * (n + 1) * 3 ** (2 * n))
                ),
                excess_over_normal_target=lower - 2 * n / 5,
            )
        )
    return rows


def itinerary(seed, count, a=3, eta=1):
    x = seed
    word = []
    odds = 0
    for _ in range(count):
        bit = x % 2
        word.append(bit)
        if bit:
            x = (a * x + eta) // 2
            odds += 1
        else:
            x //= 2
    return (word, x, odds)


def pd_report(word):
    depths = [0] * len(word)
    for t in range(len(word) - 1, -1, -1):
        if word[t]:
            depths[t] = 1 + (depths[t + 1] if t + 1 < len(word) else 0)
    future = None
    selected = []
    for t in range(len(word) - 1, -1, -1):
        score = 3 * depths[t] - 2 * t
        if future is None or score >= future:
            selected.append(t)
        future = score if future is None else max(future, score)
    selected.reverse()
    return (depths, selected)


def sparse_blocks(multiplier):
    R = 27
    stages = []
    for B, base in ((64, 16), (256, 32), (1024, 64)):
        d = base if multiplier == 'sparse' else 3 * B // 2
        prefix, z, o = itinerary(R, B)
        k = -(z + 1) * pow(3**o, -1, 2**d) % 2**d
        check(k, 'k')
        new = R + 2**B * k
        fresh, _, _ = itinerary(new, B + d + 1)
        check(
            fresh[:B] == prefix and fresh[B : B + d] == [1] * d,
            'fresh[:B] == prefix and fresh[B:B + d] == [1] * d',
        )
        check(new % 2**B == R, 'new % 2 ** B == R')
        R = new
        stages.append(
            dict(
                B=B,
                d=d,
                block_bits=k.bit_length(),
                ones=k.bit_count(),
                least_seed_bits=R.bit_length(),
            )
        )
    horizon = stages[-1]['B'] + stages[-1]['d'] + 256
    word, _, _ = itinerary(R, horizon)
    depths, pds = pd_report(word)
    middle = [t for t in pds if 160 <= t < stages[-1]['B'] - 128]
    shallow = [t for t in middle if depths[t] <= 2]
    numerator = 27
    carry = 0
    slope = 1
    worst = None
    required = F(0)
    atlarge = None
    for t, b in enumerate(word):
        Yreal = F(numerator, 2**t) + 1
        bound = 2 ** depths[t]
        if word[t]:
            ratio = Yreal / bound
            if worst is None or ratio < worst[0]:
                worst = (ratio, t, depths[t])
            need = F((bound - 1) * 2**t - carry, slope) + 1
            required = max(required, need)
            large = F(slope * (2**89 - 1) + carry, 2**t) + 1
            large_ratio = large / bound
            atlarge = large_ratio if atlarge is None else min(atlarge, large_ratio)
        numerator = 3 * numerator + 2**t if b else numerator
        if b:
            carry = 3 * carry + 2**t
            slope *= 3
    extended, _, _ = itinerary(R, max(horizon, 2000))
    cuts = normal_cuts(extended, R + 1)
    return dict(
        mode=multiplier,
        stages=stages,
        horizon=horizon,
        finite_pd_count=len(pds),
        middle_pd_count=len(middle),
        middle_shallow_pd_count=len(shallow),
        first_shallow=shallow[:12],
        fixed_bank_envelope_pass=worst[0] >= 1,
        worst_envelope_clock=worst[1],
        worst_envelope_depth=worst[2],
        worst_envelope_log=c.bitlog(worst[0]),
        fixed_bank_2_to_89_pass=atlarge >= 1,
        required_real_chart_bank_log=c.bitlog(required),
        required_real_chart_bank=str(required),
        normal_cuts=cuts,
        word=''.join(map(str, word)),
        seed=str(R),
    )


def integer_profile():
    word, _ = critical_entropic(10000, 3)
    rho = c.Q.bank_residue(word, 512, 3, 1)
    rows = []
    rational = []
    for M in range(8, 201):
        least = rho % 2**M
        near = least if least <= 2 ** (M - 1) else least - 2**M
        check(near, 'near')
        rows.append(
            dict(
                M=M,
                least_bits=least.bit_length(),
                nearest_bits=abs(near).bit_length(),
                gain=M - c.bitlog(abs(near)),
            )
        )
        red, _ = c.Q.gauss([[1, -least], [0, 2**M]], [[F(1), F(0)], [F(0), F(1)]])
        u, v = red[0] if red[0][0] % 2 else red[1]
        check(
            u % 2 and (u * least + v) % 2**M == 0 and (gcd(u, v) == 1),
            'u % 2 and (u * least + v) % 2 ** M == 0 and (gcd(u, v) == 1)',
        )
        H2 = u * u + v * v
        rational.append(
            dict(M=M, u=str(u), v=str(v), height_squared=str(H2), gain=M - c.bitlog(H2))
        )
    bits = ''.join((str(rho >> i & 1) for i in range(200)))
    blocks = []
    start = 0
    for end in range(1, 201):
        if end == 200 or bits[end] != bits[start]:
            blocks.append(
                dict(start=start, end=end, digit=int(bits[start]), length=end - start)
            )
            start = end
    maximum = max(
        rows,
        key=lambda x: F(
            2 ** x['M'], min(rho % 2 ** x['M'], 2 ** x['M'] - rho % 2 ** x['M'])
        ),
    )
    return dict(
        rows=rows,
        maximum=maximum,
        longest_bit_block=max(blocks, key=lambda x: x['length']),
        rational_profile=rational,
        rational_maximum=max(
            rational, key=lambda x: F(2 ** x['M'], int(x['height_squared']))
        ),
        chart_bank_rho=str(rho),
        source_word=''.join(map(str, word[:512])),
    )
