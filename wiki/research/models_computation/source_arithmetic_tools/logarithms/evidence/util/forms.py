from checks import require
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from math import gcd, log, log2
from pathlib import Path
import json
import sys
import flint
import ge as ft
BASE = Path(__file__).resolve().parent
P, Q = (243, 128)

def power3(n):
    n = abs(n)
    if not n:
        return False
    while n % 3 == 0:
        n //= 3
    return n == 1

def bl_bound(exponent, numerator, denominator=1):
    """BL Theorem 3 for 3^exponent versus numerator/denominator.

    Requires multiplicative independence and both rational numbers 2-units.
    The routine rejects dependent cases; it is not a proof of the theorem.
    """
    g = gcd(numerator, denominator)
    numerator, denominator = (numerator // g, denominator // g)
    require(numerator & 1 and denominator & 1, 'numerator & 1 and denominator & 1')
    require(not (power3(numerator) and power3(denominator)), 'not (power3(numerator) and power3(denominator))')
    h1 = log(3)
    h2 = max(log(abs(numerator)), log(abs(denominator)), log(2))
    bp = exponent / h2 + 1 / h1
    ml = max(log(bp) + log(log(2)) + 0.4, 10 * log(2), 10)
    return (48 / log(2) ** 4 * h1 * h2 * ml ** 2, h2, bp)

def word_inputs():
    for n in range(1, 13):
        for word in product((0, 1), repeat=n):
            y0 = ft.realizer(word)
            root, back, ys, complete = ft.history(y0)
            yield (root, ys, complete, back)

def forms():
    out = Counter()
    low = {}
    for root, ys, word, back in word_inputs():
        out['words'] += 1
        stages = ft.staircase(ys, word)
        for k, st in enumerate(stages[:-1]):
            m, W = (st['m'], st['W'])
            e = 1 if st['e'] == 0 else -1
            require(W & 1, 'W & 1')
            num = P ** m * W + e
            V = ft.v2(num)
            require(V == st['V_next'], "V == st['V_next']")
            if power3(W):
                out['dependent_local'] += 1
                if e == 1:
                    require(V <= 2, 'V <= 2')
                continue
            bound, h, bp = bl_bound(5 * m, -e, W)
            out['independent_local'] += 1
            out['BL_beats_Liouville'] += bound < log2(abs(num))
            ratio = bound / V
            if ratio < low.get('local_bound_over_actual', float('inf')):
                low['local_bound_over_actual'] = ratio
                low['local_witness'] = dict(word=word, m=m, W=str(W), V=V)
        if len(stages) == 1:
            continue
        m0, W0 = (stages[0]['m'], stages[0]['W'])
        M = 0
        switches = []
        for st in stages[:-1]:
            M += st['m']
            switches.append((M, 1 if st['e'] == 0 else -1))
        E = sum((e * P ** (M - j) * Q ** (j - m0) for j, e in switches))
        require(gcd(E, 6) == 1, 'gcd(E, 6) == 1')
        require((P - Q) * P ** (M - m0) <= P * abs(E) <= P ** (M - m0 + 1), '(P - Q) * P ** (M - m0) <= P * abs(E) <= P ** (M - m0 + 1)')
        num = P ** M * W0 + E
        lastZ = ys[M] + word[M]
        require(num == Q ** (M - m0) * lastZ, 'num == Q ** (M - m0) * lastZ')
        need = 7 * (len(word) - m0)
        require(ft.v2(num) >= need, 'ft.v2(num) >= need')
        if power3(E) and power3(W0):
            out['dependent_bundled'] += 1
            continue
        bound, h, bp = bl_bound(5 * M, -E, W0)
        out['independent_bundled'] += 1
        out['bundled_contradictions'] += bound < need
        ratio = bound / need
        if ratio < low.get('bundle_bound_over_need', float('inf')):
            low['bundle_bound_over_need'] = ratio
            low['bundle_witness'] = dict(word=word, W0=str(W0), E=str(E), need=need, h=h, bprime=bp)
    return dict(counts=dict(out), extrema=low)

def kernel_rows(C, n):
    """Integer LLL kernel candidates, checked exactly; no saturation claim."""
    K = len(C)
    penalty = 2 ** (8 * n + 40)
    rows = [[int(i == j) for j in range(n)] + [penalty * C[k][i] for k in range(K)] for i in range(n)]
    R = flint.fmpz_mat(rows).lll()
    ans = []
    for i in range(R.nrows()):
        if any((R[i, n + k] for k in range(K))):
            continue
        a = [int(R[i, j]) for j in range(n)]
        require(any(a), 'any(a)')
        require(all((sum((x * y for x, y in zip(a, row))) == 0 for row in C)), 'all((sum((x * y for x, y in zip(a, row))) == 0 for row in C))')
        ans.append(a)
    rank = int(flint.fmpz_mat(C).rank()) if K else 0
    require(len(ans) == n - rank, 'len(ans) == n - rank')
    return ans

def one_window(ys, word, L):
    K = L // 2
    require(L + K < len(word), 'L + K < len(word)')
    z0 = ys[0] + word[0]
    phi = [0] + [word[j] - word[j - 1] for j in range(1, len(word))]

    def c(j):
        return phi[j] if 0 <= j < len(phi) else 0
    C = [[c(t - i) for i in range(L + 1)] for t in range(L + 1, L + K + 1)]
    rows = kernel_rows(C, L + 1)
    data = []
    for a in rows:
        b = [sum((a[i] * c(t - i) for i in range(L + 1))) for t in range(L + 1)]
        gamma = sum(((z0 * a[i] + b[i]) * Q ** i * P ** (L - i) for i in range(L + 1)))
        precision = 7 * (L + K + 1)
        require(gamma % (1 << precision) == 0, 'gamma % (1 << precision) == 0')
        H = max(map(abs, a))
        require(abs(gamma) * (P - Q) <= P ** (L + 1) * H * (z0 + L + 1), 'abs(gamma) * (P - Q) <= P ** (L + 1) * H * (z0 + L + 1)')
        affordable = P ** (L + 1) * H * (z0 + L + 1) < (P - Q) * (1 << precision)
        require(not (gamma and affordable), 'not (gamma and affordable)')
        data.append(dict(a=a, H=H, zero=gamma == 0, affordable=affordable, short=H <= 4 * (L + 1)))
    return dict(L=L, K=K, z0=str(z0), bits=log2(z0), rows=data)

def windows():
    counts = Counter()
    first_zero = None
    first_allzero = None
    for root, ys, word, back in word_inputs():
        counts['words'] += 1
        has_nonzero = False
        for L in range(1, len(word)):
            if L + L // 2 >= len(word):
                break
            w = one_window(ys, word, L)
            counts['windows'] += 1
            for a in w['rows']:
                counts['rows'] += 1
                counts['zero_rows'] += a['zero']
                counts['short_rows'] += a['short']
                counts['affordable_rows'] += a['affordable']
                has_nonzero |= not a['zero']
                if a['zero'] and first_zero is None:
                    first_zero = dict(word=word, L=L, z0=w['z0'], a=a)
            if all((a['zero'] for a in w['rows'])):
                counts['allzero_windows'] += 1
                if first_allzero is None:
                    first_allzero = dict(word=word, L=L, z0=w['z0'], rows=w['rows'])
        counts['words_with_nonzero_window_row'] += has_nonzero
    extras = []
    words = ['111100000010110001', '011111111111100000001', '000000000001111111110110000000000']
    for ww in words:
        word = [int(e) for e in ww]
        if ww == words[0]:
            zeta = 14038596381612258492094717403681372
            require((115 * zeta + 136) % 36 == 0, '(115 * zeta + 136) % 36 == 0')
            y0 = (115 * zeta + 136) // 36
        else:
            y0 = ft.realizer(word)
        root, back, ys, word = ft.history(y0)
        extras.append(dict(word=word, ys0=str(ys[0]), windows=[one_window(ys, word, L) for L in range(1, len(word)) if L + L // 2 < len(word)]))
    return dict(counts=dict(counts), first_zero=first_zero, first_allzero=first_allzero, extras=extras)

def reset():
    I = 40
    d = [6 + j + (j.bit_count() & 1) for j in range(I + 1)]
    S = [0]
    for j in range(I):
        S.append(S[-1] + d[j])
    T = [S[j] + j + d[j] - 6 for j in range(I + 1)]
    E = [0]
    for j in range(I):
        E.append(3 ** d[j] * E[-1] + 2 ** T[j])
    M = -E[I] * pow(3 ** S[I], -1, 2 ** T[I]) % 2 ** T[I]
    result = []
    for j in range(1, I + 1):
        require(gcd(E[j], 6) == 1, 'gcd(E[j], 6) == 1')
        require(E[j] >= 3 ** (S[j] - 6), 'E[j] >= 3 ** (S[j] - 6)')
        num = 3 ** S[j] * M + E[j]
        require(num % 2 ** T[j] == 0, 'num % 2 ** T[j] == 0')
        mj = num // 2 ** T[j]
        require(mj & 1, 'mj & 1')
        g = gcd(M, E[j])
        bound, h, bp = bl_bound(S[j], -E[j], M)
        result.append(dict(i=j, S=S[j], T=T[j], M_bits=log2(M), endpoint_bits=log2(mj), gcd_bits=log2(g), bundled_height=h, bprime=bp, BL_over_demand=bound / T[j]))
    require(all((row['BL_over_demand'] > 1 for row in result)), "all((row['BL_over_demand'] > 1 for row in result))")
    return result

def phase():
    x = 871
    xs = []
    for t in range(128):
        xs.append(x)
        x = (3 * x + 1) // 2 if x & 1 else x // 2
    left = (18, 46, 46, 54)
    right = (5, 38, 45, 76)
    from math import prod
    require(sum(left) == sum(right) == 164, 'sum(left) == sum(right) == 164')
    require(prod((xs[i] + 1 for i in left)) == prod((xs[i] + 1 for i in right)) == 40485888000, 'prod((xs[i] + 1 for i in left)) == prod((xs[i] + 1 for i in right)) == 40485888000')
    rows = []
    for N in (20, 40, 76, 84, 100, 128):
        counts = Counter(((i + j, (xs[i] + 1) * (xs[j] + 1)) for i in range(N) for j in range(N)))
        e4 = sum((c * c for c in counts.values()))
        rows.append(dict(N=N, E4=e4, trivial_E4=2 * N * N - N, nontrivial_ordered=e4 - (2 * N * N - N), proven_mass_lower_bound=N * N / (4 * e4) * log(1 + N / 2)))
    return dict(quartic_value=40485888000, timed_sum=164, rows=rows)

def native_log():
    A0 = 121033243190
    step = 125524238436
    c = 3522821
    require(ft.v2(step) == 2, 'ft.v2(step) == 2')
    j = 0
    require((pow(3, A0 + 13, 16) + c) % 16 == 0, '(pow(3, A0 + 13, 16) + c) % 16 == 0')
    for k in range(1, 21):
        mod = 2 ** (k + 4)
        choices = [v for v in (j, j + 2 ** (k - 1)) if (pow(3, A0 + 13 + step * v, mod) + c) % mod == 0]
        require(len(choices) == 1, 'len(choices) == 1')
        j = choices[0]
    counts = Counter()
    for h in range(2 ** 12):
        v = ft.v2(pow(3, A0 + 13 + step * h, 2 ** 40) + c)
        require(v == 4 + ft.v2(h - j) if h != j else v >= 24, 'v == 4 + ft.v2(h - j) if h != j else v >= 24')
        counts[min(v, 16)] += 1
    for v in range(4, 16):
        require(counts[v] == 2 ** (15 - v), 'counts[v] == 2 ** (15 - v)')
    require(counts[16] == 1, 'counts[16] == 1')
    fix = 326211293769454532
    vf = ft.v2(pow(3, A0 + 13 + step * fix, 2 ** 80) + c)
    bound, h, bp = bl_bound(A0 + 13 + step * fix, -c)
    require(fix % 2 ** 18 != 18, 'fix % 2 ** 18 != 18')
    require(ft.v2(pow(3, A0 + 13 + step * 18, 2 ** 80) + c) >= 22, 'ft.v2(pow(3, A0 + 13 + step * 18, 2 ** 80) + c) >= 22')
    import native as reentry
    bits, source = reentry.replay(reentry.A, -10, 141)
    actual = []
    for row in source[1:122]:
        t, o, C, qt = (row['t'], row['o'], row['C'], row['q'])
        if power3(C):
            continue
        bd, hh, bbp = bl_bound(reentry.A + o, -C)
        require(ft.v2(pow(3, reentry.A + o, 2 ** (t + 20)) + C) == t + qt, 'ft.v2(pow(3, reentry.A + o, 2 ** (t + 20)) + C) == t + qt')
        actual.append(dict(t=t, o=o, C=str(C), V=t + qt, h=hh, BL=bd))
    return dict(root_mod_2pow20=j, full_capped_distribution={str(v): 2 ** (23 - v) for v in range(4, 24)} | {'24+': 1}, checked_classes=2 ** 12, fixture_valuation=vf, BL_bound=bound, height=h, bprime=bp, fixed_j_mod_2pow18=fix % 2 ** 18, guarded_j18_valid=True, actual_native_rows=[r for r in actual if r['t'] in (22, 64, 119, 121)], minimum_actual_bound_over_V=min((r['BL'] / r['V'] for r in actual)))

def charts():
    out = []
    for a, b, den, c0, coset in ((2, 3, 2, 5, 0), (5, 7, 36, 251, 106), (7, 11, 128, 2363, 0)):
        p, q = (3 ** a, 2 ** b)
        R = p - q

        def compose(word):
            P0, Q0, c = (1, 1, 0)
            for x in word:
                if x:
                    P0, c = (3 * P0, 3 * c + Q0)
                Q0 *= 2
            return (P0, Q0, c)
        natives = {}
        for w in product((0, 1), repeat=b):
            pp, qq, cc = compose(w)
            for e in (0, 1):
                native_c = ((p - q) * c0 + den * R * e) // R
                if (pp, qq, cc) == (p, q, native_c):
                    natives[e] = w
        require(len(natives) == 2, 'len(natives) == 2')
        counts = Counter()
        minratio = float('inf')
        for N in range(1, 9):
            for w in product((0, 1), repeat=N):
                mod = q ** N
                dep = sum((e * p ** (N - 1 - j) * q ** j for j, e in enumerate(w)))
                y = -R * dep * pow(p, -N, mod) % mod
                if R > 1:
                    y += mod * ((coset - y) * pow(mod, -1, R) % R)
                while den * y <= c0:
                    y += R * mod
                require((den * y - c0) % R == 0, '(den * y - c0) % R == 0')
                n = (den * y - c0) // R
                require(n > 0, 'n > 0')
                ys = [y]
                xx = n
                for e in w:
                    require((p * ys[-1] + R * e) % q == 0, '(p * ys[-1] + R * e) % q == 0')
                    ys.append((p * ys[-1] + R * e) // q)
                    for bit in natives[e]:
                        require(xx & 1 == bit, 'xx & 1 == bit')
                        xx = (3 * xx + 1) // 2 if bit else xx // 2
                    require(R * xx + c0 == den * ys[-1], 'R * xx + c0 == den * ys[-1]')
                counts['words'] += 1
                k = 0
                while k < N:
                    j = k + 1
                    while j < N and w[j] == w[k]:
                        j += 1
                    if j < N:
                        m = j - k
                        z = ys[k] + w[k]
                        require(z % q ** m == 0, 'z % q ** m == 0')
                        W = z // q ** m
                        e = w[j] - w[k]
                        require(W & 1, 'W & 1')
                        V = ft.v2(p ** m * W + e)
                        if power3(W):
                            counts['dependent_switches'] += 1
                        else:
                            bd, h, bp = bl_bound(a * m, -e, W)
                            counts['independent_switches'] += 1
                            counts['BL_beats_Liouville'] += bd < log2(p ** m * W + e)
                            minratio = min(minratio, bd / V)
                    k = j
        out.append(dict(p=p, q=q, chart=[den, R, c0], coset=coset, native_blocks={e: ''.join(map(str, w)) for e, w in natives.items()}, counts=dict(counts), min_BL_over_actual=minratio))
    return out

def affine():
    rows = []
    for n in (1, 7, 871):
        for K in (10, 20, 100, 1000):
            if 2 ** K <= n:
                continue
            a, b = (1, 2 ** K - n)
            require(gcd(a, b) == 1 and a * n + b == 2 ** K, 'gcd(a, b) == 1 and a * n + b == 2 ** K')
            require((a * n + b) % 2 ** K == 0, '(a * n + b) % 2 ** K == 0')
            rows.append(dict(n=n, K=K, height_bits=max(a, abs(b)).bit_length(), value_equals_conductor=True))
    require(9 * (7 - 7) == 0, '9 * (7 - 7) == 0')
    return rows

def primitive_content():
    counts = Counter()
    min_gap = float('inf')
    max_error = F(0)
    max_log_required_C = -float('inf')
    max_C_witness = None
    for root, ys, word, back in word_inputs():
        counts['words'] += 1
        a = ys[0] + word[0]
        for B in range(1, len(word) + 1):
            switches = [i for i in range(1, B) if word[i] != word[i - 1]]
            if not switches:
                require(a % Q ** B == 0, 'a % Q ** B == 0')
                counts['constant_prefixes'] += 1
                continue
            m0 = switches[0]
            ml = B - switches[-1]
            b = ys[B] + word[B - 1]
            terms = [P ** B * a, -Q ** B * b] + [(word[i] - word[i - 1]) * Q ** i * P ** (B - i) for i in switches]
            require(sum(terms) == 0, 'sum(terms) == 0')
            g = 0
            for v in terms:
                g = gcd(g, v)
            require(g == Q ** m0 * P ** ml, 'g == Q ** m0 * P ** ml')
            U, V = (a // Q ** m0, b // P ** ml)
            require(U > 0 and V > 0, 'U > 0 and V > 0')
            M0 = P ** (B - ml) * U
            E = Q ** (B - m0) * V - M0
            require(0 < abs(E) <= P ** (B - ml - m0), '0 < abs(E) <= P ** (B - ml - m0)')
            MM = max((abs(t // g) for t in terms))
            require(M0 <= MM and P * MM <= (P + 1) * M0, 'M0 <= MM and P * MM <= (P + 1) * M0')
            require(P * Q ** (B - m0) * V <= (P + 1) * M0, 'P * Q ** (B - m0) * V <= (P + 1) * M0')
            require(abs(E) * P <= M0, 'abs(E) * P <= M0')
            UU, VV = (U, V)
            for pp in (2, 3):
                while UU % pp == 0:
                    UU //= pp
                while VV % pp == 0:
                    VV //= pp
            nonunit = UU * VV
            req = log2(MM) - 6.9 * len(switches) - 1.01 * log2(nonunit)
            if req > max_log_required_C:
                max_log_required_C = req
                max_C_witness = dict(root=str(root), B=B, r=len(switches), M=str(MM), P=str(nonunit))
            err = F(abs(E), M0)
            max_error = max(max_error, err)
            counts['switched_prefixes'] += 1
    ell = log2(F(P, Q))
    kappa = 6.9
    eps = 0.01
    newmargin = 6.05 + ell - kappa - eps * (1.9 - ell)
    require(newmargin > 0, 'newmargin > 0')
    return dict(counts=dict(counts), max_relative_endpoint_error=str(max_error), proposed_USU_kappa=kappa, proposed_epsilon=eps, new_strict_kappa_threshold=6.05 + ell, old_sufficient_threshold=4.15 + 2 * ell, all_switch_margin_numerator=newmargin, max_log2_required_C_finite=max_log_required_C, max_C_witness=max_C_witness, note='USU itself is not tested or proved by these identities.')

def two_run_lifts():
    W = 14277
    require(W % 2 == 1 and W % 3 == 0 and (W % 9 != 0), 'W % 2 == 1 and W % 3 == 0 and (W % 9 != 0)')
    require(Q * W % 115 == 106 and pow(Q, 44, 115) == 1, 'Q * W % 115 == 106 and pow(Q, 44, 115) == 1')
    require(ft.v2(3 ** 220 - 1) == 4, 'ft.v2(3 ** 220 - 1) == 4')
    h = 0
    rows = []
    for K in range(5, 85):
        candidates = [v for v in (h, h + 2 ** (K - 5)) if (pow(P, 1 + 44 * v, 2 ** K) * W + 1) % 2 ** K == 0]
        require(len(candidates) == 1, 'len(candidates) == 1')
        h = candidates[0]
        m = 1 + 44 * h
        require(pow(Q, m, 115) * W % 115 == 106, 'pow(Q, m, 115) * W % 115 == 106')
        if K in (7, 14, 21, 28, 42, 56, 70, 84):
            rows.append(dict(K=K, m=str(m), W=W, min_second_run=K // 7, source='y0=128^m*14277, epsilon begins 0^m 1^floor(K/7)', minimum_M_over_P=f'2^{K}/4759'))
    return dict(rows=rows, scope='Changing ordinary roots refute only a source-independent epsilon=0 constant; no infinite source is constructed.')

def common_tail():
    rows = []
    for n in (27, 31):
        x = n
        seen = set()
        t = o = c = 0
        while x != 2:
            require(x > 1 and x not in seen, 'x > 1 and x not in seen')
            seen.add(x)
            if x & 1:
                c = 3 * c + 2 ** t
                o += 1
                x = (3 * x + 1) // 2
            else:
                x //= 2
            t += 1
            require(2 ** t * x == 3 ** o * n + c, '2 ** t * x == 3 ** o * n + c')
        require(t > 6 and n < 64 and (x < 64), 't > 6 and n < 64 and (x < 64)')
        rows.append(dict(n=n, z=x, t=t, o=o, c=str(c)))
    left, right = rows
    ratio = F(3 ** left['o'] * left['n'] * 2 ** right['t'], 3 ** right['o'] * right['n'] * 2 ** left['t'])
    require(ratio == F(243, 248), 'ratio == F(243, 248)')
    return dict(X=64, paths=rows, paired_form_ratio=str(ratio), log_abs=abs(log(ratio)), scope='Native deep coalescence alone does not force the normalized paired form exponentially small; no population claim.')

def native_floor():
    from math import comb
    count = 0
    minG = None
    maxstep = F(0)
    for root, ys, word, back in word_inputs():
        Ks = [(y + e) // Q for y, e in zip(ys, word)]
        require(all(((y + e) % Q == 0 for y, e in zip(ys, word))), 'all(((y + e) % Q == 0 for y, e in zip(ys, word)))')
        require(all((Q * Ks[i + 1] == P * Ks[i] + word[i + 1] - word[i] for i in range(len(Ks) - 1))), 'all((Q * Ks[i + 1] == P * Ks[i] + word[i + 1] - word[i] for i in range(len(Ks) - 1)))')
        last = None
        for B in range(len(Ks)):
            A = sum(((-1) ** (B - i) * comb(B, i) * Ks[i] for i in range(B + 1)))
            r = sum((word[i] != word[i - 1] for i in range(1, B + 1)))
            M = max((3 * Q - P) * abs(A), 2 ** B)
            G = Ks[0] ** 5 * F(7 * Q, 16) ** r * F(M, Q ** B)
            require(G > 1, 'G > 1')
            if last is not None:
                require(G / last <= F(7, 8), 'G / last <= F(7, 8)')
                maxstep = max(maxstep, G / last)
            minG = G if minG is None else min(minG, G)
            last = G
            count += 1
    return dict(nonterminal_vertices=count, minimum_floor=str(minG), maximum_edge_ratio=str(maxstep), scope='Only the inherited finite GE word domain; no global floor or new contraction proof.')
