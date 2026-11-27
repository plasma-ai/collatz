"""Exact first tests for phase re-encoding, restart windows and word ties.

No computation here claims an infinite positive-integer realizer. Burst
words are formal H1 controls. Rochev is tested at its printed hypotheses,
not by asserting a new source theorem.
"""
from checks import OUT, ROOT, require
from fractions import Fraction as F
from pathlib import Path
import json
import math
HERE = Path(__file__).resolve().parent

def phase_threshold(m, d):
    alpha = (2 * m + F(1, d)) / (6 * m * m)
    beta = (2 * m + F(3, d)) / (6 * (m + F(1, d)) ** 2)
    zup = (F(1, (m + 1) ** 2) + F(1, (m + 2) * (m + 1)) + F(2, (m + 2) ** 2)) / 9
    require(beta + zup < F(2 * d, 3), 'first_tests: beta + zup < F(2 * d, 3)')
    return ((F(2 * d, 3) + alpha) / (F(2 * d, 3) - beta), (F(2 * d, 3) + alpha) / (F(2 * d, 3) - beta - zup))

def phase_tests():
    u = F(2, 3)
    rows = []
    for p in range(1, 13):
        for D in (1, 3):
            a = [3 + s for s in range(p)]
            R = sum(a)
            Q = u ** (-p * D)
            sigma = 0
            for l in range(12 * p):
                s, t = (l % p, l // p)
                sigma += a[s] + D * t
                As = sum(a[:s + 1])
                formula = As + t * R + D * (p * t * (t - 1) // 2 + (s + 1) * t)
                require(sigma == formula, 'first_tests: sigma == formula')
                c = 2 ** l * u ** sigma
                Cs = 2 ** s * u ** As
                zs = 2 ** p * u ** (R + D * (s + 1))
                require(c == Cs * zs ** t * Q ** (-t * (t - 1) // 2), 'first_tests: c == Cs * zs ** t * Q ** (-t * (t - 1) // 2)')
            for d in range(1, p + 1):
                if p % d:
                    continue
                m = p // d
                lo, hi = phase_threshold(m, d)
                if p >= 3:
                    require(hi < F(3, 2), 'first_tests: hi < F(3, 2)')
                if p <= 2 and d == 1:
                    require(lo > F(8, 5), 'first_tests: lo > F(8, 5)')
                rows.append(dict(p=p, D=D, d=d, m=m, threshold_lower=str(lo), threshold_upper=str(hi), display_upper=float(hi)))
    require(3 ** 2 > 2 ** 3 and 3 ** 5 < 2 ** 8, 'first_tests: 3 ** 2 > 2 ** 3 and 3 ** 5 < 2 ** 8')
    z = lambda m: (F(1, (m + 1) ** 2) + F(1, (m + 1) * (m + 2)) + F(2, (m + 2) ** 2)) / 9
    require(F(7, 54) + F(3, 2) * (F(1, 9) + z(3)) < F(1, 3), 'first_tests: F(7, 54) + F(3, 2) * (F(1, 9) + z(3)) < F(1, 3)')
    require(F(3, 16) + F(3, 2) * (F(1, 6) + z(2)) < F(2, 3), 'first_tests: F(3, 16) + F(3, 2) * (F(1, 6) + z(2)) < F(2, 3)')
    require(F(7, 18) + F(3, 2) * (F(1, 3) + z(1)) < 1, 'first_tests: F(7, 18) + F(3, 2) * (F(1, 3) + z(1)) < 1')
    return rows

def burst_tests():
    S, count, last = (0, 0, 3)
    out = []
    for k in range(1, 17):
        b = k + 3
        require(3 * b < 5 * last + 2, 'first_tests: 3 * b < 5 * last + 2')
        count += 1 << k * k
        S += b * (1 << k * k)
        A = S
        r = b
        ramp, sums = ([], [S])
        while r < A:
            rp = 3 * r // 2
            require(3 * rp < 5 * r + 2, 'first_tests: 3 * rp < 5 * r + 2')
            r = rp
            ramp.append(r)
            S += r
            sums.append(S)
            count += 1
        last = r
        if len(ramp) >= 7:
            den = sums[-8]
            ratio = F(S, den)
            require(ratio > 2, 'first_tests: ratio > 2')
            out.append(dict(stage=k, cumulative_runs=count, cumulative_depth=str(S), pre_ramp_mass=str(A), ramp_length=len(ramp), last_eight_runs=ramp[-8:], fixed_six_window_ratio=str(ratio), display_ratio=float(ratio)))
    return out

def vp(n, p):
    require(n, 'first_tests: n')
    ans = 0
    while n % p == 0:
        n //= p
        ans += 1
    return ans

def tie_tests():
    terms = [45, 3, 16]
    require(sum(terms) == 64, 'first_tests: sum(terms) == 64')
    require(vp(45 + 3, 2) == 4 and vp(45 + 3, 3) == 1, 'first_tests: vp(45 + 3, 2) == 4 and vp(45 + 3, 3) == 1')
    require(2 ** 4 * 1 == 3 ** 1 * 5 + 1, 'first_tests: 2 ** 4 * 1 == 3 ** 1 * 5 + 1')
    require(2 ** 2 * 1 == 3 ** 1 * 1 + 1, 'first_tests: 2 ** 2 * 1 == 3 ** 1 * 1 + 1')
    require(4 != 1 + 1, 'first_tests: 4 != 1 + 1')
    out = [dict(terms=terms, banks=[5, 1, 1], D=[1, 1], K=[4, 2], actual_toll_one_word=False)]
    schedules = [[3 + i for i in range(12)], [3 + i // 3 for i in range(12)], [4 + math.isqrt(i) for i in range(12)], [4 + i + i.bit_count() % 2 for i in range(12)]]
    for runs in schedules:
        N = S = T = 0
        fs, gs, partials = ([], [], [])
        for j in range(len(runs) - 1):
            fs.append(N)
            S += runs[j]
            T = 3 ** runs[j] * T + 2 ** N
            N += runs[j + 1] + 1
            partials.append((N, S, T))
        mod = 1 << N + 1
        M = (2 ** N - T) * pow(3 ** S, -1, mod) % mod
        require(M > 0 and M % 2, 'first_tests: M > 0 and M % 2')
        banks = [M]
        for j, (Nj, Sj, Tj) in enumerate(partials):
            require(vp(3 ** Sj * M + Tj, 2) == Nj, 'first_tests: vp(3 ** Sj * M + Tj, 2) == Nj')
            m = 3 ** Sj * M + Tj >> Nj
            require(math.gcd(m, 6) == 1, 'first_tests: math.gcd(m, 6) == 1')
            banks.append(m)
            require(banks[-1] * 2 ** (runs[j + 1] + 1) == 3 ** runs[j] * banks[-2] + 1, 'first_tests: banks[-1] * 2 ** (runs[j + 1] + 1) == 3 ** runs[j] * banks[-2] + 1')
        Sfull = S
        row = [3 ** S * M]
        consumed = 0
        for j, f in enumerate(fs):
            consumed += runs[j]
            g = Sfull - consumed
            gs.append(g)
            row.append(2 ** f * 3 ** g)
        require(sum(row) == 2 ** N * banks[-1], 'first_tests: sum(row) == 2 ** N * banks[-1]')
        for j in range(1, len(fs)):
            prefix = sum(row[:j + 1])
            require(vp(prefix, 2) == fs[j], 'first_tests: vp(prefix, 2) == fs[j]')
            require(vp(prefix, 3) == gs[j - 1], 'first_tests: vp(prefix, 3) == gs[j - 1]')
            require(fs[j] + gs[j] - (fs[j - 1] + gs[j - 1]) == 1, 'first_tests: fs[j] + gs[j] - (fs[j - 1] + gs[j - 1]) == 1')
        out.append(dict(runs=runs, original_M=str(M), N=N, S=S, f=fs, g=gs, every_bank_integral=True))
    return out

def main():
    out = dict(phases=phase_tests(), bursts=burst_tests(), word_ties=tie_tests())
    (OUT / 'first_tests.json').write_text(json.dumps(out, indent=2))
    print('Phase rows:', len(out['phases']))
    print('p=3,4 enclosures:', [r for r in out['phases'] if r['p'] in (3, 4) and r['D'] == 1])
    print('Burst six-window ratios:', [(r['stage'], round(r['display_ratio'], 5)) for r in out['bursts']])
    print('Word-clock controls:', len(out['word_ties']))
if __name__ == '__main__':
    main()
