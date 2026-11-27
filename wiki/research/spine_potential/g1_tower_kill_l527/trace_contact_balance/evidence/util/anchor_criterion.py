"""Exact one-anchor arithmetic-content contraction test for root repair."""
import sys,json
from pathlib import Path
from root_line_repair import *

def logq(x):
    x=abs(fmpq(x));return log2(int(x.numerator))-log2(int(x.denominator))

def run(k,a):
    T,r,c,b,h=params(k);A=2**(2*k+25);B=a**(2*k+18);w=fmpq(A,B);G=fmpz_poly(list(M.signs(r)))
    rows=load_basis(k)['P']
    rows.sort(key=lambda v:sum(x*x for x in v));out=[]
    for index,U in enumerate(rows):
        Q=fmpz_poly(U[:h+1]);R=fmpz_poly(U[h+1:]);S=(Q*G-R).right_shift(T)
        xx=eval_hom(Q,A,B,h); yy=eval_hom(S,A,B,h-1);zz=eval_hom(R,A,B,h-1)
        g=reduce(gcd,(abs(xx),abs(yy),abs(zz)))
        require(g>0, 'anchor_criterion: g > 0')
        Mval=max(abs(fmpq(xx,B**h)),abs(fmpq(zz,B**(h-1))))
        require(Mval>0, 'anchor_criterion: Mval > 0')
        nn=sum(v*v for v in U)
        # Exact equivalent after squaring positive sides.
        good=(B-A>g and (7*(B-A-g)*Mval)**2>(8*g)**2*nn)
        logterm=3-log2(7)+.5*log2(nn)-logq(Mval)
        logkappa=log2(g)+max(0.,logterm)+log2(1+2**(-abs(logterm)))
        out.append({'index':index,'good':bool(good),'g':str(g),'log2_norm':.5*log2(nn),
                    'log2_M':logq(Mval),'log2_kappa':logkappa,'slack_bits':log2(B-A)-logkappa})
    summary={'k':k,'a':a,'good_rows':sum(v['good'] for v in out),'rank':len(rows),
             'max_log2_content':max(log2(int(v['g'])) for v in out),
             'min_slack':min(v['slack_bits'] for v in out),'max_slack':max(v['slack_bits'] for v in out),
             'shortest_row':out[0],'first_good':next((v for v in out if v['good']),None)}
    (OUTPUT/f'anchor_criterion_{k}_{a}.json').write_text(json.dumps({'summary':summary,'rows':out},indent=2)+'\n')
    print(json.dumps(summary),flush=True)
    return summary
if __name__=='__main__':
    for k in map(int,sys.argv[1:] or [3,4,5]):
        for a in (3,5):run(k,a)
