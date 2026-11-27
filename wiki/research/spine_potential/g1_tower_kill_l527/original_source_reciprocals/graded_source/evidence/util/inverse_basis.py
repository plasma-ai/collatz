"""Test a cheap literal inverse basis without dropping the high contact rows."""
import json
from pathlib import Path
from flint import fmpz_mat

HERE = Path(__file__).resolve().parent.parent / 'output'
HERE.mkdir(exist_ok=True)
CHECKS = 0


def need(ok,why):
    global CHECKS
    CHECKS += 1
    if not ok:
        raise ArithmeticError(why)


def conv(a,b,L):
    out=[0]*L
    for i,x in enumerate(a[:L]):
        if x:
            for k,y in enumerate(b[:L-i]):
                out[i+k]+=x*y
    return out


def run(n):
    N=7*n//3
    c=[0]*N
    s=i=0
    while s<N:
        c[s]=2**i
        s+=5+i+((i+1).bit_count()%2)
        i+=1
    inv=[1]+[0]*(N-1)
    for k in range(1,N):
        inv[k]=-sum(c[a]*inv[k-a] for a in range(1,k+1))
    need(conv(c,inv,N)==[1]+[0]*(N-1),'complete inverse recurrence')
    powers=[[1]+[0]*(N-1)]
    ips=[[1]+[0]*(N-1)]
    for j in range(1,5):
        powers.append(conv(powers[-1],c,N))
        ips.append(conv(ips[-1],inv,N))
        need(conv(powers[-1],ips[-1],N)==[1]+[0]*(N-1),'power inverse identity')
        for k in range(N):
            need(abs(ips[j][k])**6 <= 2**(6*j)*6**k,'exact integer consequence of the Cauchy inverse bound')
            need(2**(6*j)*abs(powers[j][k])**6 <= 3**(6*j)*6**k,'exact integer consequence of the forward bound')
        for shift in range(n-1):
            q=[0]*shift+ips[j][:n-1-shift]
            result=conv(q,powers[j],n-1)
            need(result==[int(k==shift) for k in range(n-1)],'full shifted inverse basis is integral and unit triangular')
    residuals=[conv(ips[j][:n-1],powers[j],N) for j in range(1,5)]
    rows=[[residuals[j][k] for j in range(4)] for k in range(n,N)]
    rank=fmpz_mat(rows).rank()
    record=dict(n=n,N=N,unshifted_four_family_rank=rank,
                first_failures=[next((k for k in range(n,N) if r[k]),None) for r in residuals],
                heads=[r[n-1] for r in residuals])
    print(json.dumps(record),flush=True)
    return record


if __name__=='__main__':
    rows=[run(n) for n in (12,16,24,48,96)]
    data=dict(checks=CHECKS,rows=rows)
    (HERE/'inverse_basis.json').write_text(json.dumps(data,indent=2)+'\n')
    print('PASS',CHECKS)
