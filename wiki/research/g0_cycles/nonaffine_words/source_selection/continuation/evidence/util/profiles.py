"""First tests of dip geometry, local window capacity, and ternary triples."""

from collections import Counter, defaultdict
from decimal import Decimal, localcontext
import json
import math
import sys
from common import ROOT, ASSETS, HERE, load, need, numerators, strip


def window_image(w, i, p):
    C = A = 0
    for j in range(i - p, i):
        C = 3 * C + (1 << A)
        A += w[j % len(w)]
    q = 3**p
    return C * pow(1 << A, -1, q) % q


def profile(seed):
    w = load(ASSETS / f'dip_{seed}.json')
    K = len(w)
    D, cs = numerators(w)
    cmin = min(cs)
    valley = [i for i, c in enumerate(cs) if c <= 2 * cmin]
    high = [i for i, c in enumerate(cs) if 2 * cmin <= c <= 4 * cmin]
    minima = [i for i in valley if cs[(i - 1) % K] > cs[i] < cs[(i + 1) % K]]
    dip_hits = []
    E = 0.0
    tuples = 0
    for i in minima:
        for h in range(1, 17):
            T = cs[(i - h) % K] + cs[(i + h) % K] - 2 * cs[i]
            for k in valley + high:
                for s in (-1, 1):
                    N = T + s * cs[k]
                    need(N % 2 == 1, 'N % 2 == 1')
                    p = 0
                    power = 1
                    normalized_floor = abs(N) // D
                    while normalized_floor >= power:
                        p += 1
                        power *= 3
                    E += 1 / power
                    tuples += 1
                    core, vals = strip(N)
                    if core < D:
                        dip_hits.append(
                            dict(
                                center=i,
                                lag=h,
                                phase=k,
                                sign=s,
                                v3=vals[1],
                                ratio=core / D,
                            )
                        )
    beta, q = (0, 1)
    while q * D <= 4 * cmin:
        beta += 1
        q *= 3
    invD = pow(D, -1, q)
    residues = {i: window_image(w, i, beta) for i in valley + high}
    need(
        all((residues[i] == cs[i] * invD % q for i in residues)),
        'all((residues[i] == cs[i] * invD % q for i in residues))',
    )
    table = defaultdict(list)
    for k in high:
        table[residues[k]].append(k)
    schur_hits = []
    for ai, i in enumerate(valley):
        for j in valley[ai:]:
            for k in table[(residues[i] + residues[j]) % q]:
                N = cs[i] + cs[j] - cs[k]
                need(
                    N % 2 == 1 and N % q == 0 and (abs(N) < q * D),
                    'N % 2 == 1 and N % q == 0 and (abs(N) < q * D)',
                )
                core, vals = strip(N)
                need(core < D, 'core < D')
                schur_hits.append([i, j, k, vals[1]])
    with localcontext() as ctx:
        ctx.prec = 60
        m = Decimal(cmin) / D
        lam = (Decimal(2 ** sum(w)) / Decimal(3**K)).ln()
        fixed = sum(((cmin << 80) // c for c in cs))
        S = Decimal(fixed) / Decimal(2**80)
        lower = 3 * lam * m
        upper = (3 * m + Decimal('0.5')) * lam
        need(
            lower <= S and S + Decimal(K) / Decimal(2**80) <= upper,
            'lower <= S and S + Decimal(K) / Decimal(2 ** 80) <= upper',
        )
    row = dict(
        seed=seed,
        floor_min=cmin // D,
        g=math.gcd(D, cs[0]),
        S=float(S),
        plus_local_time_bounds=[float(lower), float(upper)],
        valley_count=len(valley),
        high_count=len(high),
        local_minima=len(minima),
        dip_tuples=tuples,
        dip_model_E=E,
        dip_hits=dip_hits,
        beta=beta,
        schur_tuples=len(valley) * (len(valley) + 1) // 2 * len(high),
        schur_random_E=len(valley) * (len(valley) + 1) // 2 * len(high) / q,
        schur_hits=schur_hits,
    )
    print(
        json.dumps({**row, 'dip_hits': len(dip_hits), 'schur_hits': len(schur_hits)}),
        flush=True,
    )
    return row


def local_capacity():
    B = 330750
    need_clocks = (2 * B).bit_length()
    survivors = []
    windows = set()
    for x in range(B + 1, 2 * B + 1, 2):
        if x % 3 == 0:
            continue
        y = x
        clocks = []
        total = 0
        while total < need_clocks:
            z = 3 * y + 1
            a = (z & -z).bit_length() - 1
            y = z >> a
            if y < B:
                break
            clocks.append(a)
            total += a
        if total >= need_clocks:
            survivors.append(x)
            windows.add(tuple(clocks))
    need(len(windows) == len(survivors), 'len(windows) == len(survivors)')
    for x in survivors[:32]:
        y = x
        for _ in range(20):
            a = 1
            while True:
                v = (1 << a) * y - 1
                if v % 3 == 0 and v // 3 >= B and v // 3 % 3:
                    y = v // 3
                    need(y % 2, 'y % 2')
                    break
                a += 1
    row = dict(
        B=B,
        binary_clock_threshold=need_clocks,
        candidates=110250,
        surviving_forward_windows=len(survivors),
        distinct_windows=len(windows),
        weighted_local_capacity=sum((B / x for x in survivors)),
        sample=survivors[:32],
    )
    print(json.dumps(row), flush=True)
    return row


def controls():
    rows = []
    for mult, force, xs in [
        (3, 1, [1]),
        (3, -1, [5, 7]),
        (3, -1, [17, 25, 37, 55, 41, 61, 91]),
        (5, 1, [13, 33, 83]),
        (5, 1, [17, 43, 27]),
    ]:
        w = []
        for i, x in enumerate(xs):
            t = mult * x + force
            a = (t & -t).bit_length() - 1
            need(t >> a == xs[(i + 1) % len(xs)], 't >> a == xs[(i + 1) % len(xs)]')
            w.append(a)
        div = abs(2 ** sum(w) - mult ** len(w))
        cs = [div * x for x in xs]
        bs = [cs[(i + 1) % len(xs)] - c for i, c in enumerate(cs)]
        count = 0
        for i in range(len(xs)):
            for j in range(i, len(xs)):
                for k in range(len(xs)):
                    for s in (-1, 1):
                        need(
                            strip(bs[i] - bs[j] + s * cs[k], (2, mult))[0] >= div,
                            'strip(bs[i] - bs[j] + s * cs[k], (2, mult))[0] >= div',
                        )
                        count += 1
        m = min(xs)
        lam = sum((math.log1p(force / (mult * x)) for x in xs))
        S = sum((m / x for x in xs))
        if force == 1:
            low = mult * m * lam
            high = low / (1 - 1 / (2 * mult * m))
        else:
            low = (mult * m - 1) * -lam
            high = mult * m * -lam
        need(low - 1e-12 <= S <= high + 1e-12, 'low - 1e-12 <= S <= high + 1e-12')
        rows.append(
            dict(
                multiplier=mult,
                forcing=force,
                cycle=xs,
                D=div,
                tuples=count,
                S=S,
                local_time_bounds=[low, high],
                plus_lower_valid=S >= mult * m * abs(lam),
            )
        )
    blocks = [(1, 2), (2, 1), (2, 3)]
    w = []
    for j in range(10):
        r = 7 * j % 10
        w.extend(blocks[0 if r < 2 else 1 if r < 3 else 2])
    D, cs = numerators(w)
    need(
        D == 17588699260015 and math.gcd(D, cs[0]) == 5,
        'D == 17588699260015 and math.gcd(D, cs[0]) == 5',
    )
    native_count = 0
    bs = [cs[(i + 1) % len(w)] - c for i, c in enumerate(cs)]
    for i in range(len(w)):
        for j in range(i, len(w)):
            for k in range(len(w)):
                for s in (-1, 1):
                    native_count += strip(bs[i] - bs[j] + s * cs[k])[0] < D
    return dict(
        ordinary_controls=rows,
        native_G5=dict(D=D, g=5, forcing=D // 5, strict=native_count),
    )


if __name__ == '__main__':
    result = dict(
        profiles=[profile(seed) for seed in range(1, 14)],
        local_capacity=local_capacity(),
        controls=controls(),
    )
    (HERE / 'profiles.json').write_text(json.dumps(result, indent=2))
