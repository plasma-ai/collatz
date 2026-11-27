"""Selected finite rise phases; descriptive overlapping samples only."""

import random
from fractions import Fraction
from math import log2
from statistics import median

from forks import all_forks, history, odd


def logratio(a, b):
    return log2(abs(a)) - log2(abs(b))


def summary(H, p, end, strict_ballot=False):
    zs, bs, A, E = H
    O = [0]
    for b in bs:
        O.append(O[-1] + b)
    rec = []
    for R in all_forks(H, p, cutoff=end, max_starts=80):
        a, b, c = R['starts']
        d = R['d']
        r, s = R['contacts']
        last = R['M'] + r + 1
        if last > end:
            continue
        if strict_ballot and (
            not all((3 ** O[t] >= 2**t for t in (a + d, b + d, c + d, last)))
        ):
            continue
        de = R['g'] * R['beta']
        do = R['g'] * R['alpha']
        deficit = log2(abs(de)) - r + log2(abs(do)) - (s - 1)
        e = R['evaluations'][0]
        f = R['F']
        g = R['content']
        rec.append(
            dict(
                deficit=deficit,
                deficit_per_endpoint=deficit / last,
                centered_deficit_per_endpoint=(deficit - 2 * log2(zs[0])) / last,
                log2_rho_c=logratio(odd(g), odd(e)),
                log2_rho_a=logratio(e, zs[0] * (abs(f[0]) + abs(f[1]))),
                content_base_bits=log2(R['content_base']),
                content_residual_bits=log2(R['content_residual']),
                endpoint=last,
                rate=O[last] / last,
            )
        )
    out = dict(
        seed=zs[0],
        p=p,
        endpoint=end,
        seed_bits=zs[0].bit_length(),
        endpoint_bits=zs[end].bit_length(),
        odd_step_fraction=O[end] / end,
        n=len(rec),
        strict_ballot=strict_ballot,
    )
    if rec:
        out['medians'] = {key: median((r[key] for r in rec)) for key in rec[0]}
        out['max_log2_rho_c'] = max((r['log2_rho_c'] for r in rec))
    return out


def realize(bits):
    A, E = (1, 0)
    for t, b in enumerate(bits):
        if b:
            A *= 3
            E *= 3
        else:
            E += 2**t
    n = len(bits)
    z = -E * pow(A, -1, 2**n) % 2**n
    if z < 2:
        z += 2**n
    H = history(z, 3, n, stop_cycle=False)
    if not H[1] == bits:
        raise AssertionError('Exact obligation: H[1] == bits')
    return H


def run_controls():
    out = dict(ternary=[], quinary=[], bernoulli=[])
    endpoints = set()
    for z in (28, 704, 4092, 837800, 63728128, 670617280, 9780657631):
        H = history(z, 3, 10000)
        if not H[0][-1] in (2, 3):
            raise AssertionError('Exact obligation: H[0][-1] in (2, 3)')
        peak = max(range(len(H[0])), key=lambda t: H[0][t])
        S = summary(H, 3, peak, True)
        S['total_steps'] = len(H[1])
        out['ternary'].append(S)
        endpoints.add(max(100, peak))
        print('rise', z, 'peak', peak, 'forks', S['n'], S.get('medians'), flush=True)
    H5 = history(22, 5, 3000)
    for end in sorted(endpoints):
        S = summary(H5, 5, end)
        out['quinary'].append(S)
        print('quinary', end, S['n'], S.get('medians'), flush=True)
    rng = random.Random(4306)
    for rho in (Fraction(2, 3), Fraction(3, 4)):
        for n in (300, 600):
            bits = [
                int(rng.randrange(rho.denominator) < rho.numerator) for _ in range(n)
            ]
            H = realize(bits)
            S = summary(H, 3, n // 2, True)
            S['chosen_frequency'] = str(rho)
            S['word'] = ''.join(map(str, bits))
            S['finite_horizon'] = n
            out['bernoulli'].append(S)
            print('Bernoulli', str(rho), n, S['n'], S.get('medians'), flush=True)
    return out
