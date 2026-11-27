"""Exact first test of the three-shift displacement and its transfer limit."""
import json
from util.common import verify
from flint import fmpq, fmpq_mat, nmod_mat

def sequence(length, multiplier=3, sign=1, automatic=False):
    q, z = (fmpq(multiplier, 2), fmpq(4, multiplier))
    a, b = ([fmpq(-sign * multiplier)], [fmpq(-1)])
    for j in range(1, length):
        exponent = j + j.bit_count() % 2 if automatic else (j + 2) // 3
        a.append(q ** exponent * a[-1])
        b.append(q ** exponent * b[-1] - z ** j)
    return (a, b)

def run():
    for multiplier, sign in ((3, 1), (3, -1), (5, 1), (5, -1)):
        q, z = (fmpq(multiplier, 2), fmpq(4, multiplier))
        a, b = sequence(32, multiplier, sign)
        for j in range(25):
            toll = z ** (j + 1) * (q ** ((j + 4) // 3 + (j + 5) // 3) + z * q ** ((j + 5) // 3) + z * z)
            verify(a[j + 3] == q ** (j + 3) * a[j], 'a[j + 3] == q ** (j + 3) * a[j]')
            verify(b[j + 3] == q ** (j + 3) * b[j] - toll, 'b[j + 3] == q ** (j + 3) * b[j] - toll')
        for n in (7, 8, 12):
            for shift in (0, 1, 2):
                residual = fmpq_mat([[q ** (i + j + shift + 3) * b[i + j + shift] - b[i + j + shift + 3] for j in range(n)] for i in range(n)])
                rank = residual.rank()
                verify(rank == 7, 'rank == 7')
                print(json.dumps(dict(test='rank7', multiplier=multiplier, sign=sign, n=n, shift=shift, rank=rank)), flush=True)
        from flint import fmpq_poly
        x = fmpq_poly([0, 1])
        annihilator = (x - z) * (x ** 3 - z ** 3 * q) * (x ** 3 - z ** 3 * q * q)
        tolls = [q ** (j + 3) * b[j] - b[j + 3] for j in range(25)]
        for j in range(18):
            verify(sum((annihilator[k] * tolls[j + k] for k in range(8))) == 0, 'sum((annihilator[k] * tolls[j + k] for k in range(8))) == 0')
    q = fmpq(3, 2)
    a, b = sequence(40, automatic=True)
    for n in (8, 12, 16):
        factor = a[3] / a[0]
        residual = fmpq_mat([[a[i + j + 3] - factor * q ** (3 * (i + j)) * a[i + j] for j in range(n)] for i in range(n)])
        prime = 101
        reduced = nmod_mat([[int(residual[i, j].numerator) * pow(int(residual[i, j].denominator), -1, prime) % prime for j in range(n)] for i in range(n)], prime)
        rank = reduced.rank()
        verify(rank == n, 'rank == n')
        print(json.dumps(dict(test='automatic_homogeneous_residual', n=n, rank_mod_101=rank)), flush=True)
