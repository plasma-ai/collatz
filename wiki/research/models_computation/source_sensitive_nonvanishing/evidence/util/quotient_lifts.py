"""Fixed-original test of a weighted nonzero direction after light mass fails.

Candidate Q64: on unbounded normal indices of a hypothetical infinite
positive source, a constant-window vector with nonzero actual source value
has weighted height <=64^L. This gives qualitative GE exclusion, not T1's
finite quantitative clock floor. Exact row restriction is measured too.
"""
from checks import require

from fractions import Fraction as F
import math
import random
import time

from flint import fmpz_mat
from carries import source

p,q,R=243,128,115


def weighted(c):
    return sum((abs(x)*F(p,q)**i for i,x in enumerate(c)),F(0))


def kernel(word,T,L):
    n=T+1
    columns=[[word[i+j]-word[i] for j in range(1,L)] for i in range(n)]
    weights=[max(1,(128*p**i+q**i)//(2*q**i)) for i in range(n)]
    K=2**(8*L+48)
    rows=[]
    for i in range(n):
        row=[0]*n+[K*c for c in columns[i]]
        row[i]=weights[i]
        rows.append(row)
    reduced=fmpz_mat(rows).lll()
    basis=[]
    for i in range(n):
        v=[int(reduced[i,j]) for j in range(reduced.ncols())]
        if any(v[n:]):
            continue
        require(all((v[j] % weights[j] == 0 for j in range(n))), 'quotient_lifts: all((v[j] % weights[j] == 0 for j in range(n)))')
        c=[v[j]//weights[j] for j in range(n)]
        require(all((sum((c[i] * columns[i][j] for i in range(n))) == 0 for j in range(L - 1))), 'quotient_lifts: all((sum((c[i] * columns[i][j] for i in range(n))) == 0 for j in range(L - 1)))')
        basis.append(c)
    rank=fmpz_mat(columns).rank()
    require(len(basis) == n - rank and fmpz_mat(basis).rank() == n - rank, 'quotient_lifts: len(basis) == n - rank and fmpz_mat(basis).rank() == n - rank')
    return basis


def original_form(c,word,ys,t0,L):
    T=len(c)-1
    Neval=sum(c[i]*(ys[i]+word[i]) for i in range(T+1))
    require(Neval and Neval % q ** L == 0, 'quotient_lifts: Neval and Neval % q ** L == 0')
    t=sum(c[i]*word[i] for i in range(T+1))
    deposits=[q**i*ys[i]-p**i*ys[0] for i in range(T+1)]
    Ay=sum(c[i]*p**i*q**(T-i) for i in range(T+1))
    By=sum(c[i]*deposits[i]*q**(T-i) for i in range(T+1))+t*q**T
    require(Ay * ys[0] + By == q ** T * Neval, 'quotient_lifts: Ay * ys[0] + By == q ** T * Neval')
    n=36*t0-5
    A,B=115*Ay,251*Ay+36*By
    require(A * n + B == 36 * q ** T * Neval, 'quotient_lifts: A * n + B == 36 * q ** T * Neval')
    g=math.gcd(A,B)
    A,B=A//g,B//g
    value=A*n+B
    K=7*(T+L)+2-((g&-g).bit_length()-1)
    require(value and value % 2 ** K == 0 and (math.gcd(A, B) == 1), 'quotient_lifts: value and value % 2 ** K == 0 and (math.gcd(A, B) == 1)')
    h=weighted(c)
    require(abs(Neval) <= (ys[0] + 1) * h, 'quotient_lifts: abs(Neval) <= (ys[0] + 1) * h')
    return dict(value_nonzero=True,content=str(g),precision=K,
                evaluated_value_bits=abs(value).bit_length(),
                below_precision=abs(value)<2**K,
                source_price_bound_pass=F(q**L)<=F(ys[0]+1)*h)


def one(word,name):
    t0,ys,root,history=source(word)
    rows=[]
    for L in (4,6,8,12,16,24,32,40):
        if 3*L>len(word):
            continue
        T=2*L
        begin=time.monotonic()
        basis=kernel(word,T,L)
        source_values=[sum(c[i]*(ys[i]+word[i]) for i in range(T+1)) for c in basis]
        candidates=[(weighted(c),c,N) for c,N in zip(basis,source_values) if N]
        D=int(fmpz_mat([[word[i+j] for j in range(L+1)] for i in range(L+1)]).det())
        require(not D or candidates, 'quotient_lifts: not D or candidates')
        shortmatrix=fmpz_mat([[word[i+j]-word[i] for i in range(L)] for j in range(1,L)])
        narrow=None
        if shortmatrix.rank()==L-1:
            ns,nullity=shortmatrix.nullspace()
            require(nullity == 1, 'quotient_lifts: nullity == 1')
            c=[int(ns[i,0]) for i in range(L)]
            g=math.gcd(*c)
            c=[x//g for x in c]
            N=sum(c[i]*(ys[i]+word[i]) for i in range(L))
            require(N % q ** L == 0, 'quotient_lifts: N % q ** L == 0')
            narrow=dict(primitive_l1=sum(map(abs,c)),
                        diagnostic_log2_weighted=math.log2(float(weighted(c))),
                        source_nonzero=N!=0)
        row=dict(L=L,T=T,kernel_rank=len(basis),normal_epsilon=D!=0,
                 zero_basis_directions=source_values.count(0),
                 nonzero_basis_directions=len(candidates),narrow=narrow)
        if candidates:
            h,c,N=min(candidates,key=lambda triple:triple[0])
            row.update(Q64_first_test=h<=64**L,
                       diagnostic_log2_weighted=math.log2(float(h)),
                       signed_mass=max(sum(x for x in c if x>0),-sum(x for x in c if x<0)),
                       c=c,original=original_form(c,word,ys,t0,L))
        row['seconds']=round(time.monotonic()-begin,3)
        rows.append(row)
        print(name,{k:v for k,v in row.items() if k not in ('c','narrow','original')},flush=True)
    return dict(name=name,word=''.join(map(str,word)),source_t0=str(t0),
                source_y0=str(ys[0]),inverse_root=str(root),older_digits=history,
                B=len(word),source_bits=ys[0].bit_length(),rows=rows)


def main():
    B=144
    rng=random.Random(10903)
    words=[('random',[rng.randrange(2) for _ in range(B)]),
           ('thue',[i.bit_count()%2 for i in range(B)])]
    period=[rng.randrange(2) for _ in range(31)]
    w=[period[i%31] for i in range(B)]
    w[95]^=1
    words.append(('period31_defect95',w))
    words.append(('L4292',[int(c) for c in '111100000010110001']))
    out=[one(w,name) for name,w in words]
    rows = [row for sample in out for row in sample['rows']]
    require(len(rows) == 26 and sum(row['normal_epsilon'] for row in rows) == 22,
            'four fixed originals cover 26 windows, 22 normal')
    require(all(row.get('Q64_first_test') for row in rows),
            'every retained finite window has the stated Q64 witness')
    require(all(not row['original']['below_precision'] for row in rows),
            'complete original prices do not give a useful finite form')
    require(out[-1]['source_t0'] == '389961010600340513669297705657816',
            'the L4292 tests retain its actual original source')
    return out
