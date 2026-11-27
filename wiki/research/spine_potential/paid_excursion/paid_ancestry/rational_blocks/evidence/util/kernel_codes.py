"""Binary trace-code windows; a Vandermonde distance certificate covers every integer relation."""
from kernel_common import require, kernel_basis, original
import math
from flint import fmpz_mat

def mul(a, b):
    c = 0
    while b:
        if b & 1:
            c ^= a
        b >>= 1
        a <<= 1
        if a & 256:
            a ^= 285
    return c

def rank2(rows, n):
    piv = {}
    for row in rows:
        x = sum(((t & 1) << j for j, t in enumerate(row)))
        while x:
            k = x.bit_length() - 1
            if k not in piv:
                piv[k] = x
                break
            x ^= piv[k]
    return len(piv)

def run():
    pow2 = [1]
    for _ in range(254):
        pow2.append(mul(pow2[-1], 2))
    require(len(set(pow2)) == 255 and mul(pow2[-1], 2) == 1, 'len(set(pow2)) == 255 and mul(pow2[-1], 2) == 1')
    out = []
    for designed in (15, 31):
        roots = set()
        for i in range(1, designed):
            j = i
            while j not in roots:
                roots.add(j)
                j = 2 * j % 255
        M = len(roots)
        J = 2 * M
        require(J < 255, 'J < 255')
        word = []
        for n in range(3 * M - 1):
            a = 0
            for b in roots:
                a ^= pow2[b * n % 255]
            require(a in (0, 1), 'a in (0, 1)')
            word.append(a)
        H = fmpz_mat([[word[i + j] for j in range(M + 1)] for i in range(M + 1)])
        require(H.det() != 0, 'H.det() != 0')
        rows = [[word[i + j] for j in range(J)] for i in range(M)]
        require(rank2(rows, J) == M, 'rank2(rows, J) == M')
        require(len({tuple((word[i + j] for i in range(M))) for j in range(J)}) == J, 'len({tuple((word[i + j] for i in range(M))) for j in range(J)}) == J')
        cols = [tuple((word[i + j] for i in range(M))) for j in range(J)]
        require(not any((tuple((1 - x for x in c)) in cols for c in cols)), 'not any((tuple((1 - x for x in c)) in cols for c in cols))')
        B = kernel_basis(word, M, J, 1, 1)
        require(len(B) == M, 'len(B) == M')
        require(fmpz_mat(B).rank() == M, 'fmpz_mat(B).rank() == M')
        for c in B:
            require(all((sum((rows[i][j] * c[j] for j in range(J))) == 0 for i in range(M))), 'all((sum((rows[i][j] * c[j] for j in range(J))) == 0 for i in range(M)))')
            g = math.gcd(*c)
            prim = [v // g for v in c]
            require(sum((v % 2 for v in prim)) >= designed, 'sum((v % 2 for v in prim)) >= designed')
            require(max(sum((v for v in prim if v > 0)), -sum((v for v in prim if v < 0))) >= 8, 'max(sum((v for v in prim if v > 0)), -sum((v for v in prim if v < 0))) >= 8')
        KH = max((abs(v) for c in B for v in c))
        v0, Z = original(9, 8, 0, word)
        sums = [sum((c[j] * Z[j] for j in range(J))) for c in B]
        require(all((s % 8 ** M == 0 for s in sums)) and any((s != 0 for s in sums)), 'all((s % 8 ** M == 0 for s in sums)) and any((s != 0 for s in sums))')
        r = {'designed_distance': designed, 'M': M, 'J': J, 'normal': True, 'GF2_rank': M, 'no_delta_below': (designed + 1) // 2, 'kernel_basis_height': KH, 'log_KH_per_M': math.log(KH) / M, 'original_v_bits': v0.bit_length(), 'word': ''.join(map(str, word))}
        out.append(r)
    return out
