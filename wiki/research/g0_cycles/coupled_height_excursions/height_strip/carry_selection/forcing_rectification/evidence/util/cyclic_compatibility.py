"""Exact tests of cyclic block compatibility and integral forcing completion.

This reuses retained fixtures, not a larger source census. Every assertion
remains active under Python -O. All conclusions are recomputed from retained mathematical inputs.
"""
from fractions import Fraction as F
from itertools import combinations, product
import json
from math import gcd
from pathlib import Path

OWNER = Path(__file__).resolve().parents[1]
from util.arithmetic import compositions, primitive_period, profile, require, rho, target
from util.normal_form_quotients import internal_switch, ternary_fold


def q_for_word(alpha, v):
    q = [0]
    for a, b in zip(alpha[:-1], v[:-1]):
        q.append(q[-1] + b - a)
    m = min(q)
    return tuple(z - m for z in q)


def solve(alpha, forcing):
    t, a = len(alpha), sum(alpha)
    D = (1 << a) - 3**t
    c, A = [], 0
    for i, e in enumerate(alpha):
        c.append(3**(t - 1 - i) * (1 << A))
        A += e
    R = [F(sum(c[i] * forcing[i] for i in range(t)), D)]
    for i, e in enumerate(alpha):
        R.append((3 * R[-1] + forcing[i]) / (1 << e))
    require(R[-1] == R[0], 'all cyclic equations close')
    return R[:-1]


def envelope(p, target_d):
    t, a = p['t'], p['a']
    alpha = p['alpha'][:t]
    extremes = []
    for j in range(t):
        v = [1 + (a - t if i == j else 0) for i in range(t)]
        q = q_for_word(alpha, v)
        extremes.append(solve(alpha, [target_d * (1 << z) for z in q]))
    return [int(max(row[i] for row in extremes)) for i in range(t)]


def good_block_checks(alpha, B, R, forcing, caps=None):
    t = len(alpha)
    E = [r - b for r, b in zip(R, B)]
    fb = [(1 << alpha[i]) * B[(i + 1) % t] - 3 * B[i] for i in range(t)]
    good = [i for i in range(t) if fb[i] == forcing[i]]
    counts = [0, 0, 0]
    for mask in range(1 << len(good)):
        G = {j for k, j in enumerate(good) if mask >> k & 1}
        if len(G) == t:
            require(not any(E), 'all good edges imply the zero homogeneous cycle')
            counts[2] += 1
            continue
        starts = [i for i in G if (i - 1) % t not in G]
        for start in starts:
            L = 1
            while (start + L) % t in G:
                L += 1
            A = sum(alpha[(start + j) % t] for j in range(L))
            amplitude = F(E[start], 1 << A)
            require(amplitude.denominator == 1, 'integer amplitude at every selected block')
            prefix = 0
            for j in range(L + 1):
                require(E[(start + j) % t] == 3**j * (1 << (A - prefix)) * amplitude,
                        'homogeneous block through both endpoints, including wrapped blocks')
                if j < L:
                    prefix += alpha[(start + j) % t]
            if caps is not None:
                prefix, lower, upper = 0, None, None
                for j in range(L + 1):
                    index = (start + j) % t
                    factor = 3**j * (1 << (A - prefix))
                    lo = -((int(B[index]) - 1) // factor)
                    hi = (caps[index] - int(B[index])) // factor
                    lower = lo if lower is None else max(lower, lo)
                    upper = hi if upper is None else min(upper, hi)
                    if j < L:
                        prefix += alpha[index]
                require(lower <= amplitude <= upper, 'both endpoints and the full envelope amplitude interval')
            counts[0] += 1
            counts[1] += start + L >= t
    return counts


def one_edge_completion(p, B, target_d):
    """Complete all but one forcing entry; choose its lift using the seed B_0."""
    t, D = p['t'], p['D']
    alpha, c = p['alpha'][:t], p['c']
    N0 = sum(c)
    g = gcd(target_d, D)
    K = D // g
    caps = envelope(p, target_d)
    source_d = p['x'][0] / p['xu'][0]
    require(source_d.denominator == 1, 'actual source forcing')
    out = []
    powers = None
    if K < 200000:
        powers, residue, exponent = {}, 1 % K, 0
        while residue not in powers:
            powers[residue] = exponent
            residue = 2 * residue % K
            exponent += 1
    for i in range(t):
        r = (1 - N0 * pow(c[i], -1, K)) % K if K > 1 else 0
        positive_r = r or K
        R0 = F(target_d * (N0 + c[i] * (positive_r - 1)), D)
        least_forcing = [target_d] * t
        least_forcing[i] *= positive_r
        least_R = solve(alpha, least_forcing)
        step = target_d * c[i] // g
        require(R0.denominator == 1 and step > 0, 'integral completion lattice')
        lift = max(0, -((R0 - B[0]).numerator // ((R0 - B[0]).denominator * step)))
        residual = positive_r + K * lift
        forcing = [target_d] * t
        forcing[i] *= residual
        R = solve(alpha, forcing)
        require(all(z.denominator == 1 and z > 0 for z in R), 'positive integral completion row')
        require(R[0] >= B[0] and (lift == 0 or R[0] - step < B[0]), 'seed chooses the first lift above B_0')
        correction = [R[j % t] - source_d * p['P'][j] for j in range(t + 1)]
        require(correction[t] - correction[0] == source_d * p['U'][0], 'actual exchanged source seam')
        charge = sum(c[j] * (forcing[j] - source_d * (1 << p['ell'][j])) for j in range(t))
        charge -= (1 << p['a']) * source_d * p['U'][0]
        require(D * correction[0] == charge, 'full signed D charge without a dropped seam term')
        allowed = [q for q in range(alpha[i]) if (pow(2, q, K) - r) % K == 0]
        least_power = powers.get(r) if powers is not None else None
        candidate = None
        if least_power is not None:
            q = [0] * t
            q[i] = least_power
            v = [alpha[j] + q[(j + 1) % t] - q[j] for j in range(t)]
            candidate = dict(q=q, v=v, positive=min(v) > 0)
        out.append(dict(edge=i, modulus=K, normalized_forcing_residue=r,
                        completed_forcing=forcing, R=list(map(int, R)),
                        canonical_envelope=caps, completed_row_inside_envelope=all(z <= cap for z, cap in zip(R, caps)),
                        least_positive_completion=dict(forcing=least_forcing, R=list(map(int, least_R)),
                                                       inside_envelope=all(z <= cap for z, cap in zip(least_R, caps))),
                        legal_single_height_powers=allowed, least_power=least_power,
                        least_power_candidate=candidate))
    return out


def tests_for_case(case):
    d, w = case['forcing'], case['word']
    p = profile(w, d)
    t, a, D, M = (p[k] for k in ('t', 'a', 'D', 'M'))
    require(primitive_period(w) == 2 * t and t % 2 == 1 and len(set(p['H'])) > 1,
            'original primitive odd-half changing-height source domain')
    require(all(x.denominator == 1 and x > 0 and x.numerator % 2 for x in p['x']),
            'one positive ordinary source at its stated forcing')
    B = list(map(F, ternary_fold(p, d)['row']))
    require(all(z.denominator == 1 for z in B), 'ordinary joint-source ternary seed at actual forcing')
    alpha = p['alpha'][:t]
    unit_hits = changed_hits = 0
    support = {str(td): {} for td in (1, d)}
    smallest_support = {str(td): None for td in (1, d)}
    blocks = [0, 0, 0]
    rotated_block_check = False
    caps = {td: envelope(p, td) for td in (1, d)}
    for v in compositions(t, a):
        q = q_for_word(alpha, v)
        N = sum(c * (1 << z) for c, z in zip(p['c'], q))
        require(N == (1 << q[0]) * rho(v), 'canonical q identity')
        for td in (1, d):
            if td * N % D:
                continue
            if td == 1:
                unit_hits += 1
            else:
                changed_hits += 1
            count = sum(z > 0 for z in q)
            support[str(td)][str(count)] = support[str(td)].get(str(count), 0) + 1
            vv, _, RR = target(p, q, td)
            require(vv == list(v), 'target word matches')
            y = [RR[i] / (1 << q[i]) for i in range(t)]
            old = smallest_support[str(td)]
            if old is None or count < old['support']:
                smallest_support[str(td)] = dict(support=count, q=q, v=v, N=N,
                                                R=list(map(int, RR[:-1])))
            period = primitive_period(v)
            require(period <= t < 2 * t and sum(v[:period]) <= a < 2 * a,
                    'strict decrease of actual primitive odd and shortcut ranks')
            require(min(y) > 0 and all(z.denominator == 1 and z.numerator % 2 for z in y),
                    'positive ordinary odd values')
            require(all(z <= cap for z, cap in zip(RR, caps[td])), 'every ordinary target fits the complete envelope')
            counts = good_block_checks(alpha, B, RR[:-1], [td * (1 << z) for z in q], caps[td])
            blocks = [a + b for a, b in zip(blocks, counts)]
            if counts[0] and not rotated_block_check:
                forcing = [td * (1 << z) for z in q]
                R = RR[:-1]
                for k in range(1, t):
                    cc = good_block_checks(alpha[k:] + alpha[:k], B[k:] + B[:k],
                                           R[k:] + R[:k], forcing[k:] + forcing[:k], caps[td][k:] + caps[td][:k])
                    blocks = [a + b for a, b in zip(blocks, cc)]
                rotated_block_check = True
    sign_checks = legal_signs = 0
    for sig in product((-1, 1), repeat=t):
        h = [s * H for s, H in zip(sig, p['H'])]
        h += [-z for z in h]
        ell = [max(-z, 0) for z in h]
        e = tuple(alpha[i % t] + ell[(i + 1) % (2 * t)] - ell[i] for i in range(2 * t))
        if min(e) <= 0:
            continue
        legal_signs += 1
        pp = profile(e)
        require(pp['alpha'][:t] == alpha and pp['H'][:t] == p['H'][:t], 'signed reconstruction')
        require((rho(e) % D == 0) == (p['F'] % D == 0), 'D-fullness sign independence')
        gg = sum(p['c'][i] * sig[i] * ((1 << p['H'][i]) - 1) for i in range(t))
        require(pp['g'] == gg and (rho(e) % M == 0) == (gg % M == 0), 'signed M condition')
        sign_checks += 1
    return dict(forcing=d, t=t, a=a, D=D, M=M, alpha=alpha,
                N0=sum(p['c']), unit_targets=unit_hits, actual_forcing_targets=changed_hits,
                support_counts=support, smallest_support=smallest_support,
                blocks=blocks, legal_sign_assignments=legal_signs,
                sign_checks=sign_checks, completion={str(td): one_edge_completion(p, B, td) for td in (1, d)})


def negative_multiplier_test():
    checked = 0
    for t, a in ((1, 2), (3, 5), (5, 8), (5, 9), (7, 12), (7, 13), (9, 15), (9, 16), (9, 17)):
        M = (1 << a) + 3**t
        for v in compositions(t, a):
            n, prefix = 0, 0
            for e in v:
                n = -3 * n + (1 << prefix)
                prefix += e
            require(n % M != 0, 'no literal -3 odd-period integral cycle')
            checked += 1
    return checked


def scope_controls():
    out = []
    for multiplier, forcing, start in ((3, 1, -1), (3, 1, -5), (3, 1, -17),
                                        (3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 17)):
        x, xs, word = start, [], []
        while x not in xs:
            xs.append(x)
            n = multiplier * x + forcing
            require(n != 0, 'nonzero control numerator')
            e = (abs(n) & -abs(n)).bit_length() - 1
            word.append(e)
            x = n // (1 << e)
        require(x == start, 'control cycle starts at its primitive entry')
        require(primitive_period(word) == len(word), 'control has original primitive rank')
        antecedent = len(word) % 2 == 0 and (len(word) // 2) % 2 == 1 and sum(word) % 2 == 0
        require(not antecedent, 'control misses original even-even odd-half domain')
        out.append(dict(multiplier=multiplier, forcing=forcing, start=start,
                        values=xs, word=word, primitive_odd=len(word), primitive_shortcut=sum(word),
                        source_dimension_antecedent=antecedent))
    return out


def check_cyclic_compatibility():
    fixtures = json.loads((OWNER / 'assets/fixtures.json').read_text())
    joint = json.loads((OWNER / 'assets/joint_sources.json').read_text())
    cases = fixtures['empty_cells'] + [fixtures['interior'], dict(forcing=2617, word=joint['switch_word'])]
    out = dict(cases=[tests_for_case(case) for case in cases],
               negative_multiplier_words=negative_multiplier_test(), controls=scope_controls())
    mirrors = {}
    for case in joint['mirror_controls']:
        p = profile(case['word'], case['forcing'])
        B = list(map(F, ternary_fold(p, case['forcing'])['row']))
        mirrors[str(case['forcing'])] = dict(
            unit_S_integral=all(z.denominator == 1 for z in p['S']),
            unit_U_integral=all(z.denominator == 1 for z in p['U']),
            completions={str(d): one_edge_completion(p, B, d) for d in (1, case['forcing'])})
        require(not mirrors[str(case['forcing'])]['unit_S_integral']
                and mirrors[str(case['forcing'])]['unit_U_integral'], 'opposite one-mode controls')
    out['mirrors'] = mirrors
    out['internal_switch'] = internal_switch(joint['switch_word'])
    illegal = []
    for q in ([0, 2, 0], [0, 0, 3]):
        alpha = [2, 1, 2]
        R = solve(alpha, [1 << z for z in q])
        v = [alpha[i] + q[(i + 1) % 3] - q[i] for i in range(3)]
        y = [R[i] / (1 << q[i]) for i in range(3)]
        require(all(z.denominator == 1 for z in R) and min(v) == -1,
                'integer power-forcing row can have an illegal target exponent')
        require(any(z.denominator == 2 for z in y), 'illegal power forcing loses ordinary odd cores')
        illegal.append(dict(q=q, R=list(map(int, R)), v=v, y=list(map(str, y))))
    out['illegal_power_forcing_rows'] = illegal
    require([r['actual_forcing_targets'] for r in out['cases']] == [0, 0, 14, 504], 'complete retained cells')
    require(all(r['unit_targets'] == 0 for r in out['cases']), 'all retained unit cells empty')
    # Whole homogeneous cycle, and an explicitly wrapped block with nonzero amplitude.
    require(good_block_checks([2, 2, 2], [1, 1, 1], [1, 1, 1], [1, 1, 1])[2] == 1,
            'whole-cycle homogeneous case')
    alpha = [2, 1, 2]
    R = solve(alpha, [5, 5, 5])
    E = [12, 9, 16]  # edges 2 -> 0 and 0 -> 1 homogeneous: alpha total four.
    B = [R[i] - E[i] for i in range(3)]
    require(all(z.denominator == 1 for z in B), 'artificial integral seed')
    require(good_block_checks(alpha, B, R, [5, 5, 5])[1] > 0, 'wrapped nonzero block covered')
    out['explicit_wrapped_block'] = dict(alpha=alpha, R=list(map(int, R)), B=list(map(int, B)),
                                          E=E, start=2, length=2, amplitude=1)
    return out
