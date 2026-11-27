"""Phase-compatible finite words and fully paid source/end-center checks."""
from local_checks import require, OUT
from pathlib import Path
from fractions import Fraction as F
import json
import math
import sys
HERE = OUT
ROOT = next((p for p in HERE.parents if (p / 'pyproject.toml').exists()))
JOINT = ROOT / 'wiki/research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss'
sys.path.insert(0, str(JOINT / 'evidence/util'))
from chain import realizer

def lg(n):
    shift = max(n.bit_length() - 60, 0)
    return shift + math.log2(n >> shift)

def H(q):
    return max(abs(q.numerator), q.denominator)

def outside(n):
    n = abs(n)
    require(n, 'n')
    n >>= (n & -n).bit_length() - 1
    while n % 3 == 0:
        n //= 3
    return n

def price(M, m, N, S, q0, qj):
    A, B = (M + q0, m + qj)
    if A <= 0 or B <= 0:
        return None
    L = math.lcm(A.denominator, B.denominator)
    U = int(L * A)
    V = int(L * B)
    aa = 3 ** S * U
    rr = (V << N) - aa
    if rr == 0:
        return None
    g = math.gcd(aa, rr)
    Q = rr // g
    W = (M + 1) * H(q0) * H(qj) * outside(Q)
    return (W, Q, g)

def cfs(q):
    n, d = (q.numerator, q.denominator)
    p0, p1, r0, r1 = (0, 1, 1, 0)
    while d:
        a, n1 = divmod(n, d)
        p, r = (a * p1 + p0, a * r1 + r0)
        yield F(p, r)
        p0, p1, r0, r1 = (p1, p, r1, r)
        n, d = (d, n1)

def histories():
    data = json.loads((JOINT / 'separated_loss/pointwise_paths/evidence/assets/slow_clock_path.json').read_text())
    M = int(data['source'])
    m = M
    N = S = 0
    for j, e in enumerate(data['sequence'][:32], 1):
        D, K, C = (int(e[t]) for t in ('D', 'K', 'C'))
        top = 3 ** D * m + C
        m, r = divmod(top, 1 << K)
        require(not r, 'not r')
        N += K
        S += D
        if j in (8, 16, 32):
            yield (j, M, m, N, S)

def phase_words():
    rows = []
    for k in (1, 2, 3, 4, 8, 16):
        depths = list(range(3, 3 + k))
        word = []
        for d in depths:
            word += [0, 1, 0] + [1] * d
        word += [0]
        L = len(word)
        residue = realizer(word) % (1 << L)
        require(residue % 8 == 2, 'residue % 8 == 2')
        target = residue + 1
        z = 1
        for j in range(3, L):
            if pow(3, z, 1 << j + 1) != target % (1 << j + 1):
                z += 1 << j - 2
            require(pow(3, z, 1 << j + 1) == target % (1 << j + 1), 'pow(3, z, 1 << j + 1) == target % (1 << j + 1)')
        z += 1 << L - 2
        require(z >= 1 << L - 2 and pow(3, z, 1 << L) == target % (1 << L), 'z >= 1 << L - 2 and pow(3, z, 1 << L) == target % (1 << L)')
        x = (pow(3, z, 1 << L) - 1) % (1 << L)
        for bit in word:
            require(x % 2 == bit, 'x % 2 == bit')
            x = (3 * x + 1) // 2 if bit else x // 2
        Ds = [z + 1] + [d + 1 for d in depths[:-1]]
        Ks = [d + 3 for d in depths]
        require(all((15 <= 3 * K - 1 and 7 ** 1000 <= 1 << 951 * K for K in Ks)), 'all((15 <= 3 * K - 1 and 7 ** 1000 <= 1 << 951 * K for K in Ks))')
        rows.append(dict(edges=k, depths=depths, postrun_parity_length=L, phase=str(z), D=[str(D) for D in Ds], K=Ks, all_tolls=7, first_burst_ratio_lower=str(F(1 << L - 2, Ks[0])), envelope_c_lower_symbolic='log2(3)*(D0-K0)', banks_materialized=False))
    return rows

def main():
    witnesses = json.loads((JOINT / 'two_place/endpoint_directions/word_returns/evidence/assets/alignment_witnesses.json').read_text())
    alignment = []
    centers = []
    for (j, M, m, N, S), saved in zip(histories(), witnesses):
        require(j == saved['j'], "j == saved['j']")
        wtn = saved['best_before_alignment']
        s, w, b, r, Q = (int(wtn[k]) for k in ('s', 'w', 'b', 'r', 'Q'))
        d = (1 << s) * r
        u = 3 ** w * b - m * d
        q = F(u, d)
        R = F(m) - F(3 ** S * M, 1 << N)
        err = F(3 ** w * Q, (1 << N) * r)
        require(q == -R + err and abs(err) <= R / 2 and (abs(q) >= R / 2), 'q == -R + err and abs(err) <= R / 2 and (abs(q) >= R / 2)')
        got = price(M, m, N, S, F(0), q)
        require(got and got[0] == int(wtn['W']), "got and got[0] == int(wtn['W'])")
        alignment.append(dict(j=j, relative_alignment_error=str(abs(err) / R), gamma_bits=lg(H(q)) - lg(q.denominator), residual_bits=lg(R.numerator) - lg(R.denominator)))
        carry = F((m << N) - 3 ** S * M, 3 ** S)
        best = None
        count = zeros = 0
        for q0 in cfs(carry):
            for qj in map(F, (-2, -1, 0, 1, 2)):
                got = price(M, m, N, S, q0, qj)
                if got is None:
                    zeros += 1
                    continue
                W, Q, g = got
                count += 1
                if best is None or W < best[0]:
                    best = (W, q0, qj, Q, g)
        W, q0, qj, Q, g = best
        centers.append(dict(j=j, N=N, source=M, count=count, excluded_zero_evaluations=zeros, bounded_endpoint_centers=[-2, -1, 0, 1, 2], source_center=str(q0), endpoint_center=str(qj), W=str(W), Q=str(Q), full_gcd=str(g), J_over_N=lg(W) / N, cheap_fixed_fraction=W ** 100 < 1 << 99 * N))
    ans = dict(phase_words=phase_words(), alignment=alignment, source_center_repair=centers)
    (HERE / 'source_phase.json').write_text(json.dumps(ans, indent=2) + '\n')
    print('phase-compatible words', [(r['edges'], r['postrun_parity_length'], r['phase']) for r in ans['phase_words']])
    print('alignment', [(r['j'], r['gamma_bits'], r['residual_bits']) for r in alignment])
    print('source center repair', [(r['j'], r['count'], r['J_over_N'], r['cheap_fixed_fraction']) for r in centers])
if __name__ == '__main__':
    sys.set_int_max_str_digits(1000000)
    main()
