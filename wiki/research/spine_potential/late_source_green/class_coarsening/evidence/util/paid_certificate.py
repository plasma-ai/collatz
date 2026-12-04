"""Exact finite base, sharper charges and priced terminal-support packets.

The band prices in each packet are conditional on the earlier-time class
bounds. The successful packets below need no positive nonbase price;
this limitation is reported explicitly, not hidden by the conditional rule.
"""
from collections import defaultdict
from fractions import Fraction as F
import json
from pathlib import Path
from exact_terminal import S,T,wt,check,get_groups,g1,g2,alo,ahi,blo,bhi,bound_text

OUT = Path(__file__).resolve().parent.parent / 'output'
OUT.mkdir(exist_ok=True)
BETA={'E0':70,'E2':95,'C':95,'R':129}

def kind(x):
    if x%4==0:return 'E0'
    if not x&1:return 'E2'
    M=((x+1)&-(x+1)).bit_length()-1
    return 'C' if 3**M*((x+1)>>M)%4==1 else 'R'

def whole_base():
    upper={}
    for x in range(1,1025):
        y=x;o=0;t=0;total=F(0)
        while y!=1:
            total+=wt(o,t)[1];o+=y&1;y=T(y);t+=1
            check(t<1000,'finite base path guard')
        upper[x]=total+wt(o,t)[1]*g1[1]
    check(max(upper.values())<256,'full pointwise base price')
    maxima={X:(F(0),None) for X in BETA}
    # Membership changes only at half integers. Test each point and its
    # right limit; between changes the numerator is constant and N grows.
    for twiceN in range(2,1025):
        N=F(twiceN,2)
        for side in ('point','right_limit'):
            sums={X:F(0) for X in BETA}
            for x,g in upper.items():
                inside=(N-1<=x<2*N-1) if side=='point' else (N-1<x<=2*N-1)
                if inside:sums[kind(x)]+=g
            for X,total in sums.items():
                value=total/N
                if value>maxima[X][0]:maxima[X]=(value,{'N':str(N),'side':side})
    for X,(value,where) in maxima.items():check(value<70,'all scaled base class prices below 70')
    return {X:{'sup_upper_interval':bound_text(v),'where':where} for X,(v,where) in maxima.items()}

def charges():
    # The rounded sum / 2^(L-1) decreases for L>=10, as proved in L11986.
    Psum=sum(sum(bhi**j for j in range(M+1)) for M in range(1,11))
    Ahi=1-alo-alo**2+(1+alo)*bhi
    Dsum=sum((1-alo)*sum(bhi**j for j in range(M-1))+Ahi*bhi**(M-1)
             for M in range(1,11))
    cR=(bhi+2)/(4*(2-bhi))+Psum/512
    cC=(1-alo+Ahi)/(4*(2-bhi))+Dsum/512
    check(cR<F(11,10),'uniform R charge < 11/10')
    check(cC<F(3,5),'uniform C charge < 3/5')
    check(ahi<F(841,1000),'r < 841/2000')
    r=F(841,2000);re=r*F(513,512);e=F(1,4)+F(1,512)
    rhs={'E0':e+re*(70+95),'E2':e+re*(95+129),
         'C':F(3,5)+r*(95+129),'R':F(11,10)+re*F(27,20)*(95+129)}
    for X,z in rhs.items():check(z<BETA[X],'strict rational class supersolution')
    check(F(389*513,512)<400,'full dyadic reference budget 400')
    return {'R_charge_upper':bound_text(cR),'C_charge_upper':bound_text(cC),
            'betas':BETA,'supersolution_rhs':{k:str(v) for k,v in rhs.items()},
            'total':389,'dyadic_budget':400}

def packet(N,h,eta_map):
    data=get_groups(F(N));xs=sorted(set(x for row in data.values() for x in row['O']))
    state={};plow={};pup={};weights={}
    for x in xs:
        y=x;o=0;lo=F(0);hi=F(0)
        for t in range(h):
            wl,wu=wt(o,t);lo+=wl;hi+=wu;o+=y&1;y=T(y)
        state[x]=y;plow[x]=lo;pup[x]=hi;weights[x]=wt(o,h)
    rows=[];total_eta=sum(eta_map.values())
    check(total_eta<F(27,20),'sum of rational ratio allowances fits')
    for M,row in data.items():
        A,O=row['A'],row['O'];eta=eta_map[M]
        Ahi=row['wu']*3**M*sum(pup[x] for x in A)
        Dlo=sum(plow[x] for x in O)
        n=defaultdict(F);d=defaultdict(F)
        for x in A:n[state[x]]+=row['wu']*3**M*weights[x][1]
        for x in O:d[state[x]]+=weights[x][0]
        group_max=defaultdict(F);prices={};positive_nonbase=[]
        for y,den in d.items():
            coeff=n[y]-eta*den
            if y<=1024:
                key=('base',y);price=g1[1] if y==1 else g2[1] if y==2 else F(256)
            else:
                J=y.bit_length()-1;X=kind(y);key=(J,X);price=F(BETA[X]*(2**J+1))
                if coeff>0:positive_nonbase.append(y)
            group_max[key]=max(group_max[key],coeff);prices[key]=price
        residual=Ahi-eta*Dlo+sum(prices[k]*v for k,v in group_max.items())
        check(residual<0,'exact terminal support inequality')
        rows.append({'M':M,'eta':str(eta),'support_upper':bound_text(residual),
                     'positive_nonbase_states':positive_nonbase,
                     'comparison_terminal_states':len(d),
                     'comparison_nonbase_states':sum(y>1024 for y in d)})
    return {'N':N,'cut':h,'eta_total':str(total_eta),'rows':rows,
            'earlier_clocks':'covered by exact_terminal.py finite prefix certificate',
            'scope':'finite packet; nonbase prices require the earlier-time induction'}

if __name__=='__main__':
    # Round the previously printed diagnostic bounds upward by at least 1e-6.
    # The diagnostic file is not read by this checker.
    e615={1:F(626,1000),2:F(288,1000),3:F(176,1000),4:F(96,1000),
          5:F(69,1000),6:F(60,1000),7:F(20,1000),8:F(6,1000)}
    e1024={1:F(567,1000),2:F(332,1000),3:F(163,1000),4:F(113,1000),
           5:F(71,1000),6:F(25,1000),7:F(8,1000),8:F(7,1000)}
    result={'base':whole_base(),'charges':charges(),
            'packets':[packet(615,112,e615),packet(1024,104,e1024)]}
    (OUT/'paid_certificate.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))
