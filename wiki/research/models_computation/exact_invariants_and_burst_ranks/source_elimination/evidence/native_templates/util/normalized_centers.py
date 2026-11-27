"""Exact finite certificates for all retunings and all normalized center tails.

This extends only the nine centered languages from the partial entry OOOOE.
It is not an all-word obstruction and does not change the original source."""
from pathlib import Path
import importlib.util
import json
from .common import DATA, EVIDENCE_ROOT, TRITS, need, lift_exponents
from . import center_macros as c

def all_logs(target, trits):
    return lift_exponents(target, trits)

def run_checks():
    centers = []
    for seed in (-5, -17):
        values, _ = c.physical_cycle(seed)
        for n in values:
            h = n + 1
            if h % 2:
                continue
            _, forward = c.physical_cycle(n)
            word = forward[::-1]
            u, beta, d = c.coeff(word)
            need((u - d) * h == beta and 4 * u > 3 * d and (u < d), 'exact center and contraction')
            centers.append(dict(h=h, word=word, p=word.count('O')))
    direct = []
    for label, j in (('jstar', c.JSTAR), ('j25', 25)):
        N = c.exponent(j)
        modulus = 3 ** 240
        B = c.b_residue(j, 240)
        for center in centers:
            h, p = (center['h'], center['p'])
            raw = all_logs((h - 1) * pow(B - 1, -1, modulus) % modulus, 240)
            cutoff = next((k for k in range(1, 240 // p + 1) if raw[p * k] >= N), None)
            need(cutoff is not None, 'increase outer precision')
            direct.append(dict(source=label, h=h, cutoff_k=cutoff, least_b_at_cutoff=raw[p * cutoff]))
    rows, affordable, paid = ([], [], [])
    for direct_row in direct:
        label, h, cutoff = [direct_row[key] for key in ('source', 'h', 'cutoff_k')]
        j = c.JSTAR if label == 'jstar' else 25
        N = c.exponent(j)
        center = next((z for z in centers if z['h'] == h))
        cycle, p = (center['word'], center['p'])
        ell = len(cycle)
        need(direct_row['least_b_at_cutoff'] >= N, 'outer cutoff')
        for k in range(1, cutoff):
            m0 = p * k
            trits = max(240, m0 + 32)
            modulus = 3 ** trits
            B = c.b_residue(j, trits)
            target = (h - 1 - h * 3 ** m0 * pow(2, -ell * k, modulus)) * pow(B - 1, -1, modulus) % modulus
            logs = all_logs(target, trits)
            cutoff_r = None
            checks = []
            for r in range(trits - m0 + 1):
                b = logs[m0 + r]
                if b >= N:
                    cutoff_r = r
                    checks.append([r, b])
                    break
                checks.append([r, b])
                period = 2 * 3 ** (m0 + r - 1)
                for rep in range(b, k + r, period):
                    word = 'OOOOE' + 'E' * rep + cycle * k + 'O' * r
                    result = c.check_finite_word(j, word)
                    need(result['native'], 'full native divisor')
                    row = dict(source=label, h=h, k=k, r=r, b=rep, **result)
                    affordable.append(row)
                    if result['mod9'] % 3 and result['price_sign'] > 0:
                        paid.append(row)
            need(cutoff_r is not None, 'increase exact lifting precision')
            rows.append(dict(source=label, h=h, k=k, cutoff_r=cutoff_r, checked_least_exponents=checks))
    out = dict(scope='All b>=0,k>=1,r>=0 in O^4 E^(b+1) C^k O^r, nine listed cycle phases, fixed jstar and j25 only', argument='Payer implies b<N and b<k+r; nested monotone least exponents give finite k/r cutoffs; every remaining representative is replayed at full price', outer_certificates=direct, rows=rows, affordable_candidates=affordable, payers=paid)
    return out
