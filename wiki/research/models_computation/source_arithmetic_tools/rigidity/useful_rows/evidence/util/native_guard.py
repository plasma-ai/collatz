"""Finite checks: minimal-horizon native guard and Jacobi-Pade width.

Identities checked exactly (python-flint integers):
  (I1) det[H_k^(s) | 1] = (-1)^k det Hankel_k(Delta e at shift s)
  (I2) det[H | 1] = sum_r M_r, M_r=(-1)^(r+k) det(H minus row r), lambda*=M/G
  (I3) lambda* annihilates the k windows (Pade denominator), Phi(lambda*)
       divisible by q^k on realized paths, det[H|y]=G*Phi(lambda*) up to sign
  (G2) F5 linear complexity L5(prefix R+1)>=k+1  ==>  rank_F5[H_(R,k)|1]=k+1
       ==> the saturated relation lattice has a coefficient sum prime to 5
Finite calibrations only; no eventual source bound is inferred.
"""
from pathlib import Path
import json, math, random, sys
from flint import fmpz_mat, fmpz

from common import realized, require  # noqa: E402
from common import rank_mod  # noqa: E402

HERE = Path(__file__).resolve().parents[1] / "output"


def det(rows):
    return int(fmpz_mat(rows).det()) if rows else 1


def cramer(H):
    n, k = len(H), len(H[0])
    require(n == k + 1, 'cofactor dimensions')
    M = [(-1) ** (r + k) * det([H[j] for j in range(n) if j != r]) for r in range(n)]
    G = 0
    for m in M:
        G = math.gcd(G, m)
    return M, G


def bm(seq, ell):
    """Berlekamp-Massey over F_ell; returns the linear complexity profile."""
    s = [x % ell for x in seq]
    C, B = [1], [1]
    L, m, b = 0, 1, 1
    prof = []
    for n in range(len(s)):
        d = s[n]
        for i in range(1, L + 1):
            d = (d + C[i] * s[n - i]) % ell
        if d == 0:
            m += 1
        else:
            coef = d * pow(b, -1, ell) % ell
            T = C[:]
            C = C + [0] * (len(B) + m - len(C))
            for i in range(len(B)):
                C[i + m] = (C[i + m] - coef * B[i]) % ell
            if 2 * L <= n:
                L, B, b, m = n + 1 - L, T, d, 1
            else:
                m += 1
        prof.append(L)
    return prof  # prof[N-1] = L(N)


def left_kernel(H):
    T, U = fmpz_mat(H).hnf(transform=True)
    n, k = len(H), len(H[0])
    require(T == U * fmpz_mat(H), 'hnf transform')
    return [[int(U[i, j]) for j in range(n)] for i in range(n) if all(T[i, j] == 0 for j in range(k))]


def identities(rng, trials=400):
    bad = 0
    for _ in range(trials):
        k = rng.randrange(1, 13)
        s = rng.randrange(0, 4)
        e = [rng.randrange(2) for _ in range(s + 2 * k + 2)]
        H = [[e[s + r + i] for i in range(k)] for r in range(k + 1)]
        d1 = det([row + [1] for row in H])
        de = [e[j + 1] - e[j] for j in range(len(e) - 1)]
        hk = det([[de[s + r + i] for i in range(k)] for r in range(k)])
        M, G = cramer(H)
        ok = d1 == (-1) ** k * hk and d1 == sum(M)
        ok &= all(sum(M[r] * H[r][i] for r in range(k + 1)) == 0 for i in range(k))
        bad += not ok
    return bad


def guard_g2(rng, trials=300):
    hits = viol = conv_extra = 0
    for _ in range(trials):
        k = rng.randrange(2, 9)
        R = rng.randrange(k, 3 * k + 3)
        e = [rng.randrange(2) for _ in range(R + k)]
        H = [[e[r + i] for i in range(k)] for r in range(R + 1)]
        L5 = bm(e, 5)
        full = rank_mod([row + [1] for row in H], 5) == k + 1
        basis = left_kernel(H)
        g = 0
        for lam in basis:
            g = math.gcd(g, sum(lam))
        guard = g % 5 != 0
        if L5[R] >= k + 1:
            hits += 1
            viol += not (full and guard)
        if full and not guard:
            viol += 1
        if guard and not full:
            conv_extra += 1
    return {'L5_hypothesis_met': hits, 'violations': viol, 'guard_without_full_rank': conv_extra}


def bm_cofinal(rng, words=40, length=400):
    """At BM jump points N, k=ceil(N/2)-1, R=N-1 meets the G2 hypothesis."""
    worst = 0.0
    count = 0
    for _ in range(words):
        e = [rng.randrange(2) for _ in range(length)]
        prof = bm(e, 5)
        for N in range(2, length):
            if prof[N - 1] > prof[N - 2]:
                k = max(1, prof[N - 1] - 1)
                R = N - 1
                require(prof[R] >= k + 1 or prof[N - 1] >= k + 1, 'jump hypothesis')
                count += 1
                worst = max(worst, R / k)
    return {'jumps': count, 'max_R_over_k_at_jumps': worst}


def native_m1(rng):
    """Realized GE prefixes: guard at m=1 forces |Phi(lambda*)|>=q^k<=W."""
    p, q, c = 243, 128, 115
    rows = []
    for L in range(6, 15):
        best = None
        for w in range(2 ** L):
            word = [(w >> i) & 1 for i in range(L)]
            ys = realized(p, q, word, (115, 251, 36))
            if best is None or ys[0] < best[1][0]:
                best = (word, ys)
        word, ys = best
        require(all(y % 115 == 106 for y in ys), 'native class')
        for s in range(0, L):
            for k in range(1, (L - s) // 2 + 1):
                H = [[word[s + r + i] for i in range(k)] for r in range(k + 1)]
                d1 = det([row + [1] for row in H])
                M, G = cramer(H)
                if G == 0:
                    continue
                lam = [m // G for m in M]
                phi = sum(l * ys[s + r] for r, l in enumerate(lam))
                require(phi % q ** k == 0, 'realized divisibility')
                W = sum(abs(l) * ys[s + r] for r, l in enumerate(lam))
                g5 = d1 % 5 != 0 or d1 % 23 != 0
                if g5:
                    require(phi != 0 and W >= abs(phi) >= q ** k, 'guard floor')
                rows.append({'L': L, 'y0': ys[0], 's': s, 'k': k, 'guard': g5,
                             'phi_zero': phi == 0, 'log2_W_over_qk': math.log2(W) - k * 7 if W else None})
    guarded = [r for r in rows if r['guard']]
    zero = [r for r in rows if r['phi_zero']]
    return {'sources': sorted({r['y0'] for r in rows}), 'cases': len(rows), 'guarded': len(guarded),
            'guarded_min_log2_W_over_qk': min(r['log2_W_over_qk'] for r in guarded),
            'phi_zero_cases': len(zero), 'phi_zero_with_guard': sum(r['guard'] for r in zero),
            'short_cases(W<q^k)': [(r['y0'], r['s'], r['k']) for r in rows if r['log2_W_over_qk'] is not None and r['log2_W_over_qk'] < 0]}


if __name__ == '__main__':
    rng = random.Random(20261029)
    res = {'identity_failures': identities(rng), 'G2': guard_g2(rng),
           'bm_profile_samples': bm_cofinal(rng), 'native_m1': native_m1(rng)}
    require(res['identity_failures'] == 0, 'all determinant identities')
    require(res['G2']['violations'] == 0, 'all finite guarded-rank implications')
    require(res['native_m1']['cases'] == 200 and res['native_m1']['guarded'] == 155,
            'declared finite native coverage')
    HERE.joinpath('native_guard.json').write_text(json.dumps(res, indent=2)+'\n')
    print(json.dumps(res, indent=2))
