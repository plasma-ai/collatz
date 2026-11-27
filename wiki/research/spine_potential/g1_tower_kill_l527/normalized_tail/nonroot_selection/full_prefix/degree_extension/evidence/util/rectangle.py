"""Full fixed-contact kernels, complete odd images and paid integral lifts."""

import json
import time
from fractions import Fraction as F
from math import gcd, isqrt, lcm
from flint import fmpz_mat, fmpq_mat
from common import c, fast_lattice, lg2, require


def binary_dependency(rows):
    pivots = {}
    for i, row in enumerate(rows):
        value = sum((x % 2 << j for j, x in enumerate(row)))
        mask = 1 << i
        while value:
            p = (value & -value).bit_length() - 1
            if p not in pivots:
                pivots[p] = (value, mask)
                break
            vv, mm = pivots[p]
            value ^= vv
            mask ^= mm
        if not value:
            return mask
    return 0


def rectangle(f, n, H, a=3, full_integer=False):
    N = 2 * n
    A = (
        fmpz_mat([[f[k - l] for l in range(H + 1)] for k in range(H + 1, N)])
        if H < N - 1
        else fmpz_mat(0, H + 1)
    )
    if H == N - 1:
        K = fmpz_mat([[int(i == j) for j in range(H + 1)] for i in range(H + 1)])
    elif full_integer:
        T, U = A.transpose().lll(transform=True)
        zero = [
            i for i in range(H + 1) if all((T[i, j] == 0 for j in range(A.nrows())))
        ]
        K = fmpz_mat([[U[i, j] for j in range(H + 1)] for i in zero])
    else:
        null, rank = A.nullspace()
        rows = []
        for j in range(rank):
            row = [int(null[i, j]) for i in range(H + 1)]
            g = gcd(*row)
            rows.append([x // g for x in row])
        divisions = 0
        while mask := binary_dependency(rows):
            i = mask.bit_length() - 1
            row = [
                sum((rows[j][k] for j in range(rank) if mask >> j & 1))
                for k in range(H + 1)
            ]
            g = gcd(*row)
            require(g > 0 and g % 2 == 0, 'g > 0 and g % 2 == 0')
            rows[i] = [x // g for x in row]
            divisions += 1
            require(divisions < 100000, 'divisions < 100000')
        K = fmpz_mat(rows)
    require(
        K * A.transpose() == fmpz_mat(K.nrows(), A.nrows()),
        'K * A.transpose() == fmpz_mat(K.nrows(), A.nrows())',
    )
    require(K.nrows() == 2 * (H - n + 1), 'K.nrows() == 2 * (H - n + 1)')
    P = [[int(K[i, j]) for j in range(H + 1)] for i in range(K.nrows())]
    Cs = [c.convolution(p, f, H + 1) for p in P]
    I = fmpz_mat([[int(x) for x in c.image(p, cc, H, a)] for p, cc in zip(P, Cs)])
    Herm = I.hnf()
    nonzero = [
        [int(Herm[i, j]) for j in range(2)]
        for i in range(Herm.nrows())
        if any((Herm[i, j] for j in range(2)))
    ]
    require(len(nonzero) == 2, 'len(nonzero) == 2')
    h1, h12 = nonzero[0]
    h2 = nonzero[1][1]
    require(
        nonzero[1][0] == 0 and h1 > 0 and (h2 > 0),
        'nonzero[1][0] == 0 and h1 > 0 and (h2 > 0)',
    )
    minor_gcd = gcd(
        *(
            int(I[i, 0]) * int(I[j, 1]) - int(I[i, 1]) * int(I[j, 0])
            for i in range(I.nrows())
            for j in range(i + 1, I.nrows())
        )
    )
    require(minor_gcd == h1 * h2, 'minor_gcd == h1 * h2')
    al, ga = (2 ** c.v2(h1), 2 ** c.v2(h2))
    be = h12 * pow(h1 // al, -1, ga) % ga if ga > 1 else 0
    weights = [2**l * a ** (H - l) for l in range(H + 1)]
    W = c.qm([[x * weights[l] for l, x in enumerate(p)] for p in P])
    G = W * W.transpose()
    IQ = fmpq_mat(I)
    D = IQ.transpose() * G.inv() * IQ
    Q = D.inv()
    if H == n and n > 1:
        _, _, oldQ, oldS = fast_lattice(f, n, a)
        require(
            Q == oldQ and (al, be, ga) == oldS, 'Q == oldQ and (al, be, ga) == oldS'
        )
    return (Q, (al, be, ga), K, IQ, G)


def run(f, J, n, Hs, label, a=3, Y=0):
    oldQ = None
    oldS = None
    base = a**n * 2 ** J[n - 1]
    for H in Hs:
        start = time.monotonic()
        Q, S, K, I, G = rectangle(f, n, H, a)
        B = c.gauss([[S[0], S[1]], [0, S[2]]], Q)
        sq = c.quadratic(B[1], B[1], Q)
        value = B[0] if Y * B[0][0] + B[0][1] else B[1]
        nonroot = c.quadratic(value, value, Q)
        if oldQ is not None:
            diff = oldQ - Q
            require(
                diff[0, 0] >= 0 and diff[1, 1] >= 0 and (diff.det() >= 0),
                'diff[0, 0] >= 0 and diff[1, 1] >= 0 and (diff.det() >= 0)',
            )
            for z in [[oldS[0], oldS[1]], [0, oldS[2]]]:
                require(
                    z[0] % S[0] == 0 and (z[1] - z[0] // S[0] * S[1]) % S[2] == 0,
                    'z[0] % S[0] == 0 and (z[1] - z[0] // S[0] * S[1]) % S[2] == 0',
                )
        E = 2 * n + J[2 * n - H - 1]
        if Y:
            require(
                all(((Y * z[0] + z[1]) % 2**E == 0 for z in B)),
                'all(((Y * z[0] + z[1]) % 2 ** E == 0 for z in B))',
            )
        print(
            json.dumps(
                dict(
                    label=label,
                    n=n,
                    H=H,
                    dim=K.nrows(),
                    rate=(lg2(sq) / 2 - lg2(base)) / n,
                    nu_rate=(lg2(nonroot) / 2 - lg2(base)) / n,
                    passes=sq**5 <= base**10 * 2 ** (4 * n),
                    paid_passes=sq**5 * 2 ** (10 * (J[n - 1] - J[2 * n - H - 1]))
                    <= base**10 * 2 ** (4 * n),
                    E=E,
                    lost_precision=J[n - 1] - J[2 * n - H - 1],
                    image_bits=c.v2(S[0] * S[2]),
                    alpha=S[0],
                    seconds=time.monotonic() - start,
                )
            ),
            flush=True,
        )
        oldQ, oldS = (Q, S)


def odd_witness(f, J, n, H, label, a=3, Y=0):
    Q, S, K, I, G = rectangle(f, n, H, a)
    B = c.gauss([[S[0], S[1]], [0, S[2]]], Q)
    II = fmpz_mat([[int(I[i, j]) for j in range(2)] for i in range(I.nrows())])
    Her, U = II.hnf(transform=True)
    require(U * II == Her, 'U * II == Her')
    nz = [i for i in range(Her.nrows()) if any((Her[i, j] for j in range(2)))]
    I2 = c.qm([[int(Her[i, j]) for j in range(2)] for i in nz])
    L = U * K
    K2 = c.qm([[int(L[i, j]) for j in range(H + 1)] for i in nz])
    null, rank = II.transpose().nullspace()
    kercoef = fmpz_mat([[null[i, j] for i in range(null.nrows())] for j in range(rank)])
    ker = kercoef * K
    require(kercoef * II == fmpz_mat(rank, 2), 'kercoef * II == fmpz_mat(rank, 2)')
    kerq = fmpq_mat(ker)
    kergram = kerq * kerq.transpose()
    weights = [2**j * a ** (H - j) for j in range(H + 1)]
    kerbound = sum(
        (
            isqrt(sum(((int(ker[i, j]) * weights[j]) ** 2 for j in range(H + 1)))) + 1
            for i in range(rank)
        )
    )
    data = []
    for z in B:
        zq = c.qm([z])
        P0 = zq * I2.inv() * K2
        require(
            all((c.fq(x).denominator % 2 for x in P0.entries())),
            'all((c.fq(x).denominator % 2 for x in P0.entries()))',
        )
        optimum = zq * Q * I.transpose() * G.inv() * fmpq_mat(K)
        diff = optimum - P0
        coeff = diff * kerq.transpose() * kergram.inv() if rank else c.qm([[]])
        require(not rank or coeff * kerq == diff, 'not rank or coeff * kerq == diff')
        optnorm = c.quadratic(z, z, Q)
        denom = 2 * (2**20 * kerbound * optnorm.denominator) + 1
        rounded = []
        for x in coeff.entries():
            t = c.fq(x) * denom + F(1, 2)
            rounded.append(F(t.numerator // t.denominator, denom))
        P = P0 + c.qm([rounded]) * kerq if rank else P0
        pp = [c.fq(x) for x in P.entries()]
        clear = lcm(*(x.denominator for x in pp))
        require(clear % 2, 'clear % 2')
        ip = [int(x * clear) for x in pp]
        cc = c.convolution(ip, f, H + 1)
        image = c.image(ip, cc, H, a)
        require(
            image == (clear * z[0], clear * z[1]),
            'image == (clear * z[0], clear * z[1])',
        )
        require(
            all((not x for x in c.convolution(ip, f, 2 * n)[H + 1 :])),
            'all((not x for x in c.convolution(ip, f, 2 * n)[H + 1:]))',
        )
        odd = c.odd(gcd(int(image[0]), int(image[1])))
        paid = c.norm2(ip, H, a) / odd**2
        require(
            paid <= F(1025, 1024) ** 2 * optnorm, 'paid <= F(1025, 1024) ** 2 * optnorm'
        )
        value = Y * int(image[0]) + int(image[1])
        if Y and value:
            require(
                c.v2(value) >= 2 * n + J[2 * n - H - 1],
                'c.v2(value) >= 2 * n + J[2 * n - H - 1]',
            )
        base = a**n * 2 ** J[2 * n - H - 1]
        data.append(
            dict(
                clear_bits=clear.bit_length(),
                odd_image_content_bits=odd.bit_length(),
                paid_rate=(lg2(paid) / 2 - lg2(base)) / n,
                paid_pass=paid**5 <= base**10 * 2 ** (4 * n),
                root=value == 0,
                exact_minimizer_even_denominator=any(
                    (c.fq(x).denominator % 2 == 0 for x in optimum.entries())
                ),
            )
        )
    print(
        json.dumps(
            dict(test='explicit_odd_lifts', label=label, n=n, H=H, witnesses=data)
        ),
        flush=True,
    )
