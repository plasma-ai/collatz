"""Native signs, native primes, all interleavings and clearing for graph forms."""
from checks import require
import circuit_paths
import json
import math
from fractions import Fraction as F
from pathlib import Path
from audit import source,ASSET
from residue_circuits import precision_graph,shortcut

HERE=circuit_paths.OUTPUT


def from_bits(bits,mu,c):
    A=len(bits);K=sum(bits);S=0
    for j,b in enumerate(bits):
        if b:S=mu*S+c*(1<<j)
    D=(1<<A)-mu**K
    if D<0:S,D=-S,-D
    ns=[];n=S
    for b in bits:
        ns.append(n)
        n=((mu*n+c*D) if b else n)//2
    require(n == S, 'native_circuits.py: n == S')
    q=D//math.gcd(D,S)
    xs=[q*n//D for n in ns]
    require(all((q * n % D == 0 for n in ns)), 'native_circuits.py: all((q * n % D == 0 for n in ns))')
    return xs,q*c


def norm(n,p):
    require(n, 'native_circuits.py: n')
    n=abs(n)
    for pp in [2,p]:
        while n%pp==0:n//=pp
    return n


def test(name,bits,mu,c):
    xs,forcing=from_bits(bits,mu,c)
    zeros=nonzero=0;minimum=None
    for h,t in [(2,1),(4,2),(6,3)]:
        M=(1<<h)*mu**t
        edges,extra,pot,cycle,verts=precision_graph(xs,1,h,t,prime=mu)
        for u,v,i in extra:
            val=xs[i]+pot[u]-pot[v]
            coeff=cycle(u,v,i)
            require(sum((sign * xs[j] for j, sign in coeff)) == val, 'native_circuits.py: sum((sign * xs[j] for j, sign in coeff)) == val')
            require(val % M == 0, 'native_circuits.py: val % M == 0')
            if val==0:zeros+=1;continue
            nv=norm(val,mu)
            require(nv >= 1, 'native_circuits.py: nv >= 1')
            nonzero+=1;minimum=nv if minimum is None else min(minimum,nv)
    return {'name':name,'mu':mu,'forcing':forcing,'zeros':zeros,'nonzero':nonzero,'minimum_native_norm':minimum}


def main():
    data=json.loads(ASSET.read_text())
    out=[]
    for name,w,mu,c in data['sources']:
        if len(w)<=10:out.append(test(name,shortcut(w),mu,c))
    for j,b in enumerate(data['controls']['short_interleaved_words']):
        out.append(test('interleaving '+str(j+1),list(map(int,b)),3,1))
    r=data['controls']['high_control']
    out.append(test('native offset 5077565',list(map(int,r['word'])),3,r['c']))
    require(len(out) == 31, 'native_circuits.py: len(out) == 31')
    (HERE/'native_circuits.json').write_text(json.dumps(out,indent=2))
    print('PASS',len(out),'native or literal-cleared sources;',sum(r['nonzero'] for r in out),'nonzero circuits;',sum(r['zeros'] for r in out),'zeros retained')


if __name__=='__main__':
    main()
