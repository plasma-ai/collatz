"""L1457 smooth-sum first test and exact distinguished controls."""
from local_checks import require, OUT
from pathlib import Path
import importlib.util
import json
import math
from collections import Counter
from fractions import Fraction as F
import partitions as ch
ex = ch.ex

def greedy(n):
    terms = []
    while n:
        best = 1
        p = 1
        while p <= n:
            k = (n // p).bit_length() - 1
            t = p << k
            best = max(best, t)
            p *= 3
        terms.append(best)
        n -= best
    return terms

def admissible_sources(terms, N):
    choices = []
    for k, source in enumerate(terms):
        if source % 2 == 0:
            continue
        S = ex.v(source, 3)
        carries = sorted(terms[:k] + terms[k + 1:], key=lambda t: ex.v(t, 2))
        betas = [ex.v(t, 2) for t in carries]
        alphas = [ex.v(t, 3) for t in carries]
        if not betas or betas[0] != 0 or len(set(betas)) < len(betas):
            continue
        if alphas[-1] != 0 or any((u <= v for u, v in zip([S] + alphas, alphas))):
            continue
        D = [u - v for u, v in zip([S] + alphas, alphas)]
        K = [u - v for u, v in zip(betas[1:] + [N], betas)]
        m = 1
        banks = [m]
        integral = True
        for d, q in zip(D, K):
            m0 = 3 ** d * m + 1
            if m0 % (1 << q):
                integral = False
                break
            m = m0 >> q
            banks.append(m)
        shared = all((D[i + 1] == K[i] - 1 for i in range(len(D) - 1)))
        choices.append(dict(source=k, D=D, K=K, banks=banks, integral=integral, complete_g1_clock=shared and K[-1] >= 2))
    return choices

def main():
    out = []
    for N in (32, 64, 128, 256, 512, 1024):
        terms = [1] + greedy((1 << N) - 1)
        require(sum(terms) == 1 << N, 'smooth_controls.py:64')
        require(all((ex.out(t) == 1 for t in terms)), 'smooth_controls.py:65')
        vc = Counter((ex.v(t, 2) for t in terms))
        sources = admissible_sources(terms, N)
        row = dict(N=N, terms=[str(t) for t in terms], count=len(terms), repeated_binary_valuations={str(v): c for v, c in vc.items() if c > 1}, valid_staircase_sources=sources)
        out.append(row)
        print(N, 'terms', len(terms), 'repeated binary valuations', row['repeated_binary_valuations'], 'admissible staircase sources', len(sources), flush=True)
    positive7 = [7]
    while positive7[-1] != 1:
        n = positive7[-1]
        positive7.append((3 * n + 1) // 2 if n % 2 else n // 2)
    require(positive7 == [7, 11, 17, 26, 13, 20, 10, 5, 8, 4, 2, 1], 'smooth_controls.py:79')
    require(4 * 7 == 27 + 1 and 128 == 9 * 7 + 65, 'smooth_controls.py:80')
    require((28 << 9) - 59 * 3 ** 5 == -1, 'smooth_controls.py:83')
    require(math.gcd(59, 1 + 1) == 1, 'smooth_controls.py:84')
    require(ex.price(1, 1, 9, 5, F(1), F(-3, 59)) == 118, 'smooth_controls.py:85')
    require(math.gcd(3 ** 5 * 118, 512 * 56) == 2, 'smooth_controls.py:86')
    require(81 - 9 - 8 == 64 and 81 > 64, 'smooth_controls.py:87')
    require(32 == 25 + 7, 'smooth_controls.py:88')
    require(3 ** 60 < 2 ** 99 < 5 ** 60, 'smooth_controls.py:89')
    (OUT / 'smooth_controls.json').write_text(json.dumps(dict(smooth=out, seed_seven=positive7, seed_seven_centers=dict(q0='1', qj='-3/59', W=118, Q=-1, primitive_pair=[14337, -1], full_gcd=2, source_root_divisor=1), signed_terms=[81, -9, -8], five_reset=[32, 25, 7]), indent=2) + '\n')
if __name__ == '__main__':
    main()
