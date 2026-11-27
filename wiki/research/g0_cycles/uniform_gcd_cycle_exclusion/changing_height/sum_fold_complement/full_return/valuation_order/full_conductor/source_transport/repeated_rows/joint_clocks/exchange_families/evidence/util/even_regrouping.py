"""Check the mean-exchange reduction on nonprimitive equal sum blocks."""
from paths import ASSETS, write_result
from pathlib import Path
from fractions import Fraction as F
from math import lcm
import sys
import json

sys.path.insert(0,str(Path(__file__).resolve().parent))
from first_tests import JC, need, v2
sys.path.insert(0,str(JC/'util'))
from mean_denominator import inspect
from exact_clock_spacings import inspect as clocks
from relocation import rotated_build
from paired import period


def one(H,k,kind):
    gamma=[1]*H+[H+1]
    base_n=len(gamma)
    q=k//2
    beta=gamma*q
    n=len(beta)
    highs=[j*base_n+base_n-1 for j in range(k)]
    rev={highs[-1]} if kind=='normal' else {highs[0],highs[q],highs[-1]}
    if len(rev)%2!=1:return None
    row=inspect(H,beta,rev)
    need(row is not None,'original primitive source')
    exact=clocks(row)
    B=1 << H;c=B-1;f=row['f']
    pairs,literal=rotated_build(H,beta*2,rev,f=f)
    need(period(beta)==base_n and period(literal)==2*k*base_n,'primitive base and literal rank')
    need(all(x.denominator==1 and int(x)%2 and x>0 for pair in pairs for x in pair),'all ordinary positive inverse phases')
    S=[l+B*s for l,s in pairs]
    W=[int(l-B*s) for l,s in pairs]
    need(all(S[j]==S[j+n] and W[j]!=W[j+n] for j in range(n)),'equal sums and distinct actual rows')
    differ=[j for j in range(n) if (j in rev)!=(j+n in rev)]
    need(len(differ)%2==1,'odd differing flags')
    def product(i):
        a=W[i%(2*n)];b=W[(i+n)%(2*n)]
        return (a-b)*(a+b)
    exchanges=normal_exchanges=0
    for ix,end in enumerate(differ):
        start=(differ[ix-1]+1)%n
        end_lift=end if end>=start else end+n
        end_next=differ[(ix+1)%len(differ)]
        length=(end_next-end)%n or n
        A_next=sum(beta[(end+1+j)%n] for j in range(length))
        V=F(W[end]+W[end+n],2)
        need(V.denominator==1 and int(V)%2,'ordinary odd terminal mean')
        need(v2(3*int(V)-f*c)==beta[end]+A_next>=2*H+2,'doubled terminal on nonprimitive grouped block')
        exchange=product(start)*product(end_lift+1)<0
        common=any((j%(2*n) in rev) and ((j+n)%(2*n) in rev) for j in range(start,end_lift))
        exchanges+=exchange
        normal_exchanges+=exchange and not common
    need(exchanges%2==1,'odd absolute-order exchanges after physical row swap')
    return dict(H=H,k=k,grouped_word_repetition=q,kind=kind,rank=period(literal),
                groups=len(differ),exchanges=exchanges,normal_exchanges=normal_exchanges,
                d=row['d'],clock_groups=exact['groups'])


def main():
    rows=[]
    for H in (2,3,5,8):
        for k in (2,4,6,8,10):
            for kind in ('normal','common'):
                r=one(H,k,kind)
                if r is not None:rows.append(r)
    out=dict(sources=len(rows),nonprimitive_grouped_blocks=sum(r['grouped_word_repetition']>1 for r in rows),
             exchanges=sum(r['exchanges'] for r in rows),normal_exchanges=sum(r['normal_exchanges'] for r in rows),
             rows=rows,standing='Complete changed-forcing controls; no forcing-one source claimed.')
    write_result('even_regrouping.json', out)
    print(json.dumps({k:v for k,v in out.items() if k!='rows'},indent=2))

    return out


if __name__=='__main__':main()
