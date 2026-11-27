"""First test of surplus transfer: retain every inverse count, not one head."""
import json
from functools import cache
from fractions import Fraction as F
from pathlib import Path


@cache
def heads(x):
    if x < -1:
        return {}
    if x.denominator == 1:
        return {0:''} if x == -1 else {}
    d=x.denominator.bit_length()-1
    if (x+1)*2**d > 4*3**d:
        return {}
    r=x.numerator*pow(x.denominator,-1,3)%3
    opts=[('P',4*x+2,0)]
    if r==0:
        opts.append(('U',4*x/3,1))
    if r==2:
        opts.append(('V',(2*x-1)/3,1))
    out={}
    for c,y,add in opts:
        for f,w in heads(y).items():
            out[f+add]=c+w
    return out


def main():
    residual=json.loads((Path(__file__).resolve().parents[1] / 'output' / 'residual_symbolic.json').read_text())
    good={r['D'] for r in residual['rows'] if r['paying']}
    frontier=[('u',F(-3,4),1,2)]
    found=[]
    checked=0
    maxgap = dict(gap=0)
    maxjump = dict(jump=0)
    for cost in range(2,19):
        todo=[row for row in frontier if row[3]==cost]
        frontier=[row for row in frontier if row[3]!=cost]
        for g,x,a,b in todo:
            hh=heads(x)
            d=x.denominator.bit_length()-1
            possible={b+f-d-a+2:w for f,w in hh.items() if b+f-d-a+2>=3}
            spectrum=sorted(hh)
            gap=max((y-x-1 for x,y in zip(spectrum,spectrum[1:])),default=0)
            if gap>maxgap['gap']:
                maxgap=dict(gap=gap,g=g,gamma=str(x),spectrum=spectrum)
            if possible and min(possible)-2>maxjump['jump']:
                maxjump=dict(jump=min(possible)-2,g=g,gamma=str(x),a=a,
                             spectrum=spectrum,D=possible)
            checked+=1
            if possible and not (set(possible) & good):
                found.append(dict(g=g,gamma=str(x),a=a,b=b,heads=hh,D=possible))
                break
            if b+1<=18:
                frontier.append((g+'o',(3*x+1)/2,a+1,b+1))
            if b+2<=18:
                frontier.append((g+'u',3*x/4,a+1,b+2))
                frontier.append((g+'p',(x-2)/4,a,b+2))
        print(cost,checked,'states',heads.cache_info().currsize,'found',found,flush=True)
        if found:
            break
    (Path(__file__).resolve().parents[1] / 'output' / 'head_sets.json').write_text(json.dumps(
        dict(checked=checked,found=found,maxgap=maxgap,maxjump=maxjump),indent=2)+'\n')
    print('maxgap',maxgap,'maxjump',maxjump,flush=True)


if __name__=='__main__':
    main()
