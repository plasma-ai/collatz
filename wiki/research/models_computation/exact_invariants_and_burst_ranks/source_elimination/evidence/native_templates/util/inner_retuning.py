"""Original-source inner retuning: complete remaining exponents for fixed c.

For c=1,2, every b,r>=0,k,l>=1 is covered in each specified center order.
The proof supplies b+c<2N. A deliberately relaxed necessary price bound
b+c<=k+l+r uses the positive admission integer and needs no prior exclusion.
This is NOT a quantification over every c or every inverse word."""
from fractions import Fraction
from pathlib import Path
import json
from .common import DATA, EVIDENCE_ROOT, TRITS, need, lift_exponents
F = DATA
MODULUS = 3 ** TRITS

def lift(target, mmax, ceiling):
    need(mmax == TRITS, 'fixed lifting precision')
    return lift_exponents(target, mmax, ceiling)

def coeff(word):
    u, beta, d = (1, 0, 1)
    for ch in word:
        if ch == 'E':
            u, beta = (2 * u, 2 * beta + d)
        elif ch == 'O':
            u, beta, d = (2 * u, 2 * beta, 3 * d)
        else:
            raise ValueError('alphabet')
    return (u, beta, d)

def replay(N, word):
    mod = 3 ** (word.count('O') + 3)
    H = (pow(2, N + 2, mod) - 4) % mod
    for ch in word:
        if ch == 'E':
            H = (2 * H - 1) % mod
        else:
            need(H % 3 == 0, 'full original native divisor')
            H = 2 * H // 3
            mod //= 3
            H %= mod
    u, beta, d = coeff(word)
    L = d * 2 ** 36 - 4 * F['D'] * u
    K = d * (F['D'] - F['C0']) + F['D'] * (4 * u + beta)
    need(N > abs(K).bit_length() + 2, 'full price dominance')
    return dict(L=L, K=K, residue=H % 27, canonical=H % 3 != 0, pays=L > 0 or (L == 0 and K > 0))

def run_checks():
    centers = [(-4, 'EOO'), (-16, 'EEEOOOEOOOO')]
    checks = 0
    for h, C in centers:
        u, beta, d = coeff(C)
        need((u - d) * h == beta and Fraction(3, 4) < Fraction(u, d) < 1, 'rederive exact negative center')
        for k in range(1, 5):
            U, BETA, D = coeff(C * k)
            need(Fraction(U, D) == Fraction(u, d) ** k, 'iterate coefficient')
            need(Fraction(-BETA, D) == h * (1 - Fraction(u, d) ** k), 'iterate constant')
            checks += 2
    rows, candidates, payers = ([], [], [])
    for exponent in [0, 1, 2, 3, 17, 300, F['N0'], F['N0'] + F['P'] * F['j']]:
        target = pow(2, exponent, MODULUS)
        cap = max(2, exponent // 3)
        exponents = lift(target, TRITS, cap) if exponent >= 2 else None
        if exponents:
            for m, got in exponents.items():
                if got < cap:
                    need(pow(2, got, 3 ** m) == target % 3 ** m, 'independent log replay')
                    checks += 1
    for label, j in [('jstar', F['j']), ('j25', 25)]:
        N = F['N0'] + F['P'] * j
        modulus = 3 ** TRITS
        B = (pow(2, N + 7, 81 * modulus) - 209) // 81 % modulus
        invB = pow(B - 1, -1, modulus)
        for h1, C1 in centers:
            for h2, C2 in centers:
                p1, p2 = (C1.count('O'), C2.count('O'))
                ell1, ell2 = (len(C1), len(C2))
                base = lift((h1 - 1) * invB % modulus, TRITS, 2 * N)
                kcut = next((k for k in range(1, TRITS // p1 + 1) if base[p1 * k] >= 2 * N))
                for c in (1, 2):
                    invc = pow(2, -c, modulus)
                    middle, inner = ([], [])
                    for k in range(1, kcut):
                        d1 = 3 ** (p1 * k)
                        u1 = 2 ** (ell1 * k)
                        target2 = (h1 - 1 + ((h2 - 1) * invc - (h1 - 1)) * d1 * pow(u1, -1, modulus)) * invB % modulus
                        midlift = lift(target2, TRITS, 2 * N)
                        lcut = next((l for l in range(1, (TRITS - p1 * k) // p2 + 1) if midlift[p1 * k + p2 * l] >= 2 * N))
                        middle.append(dict(k=k, cutoff_l=lcut, certified_b_lower=midlift[p1 * k + p2 * lcut]))
                        for ell in range(1, lcut):
                            word_mid = C1 * k + 'E' * c + C2 * ell
                            u, beta, d = coeff(word_mid)
                            m0 = p1 * k + p2 * ell
                            target3 = (beta * pow(u, -1, modulus) - 1) * invB % modulus
                            finlift = lift(target3, TRITS, 2 * N)
                            rcut = next((r for r in range(TRITS - m0 + 1) if finlift[m0 + r] >= 2 * N))
                            smallest = None
                            for r in range(rcut):
                                b = finlift[m0 + r]
                                bound = k + ell + r - c
                                delta = b - bound
                                if smallest is None or delta < smallest:
                                    smallest = delta
                                period = 2 * 3 ** (m0 + r - 1)
                                for rep in range(b, bound + 1, period):
                                    need(rep + c < 2 * N, 'global height bound')
                                    whole = 'OOOOE' + 'E' * rep + word_mid + 'O' * r
                                    rr = replay(N, whole)
                                    item = dict(source=label, h1=h1, h2=h2, b=rep, c=c, k=k, l=ell, r=r, word=whole, **rr)
                                    candidates.append(item)
                                    if rr['pays']:
                                        payers.append(item)
                            inner.append(dict(k=k, l=ell, cutoff_r=rcut, certified_b_lower=finlift[m0 + rcut], min_price_bound_excess=smallest))
                    row = dict(source=label, N=N, h1=h1, h2=h2, c=c, cutoff_k=kcut, certified_b_lower=base[p1 * kcut], middle=middle, inner=inner)
                    rows.append(row)
    out = dict(scope='Fixed c=1,2; either of the two centers at each stage; all b,r>=0,k,l>=1, on jstar,j25 only', assumptions='Native positive ordinary steps; b+c<2N and b+c<=k+l+r proved in text', identity_checks=checks, rows=rows, candidates=candidates, payers=payers)
    return out
