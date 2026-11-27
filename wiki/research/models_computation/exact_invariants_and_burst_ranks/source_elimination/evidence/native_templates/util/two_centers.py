"""Complete first test of two different contracting inverse centers.

At B=O^4 E(H0), consider E^b C1^k C2^l O^r, all b,r>=0,k,l>=1.
For the two chosen orders, a payer must have b<2N and b<k+l+r.
Nested monotone exponent lifts turn this all-parameter question into exact
finite certificates. No conclusion about three switches or other entries."""
from pathlib import Path
import json
from .common import DATA, EVIDENCE_ROOT, TRITS, need, lift_exponents
F = DATA

def logs(target, trits):
    return lift_exponents(target, trits)

def coeff(word):
    u, b, d = (1, 0, 1)
    for ch in word:
        if ch == 'E':
            u, b = (2 * u, 2 * b + d)
        else:
            u, b, d = (2 * u, 2 * b, 3 * d)
    return (u, b, d)

def replay(N, word):
    p = word.count('O')
    mod = 3 ** (p + 3)
    h = (pow(2, N + 2, mod) - 4) % mod
    for ch in word:
        if ch == 'E':
            h = (2 * h - 1) % mod
        else:
            need(h % 3 == 0, 'whole native word')
            h = 2 * h // 3
            mod //= 3
            h %= mod
    u, b, d = coeff(word)
    L = d * 2 ** 36 - 4 * F['D'] * u
    K = d * (F['D'] - F['C0']) + F['D'] * (4 * u + b)
    need(N > abs(K).bit_length() + 2, 'full price dominance')
    return dict(O=p, E=len(word) - p, L=L, K=K, residue=h % 27, canonical=h % 3 != 0, pays=L > 0 or (L == 0 and K > 0))

def run_checks():
    centers = [(-4, 'EOO'), (-16, 'EEEOOOEOOOO')]
    for h, word in centers:
        u, b, d = coeff(word)
        need(b == (u - d) * h and 4 * u > 3 * d and (u < d), 'exact contracting center')
    all_rows = []
    candidates = []
    payers = []
    for label, j in [('jstar', F['j']), ('j25', 25)]:
        N = F['N0'] + F['P'] * j
        ceiling = 2 * N
        trits = 240
        modulus = 3 ** trits
        B = (pow(2, N + 7, 81 * modulus) - 209) // 81 % modulus
        inv = pow(B - 1, -1, modulus)
        for first, second in [(centers[0], centers[1]), (centers[1], centers[0])]:
            h1, C1 = first
            h2, C2 = second
            p1, p2 = (C1.count('O'), C2.count('O'))
            ell1, ell2 = (len(C1), len(C2))
            base = logs((h1 - 1) * inv % modulus, trits)
            cut_k = next((k for k in range(1, trits // p1 + 1) if base[p1 * k] >= ceiling), None)
            need(cut_k is not None, 'increase outer precision')
            middle = []
            inner = []
            for k in range(1, cut_k):
                target2 = (h1 - 1 + (h2 - h1) * 3 ** (p1 * k) * pow(2, -ell1 * k, modulus)) * inv % modulus
                lift2 = logs(target2, trits)
                cut_l = next((l for l in range(1, (trits - p1 * k) // p2 + 1) if lift2[p1 * k + p2 * l] >= ceiling), None)
                need(cut_l is not None, 'increase middle precision')
                middle.append(dict(k=k, cutoff_l=cut_l, least_b=lift2[p1 * k + p2 * cut_l]))
                for ell in range(1, cut_l):
                    middle_word = C1 * k + C2 * ell
                    u, beta, d = coeff(middle_word)
                    m0 = p1 * k + p2 * ell
                    target3 = (beta * pow(u, -1, modulus) - 1) * inv % modulus
                    lift3 = logs(target3, trits)
                    cut_r = None
                    minimum = None
                    minimum_at = None
                    for r in range(trits - m0 + 1):
                        b = lift3[m0 + r]
                        if b >= ceiling:
                            cut_r = r
                            break
                        delta = b - (k + ell + r)
                        if minimum is None or delta < minimum:
                            minimum, minimum_at = (delta, r)
                        period = 2 * 3 ** (m0 + r - 1)
                        for rep in range(b, k + ell + r, period):
                            word = 'OOOOE' + 'E' * rep + middle_word + 'O' * r
                            result = replay(N, word)
                            item = dict(source=label, h1=h1, h2=h2, k=k, l=ell, r=r, b=rep, word=word, **result)
                            candidates.append(item)
                            if result['canonical'] and result['pays']:
                                payers.append(item)
                    need(cut_r is not None, 'increase inner precision')
                    inner.append(dict(k=k, l=ell, cutoff_r=cut_r, least_b_at_cutoff=lift3[m0 + cut_r], minimum_price_bound_difference=minimum, minimum_at_r=minimum_at))
            row = dict(source=label, N=N, h1=h1, h2=h2, C1=C1, C2=C2, cutoff_k=cut_k, least_b_at_cutoff=base[p1 * cut_k], middle=middle, inner=inner)
            all_rows.append(row)
    out = dict(scope='All b,r>=0,k,l>=1 for O^4 E^(b+1) C1^k C2^l O^r, the two displayed orders and unchanged jstar,j25 only', proof_bounds='Payer has b<2N and b<k+l+r; nested least representatives are monotone separately in k,l,r at the preceding parameters fixed', rows=all_rows, candidates=candidates, payers=payers)
    return out
