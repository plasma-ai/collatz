from checks import require
from collections import Counter
from fractions import Fraction as F
from math import gcd, log2
from pathlib import Path
import json
import sys
import ge as ft
from forms import word_inputs, bl_bound, power3
BASE = Path(__file__).resolve().parents[1] / 'assets'
p, q, R = (243, 128, 115)

def outpart(n):
    n = abs(n)
    require(n, 'n')
    for prime in (2, 3):
        while n % prime == 0:
            n //= prime
    return n

def valuation(n, prime):
    require(n, 'n')
    n = abs(n)
    v = 0
    while n % prime == 0:
        n //= prime
        v += 1
    return v

def alternate():
    counts = Counter()
    maximum = F(0)
    max_logC = -float('inf')
    max_witness = None
    for root, ys, word, back in word_inputs():
        counts['words'] += 1
        zs = [(p + q) * y + q + R * e for y, e in zip(ys, word)]
        require(all((z % R == 9 and gcd(z, R) == 1 for z in zs)), 'all((z % R == 9 and gcd(z, R) == 1 for z in zs))')
        require(valuation(ys[0] + word[0], 3) < 5, 'valuation(ys[0] + word[0], 3) < 5')
        require(valuation(zs[0], 3) < 5, 'valuation(zs[0], 3) < 5')
        for L in range(1, len(zs)):
            defects = [j for j in range(1, L + 1) if word[j] == word[j - 1]]
            r = sum((word[j] != word[j - 1] for j in range(1, L + 1)))
            require(len(defects) + r == L, 'len(defects) + r == L')
            for j in range(1, L + 1):
                sigma = 2 * word[j - 1] - 1 if word[j] == word[j - 1] else 0
                require(q * zs[j] == p * zs[j - 1] + q * R * sigma, 'q * zs[j] == p * zs[j - 1] + q * R * sigma')
            if not defects:
                require(zs[0] % q ** L == 0, 'zs[0] % q ** L == 0')
                counts['zero_defect'] += 1
                continue
            m0, ml = (defects[0], L - defects[-1])
            terms = [p ** L * zs[0], -q ** L * zs[L]] + [R * (2 * word[j - 1] - 1) * q ** j * p ** (L - j) for j in defects]
            require(sum(terms) == 0, 'sum(terms) == 0')
            g = 0
            for term in terms:
                g = gcd(g, term)
            require(g == q ** m0 * p ** ml, 'g == q ** m0 * p ** ml')
            U, V = (zs[0] // q ** m0, zs[L] // p ** ml)
            require(U > 0 and V > 0, 'U > 0 and V > 0')
            M0 = p ** (L - ml) * U
            E = q ** (L - m0) * V - M0
            require(0 < abs(E) < p ** (L - m0 - ml + 1), '0 < abs(E) < p ** (L - m0 - ml + 1)')
            require(abs(E) < M0, 'abs(E) < M0')
            M = max((abs(term // g) for term in terms))
            require(M0 <= M < 2 * M0, 'M0 <= M < 2 * M0')
            P = 1
            for term in terms:
                P *= outpart(term // g)
            require(P == R ** len(defects) * outpart(U) * outpart(V), 'P == R ** len(defects) * outpart(U) * outpart(V)')
            require(P <= R ** len(defects) * U * V, 'P <= R ** len(defects) * U * V')
            require(min(abs(terms[0]), abs(terms[1])) > sum((abs(x) for x in terms[2:])), 'min(abs(terms[0]), abs(terms[1])) > sum((abs(x) for x in terms[2:]))')
            maximum = max(maximum, F(abs(E), M0))
            req = log2(M) - 10 * len(defects) - 1.01 * log2(P)
            if req > max_logC:
                max_logC = req
                max_witness = dict(root=str(root), L=L, defects=len(defects), M=str(M), P=str(P))
            counts['with_defect'] += 1
    require(115 ** 101 < 2 ** 700, '115 ** 101 < 2 ** 700')
    require(3 ** 15 > 2 ** 23, '3 ** 15 > 2 ** 23')
    lam = F(18071, 27000)
    require(-10 * lam + 17 * (1 - lam) == -F(1071, 1000), '-10 * lam + 17 * (1 - lam) == -F(1071, 1000)')
    margin = F(124, 25) + F(101, 100) * F(2, 3) - 17 * (1 - lam)
    require(margin == F(307, 27000) > 0, 'margin == F(307, 27000) > 0')
    return dict(counts=dict(counts), max_relative_error=str(maximum), max_log2_required_C=max_logC, witness=max_witness, weight=str(lam), exact_margin_at_ell_two_thirds=str(margin), note='The two uniform estimates with kappa=10 are not established.')

def endpoint_factors():
    counts = Counter()
    v3max = 0
    v2max = 0
    min_discrepancy = float('inf')
    for root, ys, word, back in word_inputs():
        a = ys[0] + word[0]
        require(valuation(a, 3) < 5, 'valuation(a, 3) < 5')
        for B in range(1, len(word) + 1):
            js = [i for i in range(1, B) if word[i] != word[i - 1]]
            if not js:
                continue
            m0, ml = (js[0], B - js[-1])
            U = a // q ** m0
            V = (ys[B] + word[B - 1]) // p ** ml
            require(U % 2 and V % 3, 'U % 2 and V % 3')
            c, v = (valuation(U, 3), valuation(V, 2))
            require(c < 5, 'c < 5')
            P = outpart(U) * outpart(V)
            require(P == U * V // (3 ** c * 2 ** v), 'P == U * V // (3 ** c * 2 ** v)')
            if B < len(word) and word[B] != word[B - 1]:
                require(V % 2, 'V % 2')
                counts['switch_endpoint'] += 1
            v3max = max(v3max, c)
            v2max = max(v2max, v)
            counts['prefixes'] += 1
    return dict(counts=dict(counts), root_v3_max=v3max, endpoint_v2_max=v2max, note='Exact outside-factor formula, not a uniform lower bound for those factors.')

def local_product():
    counts = Counter()
    min_ratio = None
    for root, ys, word, back in word_inputs():
        stages = ft.staircase(ys, word)
        for k in range(1, len(stages) - 2):
            u, v = (stages[k], stages[k + 1])
            W, V = (u['W'], v['W'])
            m, n = (u['m'], v['m'])
            e = 1 if u['e'] == 0 else -1
            require(gcd(W, 6) == gcd(V, 6) == 1, 'gcd(W, 6) == gcd(V, 6) == 1')
            require(p ** m * W + e == q ** n * V, 'p ** m * W + e == q ** n * V')
            M = max(p ** m * W, q ** n * V)
            P = W * V
            counts['internal_triples'] += 1
            if W >= q ** n + 1:
                require(V > p ** m, 'V > p ** m')
                require(P > M, 'P > M')
                counts['automatic_M_less_P'] += 1
            if P < M:
                counts['P_less_M'] += 1
            ratio = F(P, M)
            min_ratio = ratio if min_ratio is None else min(min_ratio, ratio)
    return dict(counts=dict(counts), min_P_over_M=str(min_ratio), conclusion='Even the local inequality M<=P is automatic eventually on a hypothetical infinite bounded-run positive history.')

def dubickas_compare():
    beta = F(q, p)
    product_T = F(1)
    for j in range(7):
        product_T *= 1 - beta ** 2 ** j
    u = beta ** 128
    Tlo = product_T * (1 - u / (1 - u))
    Thi = product_T
    Elo = (1 - (1 - beta) * Thi) / (2 * beta)
    Ehi = (1 - (1 - beta) * Tlo) / (2 * beta)
    require(Elo < Ehi < F(1), 'Elo < Ehi < F(1)')
    counts = Counter()
    witness = None
    maxlo = F(0)
    for root, ys, word, back in word_inputs():
        hit = False
        for n in range(1, len(word)):
            if word[n] == word[n - 1]:
                continue
            value = sum((F(word[j] - word[j - 1]) * beta ** (j - n) for j in range(n, len(word))))
            lower = abs(value) - beta ** (len(word) - n)
            if lower > Ehi:
                hit = True
                counts['forced_large_switch_tails'] += 1
                if witness is None:
                    witness = dict(clock_root=str((root + 9) // R), word=''.join(map(str, word)), start=n, tail_abs_lower=str(lower))
                maxlo = max(maxlo, lower)
        counts['words'] += 1
        counts['words_with_forced_large_tail'] += hit
    return dict(E_interval=[float(Elo), float(Ehi)], interval_width=str(Ehi - Elo), exact_E_lower=str(Elo), exact_E_upper=str(Ehi), counts=dict(counts), first_witness=witness, max_forced_tail_lower=str(maxlo), scope='Tests a necessary application bridge; does not consume the published theorem or refute a source-dependent eventual upper bound.')

def primitive_runs():
    rows = []
    for e in (1, 2, 3, 4, 8, 16, 32, 64):
        r = 1
        while 9 ** r <= 2 ** (3 * r + e):
            r += 1
        A = 5 * pow(9, -r, 2 ** e) % 2 ** e
        require(A > 0 and A % 2, 'A > 0 and A % 2')
        m = 8 ** r * A - 5
        z = (9 ** r * A - 5) // 2 ** e
        word = '110' * r + '0' * e
        x = m
        odds = 0
        lam = F(9 ** r, 2 ** (3 * r + e))
        require(F(1) < lam < F(9, 8), 'F(1) < lam < F(9, 8)')
        for j, bit in enumerate(word, 1):
            require(x > 1 and x % 2 == int(bit), 'x > 1 and x % 2 == int(bit)')
            odds += int(bit)
            x = (3 * x + 1) // 2 if x % 2 else x // 2
            coeff = F(3 ** odds, 2 ** j)
            require(coeff >= lam, 'coeff >= lam')
            if j < len(word):
                require(coeff > lam, 'coeff > lam')
        require(x == z, 'x == z')
        require(2 ** r <= (z + 1) ** 8, '2 ** r <= (z + 1) ** 8')
        rows.append(dict(e=e, R=r, N=1, source_bits=m.bit_length(), endpoint_bits=z.bit_length(), R_over_log2_endpoint=r / log2(z + 1)))
    return dict(rows=rows, scope='Exact native primitive calibration for the additional row7 interface; no uniform PR theorem.')

def two_run_positive_epsilon():
    data = json.loads((BASE / 'attack_two_run_lifts.json').read_text())
    rows = []
    for row in data['rows']:
        K, m, W = (row['K'], int(row['m']), row['W'])
        v = K
        while (pow(p, m, 2 ** (v + 1)) * W + 1) % 2 ** (v + 1) == 0:
            v += 1
        require((pow(p, m, 2 ** (v + 1)) * W + 1) % 2 ** (v + 1) == 2 ** v, '(pow(p, m, 2 ** (v + 1)) * W + 1) % 2 ** (v + 1) == 2 ** v')
        require(101 * v <= 2212 + 7 * m, '101 * v <= 2212 + 7 * m')
        rows.append(dict(K=K, m=str(m), exact_valuation=v, integer_margin=str(2212 + 7 * m - 101 * v)))
    return dict(rows=rows, scope='Exact positive-epsilon price on the varying-root lift fixtures, including huge exponents represented symbolically.')

def selected_outliers():
    inputs = [('simple_zero', 173654016), ('positive_gamma_zero', (115 * 14038596381612258492094717403681372 + 136) // 36)]
    for ww in ('011111111111100000001', '000000000001111111110110000000000'):
        inputs.append((ww, ft.realizer(tuple(map(int, ww)))))
    results = []
    for name, source in inputs:
        root, back, ys, word = ft.history(source)
        counts = Counter()
        maxloss = -float('inf')
        for B in range(1, len(word) + 1):
            switches = [j for j in range(1, B) if word[j] != word[j - 1]]
            r = len(switches)
            if 8 * r <= 5 * B:
                js = switches
                if not js:
                    counts['empty'] += 1
                    continue
                terms = [p ** B * (ys[0] + word[0]), -q ** B * (ys[B] + word[B - 1])] + [(word[j] - word[j - 1]) * q ** j * p ** (B - j) for j in js]
                branch = 'ordinary'
            else:
                L = B - 1
                js = [j for j in range(1, L + 1) if word[j] == word[j - 1]]
                if not js:
                    counts['empty'] += 1
                    continue
                zs = [(p + q) * ys[j] + q + R * word[j] for j in range(B)]
                terms = [p ** L * zs[0], -q ** L * zs[L]] + [R * (2 * word[j - 1] - 1) * q ** j * p ** (L - j) for j in js]
                branch = 'alternating'
            require(sum(terms) == 0, 'sum(terms) == 0')
            g = 0
            for v in terms:
                g = gcd(g, v)
            terms = [t // g for t in terms]
            M = max(map(abs, terms))
            PP = 1
            for v in terms:
                PP *= outpart(v)
            require(M ** 100 <= 2 ** (1000 * len(js)) * PP ** 101, 'M ** 100 <= 2 ** (1000 * len(js)) * PP ** 101')
            maxloss = max(maxloss, log2(M) - 10 * len(js) - 1.01 * log2(PP))
            counts[branch] += 1
        results.append(dict(name=name, root_bits=((root + 9) // R).bit_length(), full_length=len(word), counts=dict(counts), max_log2_required_C=maxloss))
    return dict(rows=results, scope='Exact C=1 check only on these four complete finite histories; no uniform supplier.')

def coupled_bundles():
    counts = Counter()
    minimum = float('inf')
    for root, ys, word, back in word_inputs():
        A0 = ys[0] + word[0]
        Z0 = (p + q) * ys[0] + q + R * word[0]
        C = D = 0
        switch_indices = []
        defect_indices = []
        for N in range(1, len(word)):
            delta = word[N] - word[N - 1]
            sigma = 2 * word[N - 1] - 1 if delta == 0 else 0
            C = p * C + delta * q ** N
            D = p * D + R * sigma * q ** N
            if delta:
                switch_indices.append(N)
            else:
                defect_indices.append(N)
            AN = ys[N] + word[N]
            ZN = (p + q) * ys[N] + q + R * word[N]
            require(q ** N * AN == p ** N * A0 + C, 'q ** N * AN == p ** N * A0 + C')
            require(q ** N * ZN == p ** N * Z0 + D, 'q ** N * ZN == p ** N * Z0 + D')
            require(D - (p + q) * C == q ** (N + 1) * (1 - 2 * word[N]) - q * p ** N * (1 - 2 * word[0]), 'D - (p + q) * C == q ** (N + 1) * (1 - 2 * word[N]) - q * p ** N * (1 - 2 * word[0])')
            require(abs(D) + (p + q) * abs(C) >= q * (p ** N - q ** N), 'abs(D) + (p + q) * abs(C) >= q * (p ** N - q ** N)')
            counts['coupled_identities'] += 1
            if 8 * len(switch_indices) <= 5 * (N + 1):
                inds, deposit, source = (switch_indices, C, A0)
                name = 'ordinary'
            else:
                inds, deposit, source = (defect_indices, D, Z0)
                name = 'alternating'
            if not inds:
                counts['homogeneous_selected'] += 1
                continue
            m0 = inds[0]
            E, U = (deposit // q ** m0, source // q ** m0)
            require(E % 2 and U % 2, 'E % 2 and U % 2')
            need = 7 * (N - m0 + 1)
            require((p ** N * U + E) % 2 ** need == 0, '(p ** N * U + E) % 2 ** need == 0')
            if power3(E) and power3(U):
                counts['dependent_selected'] += 1
                continue
            bound, h, bp = bl_bound(5 * N, -E, U)
            counts[name + '_selected'] += 1
            counts['BL_below_demand'] += bound < need
            minimum = min(minimum, bound / need)
    return dict(counts=dict(counts), minimum_BL_over_demand=minimum, scope='The complementary source-free identity retains a growing deposit height; no uniform tuple estimate follows.')
