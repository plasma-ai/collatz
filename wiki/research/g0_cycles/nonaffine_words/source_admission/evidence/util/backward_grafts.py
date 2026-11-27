"""Literal sibling grafts close in the original basin, preserving its rank."""
from pathlib import Path
import json
import sys

HERE=Path(__file__).resolve().parent
OUT = HERE.parent / "output"
OUT.mkdir(exist_ok=True)
sys.path.insert(0,str(Path(__file__).resolve().parents[7]/'wiki/research/g0_cycles/nonaffine_words/native_traces/evidence/util'))
from arithmetic import literal,step,follow,need


def main():
    cases=[('minus17',3,-1,[1,1,1,2,1,1,4],6,2),
           ('five13',5,1,[1,1,5],2,4),
           ('native191',3,191,[2,3,2,1,1,2,1,1,2,2,2,1,1,2,3,1,2,2,1,2,2,5,1,4],21,2),
           ('prime',3,2428309,[1]*12+[2,3,7],14,2)]
    out=[]
    for name,m,d,w,i,k in cases:
        xs=literal(w,d,m)
        h=(2**k-1)*d//m
        need((2**k-1)*d==m*h,'integer sibling constant')
        x=xs[i]
        y=(x-h)//2**k
        need(x==2**k*y+h and y>0 and y%2,'smaller positive integer sibling')
        yy,e=step(y,d,m)
        need(yy==xs[(i+1)%len(w)] and e==w[i]-k,'literal sibling merges one row later')
        landing=follow(y,d,m)
        need((landing['K'],landing['M'])==(len(w),max(xs)),'eventual primitive rank unchanged')
        out.append(dict(name=name,d=d,m=m,x=x,smaller=y,successor=yy,
                        source_exponent=w[i],target_exponent=e,rank=[landing['K'],landing['M']]))
    return out


if __name__=='__main__':
    out=main()
    (OUT/'backward_grafts.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2))
