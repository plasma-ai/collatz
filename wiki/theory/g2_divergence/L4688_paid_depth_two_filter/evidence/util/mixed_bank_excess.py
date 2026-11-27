"""Retain every original in the new finite bank across mixed depths."""
from fractions import Fraction as F
from pathlib import Path
import json
from carry_checks import ev, require
from sparse_atlas_search import uniform
from excursion_reset import transition

HERE=Path(__file__).resolve().parents[1]/'output'
HERE.mkdir(exist_ok=True)


def mixed_closure(k,p):
    queue=[(0,F(-5),[])]
    seen=set()
    while queue and len(seen)<100:
        delta,q,history=queue.pop(0)
        if (delta,q) in seen:
            continue
        if not uniform(k,q):
            return dict(closed=False,departure=history,delta=delta,q=str(q))
        seen.add((delta,q))
        for d in (0,3,4,5):
            dd,qq=transition(k,p,delta,q,d)
            queue.append((dd,qq,history+[d]))
    return dict(closed=not queue,states=len(seen))


def main():
    head=ev.I*6+'1110'+ev.I*6+'11110'
    word=head+ev.I*6
    N=ev.seed(word)
    period=1 << len(word)
    models=[(4,13),(10,631),(10,835),(4,15)]
    rows=[]
    for k,p in models:
        n=ev.completed_original(head+ev.w(6)*3+ev.I*6)
        m=F(p,1 << k)*(n+5)-5
        require(m.denominator==1 and m>0 and ev.price(int(m))<ev.price(n),'fixed original price')
        x,iw=ev.word_run(n,len(head))
        y,ow=ev.word_run(int(m),len(head))
        a0=F(p,1 << k)
        state=ev.affine_tile((a0,4*a0-4),iw,ow)
        a,b=state
        q=b-4*a-1
        require(y+1==a*(x+1)+b,'both exact coordinates')
        L=18-k
        reference,first=ev.rational_run(q,L)
        require(ev.word_run(y,L)[1]==first,'literal first deposits')
        deposit=F(ev.deposit(first),3**first.count('1'))
        excess=b+deposit-a*ev.C6
        require(excess>0,'whole-future sparse-gap excess')
        for lift in (0,1,2,11):
            start=N+period*lift
            source=a0*(start+5)-5
            require(source.denominator==1 and source>0,'whole-cylinder source')
            xx,ww=ev.word_run(start,len(head))
            yy,vv=ev.word_run(int(source),len(head))
            require(ww==iw and vv==ow,'uniform original output cylinder')
            require(yy+1==a*(xx+1)+b,'uniform original state')
            require(ev.price(int(source))<ev.price(start),'uniform original payment')
        rows.append(dict(k=k,p=p,a=str(a),b=str(b),q=str(q),input=head,output=ow,
                         first_length=L,first_output=first,deposit=str(deposit),
                         excess=str(excess),original=str(n),source=str(m)))
    candidates=json.loads((HERE/'dyadic_atlas_search.json').read_text())['rows']
    mix=[]
    for candidate in candidates:
        if candidate['d']!=3:
            continue
        k,p=candidate['k'],candidate['p']
        mix.append(dict(k=k,p=p,**mixed_closure(k,p)))
    result=dict(head=head,bank=rows,mixed_atlas_first_test=mix)
    (HERE/'mixed_bank_excess.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(dict(head=head,bank=[{k:v for k,v in row.items() if k not in ('original','source')}
                        for row in rows],mixed_atlas_first_test=mix),indent=2))


if __name__=='__main__':
    main()
