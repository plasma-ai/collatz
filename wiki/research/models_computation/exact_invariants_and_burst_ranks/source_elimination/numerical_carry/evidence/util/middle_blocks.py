"""Exact first test of a nonpaying middle block. No universal claim."""
from __future__ import annotations
import argparse
from fractions import Fraction as F
import json
from pathlib import Path
import sys
import time
sys.set_int_max_str_digits(0)

from util.full_normal_form import N,sign
from util.hensel_terminal import terminal
from util.carry import need, replay

from util.common import OUT

def least(y,k):
    mod=3**k
    need(y%3!=0,'a unit has a root')
    a=1 if y%3==1 else 2
    period=2
    for j in range(1,k):
        p=3**(j+1)
        choices=[a+t*period for t in range(3) if (pow(2,a+t*period,p)*y+1)%p==0]
        need(len(choices)==1,'unique lift')
        a=choices[0];period*=3
    need(1<=a<=period and (pow(2,a,mod)*y+1)%mod==0,'least positive guard')
    return a

def val3(x):
    need(x!=0,'nonzero valuation')
    v=0
    while x%3==0:
        x//=3;v+=1
    return v

def literal():
    count=0
    for nn in range(5,20):
        for d in range(min(nn,6)):
            X=3**(d+1)*2**(nn-d-1)-1
            y=3**d*2**(nn+4-d)-11
            need(3*y==32*X-1,'first inverse block')
            for a in range(1,9):
                raw=2**a*y+1
                for b in range(1,val3(raw)+1):
                    Y=2**b*raw//3**b-1
                    need(replay(Y,'O'*b+'E'*a)==y,'middle literal native replay')
                    for s in range(1,7):
                        raw2=2**s*Y+1
                        for v in range(1,val3(raw2)+1):
                            q=2**v*raw2//3**v-1
                            L=2**(a+s+b)*y+2**(s+b)-3**b*(2**s-1)
                            need((q+1)*3**(b+v)==2**v*L,'combined numerator')
                            need(replay(q,'O'*v+'E'*s+'O'*b+'E'*a+'O'+'E'*4)==X,'full forward replay')
                            if b>d:
                                need(val3(11*2**a-1)==d,'post-crossing reserve valuation')
                            count+=1
    return count

def run(dmax,emax,representatives,precision,resume=False):
    OUT.mkdir(parents=True, exist_ok=True)
    rows=json.loads((OUT/'middle_results.json').read_text())['rows'] if resume else []
    done={(r['d'],r['e'],r['representative']) for r in rows}
    for d in range(1,dmax+1):
        for e in range(1,emax+1):
            b=d+e
            mod=3**b
            y=(3**d*pow(2,N+4-d,mod)-11)%mod
            amin=least(y,b)
            for j in range(representatives):
                if (d,e,j) in done:
                    continue
                start=time.monotonic()
                a=amin+j*2*3**(b-1)
                need(a<2_000_000,'finite first-test coefficient memory bound')
                C=(11*2**a-1)//3**d
                need(val3(11*2**a-1)==d,'exact source shadow reserve')
                need((pow(2,N+4-d+a,3**e)-C)%3**e==0,'full post-crossing source guard')
                A=2**(a+e+4);B=-2**(d+e)*C-3**e;D=3**e
                need((A*pow(2,N,D)+B)%D==0,'middle ordinary integer')
                rel=sign(F(A,D)-F(512,729), F(B,D)+F(1129,729))
                need(rel>=0,'old two-block obstruction retained')
                row={'d':d,'e':e,'b':b,'representative':j,'a':a,'A_bits':A.bit_length(),
                     'B_bits':abs(B).bit_length(),'D':D,'middle_vs_n':rel}
                if rel==0:
                    row.update(complete=True,payers=[],reason='returns original n, a multiple of 3')
                else:
                    test=terminal(A,B,D,f'd{d}e{e}j{j}',precision)
                    row.update(complete=test['complete'],payers=test['payers'],
                               price_tests=test.get('price_tests',[]),closed=test.get('closed'),
                               reason=test.get('reason'))
                row['seconds']=round(time.monotonic()-start,3)
                rows.append(row)
                print(json.dumps({key:row[key] for key in ['d','e','b','representative','a','complete','seconds']}|{
                    'payers':len(row['payers']),'price_tests':len(row.get('price_tests',[])),
                    'closing_v':row['closed']['v'] if row.get('closed') else None}),flush=True)
                (OUT/'middle_results.json').write_text(json.dumps({'rows':rows,'scope':'listed exact middle states; complete terminal continuations only'},indent=2))
    return rows

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--dmax',type=int,default=8);p.add_argument('--emax',type=int,default=4)
    p.add_argument('--representatives',type=int,default=2);p.add_argument('--precision',type=int,default=3810)
    p.add_argument('--resume',action='store_true',help='continue this exploratory panel; default recomputes every row')
    args=p.parse_args()
    print(json.dumps({'literal_compositions':literal()}),flush=True)
    rows=run(args.dmax,args.emax,args.representatives,args.precision,args.resume)
    print(json.dumps({'total':len(rows),'payers':sum(len(r['payers']) for r in rows),
                      'price_tests':sum(len(r.get('price_tests',[])) for r in rows)}),flush=True)
