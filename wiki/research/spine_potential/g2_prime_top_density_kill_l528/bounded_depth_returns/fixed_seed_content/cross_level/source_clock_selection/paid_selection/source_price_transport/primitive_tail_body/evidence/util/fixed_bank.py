"""A fixed early bank pays every later eligible output at a source constant.

The norm and quality comparisons are exact. This supplies no new good row
and no local price acquisition bound. All prefix costs remain in the matrix.
"""
from fractions import Fraction as F
from math import gcd, lcm
from pathlib import Path
import json

from body_arithmetic import need, orbit, v


def det(M):
    return (M[0][0]*(M[1][1]*M[2][2]-M[1][2]*M[2][1])
            -M[0][1]*(M[1][0]*M[2][2]-M[1][2]*M[2][0])
            +M[0][2]*(M[1][0]*M[2][1]-M[1][1]*M[2][0]))


def inverse_apply(M, target):
    D = det(M)
    need(D != 0, 'literal independent early bank')
    result = []
    for j in range(3):
        mat = [r[:] for r in M]
        for i in range(3):
            mat[i][j] = target[i]
        result.append(F(det(mat), D))
    return result


def bank(z, p=3, anchor=0):
    ys, aa, ee, _ = orbit(z, p, anchor+1)
    need(ys[anchor] % 2 == 0, 'positive depth anchor')
    M0 = anchor+v(ys[anchor], 2)
    U = M0+1
    ys, aa, ee, _ = orbit(z, p, U+1)
    inds = (M0-1, M0, U)
    mat = [[2**i*ys[i] for i in inds], [aa[i+1] for i in inds],
           [2**(i+1)*ys[i+1] for i in inds]]
    ra = inverse_apply(mat, (0, 1, z))
    rb = inverse_apply(mat, (0, 0, 1))
    weights = [aa[i+1]+ee[i+1] for i in inds]
    Kc = max(sum(w*abs(x) for w, x in zip(weights, ra)),
             sum(w*abs(x) for w, x in zip(weights, rb)))
    Ke = weights[-1]*max(sum(map(abs, ra)), sum(map(abs, rb)))
    need(F(1) <= Kc <= Ke, 'source-dependent norm constants')
    return {'z': z, 'p': p, 'M0': M0, 'support': inds, 'ra': ra, 'rb': rb,
            'weights': weights, 'K_column': Kc, 'K_endpoint': Ke,
            'matrix': mat, 'prefix_a': aa, 'prefix_E': ee}


def pay(bk, A, B):
    z = bk['z']
    V = A*z+B
    need(A > 0 and A % 2 and gcd(A, B) == 1 and V != 0
         and v(V, 2) >= bk['M0'], 'old-bank eligibility')
    sol = [ra*A+rb*B for ra, rb in zip(bk['ra'], bk['rb'])]
    sigma = lcm(*(x.denominator for x in sol))
    cs = [int(x*sigma) for x in sol]
    need(sigma % 2 and gcd(*cs) == 1 and sum(cs) % 2, 'full odd scalar and row')
    inds = bk['support']
    aa, ee = bk['prefix_a'], bk['prefix_E']
    output = (sum(c*aa[i+1] for c, i in zip(cs, inds)),
              sum(c*ee[i+1] for c, i in zip(cs, inds)))
    need(output == (sigma*A, sigma*B) and gcd(*output) == sigma, 'full output content')
    need(sum(c*x for c, x in zip(cs, bk['matrix'][0])) == 0, 'literal source zero')
    need(cs[-1] != 0, 'odd eligible output retains full endpoint')
    Jc = sum(w*abs(c) for w, c in zip(bk['weights'], sol))
    Je = bk['weights'][-1]*sum(map(abs, sol))
    N = A+abs(B)
    need(N <= Jc <= Je <= bk['K_endpoint']*N, 'complete endpoint norm equivalence')
    need(Jc <= bk['K_column']*N, 'complete column norm equivalence')
    Q, Qc, Qe = F(2**v(V, 2), N), F(2**v(V, 2), Jc), F(2**v(V, 2), Je)
    need(Q/bk['K_endpoint'] <= Qe <= Qc <= Q, 'fully paid quality threshold')
    return {'A': A, 'B': B, 'row': cs, 'scalar': sigma, 'row_content': gcd(*cs),
            'output_content': gcd(*output), 'endpoint': inds[-1],
            'J_column': str(Jc), 'J_endpoint': str(Je), 'original_Q': str(Q),
            'paid_Q': str(Qe), 'J_endpoint_over_original_norm': str(Je/N)}


def main():
    here = Path(__file__).resolve().parent.parent/'output'
    banks, checks = {}, []
    cells = json.loads((here/'cell_dynamics.json').read_text())
    for item in cells['renewals']:
        z, p = (item['p']-2)*item['x']+1, item['p']
        key = (z, p)
        bk = banks.setdefault(key, bank(z, p))
        ys, aa, ee, _ = orbit(z, p, item['cut'])
        t, Y = item['cut'], ys[-1]
        for row in item['selected']:
            A, B = row['A'], row['B']
            paid = pay(bk, A, B)
            need(paid['J_endpoint'] == row['paid']['J_endpoint'], 'retained exact cost replay')
            al, be = row['local']
            h = gcd(2**t*A, aa[t]*B-A*ee[t])
            G = gcd(aa[t]*al, ee[t]*al+2**t*be)
            need(h*G == 2**t*aa[t], 'full pullback and pushforward contents')
            C, rho = F(ee[t], aa[t]), F(2**t, aa[t])
            normalized = F(2**t, h)*F(paid['J_endpoint'])
            targetnorm = al+abs(C*al+rho*be)
            need(normalized <= bk['K_endpoint']*targetnorm
                 <= bk['K_endpoint']*(1+C+rho)*max(al, abs(be)),
                 'complete transformed endpoint cost without dropping prefix')
            paid.update({'cut': t, 'p': p, 'z': z, 'local_price': row['price'],
                         'normalized_endpoint_price': str(normalized),
                         'normalized_bound': str(bk['K_endpoint']*(1+C+rho)*row['price'])})
            checks.append(paid)
    renewals = json.loads((here/'departure_selection.json').read_text())
    for item in renewals:
        z = item['source_z']
        bk = banks.setdefault((z, 3), bank(z))
        for row in item['first_box_pair_after_prefix']['rows']:
            paid = pay(bk, row['A'], row['B'])
            need(paid['J_endpoint'] == row['paid']['J_endpoint'], 'large native departure replay')
            paid.update({'z': z, 'p': 3, 'cut': item['first_box_pair_after_prefix']['t']})
            checks.append(paid)
    # The operator norm covers every primitive original, not only chosen optimizers.
    small_count = 0
    for z, p in ((28, 3), (32, 3), (704, 3), (22, 5), (61356, 3), (-4, 3), (-16, 3)):
        bk = banks.setdefault((z, p), bank(z, p))
        for A in range(1, 64, 2):
            for B in range(-160, 161):
                V = A*z+B
                if V and gcd(A, B) == 1 and v(V, 2) >= bk['M0']:
                    pay(bk, A, B)
                    small_count += 1
    reports = [{'z': z, 'p': p, 'support': bk['support'],
                'coefficient_A': list(map(str, bk['ra'])),
                'coefficient_B': list(map(str, bk['rb'])),
                'full_endpoint_weight': bk['weights'][-1],
                'K_column': str(bk['K_column']), 'K_endpoint': str(bk['K_endpoint'])}
               for (z, p), bk in banks.items()]
    print(json.dumps({'banks': reports, 'selected_checks': checks,
                      'small_originals_checked': small_count,
                      'shifted_geometry_factor': 196}, indent=2))


if __name__ == '__main__':
    main()
