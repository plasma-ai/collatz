"""First test of the surviving (0,2,1)/(1,1,1) pure-power-top exception."""
from itertools import combinations, product
from collections import defaultdict
from pathlib import Path
from math import gcd
import json
from transport_checks import literals, triangle, form, Q, need, height, gi, log2

HERE=Path(__file__).resolve().parents[1] / 'output'
ASSETS=HERE.parent / 'assets'
HERE.mkdir(exist_ok=True)


def main():
    report={}
    for name,src,windows in literals():
        lo,mi,hi=[list(w) for w in windows]
        groups=defaultdict(list)
        for a,b in combinations(mi,2):
            for c in hi:
                if not height(src,a)<height(src,b)<height(src,c):continue
                f=triangle(src,(a,b,c))
                if f:groups[f['u']*f['coeff'][c]*src.mu(0,c)].append(f)
        out=dict(matches=0,pure_top=0,other_top=0,zero_middle=0,close=0,
                 middle_expansions=0,zero_leading_middle=0,top_quotients={},examples=[])
        for labs in product(lo,mi,hi):
            g=triangle(src,labs)
            if not g:continue
            key=g['u']*g['coeff'][labs[2]]*src.mu(0,labs[2])
            for f in groups.get(key,[]):
                out['matches']+=1
                both=(g['d']==gcd(g['m'],g['d']) and f['d']==gcd(f['m'],f['d']))
                out['pure_top' if both else 'other_top']+=1
                q1=((1<<f['d'])-1)//f['g'];q2=((1<<g['d'])-1)//g['g']
                need(q2==1 and q1 in (1,3,9),'complete small-versus-large repunit exceptions')
                out['top_quotients'][str(q1)]=out['top_quotients'].get(str(q1),0)+1
                gam,w0=gi(src,f,g,lo)
                mid=sum((gam.get(i,0)*src.mu(0,i) for i in mi),Q(0))
                need(sum((gam.get(i,0)*src.mu(0,i) for i in hi),Q(0))==0,'matched actual top')
                out['zero_middle']+=not mid
                out['close']+=0<abs(f['value']-g['value'])<2
                a,b,c=f['labels'];A,B,C=g['labels']
                ma=src.mu(0,a)/src.mu(0,B);mb=src.mu(0,b)/src.mu(0,B)
                ee=f['m']-g['m'];mm=g['m'];dd=g['d']
                leading=f['U']*Q(2)**ee*(ma-Q(2)**f['d']*mb)+g['u']
                constant=-f['U']*(ma-mb)
                qlower=((1<<mm)-1)//((1<<dd)-1)
                need(mid/src.mu(0,B)==Q(2)**mm*leading+g['u']*qlower+constant,'mixed middle geometric-quotient identity')
                need(f['u']>0 and g['u']>0 and ma<mb and constant>0,'ordered literal multipliers give positive constant')
                out['middle_expansions']+=1;out['zero_leading_middle']+=not leading
                if len(out['examples'])<5:
                    out['examples'].append(dict(labels=[f['labels'],g['labels']],
                        gaps=[[f['m'],f['d']],[g['m'],g['d']]],
                        divisor_exponents=[gcd(f['m'],f['d']),gcd(g['m'],g['d'])],
                        units=[str(f['u']),str(g['u'])],
                        middle_slope_log2=log2(mid/src.mu(0,min(mi))),
                        first_response_log2=log2(w0),gap_log2=log2(f['value']-g['value'])))
        report[name]=out
        print(name,{k:v for k,v in out.items() if k!='examples'},flush=True)
    (HERE/'mixed_resonance_checks_results.json').write_text(json.dumps(report,indent=2)+'\n')


if __name__=='__main__':main()
