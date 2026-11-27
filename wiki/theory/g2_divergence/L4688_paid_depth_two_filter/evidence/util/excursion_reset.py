"""Exact uniform transitions for I^r 1^d 0, r>=6."""
from fractions import Fraction as F
from pathlib import Path
import json
from carry_checks import ev, require
from sparse_atlas_search import uniform

HERE=Path(__file__).resolve().parents[1]/'output'
HERE.mkdir(exist_ok=True)


def transition(k,p,delta,q,d,r=6):
    qk,word=ev.rational_run(q,3*r-k)
    e=delta+word.count('1')-2*r-d
    c=9*2**d-4*3**d
    value,tail=ev.rational_run(qk-p*c*F(3)**e,k+d+1)
    return e+tail.count('1'),value


def explore(p,depths,limit=100):
    queue=[(0,F(-5))]
    seen={}
    rows=[]
    while queue and len(seen)<limit:
        delta,q=queue.pop(0)
        if (delta,q) in seen:
            continue
        seen[(delta,q)]=True
        if not uniform(4,q):
            rows.append(dict(delta=delta,q=str(q),uniform=False))
            continue
        outs=[]
        for d in depths:
            following=transition(4,p,delta,q,d)
            require(following==transition(4,p,delta,q,d,7),'all-r cancellation')
            outs.append(dict(d=d,delta=following[0],q=str(following[1])))
            queue.append(following)
        rows.append(dict(delta=delta,q=str(q),uniform=True,outs=outs))
    return dict(p=p,depths=depths,complete=not queue,rows=rows)


def main():
    rows=[]
    for p,depths in ((13,[0,3]),(13,[3]),(13,[0,3,4,5]),(15,[0,3])):
        row=explore(p,depths)
        rows.append(row)
        print(json.dumps(row),flush=True)
    # The short word is the all-r induction tile for the successful repair.
    a,b=F(13,16),F(-3,4)
    require(ev.affine_tile((a,b),'1101110','1011110')==(a,b),'depth-three return')
    for r in (2,3,6,12,100):
        word=ev.I*r+'1110'+ev.I*8
        n=ev.completed_original(word)
        m=F(13*n-15,16)
        require(m.denominator==1 and m>0 and ev.price(int(m))<ev.price(n),'same original price')
        x,iw=ev.word_run(n,3*r+4)
        y,ow=ev.word_run(int(m),3*r+4)
        require(ow==ev.I*(r-1)+'1011110','literal all-r output')
        require(y+1==a*(x+1)+b,'same-original return')
    (HERE/'excursion_reset.json').write_text(json.dumps(rows,indent=2)+'\n')


if __name__=='__main__':
    main()
