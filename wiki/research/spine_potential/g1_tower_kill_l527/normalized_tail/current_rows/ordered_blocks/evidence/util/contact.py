"""Signed root, transverse and shear payments for each retained contact row."""
from fractions import Fraction as F
import json
from flint import fmpq_mat
from common import k, check, fq, scalar, qf, qm, OUTPUT
import sources as d
import sources as met

def metric(C, T, Y):
    H = T.transpose() * C * T
    if H.det() == 0:
        return None
    Q = H.inv()
    root = fmpq_mat([[1, -Y]])
    ell2 = scalar(root * Q * root.transpose())
    detQ = fq(Q.det())
    return Q, ell2, detQ, detQ / ell2


def audit(word, Y, a, eta, n, name):
    f, J, _ = k.c.source_data(word, 2*n+2, eta)
    weights = [2**(n-m) * a**m for m in range(n+1)]
    sums = []
    s = F(0)
    for m in range(n+1):
        s += F(f[m] * 2**m, a**m)
        sums.append(s)
    T = qm([[1, s] for s in sums])
    C = fmpq_mat([[int(i == j) for j in range(n+1)] for i in range(n+1)])
    root = fmpq_mat([[1, -Y]])
    unit_value = fmpq_mat([[0, 1]])
    initial = metric(C, T, Y)
    if initial is None:
        return dict(name=name, n=n, rank=1, rows=[])
    Q, ell2, detQ, gamma2 = initial
    initial_ratio = ell2/gamma2
    product = F(1)
    rows = []
    for j in range(1, n):
        h = qm([[F(f[m+j], weights[m])] for m in range(n+1)])
        Ch = C*h
        h2 = scalar(h.transpose()*Ch)
        N = n+j+1
        if not h2:
            rows.append(dict(j=j, N=N, kind='redundant'))
            continue
        t = T.transpose()*Ch
        parallel = scalar(t.transpose()*Q*t)
        delta = h2-parallel
        check(delta >= 0, 'free-row energy nonnegative')
        Cnew = C-Ch*Ch.transpose()/qf(h2)
        fresh = metric(Cnew, T, Y)
        if not delta:
            check(fresh is None, 'zero free energy loses real image rank')
            rows.append(dict(j=j, N=N, kind='rank_drop'))
            break
        check(fresh is not None, 'positive free energy preserves rank two')
        newQ, newell2, newdetQ, newgamma2 = fresh
        b = Q*t
        p = scalar(root*b)
        q = scalar(unit_value*b)
        theta = scalar(root*Q*unit_value.transpose())/ell2
        R = p**2/(delta*ell2)
        transverse = parallel/delta-R
        check(transverse == (q-theta*p)**2/(delta*gamma2), 'transverse signed channel')
        check(R >= 0 and transverse >= 0, 'nonnegative split')
        check(newQ == Q + b*b.transpose()/qf(delta), 'Schur metric update')
        check(newell2 == ell2*(1+R), 'root update')
        check(newdetQ == detQ*(1+R+transverse), 'area update')
        check(newgamma2 == gamma2*(1+R+transverse)/(1+R), 'transverse update')
        theta_new = scalar(root*newQ*unit_value.transpose())/newell2
        shift = p*(q-theta*p)/(delta*ell2+p*p)
        check(theta_new == theta+shift, 'signed shear update')
        factor = (1+R)**2/(1+R+transverse)
        check(newell2/newgamma2 == ell2/gamma2*factor, 'signed ratio update')
        product *= factor
        check(newell2/newgamma2 == initial_ratio*product, 'signed product telescopes')
        if n <= 16 or j in (1, n//2, n-1):
            snap = k.snapshot(f, J, n, N, list(range(n+1)), a, Y)
            check(snap['image_rank'] == 2 and snap['Q'] == newQ,
                  'independent complete kernel metric')
        # Sum the actual valuations; no real-envelope substitution.
        g = J[j]-J[j-1]
        Wprev = F(a,2)**(j-1)*(Y+sum(F(f[i]*2**i,a**i) for i in range(j)))
        G = F(a,2)*Wprev-eta*2**J[j-1]
        is_actual_gap = (k.v2(G) == J[j])
        rows.append(dict(j=j,N=N,M=N+J[j],gap=g,actual_gap=is_actual_gap,
                         R=str(R),B=str(transverse),factor=str(factor),
                         theta=str(theta_new),theta_shift=str(shift),
                         log_factor=k.c.bitlog(factor),
                         root_bits=k.c.bitlog(newell2)/2,
                         transverse_bits=k.c.bitlog(newgamma2)/2,
                         determinant_bits=k.c.bitlog(newdetQ)/2))
        C,Q,ell2,detQ,gamma2 = Cnew,newQ,newell2,newdetQ,newgamma2
    done = [r for r in rows if 'factor' in r]
    return dict(name=name,Y=Y,a=a,eta=eta,n=n,rank=2,
                completed=len(done),
                positive=sum(F(r['factor']) > 1 for r in done),
                negative=sum(F(r['factor']) < 1 for r in done),
                initial_ratio=str(initial_ratio),product=str(product),
                block_log_factor=k.c.bitlog(product),
                ending=rows[-1]['kind'] if rows and 'kind' in rows[-1] else 'rank_two',
                rows=rows)


def run():
    cases = []
    for seed,a,eta in ((27,3,1),(97,3,1),(77031,3,1),(17,3,-1),(7,5,1)):
        word=d.actual(seed,2400,a,eta)
        for n in (8,12,24):
            cases.append((word,(a-2)*seed+eta,a,eta,n,f'actual_{seed}_{a}_{eta}'))
    for depth in (8,12,16):
        seed=2**depth-1
        word=d.actual(seed,2400,3,1)
        cases.append((word,seed+1,3,1,depth+4,f'actual_depth_{depth}'))
    for n in (12,24,40):
        cases.append((met.p9(2200),8,3,1,n,'P9'))
        cases.append((met.bounded(2200,'thue'),8,3,1,n,'bounded_thue'))
    output=[]
    path=OUTPUT/'contact.jsonl'
    with path.open('w') as out:
        for args in cases:
            result=audit(*args)
            out.write(json.dumps(result)+'\n')
            out.flush()
            output.append(result)
            print({kk:result[kk] for kk in ('name','n','rank','completed','positive','negative','block_log_factor','ending') if kk in result},flush=True)
    check(len(output) == 24 and sum(r.get('completed',0) for r in output) == 356,
          'complete declared contact-update coverage')
    deep=next(r for r in output if r['name']=='actual_depth_12')
    product=F(1)
    for row in deep['rows'][:12]:
        check(row['actual_gap'], 'deep-block gap comes from the actual bank')
        product*=F(row['factor'])
    check(F(1,8)<product<F(1,6), 'complete deep-block ratio decreases strictly')
    check([row['gap'] for row in deep['rows'][:12]] == [0]*11+[4], 'entire depth-twelve block retained')
    print('total cases',len(output),'exact nonredundant rank-two updates',
          sum(r.get('completed',0) for r in output),flush=True)
