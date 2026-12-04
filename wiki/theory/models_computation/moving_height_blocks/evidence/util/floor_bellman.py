"""Native tests of the internal-floor Bellman operator and deep-valley family."""
from pathlib import Path

OUT = Path(__file__).resolve().parents[1]/'output'/'construction'
import json
from .floor_windows import chain, cover_cell, require, panel

HERE=OUT


def step(n,d,c):
    K=n.bit_length()
    minimum=n
    A=0
    while A<K and n!=1:
        minimum=min(minimum,n)
        v=d*n+c
        a=(v&-v).bit_length()-1
        n=v>>a
        A+=a
    return n,minimum


def comparison(bound=1024,J=16):
    checks=[]
    for d,c in ((3,1),(3,-1),(5,1)):
        for R in (1,2,4,16):
            full={x:x for x in range(3,bound,2)}
            compressed={x:x for x in full}
            sizes=[]
            for j in range(1,J+1):
                new_full={}
                expected={}
                for x,n in full.items():
                    z,m=step(n,d,c)
                    if z>=x and R*m>=x:
                        new_full[x]=z
                        expected[z]=min(expected.get(z,x),x)
                actual={}
                for n,label in compressed.items():
                    z,m=step(n,d,c)
                    if z>=label and R*m>=label:
                        actual[z]=min(actual.get(z,label),label)
                require(actual==expected,(d,c,R,j))
                full,compressed=new_full,actual
                sizes.append([len(full),len(compressed)])
            checks.append(dict(d=d,c=c,R=R,original_bound=bound,
                               sizes=sizes,final_labels=sorted(set(compressed.values()))))
    return checks


def families():
    rows=[]
    for s in range(1,65):
        m=(1<<(4*s+1))-1
        x=((1<<(2*s))*m-1)//3
        require(3*x+1==(1<<(2*s))*m,'family native first valuation')
        r=chain(x,1)[0]
        require(x.bit_length()==6*s,'family bit length')
        require(r['A']==6*s and r['T']==4*s+1,'family exact clock')
        require(r['n']==2*3**(4*s)-1>x,'family unpaid endpoint')
        require(r['minimum']==m<x,'family internal minimum')
        require(r['R']==-(-x//m),'family integer floor factor')
        rows.append(dict(s=s,x=x,z=r['n'],minimum=m,R=r['R'],T=r['T'],A=r['A']))
    return rows


def main():
    source=panel()
    covers=0
    for item in source:
        if item['d']!=3 or item['c']!=1:
            continue
        x=item['x']
        for r in item['rows']:
            if r['n']<x:
                continue
            require(r['R']<=16,'retained-original floor region')
            h=x.bit_length()-1
            if 16*r['T']<3*(1<<h):
                lo,hi=cover_cell(r['n'],h,r['T'],r['A'],16)
                require(lo<=x<=hi,'retained-original interval')
                covers+=1
    require(covers==189,'exact retained-original cover domain')
    result=dict(comparison=comparison(),families=families(),original_cover_checks=covers)
    (OUT/'floor_bellman.json').write_text(json.dumps(result,indent=2)+'\n')
    for r in result['comparison']:
        print('map',r['d'],r['c'],'R',r['R'],'final',r['sizes'][-1],
              'cycle_labels',[x for x in (5,13,17,27) if x in r['final_labels']])
    print('families',len(result['families']),'cover checks',covers,
          'first R>16',next(r for r in result['families'] if r['R']>16))
