"""All-exponent native test of E^(2a) O (EO)^v O^w at the actual first cut.

Payer requires 2a<w<N; nested exponent lifts therefore give finite cutoffs.
The certificate retains the full 3^23 source divisor and exact original price."""
from pathlib import Path
import json
from .common import DATA, EVIDENCE_ROOT, TRITS, need, lift_exponents
F = DATA

def logs(target, trits):
    return lift_exponents(target, trits)

def n_mod(N, modulus):
    value = (pow(2, N + 36, F['D'] * modulus) - F['C0']) % (F['D'] * modulus)
    need(value % F['D'] == 0, 'complete source divisor')
    return value // F['D']

def replay(N, word):
    p = word.count('O')
    modulus = 3 ** (p + 3)
    R = (n_mod(N, modulus) + 1) % modulus
    value = 3 * R * pow(2, -1, modulus) % modulus
    u, beta, d = (1, 0, 1)
    for ch in word:
        if ch == 'E':
            u, beta = (2 * u, 2 * beta + d)
            value = (2 * value - 1) % modulus
        else:
            need(value % 3 == 0, 'full native step')
            value = 2 * value // 3
            modulus //= 3
            value %= modulus
            u, beta, d = (2 * u, 2 * beta, 3 * d)
    L = (2 * d - 3 * u) * 2 ** 36
    K = (2 * d - 3 * u) * (F['D'] - F['C0']) + 2 * F['D'] * beta
    need(N > abs(K).bit_length() + 2, 'exact price dominance')
    return dict(word=word, O=p, E=len(word) - p, L=L, K=K, native=True, canonical=value % 3 != 0, pays=L > 0 or (L == 0 and K > 0), residue=value % 27)

def run_checks():
    rows, candidates, payers = ([], [], [])
    for label, j in [('jstar', F['j']), ('j25', 25)]:
        N = F['N0'] + F['P'] * j
        trits = 240
        modulus = 3 ** trits
        n = n_mod(N, modulus)
        inv = pow(3 * n + 1, -1, modulus)
        base = logs(4 * inv % modulus, trits)
        cutoff_v = next((v for v in range(trits) if base[v + 1] >= N), None)
        need(cutoff_v is not None, 'increase outer precision')
        outer = [[v, base[v + 1]] for v in range(cutoff_v + 1)]
        inner = []
        for v in range(cutoff_v):
            target = (4 - 2 * 3 ** (v + 1) * pow(4, -v, modulus)) * inv % modulus
            lifted = logs(target, trits)
            cutoff_w = None
            checks = []
            for w in range(trits - v):
                m = v + w + 1
                b = lifted[m]
                need(b % 2 == 0, 'even preimage lift')
                checks.append([w, b])
                if b >= N:
                    cutoff_w = w
                    break
                period = 2 * 3 ** (m - 1)
                for rep in range(b, w, period):
                    if rep < 2:
                        continue
                    word = 'E' * rep + 'O' + 'EO' * v + 'O' * w
                    result = replay(N, word)
                    row = dict(source=label, v=v, w=w, b=rep, **result)
                    candidates.append(row)
                    if result['canonical'] and result['pays']:
                        payers.append(row)
            need(cutoff_w is not None, 'increase inner precision')
            inner.append(dict(v=v, cutoff_w=cutoff_w, checked_least_exponents=checks))
        rows.append(dict(source=label, N=N, cutoff_v=cutoff_v, outer_least_exponents=outer, inner=inner))
    calibration_N = F['N0'] + F['P'] * 156
    calibration = replay(calibration_N, 'EEO' + 'EO' + 'O' * 5)
    need(calibration['canonical'] and calibration['pays'], 'j156 positive construction control')
    cal_mod = 3 ** 12
    cal_inv = pow(3 * n_mod(calibration_N, cal_mod) + 1, -1, cal_mod)
    cal_target = (4 - 2 * 3 ** 2 * pow(4, -1, cal_mod)) * cal_inv % cal_mod
    need(logs(cal_target, 12)[7] == 2, 'positive affordable exponent is retained')
    out = dict(scope='All a>=1,v>=0,w>=0 in E^(2a) O (EO)^v O^w at actual source cut1, unchanged jstar and j25', argument='Payer requires b=2a<w<N. Nested monotone least exponents cut off v then w; remaining b<w representatives replayed.', rows=rows, candidates=candidates, payers=payers, positive_control_j156=calibration)
    return out
