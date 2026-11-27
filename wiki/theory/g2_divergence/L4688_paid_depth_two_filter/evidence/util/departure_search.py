"""Test fixed, originally paid alternative charts through a depth excursion."""
from fractions import Fraction as F
from pathlib import Path
import json
from carry_checks import ev, require
from sparse_atlas_search import uniform, update

HERE=Path(__file__).resolve().parents[1]/'output'
HERE.mkdir(exist_ok=True)


def close(k,p,delta,q):
    seen={}
    states=[]
    for _ in range(80):
        if (delta,q) in seen:
            return states,seen[(delta,q)]
        if not uniform(k,q):
            return None
        seen[(delta,q)]=len(states)
        states.append((delta,q))
        delta,q=update(k,p,delta,q)
    return None


def test(r,d):
    head=ev.I*r+'1'*d+'0'
    tail=ev.w(6)*3+ev.I*3
    n=ev.completed_original(head+tail)
    x,inp=ev.word_run(n,len(head))
    require(inp==head,'fixed input')
    successes=[]
    tested=0
    refs=[-u for u in range(1,101) if uniform(4,F(-u))]
    for k in (4,6,8,10,12):
        if k>3*r:
            continue
        for p in range(1,min(1 << k,256),2):
            for q in refs:
                m=F(p,1 << k)*(n+5)+q
                if m.denominator!=1 or m<=0 or ev.price(int(m))>=ev.price(n):
                    continue
                tested+=1
                y,out=ev.word_run(int(m),len(head))
                delta=out.count('1')-inp.count('1')
                a=F(p,1 << k)*F(3)**delta
                qq=F(y)-a*(x+5)
                if qq.denominator%2==0:
                    continue
                answer=close(k,p,delta,qq)
                if answer is None:
                    continue
                states,cycle=answer
                # Retain the complete finite original and output head; this
                # first search's price remains finite until a cylinder proof.
                successes.append(dict(k=k,p=p,q=q,delta=delta,terminal_q=str(qq),
                           output=out,states=[[i,str(j)] for i,j in states],cycle=cycle,
                           original=str(n),source=str(m)))
    return dict(r=r,d=d,tested=tested,successes=successes)


def main():
    results=[]
    for r,d in ((6,3),(12,3),(6,5),(6,4)):
        result=test(r,d)
        results.append(result)
        print(json.dumps(dict(r=r,d=d,tested=result['tested'],count=len(result['successes']),
                             examples=[{k:v for k,v in x.items() if k not in ('original','source')}
                                       for x in result['successes'][:12]])),flush=True)
    (HERE/'departure_search.json').write_text(json.dumps(results,indent=2)+'\n')


if __name__=='__main__':
    main()
