"""Exact source-zero images, Gram covolumes, shears and parity examples."""

from math import gcd
import random
import sys
from flint import fmpz_mat, fmpq_mat
from core import (NATIVE, content_and_cycles, det_odd, dot, finish, hankel,
                  kernel, mod2rank, next_normal, rank2, realized, require,
                  rows, word)

def image_index(vals):
    return gcd(*(a * d - b * c for i, (a, b) in enumerate(vals) for c, d in vals[i + 1:]))

def projection_gram(L, vectors):
    evals = fmpq_mat([[dot(row, v) for v in vectors] for row in rows(L)])
    gram = fmpq_mat(L * L.transpose())
    return evals.transpose() * gram.inv() * evals

def check(e, ys, p, q, N, k, lift):
    R, c = (N - 1, p - q)
    require(det_odd(e, N), 'geometry: det_odd(e, N)')
    cols = [[e[r + i] for i in range(k)] for r in range(N)]
    L = kernel(cols)
    A = kernel([row + [ys[r]] for r, row in enumerate(cols)])
    smaller = [[e[r + i] for i in range(k + 1)] for r in range(R)]
    parity_rank = rank2([sum((x << i for i, x in enumerate(row))) for row in smaller])
    require(parity_rank == k + 1, 'geometry: parity_rank == k + 1')
    Lsmall = kernel(smaller)
    Brows = []
    for row in rows(Lsmall):
        v = [-p * x for x in row] + [0]
        for r, x in enumerate(row):
            v[r + 1] += q * x
        Brows.append(v)
    B = fmpz_mat(Brows)
    u = [p ** r * q ** (R - r) for r in range(N)]
    pair = [[dot(row, ys[:N]), dot(row, u)] for row in rows(L)]
    I = gcd(*(v[0] for v in pair))
    g = gcd(*(dot(row, u) for row in rows(A)))
    J = image_index(pair)
    require(I > 0 and g > 0 and (J == I * g), 'geometry: I > 0 and g > 0 and (J == I * g)')
    require(all((v[0] % q ** k == 0 for v in pair)), 'geometry: all((v[0] % q ** k == 0 for v in pair))')
    reduced_pair = [[v[0] // q ** k, v[1]] for v in pair]
    require(image_index(reduced_pair) % 2 == 1, 'geometry: image_index(reduced_pair) % 2 == 1')
    require(g % 2 == 1 and I // q ** k % 2 == 1, 'geometry: g % 2 == 1 and I // q ** k % 2 == 1')
    for row, val in zip(rows(L), reduced_pair):
        require((val[0] - dot(row, [e[r + k] for r in range(N)])) % 2 == 0, 'geometry: (val[0] - dot(row, [e[r + k] for r in range(N)])) % 2 == 0')
        require((val[1] - row[R]) % 2 == 0, 'geometry: (val[1] - row[R]) % 2 == 0')
    for row in rows(B):
        require(dot(row, u) == dot(row, ys[:N]) == 0, 'geometry: dot(row, u) == dot(row, ys[:N]) == 0')
        require(all((dot(row, [e[r + i] for r in range(N)]) == 0 for i in range(k))), 'geometry: all((dot(row, [e[r + i] for r in range(N)]) == 0 for i in range(k)))')
    GL, GA, GB = (int((K * K.transpose()).det()) for K in (L, A, B))
    projected = projection_gram(L, [ys[:N], u])
    area2 = projected.det()
    require(area2 > 0, 'geometry: area2 > 0')
    require(area2 / J ** 2 == fmpq_mat([[GB]])[0, 0] / GL, 'geometry: area2 / J ** 2 == fmpq_mat([[GB]])[0, 0] / GL')
    yy = projected[0, 0]
    au2 = area2 / yy
    require(fmpq_mat([[GA]])[0, 0] / GB == g * g / au2, 'geometry: fmpq_mat([[GA]])[0, 0] / GB == g * g / au2')
    require(fmpq_mat([[GA]])[0, 0] / GL == yy / (I * I), 'geometry: fmpq_mat([[GA]])[0, 0] / GL == yy / (I * I)')
    shifted = [ys[r] + lift * p ** r * q ** (len(e) - r) for r in range(len(ys))]
    require(all((q * shifted[r + 1] == p * shifted[r] + c * e[r] for r in range(len(e)))), 'geometry: all((q * shifted[r + 1] == p * shifted[r] + c * e[r] for r in range(len(e))))')
    shear = lift * q ** (len(e) - R)
    require(all((shifted[r] - ys[r] == shear * u[r] for r in range(N))), 'geometry: all((shifted[r] - ys[r] == shear * u[r] for r in range(N)))')
    pair2 = [[dot(row, shifted[:N]), dot(row, u)] for row in rows(L)]
    require(image_index(pair2) == J, 'geometry: image_index(pair2) == J')
    projected2 = projection_gram(L, [shifted[:N], u])
    require(projected2.det() == area2, 'geometry: projected2.det() == area2')
    v = [(q ** r * ys[r] - p ** r * ys[0]) * q ** (R - r) // c for r in range(N)]
    require(all((q ** R * ys[r] == ys[0] * u[r] + c * v[r] for r in range(N))), 'geometry: all((q ** R * ys[r] == ys[0] * u[r] + c * v[r] for r in range(N)))')
    word_index = image_index([[dot(row, v), dot(row, u)] for row in rows(L)])
    require(J * q ** R == c * word_index, 'geometry: J * q ** R == c * word_index')
    return dict(p=p, q=q, N=N, k=k, source=ys[0], second_source=shifted[0], rank_mod2=parity_rank, g_A=g, value_image_over_qk=I // q ** k, joint_index_over_qk=J // q ** k, joint_index=J, area_squared=str(area2), gramL=GL, gramA=GA, gramB=GB, projected_eval_squared=str(au2))

def exhaustive_parity():
    count = deficient = zero = 0
    defect_examples = []
    p, q, N, k = (9, 8, 6, 3)
    for bits in range(1 << 2 * N - 1):
        e = [bits >> i & 1 for i in range(2 * N - 1)]
        if not det_odd(e, N):
            continue
        ys = realized(p, q, e, (1, 5, 2))
        cols = [[e[r + i] for i in range(k)] for r in range(N)]
        A = kernel([row + [ys[r]] for r, row in enumerate(cols)])
        u = [p ** r * q ** (N - 1 - r) for r in range(N)]
        g = gcd(*(dot(row, u) for row in rows(A)))
        short = [[e[r + i] for i in range(k + 1)] for r in range(N - 1)]
        r2 = rank2([sum((x << i for i, x in enumerate(row))) for row in short])
        if r2 == k + 1:
            require(g > 0 and g % 2 == 1, 'geometry: g > 0 and g % 2 == 1')
            count += 1
        else:
            deficient += 1
            zero += g == 0
            if g and g % 2 == 0 and (len(defect_examples) < 3):
                defect_examples.append(dict(word=e, source=ys[0], g_A=g, shortened_rank_mod2=r2, shortened_rank_Q=fmpz_mat(short).rank()))
    return dict(full_rank=count, deficient=deficient, zero_image=zero, even_nonzero_examples=defect_examples)

def named_counterexamples():
    cases = [([0]*7+[1]+[0]*7, 8, 4, 23127994138624, 46255988277243, 0, 4),
             ([0,1,1,1,0,1,0,0,0,0,0], 6, 3, 3741392440, 7482784875, 2, 4)]
    for digits, n, k, source, original, expected_g, expected_rank in cases:
        ys = realized(9, 8, digits, (1,5,2))
        require(ys[0] == source and 2*source-5 == original,
                'named counterexample keeps its original')
        require(det_odd(digits,n), 'named counterexample is odd normal')
        columns = hankel(digits,n,k)
        a = kernel([row+[ys[r]] for r,row in enumerate(columns)])
        u = [9**r*8**(n-1-r) for r in range(n)]
        g = gcd(*(dot(row,u) for row in rows(a)))
        require(g == expected_g, 'exact exceptional evaluation image')
        short = hankel(digits,n-1,k+1)
        require(fmpz_mat(short).rank() == expected_rank,
                'named counterexample rational shortened rank')
        if expected_g == 0:
            require(a.nrows() == 3, 'rank-zero quotient has source-zero rank three')
        else:
            require(mod2rank(short) == 3, 'even image has deficient shortened parity rank')


def main():
    rng = random.Random(6937)
    digits = [rng.randrange(2) for _ in range(100)]
    records = []
    for p,q,chart in NATIVE:
        states = realized(p,q,digits,chart)
        for desired in (12,22,32):
            n = next_normal(digits,desired)
            record = check(digits,states,p,q,n,n//2,chart[0])
            records.append(record)
            expected = {(9,8):(1,1,1), (243,128):(1,115,115),
                        (2187,2048):(139,1,139)}[(p,q)]
            require(tuple(record[key] for key in ('value_image_over_qk','g_A',
                                                  'joint_index_over_qk')) == expected,
                    'native raw-image normalization')
    digits,states = word('q2',100)
    n = next_normal(digits,32)
    records.append(check(digits,states,3,2,n,n//2,1))
    named_counterexamples()
    if '--quick' not in sys.argv:
        census = exhaustive_parity()
        require((census['full_rank'],census['deficient'],census['zero_image']) ==
                (768,256,172), 'all 2048 binary eleven-prefixes covered')
        print('Parity census:',census,flush=True)
    content_and_cycles()
    print('Exact full geometry windows:',len(records),flush=True)
    return finish()


if __name__ == '__main__':
    raise SystemExit(main())
