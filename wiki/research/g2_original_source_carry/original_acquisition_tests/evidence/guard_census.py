"""Complete fixed-length unlock paths, followed by the proved guarded burst.
No beam or floating ranking. Coverage is only this finite family.
"""
from fractions import Fraction as F
from inverse_bursts import ev,N,P,initial,v3

def derive(a,b,word,p,k):
    d0=min(ev.depth(b),(a&-a).bit_length()-1)
    R=max(F(a,P),F(b+1,N+1))**9*F(2)**(8*(4-d0))
    h=0
    while R*F(2,3**9)**h>=1:h+=1
    mod=3**h;c0=(-(b+1)*pow(a,-1,mod))%mod
    n0=N+P*c0
    m0=2**h*(a*c0+b+1)//mod-1
    if n0%3==2:return None
    ev.require(m0>0 and ev.price(m0)<ev.price(n0),'derived paid branch')
    sourceword='1'*h+word
    target,out=ev.word_run(m0,len(sourceword))
    ta,tb=initial(p,k,len(ev.P))
    ev.require(out==sourceword and target==tb+ta*c0,'derived branch full parity')
    return dict(p=p,k=k,h=h,c0=str(c0),d0=d0,unlock_length=len(word),
                word=word,ratio_bound=str(R*F(2,3**9)**h))

def covers(rows):
    kept=[]
    for row in sorted(rows,key=lambda r:r['h']):
        h,c=row['h'],int(row['c0'])
        if any(c%(3**hh)==cc for hh,cc in kept):continue
        kept.append((h,c))
    return kept,sum((F(1,3**h) for h,c in kept),F(0))

def run():
    allrows=[];summary=[]
    for p,k in [(13,4),(15,4),(631,10),(835,10)]:
        aa,bb=initial(p,k,len(ev.P));H=v3(aa);limit=32
        queue=[(aa,bb,'',0)];visited=0;rows=[]
        while queue:
            a,b,word,o=queue.pop();visited+=1
            if o==H:
                row=derive(a,b,word,p,k)
                if row is not None:rows.append(row)
                continue
            if b%3==0:continue
            remaining=limit-len(word)-(H-o)
            for e in range(remaining+1):
                z=b<<e
                if z%3!=2:continue
                queue.append(((a<<e)*2//3,(2*z-1)//3,'1'+'0'*e+word,o+1))
        kept,measure=covers(rows)
        allrows.extend(rows)
        hist={}
        for h,c in kept:hist[str(h)]=hist.get(str(h),0)+1
        summary.append(dict(p=p,k=k,H=H,max_unlock_length=limit,visited=visited,
                            successful_guard_count=len(rows),antichain_count=len(kept),
                            guard_depth_histogram=hist,measure=str(measure)))
    kept,measure=covers(allrows)
    return dict(summary=summary, rows=allrows,
                union_guards=[dict(h=h,c0=str(c)) for h,c in kept],
                union_measure=str(measure))
