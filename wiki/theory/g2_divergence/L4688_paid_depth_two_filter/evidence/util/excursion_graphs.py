"""Literal original-source checks for the three repaired guarded atlases."""
from fractions import Fraction as F
from pathlib import Path
from itertools import product
import json
from carry_checks import ev, require
from excursion_reset import transition
from sparse_atlas_search import uniform

HERE=Path(__file__).resolve().parents[1]/'output'
HERE.mkdir(exist_ok=True)
MODELS=[(4,13,3,[(0,F(-5)),(1,F(-13))]),
        (10,631,4,[(0,F(-5)),(1,F(-13))]),
        (10,835,5,[(0,F(-5)),(1,F(-14))])]


def macro(r,d):
    return ev.I*r+'1'*d+'0'


def chart(k,p,delta,q):
    a=F(p,1 << k)*F(3)**delta
    return a,q+1+4*a


def check_model(k,p,D,states):
    tiles=[]
    for delta,q in states:
        for d in (0,D):
            row=[]
            for r in (6,7,32,100):
                inp=macro(r,d)
                n=ev.completed_original(inp+ev.I*6)
                a,b=chart(k,p,delta,q)
                m=a*(n+1)+b-1
                require(m.denominator==1 and m>0,'source chart and binary guard')
                x,iw=ev.word_run(n,len(inp))
                y,ow=ev.word_run(int(m),len(inp))
                following=transition(k,p,delta,q,d,r)
                require(following in states,'finite-state closure')
                require(ev.affine_tile((a,b),inp,ow)==chart(k,p,*following),
                        'two-coordinate exact transition')
                require(y+1==chart(k,p,*following)[0]*(x+1)+chart(k,p,*following)[1],
                        'actual endpoint')
                K=3*r-k
                ref,front=ev.rational_run(q,K)
                e=delta+front.count('1')-2*r-d
                c=9*2**d-4*3**d
                vv,tail=ev.rational_run(ref-p*c*F(3)**e,k+d+1)
                require(ow==front+tail,'full literal output word')
                if r==6:
                    row=dict(delta=delta,q=str(q),d=d,output=ow,
                             next_delta=following[0],next_q=str(following[1]),
                             first=front,tail=tail)
            tiles.append(row)
    # Fixed originals, each retaining its own source across every transition.
    checks=0
    for ds in product((0,D), repeat=6):
        sizes=(6,7,6,12,32,6)
        word=''.join(macro(r,d) for r,d in zip(sizes,ds))+ev.I*6
        n=ev.completed_original(word)
        m=F(p,1 << k)*(n+5)-5
        require(m.denominator==1 and 0<m<n,'positive cheaper-sized original')
        require(ev.depth(n)==ev.depth(int(m))==2,'same original depth')
        require(ev.price(int(m))<ev.price(n),'original J9 payment')
        x,y=n,int(m)
        delta,q=states[0]
        for r,d in zip(sizes,ds):
            xx,iw=ev.word_run(x,len(macro(r,d)))
            yy,ow=ev.word_run(y,len(iw))
            following=transition(k,p,delta,q,d,r)
            a,b=chart(k,p,*following)
            require(yy+1==a*(xx+1)+b,'same original through arbitrary switches')
            delta,q=following
            x,y=xx,yy
            checks+=1
    controls={}
    def longest(word):
        return max(map(len,word.split('0')))
    run_bound=max(longest(left['output']+right['output'])
                  for left in tiles for right in tiles)
    require(run_bound=={3:4,4:5,5:10}[D], 'complete tile-boundary run bound')
    # Compare the same finite algebra with native multiplier and sign.
    for multiplier,sign in ((3,-1),(5,1)):
        a,b=chart(k,p,*states[0])
        inp=macro(6,D)
        out=next(row['output'] for row in tiles if row['delta']==0 and row['d']==D)
        end=chart(k,p,*transition(k,p,*states[0],D))
        controls[f'{multiplier},{sign}']=ev.affine_tile((a,b),inp,out,multiplier,sign)!=end
        require(controls[f'{multiplier},{sign}'],'native control rejects ternary table')
    # The cross-depth departure of THIS paid source, before any replacement.
    departures=[]
    for d in (3,4,5):
        out=transition(k,p,0,F(-5),d)
        departures.append(dict(d=d,delta=out[0],q=str(out[1]),
                               uniform=uniform(k,out[1])))
    return dict(k=k,p=p,D=D,tiles=tiles,fixed_original_transitions=checks,
                output_run_bound=run_bound,full_D_bound=3*run_bound,
                controls=controls,departures=departures)


def main():
    rows=[check_model(*model) for model in MODELS]
    (HERE/'excursion_graphs.json').write_text(json.dumps(rows,indent=2)+'\n')
    for row in rows:
        print(json.dumps(row),flush=True)


if __name__=='__main__':
    main()
