"""Whole-source parameter contacts, simple Hensel branches, positive lifts."""
from pathlib import Path

OUTPUT=Path(__file__).resolve().parents[1]/'output'
OUTPUT.mkdir(exist_ok=True)
from fractions import Fraction as F
from math import gcd,log2,isqrt
import os,json,time
import positive_hankel as h
from parameter_ideal import specialize
from parameter_content_tree import compose


def evalmod(cs,x,mod):
    v=0
    for c in reversed(cs):v=(v*x+c)%mod
    return v


def source_coefficients(record,precision):
    xi,terms=h.source(record['name'],precision);mod=1<<precision
    rows=[[int(x) for x in row] for row in record['coefficient_matrix']]
    cs=[evalmod([row[j] for row in rows],xi,mod) for j in range(record['N']+1)]
    return cs,terms


def branches(record,precision):
    cs,terms=source_coefficients(record,precision);n=record['N'];nodes=0;roots=[];leaves=[]
    todo=[(0,0,1,0,precision,cs),(1,0,1,0,precision,[cs[n-j]*2**j%(1<<precision) for j in range(n+1)])]
    while todo:
        chart,a,step,base,pr,ps=todo.pop();nodes+=1
        h.require(nodes<10000,'source-root tree is bounded')
        ps=[x%(1<<pr) for x in ps]
        h.require(any(ps),'source polynomial resolved at working precision')
        shift=min(h.v2(x) for x in ps if x);base+=shift;pr-=shift;ps=[x>>shift for x in ps]
        h.require(pr>100,'source Hensel chart retains exact precision margin')
        derivative=[j*ps[j] for j in range(1,n+1)]
        for r in (0,1):
            if evalmod(ps,r,2):
                leaves.append(dict(chart=chart,residue=str(a+step*r),modulus=str(2*step),V=base))
            elif evalmod(derivative,r,2):
                roots.append(dict(chart=chart,offset=str(a),step=str(step),base=base,local_residue=r,
                                  precision=pr,coefficients=list(map(str,ps))))
            else:
                todo.append((chart,a+step*r,2*step,base,pr,[x%(1<<pr) for x in compose(ps,r,2)]))
    # Check every constant-valuation leaf at two fresh rational representatives.
    mod=1<<precision
    for leaf in leaves:
        for k in (0,1):
            z=int(leaf['residue'])+k*int(leaf['modulus']);s,t=(1,z) if leaf['chart']==0 else (2*z,1)
            v=sum(cs[j]*pow(s,n-j,mod)*pow(t,j,mod) for j in range(n+1))%mod
            h.require(v!=0 and h.v2(v)==leaf['V'],'exact source valuation outside all Hensel root balls')
    result=dict(N=n,source_precision=precision,source_terms=terms,nodes=nodes,roots=roots,leaves=leaves)
    print(json.dumps(dict(N=n,nodes=nodes,roots=[{k:v for k,v in r.items() if k!='coefficients'} for r in roots],leaves=len(leaves))),flush=True)
    return result


def lift_root(root,bits):
    h.require(bits<root['precision']-2,'Hensel lift within certified source precision')
    cs=list(map(int,root['coefficients']));d=[j*cs[j] for j in range(1,len(cs))]
    x=root['local_residue'];known=1
    while known<bits:
        known=min(2*known,bits);mod=1<<known
        x=(x-evalmod(cs,x,mod)*pow(evalmod(d,x,mod),-1,mod))%mod
    h.require(evalmod(cs,x,1<<bits)==0,'whole-source simple Hensel root lift')
    return x


def gauss_basis(v,w):
    dot=lambda a,b:a[0]*b[0]+a[1]*b[1]
    while True:
        if dot(w,w)<dot(v,v):v,w=w,v
        q=F(dot(v,w),dot(v,v));k=(q.numerator+q.denominator//2)//q.denominator
        if k==0:return v,w
        w=(w[0]-k*v[0],w[1]-k*v[1])


def positive_lifts(root,bits):
    u=lift_root(root,bits);a=int(root['offset']);step=int(root['step'])
    z=(a+step*u)%(step*(1<<bits));mod=step*(1<<bits)
    # chart 0 is T=z*S (mod mod); chart 1 is S=2*z*T (mod 2*mod).
    residue=z if root['chart']==0 else 2*z
    modulus=mod if root['chart']==0 else 2*mod
    v,w=gauss_basis((1,residue),(0,modulus));pairs=set()
    for i in range(-10,11):
        for j in range(-10,11):
            s=i*v[0]+j*w[0];t=i*v[1]+j*w[1]
            if s>0 and t>0 and s%2==1 and gcd(s,t)==1:
                pairs.add((s,t) if root['chart']==0 else (t,s))
    # A positive primitive representative always exists; it need not be short.
    pairs.add((1,residue or modulus) if root['chart']==0 else (residue or modulus,1))
    for s,t in pairs:
        h.require((t-residue*s)%modulus==0 if root['chart']==0 else (s-residue*t)%modulus==0,
                  'positive rational direction lies in the exact root contact lattice')
    return sorted(pairs,key=lambda st:max(st))[:5]


def main():

    data=json.loads((OUTPUT/'parameter_ideal.json').read_text());records=[]
    for record in data['records']:
        n=record['N'];precision=2*max(int(x).bit_length() for row in record['coefficient_matrix'] for x in row)+4096
        r=branches(record,precision);r['tests']=[]
        for index,root in enumerate(r['roots']):
            for bits in (32,128,512):
                tests=[specialize(record,s,t) for s,t in positive_lifts(root,bits)]
                best=max(tests,key=lambda x:x['gain']);best['root_index']=index;best['local_contact_bits']=bits
                best['directions_tested']=len(tests);r['tests'].append(best)
                print(json.dumps(dict(N=n,**{k:v for k,v in best.items() if k not in ('polynomial','S','T')})),flush=True)
        records.append(r)
        (OUTPUT/(Path(__file__).stem+'.json')).write_text(json.dumps(dict(checks=h.CHECKS,records=records),indent=2)+'\n')
    print('PASS',h.CHECKS,'source-root and positive contact lattice checks',flush=True)

if __name__=='__main__':main()
