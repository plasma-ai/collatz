"""Finite ordered-word comparisons; costs are those of displayed rational lifts."""
from fractions import Fraction as F
import json
import time
from flint import fmpq_mat
from common import k, check, OUTPUT
from sources import p9, bounded, active
from words import critical_entropic
OUT=OUTPUT/'comparisons.jsonl'

def row(label, word, n, N, a, eta, Y):
    started = time.monotonic()
    f, J, _ = k.c.source_data(word, N+1, eta)
    # Retain and check every ordered coefficient, rather than just its sum.
    running = 1
    for j in range(N+1):
        running += eta*f[j]
        check(running == 2**J[j], 'every ordinal pure-power prefix')
    z = k.snapshot(f, J, n, N, list(range(n+1)), a, Y)
    result = dict(label=label, n=n, N=N, a=a, eta=eta, Y=str(Y),
                  image_rank=z['image_rank'], kernel_rank=z['kernel'])
    if z['image_rank'] != 2:
        result['seconds'] = time.monotonic()-started
        return result
    e = z['M']
    rho = k.c.Q.bank_residue(word, e, a, eta)
    mod = 2**e
    form = k.mat_list(z['Q'])
    for u,v in ((z['a2'], z['b2']), (0,z['c2'])):
        check((u*rho+v)%mod == 0, 'complete old image inclusion')
    price = z['price']
    root = [1, -Y]
    root2 = k.c.Q.quadratic(root, root, form)
    detQ = F(form[0][0]*form[1][1]-form[0][1]**2)
    transverse2 = detQ/root2
    # This is the real norm of a value-one direction orthogonal to the root.
    result.update(e=e, mismatch=k.v2(F(rho-Y)) if rho != Y else None,
                  log_price=k.c.bitlog(price), root_log=k.c.bitlog(root2)/2,
                  transverse_unit_log=k.c.bitlog(transverse2)/2,
                  root_over_transverse_log=k.c.bitlog(root2/transverse2)/2,
                  root_transverse_ratio_sq=str(root2/transverse2),
                  old_index_bits=k.v2(z['a2']*z['c2']))
    for name,basis in [('old', [[z['a2'],z['b2']],[0,z['c2']]]),
                       ('direct', [[1,-rho],[0,mod]])]:
        w,red = active(basis,form,Y)
        q2 = k.c.Q.quadratic(w,w,form)
        lift = fmpq_mat([w])*z['Q']*z['R'].transpose()*fmpq_mat(z['K'])
        check(lift*fmpq_mat(z['T']) == fmpq_mat([w]), 'full rational coefficient lift')
        weights=[2**(n-m)*a**m for m in range(n+1)]
        D=sum(abs(k.c.Q.fq(lift[0,j]))*weights[j] for j in range(n+1))
        check(abs(Y*w[0]+w[1]) <= D*price, 'paid full source bound')
        if (Y-rho)%mod == 0:
            check(D*price >= mod, 'actual bank integer ceiling')
        result[name] = dict(mu_log=k.c.bitlog(q2)/2,
                            l1_margin=e-k.c.bitlog(D*price),
                            root_first=Y*red[0][0]+red[0][1] == 0)
    result['seconds'] = time.monotonic()-started
    return result


def run():
    # Small checks first; normal/short-contact cuts of modest exact matrices.
    words = [
        ('periodic2', [1,1,0]*1400, 3,1,8),
        ('periodic3', [1,1,1,0]*1100, 3,1,8),
        ('p9',p9(4400),3,1,8),
        ('bounded_thue',bounded(4400,'thue'),3,1,8),
        ('bounded_lcg',bounded(4400,'lcg'),3,1,8),
        ('critical11',critical_entropic(4400,11)[0],3,1,2**89),
        ('actual27',k.c.Q.word_integer(27,4400,3,1),3,1,28),
        ('actual7_five',k.c.Q.word_integer(7,4400,5,1),5,1,22),
        ('actual17_signed',k.c.Q.word_integer(17,4400,3,-1),3,-1,16),
    ]
    count, rank_two = 0, 0
    with OUT.open('w') as file:
        for n in (12,24,48,80,120):
            for label,word,a,eta,Y in words:
                if n>48 and (label.startswith('actual') or label.startswith('periodic')):
                    continue
                for N in sorted(set((8*n//5,2*n))):
                    result=row(label,word,n,N,a,eta,Y)
                    file.write(json.dumps(result)+'\n')
                    file.flush()
                    count += 1
                    rank_two += result['image_rank'] == 2
                    print({key: result[key] for key in ('label', 'n', 'N', 'image_rank')}, flush=True)
    check((count, rank_two) == (70, 48), 'complete declared finite comparison and rank coverage')
