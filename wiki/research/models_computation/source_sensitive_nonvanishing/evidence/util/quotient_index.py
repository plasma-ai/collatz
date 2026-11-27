"""Exact two-coordinate quotient and primitive image-index tests.

All windows of a tape retain its single native positive original. These
finite tests do not construct an infinite original or certify a lift bound.
"""
from checks import require

from fractions import Fraction
import math
import random

from flint import fmpz_mat

from carries import source
from quotient_lifts import kernel, weighted

P, Q, R = 243, 128, 115


def row_index(rows, rank):
    h = fmpz_mat(rows).hnf()
    nz = [[int(h[i, j]) for j in range(h.ncols())]
          for i in range(h.nrows())
          if any(h[i, j] for j in range(h.ncols()))]
    require(len(nz) == rank, 'quotient_index: len(nz) == rank')
    return abs(int(fmpz_mat(nz).det()))


def pair_det(a, b):
    return a[0] * b[1] - a[1] * b[0]


def one(word, name, orders):
    t0, ys, root, older = source(word)
    rows = []
    for L in orders:
        T = 2 * L
        require(T + L <= len(word), 'quotient_index: T + L <= len(word)')
        normal = int(fmpz_mat([[word[i+j] for i in range(L+1)]
                              for j in range(L+1)]).det()) != 0
        if not normal:
            rows.append(dict(L=L, normal=False))
            continue
        basis = kernel(word, T, L)
        delta = [b-a for a, b in zip(word, word[1:])]
        delta_rows = [[delta[i+j] for j in range(L)] for i in range(T)]
        require(fmpz_mat(delta_rows).rank() == L, 'quotient_index: fmpz_mat(delta_rows).rank() == L')
        require(len(basis) == L + 2, 'quotient_index: len(basis) == L + 2')
        source_deposits = [Q**i * ys[i] - P**i * ys[0]
                           for i in range(T+1)]
        images = []
        priced = []
        for c in basis:
            A = sum(c[i]*P**i*Q**(T-i) for i in range(T+1))
            t = sum(c[i]*word[i] for i in range(T+1))
            B = sum(c[i]*source_deposits[i]*Q**(T-i)
                    for i in range(T+1)) + t*Q**T
            N = sum(c[i]*(ys[i]+word[i]) for i in range(T+1))
            require(A * ys[0] + B == Q ** T * N, 'quotient_index: A * ys[0] + B == Q ** T * N')
            require(N % Q ** L == 0, 'quotient_index: N % Q ** L == 0')
            images.append((A, B))
            priced.append((weighted(c), c, (A, B), N))
        require(fmpz_mat(images).rank() == 2, 'quotient_index: fmpz_mat(images).rank() == 2')
        image_det = math.gcd(*(pair_det(images[i], images[j])
                              for i in range(len(images))
                              for j in range(i)))
        ga = math.gcd(*(a for a, _ in images))
        full_delta_index = row_index(delta_rows, L)
        target = [P**j*Q**(L-1-j) for j in range(L)]
        enlarged_index = row_index(delta_rows+[target], L)
        require(full_delta_index % enlarged_index == 0, 'quotient_index: full_delta_index % enlarged_index == 0')
        carry_index = full_delta_index // enlarged_index
        require(image_det == Q ** (T + L) * ga * carry_index, 'quotient_index: image_det == Q ** (T + L) * ga * carry_index')

        # Independent images, not merely independent coefficient vectors.
        priced.sort(key=lambda row: row[0])
        first = next(row for row in priced if row[2] != (0, 0))
        second = next(row for row in priced if pair_det(first[2], row[2]))
        require(first[3] or second[3], 'quotient_index: first[3] or second[3]')
        cpair = [first[1], second[1]]
        heights = [first[0], second[0]]
        item = dict(L=L, normal=True, kernel_rank=len(basis),
                    source_factor_zero_rank=T-L,
                    image_index_over_q_power=str(ga*carry_index),
                    homogeneous_image_gcd=str(ga),
                    delta_image_index=str(full_delta_index),
                    carry_target_order=str(carry_index),
                    full_image_index_bits=image_det.bit_length(),
                    q_power=7*(T+L),
                    two_lift_Q64_test=all(h <= 64**L for h in heights),
                    lift_log2_H=[math.log2(float(h)) for h in heights],
                    lifts=cpair,
                    source_nonzero=[first[3] != 0, second[3] != 0])
        rows.append(item)
        print(name, {k:v for k,v in item.items() if k != 'lifts'}, flush=True)
    return dict(name=name, word=''.join(map(str, word)),
                t0=str(t0), y0=str(ys[0]), inverse_root=str(root),
                older_digits=older, rows=rows)


def circuit_bound():
    # For r=L-1 rows, every maximal minor of the difference matrix
    # has absolute value <= L^(L/2)/2^(L-1). For T=L+1, a circuit has
    # weighted l1 at most this times sum_{i=0}^{L+1}(P/Q)^i.
    # Squaring makes the resulting comparison exact even for odd L.
    def test(L):
        numerator = sum(P**i*Q**(L+1-i) for i in range(L+2))
        upper_square_num = L**L * numerator**2
        upper_square_den = 2**(2*(L-1))*Q**(2*(L+1))
        return upper_square_num <= 64**(2*L)*upper_square_den
    orders = (1, 2, 4, 6, 8, 12, 16, 24, 32, 40, 100, 1000, 4000,
              4500, 4600, 5000, 10000)
    result = [dict(L=L, universal_narrow_circuit_implies_Q64=test(L))
              for L in orders]
    require(all((row['universal_narrow_circuit_implies_Q64'] for row in result if row['L'] <= 40)), "quotient_index: all((row['universal_narrow_circuit_implies_Q64'] for row in result if row['L'] <= 40))")
    return result


def main():
    rng = random.Random(10903)
    words = [('random', [rng.randrange(2) for _ in range(144)])]
    words.append(('thue', [i.bit_count() % 2 for i in range(144)]))
    period = [rng.randrange(2) for _ in range(31)]
    periodic = [period[i % 31] for i in range(144)]
    periodic[95] ^= 1
    words.append(('period31_defect95', periodic))
    out = dict(circuit_bound=circuit_bound(), cases=[])
    for name, word in words:
        out['cases'].append(one(word, name, (4, 6, 8, 12, 16, 24, 32, 40)))
    out['cases'].append(one([int(c) for c in '111100000010110001'],
                            'L4292', (4, 6)))
    rows = [row for sample in out['cases'] for row in sample['rows']]
    normal = [row for row in rows if row['normal']]
    require(len(rows) == 26 and len(normal) == 22,
            'the exact image test covers all 22 normal windows')
    require(all(row['two_lift_Q64_test'] for row in normal),
            'the retained normal windows have two affordable independent images')
    require(all(row['homogeneous_image_gcd'] == '1'
                and row['carry_target_order'] == '1' for row in normal),
            'both observed image indices are one, on exactly these inputs')
    return out
