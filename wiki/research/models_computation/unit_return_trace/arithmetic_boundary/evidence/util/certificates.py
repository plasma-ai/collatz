"""Check retained rational dependencies without replaying linear programming."""
from fractions import Fraction as F
from pathlib import Path
from math import comb
import json
import sympy as sp
from checks import require

ASSETS = Path(__file__).resolve().parents[1] / 'assets'

def succ(n):
    y = 3*n+1
    return y // (y & -y)

def vectors(H, M, d, band=False):
    domain = [n for n in range(3,H+1,2) if n%3]
    keys = sorted({(n.bit_length(), n%M) if band else n%M for n in domain})
    ix = {k:i for i,k in enumerate(keys)}
    dimension = len(keys)*(d+1)
    scale = 1 << (d*(H.bit_length()-1))
    weights = {}
    for n in domain:
        key = (n.bit_length(), n%M) if band else n%M
        lo = 1 << (n.bit_length()-1)
        v = [0]*dimension
        for j in range(d+1):
            v[ix[key]*(d+1)+j] = (comb(d,j)*(n-lo)**j*(2*lo-n)**(d-j)*(scale//lo**d)
                                  if band else comb(d,j)*n**j*(H-n)**(d-j))
        weights[n] = v
    drift = {n:v.copy() for n,v in weights.items()}
    for n in domain:
        y = succ(n)
        if y in drift:
            drift[y] = [a-b for a,b in zip(drift[y],weights[n])]
    return weights, drift

def farkas(record, band=False):
    W,D = vectors(record['H'],record['mod'],record['degree'],band)
    sums = [F(0)]*len(next(iter(W.values())))
    total = F(0)
    for row in record['certificate']:
        weight = F(row['weight'])
        require(weight>=0, 'Farkas weights nonnegative')
        require(row['kind'] in ('weight','drift'), 'constraint type')
        v = (W if row['kind']=='weight' else D)[row['n']]
        sums = [a+weight*b for a,b in zip(sums,v)]
        total += weight
    require(total==1 and all(x==0 for x in sums), 'normalized exact Farkas dependence')
    require(len(record['certificate'])==record['support'], 'complete support')

def positive(record, band=False):
    W,D = vectors(record['H'],record['mod'],record['degree'],band)
    cs = [F(v) for v in record['coefficients']]
    # Band discovery uses n/lo Bernstein polynomials; vectors above use one common scale.
    require(len(cs)==len(next(iter(W.values()))), 'complete coefficient vector')
    require(all(sum(c*x for c,x in zip(cs,row))>0 for row in [*W.values(),*D.values()]),
            'every exact weight and incoming drift is positive')

def bits(n,width=None):
    bitstring=bin(n)[2:][::-1]
    pos=[i for i,b in enumerate(bitstring) if b=='1']
    trail=0
    while trail<len(bitstring) and bitstring[trail]=='1':trail+=1
    result=[len(bitstring),len(pos),trail]
    if width is not None:
        padded='0'*(width-1)+bitstring+'0'*(width-1)
        counts=[0]*2**width
        for i in range(len(padded)-width+1): counts[int(padded[i:i+width],2)]+=1
        result += counts[1:]+[max(pos),sum(pos),sum(i*i for i in pos),
                            sum(abs(a-b) for j,a in enumerate(pos) for b in pos[:j])]
    return result

def factor(n):
    result={};p=3
    while p*p<=n:
        while n%p==0:result[p]=result.get(p,0)+1;n//=p
        p+=2
    if n>1:result[n]=result.get(n,0)+1
    return result

def features():
    data=json.loads((ASSETS/'feature_certificates.json').read_text())
    require([(r['H'],r['W']) for r in data['window']]==[(255,4),(255,6),(1023,8),(4095,8)], 'window input coverage')
    for r in data['window']:
        accum=None;total=0
        for label,weight in r['integer_weights'].items():
            n,y=map(int,label.split('->'))
            require(3<=n<=r['H'] and 3<=y<=r['H'] and succ(n)==y and weight>0,'genuine weighted internal edge')
            diff=[a-b for a,b in zip(bits(n,r['W']),bits(y,r['W']))]
            if accum is None:accum=[0]*len(diff)
            accum=[a+weight*b for a,b in zip(accum,diff)];total+=weight
        require(total>0 and all(v==0 for v in accum),'exact binary feature dependence')
        require(len(r['integer_weights'])==r['support'],'complete binary support')
    require(len(data['additive'])==4,'additive certificate coverage')
    for r in data['additive']:
        accum={};bitacc=[0]*3;total=0
        require(len(r['weights'])==r['support'],'complete additive support')
        for label,w in r['weights']:
            n,y=map(int,label.split('->'))
            require(w>0 and succ(n)==y and 3<=n<=r['H'] and 3<=y<=r['H'],'additive internal edge')
            for sign,v in ((1,n),(-1,y)):
                for p,e in factor(v).items():accum[p]=accum.get(p,0)+sign*w*e
            bitacc=[z+w*(a-b) for z,a,b in zip(bitacc,bits(n),bits(y))];total+=w
        require(total>0 and all(v==0 for v in accum.values()),'exact prime valuation dependence')
        require(not r['extra'] or all(v==0 for v in bitacc),'added three binary statistics')
    print('four binary and four additive certificates checked exactly')

def main():
    data=json.loads((ASSETS/'rational_certificates.json').read_text())
    require(len(data['polynomial'])==3 and len(data['band_positive'])==1 and len(data['weak'])==2,'rational input coverage')
    for row in data['polynomial']:
        (farkas if 'certificate' in row else positive)(row)
    farkas(data['band'],True)
    for row in data['band_positive']:positive(row,True)
    for row in data['weak']:
        W,_=vectors(row['H'],row['mod'],row['degree'])
        edges=[(n,succ(n)) for n in W if succ(n) in W]
        require(edges==[tuple(e) for e in row['edges']],'all internal edges included')
        A=[[a-b for a,b in zip(W[y],W[n])] for n,y in edges]
        ws=[F(v) for v in row['weights']]
        require(len(ws)==len(A) and min(ws)>0,'strictly positive dependence')
        require(all(sum(w*a[j] for w,a in zip(ws,A))==0 for j in range(len(A[0]))),'weak null identity')
        require(sp.Matrix(A).rank()==len(A[0])-1,'only constants in the kernel')
    # CRT construction from the rational rigidity proof.
    for M in (3,9,27,81):
        units=[r for r in range(M) if r%3]
        period=2*M//3
        require(len({pow(2,a,M) for a in range(period)})==period,'primitive powers of two')
        for r in units:
            for q in units:
                a0=next(a for a in range(1,period+1) if pow(2,a,M)*q%M==(3*r+1)%M)
                for a in (a0,a0+period):
                    modulus=2**(a+1)
                    target=((2**a-1)*pow(3,-1,modulus))%modulus
                    n=r+M*((target-r)*pow(M,-1,modulus)%modulus)+2*M*modulus
                    y=succ(n)
                    require(n%2 and n%M==r and y%M==q and 3*n+1==2**a*y,'CRT exact valuation edge')
    features()
    print('rational, band, rank, and 6560 CRT checks passed')

if __name__=='__main__':main()
