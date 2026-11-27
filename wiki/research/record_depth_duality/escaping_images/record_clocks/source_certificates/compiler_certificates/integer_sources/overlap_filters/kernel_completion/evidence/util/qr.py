"""The large QR Hankel determinant does not force a large full-kernel height."""
from pathlib import Path
import json
from flint import nmod_mat
from util.helpers import need

def run():
    P = 263
    residues = {x * x % P for x in range(1, P)}
    e = [int(i % P in residues) for i in range(3 * P)]
    m = P
    n = 2 * P
    N = m + n
    q = [[e[i + j + 1] - e[i + j] for j in range(n)] for i in range(m)]
    rank = int(nmod_mat(q, 1000003).rank())
    need(rank == P - 1, 'exact finite obligation')
    phi = [1] * P
    basis = [[0] * j + phi + [0] * (n - P - j) for j in range(n - P + 1)]
    need(len(basis) == n - (P - 1), 'exact finite obligation')
    need(all((sum((c[j] * q[i][j] for j in range(n))) == 0 for c in basis for i in range(m))), 'exact finite obligation')
    need(max((abs(x) for c in basis for x in c)) == 1, 'exact finite obligation')
    shift_rank = N - P + 1
    shift_basis = [[0] * j + phi + [0] * (N - P - j) for j in range(N - P + 1)]
    need(int(nmod_mat(shift_basis, 1000003).rank()) == shift_rank, 'exact finite obligation')
    num = 0
    for j, d in enumerate(e):
        num = 9 * num + d * 8 ** j
    mod = 8 ** N
    g = -num * pow(9 ** N, -1, mod) % mod
    g = g or mod
    x = g
    for d in e:
        need((9 * x + d) % 8 == 0, 'exact finite obligation')
        x = (9 * x + d) // 8
    out = dict(period=P, m=m, n=n, N=N, q_rank=rank, kernel_dimension=len(basis), saturated_basis_height=1, shifted_rank=shift_rank, shifted_deficiency=P - 1, original_source=g, last_state=x, source_bits=g.bit_length(), primitive_polynomial=phi, proof='Monic division and the rank262 certificate prove every integer kernel polynomial is an integer multiple of Phi_263.')
    need(out == json.loads((Path(__file__).resolve().parent.parent / 'assets/qr_completion.json').read_text()), 'retained QR source and ranks')
    pass
    return out
