"""A clean native source-image index does not supply its guarded price.

Retain the exact ternary slope of the native r=6 image, including its eight
extra ternary digits. Replace only its binary source phase by fixed u0=7.
Full primitive division and both residuals are checked against the complete
profile twin. Its nonnative carries and failed clearance are not H1 data.
"""
from fractions import Fraction as F
from math import gcd, isqrt
from flint import fmpz_mat
import json
from q_repair import HERE, model, need


def main():
    rec=next(x for x in json.loads((HERE/'q_margin.json').read_text()) if x['r']==6)
    fs=rec['forms'];e=max(f['precision'] for f in fs)
    matrix=fmpz_mat([[2**(e-f['precision'])*int(f[k]) for k in ('A','B')] for f in fs])
    H=matrix.hnf()
    rows=[[int(H[i,j]) for j in range(2)] for i in range(H.nrows()) if H[i,0] or H[i,1]]
    need(len(rows)==2 and rows[1][0]==0,'full two-dimensional source image')
    a,b=rows[0];vertical=rows[1][1]
    v=model.vp(a,3);s=model.vp(vertical,3)
    need(a==3**v and vertical==2**e*3**s,'no outside source-image index')
    beta=b%3**s
    need(beta%3!=0 and v>0 and s>0,'all retained ternary data are nontrivial')
    native_phase=(-b*pow(a,-1,2**e))%2**e
    depths=[16+i+isqrt(i) for i in range(83)]
    native_rows=[(depths[i],1,depths[i+1]+1) for i in range(82)]
    source,anchors=model.source(native_rows,depths)
    need(source%2**e==native_phase,'native binary phase is the unchanged original source')
    u=7;binary=(-a*u)%2**e
    bb=binary+2**e*((beta-binary)*pow(2**e,-1,3**s)%3**s)
    twin_image=fmpz_mat([[a,bb],[0,vertical]])
    L,T=twin_image.lll(transform=True)
    need(T*twin_image==L and abs(int(T.det()))==1,'same complete module, changed binary phase only')
    twinrows,twinbanks,_=model.twin(82,u)
    P,C,K=model.compose(3,twinrows)
    output=[]
    for i in range(2):
        ar,br=int(L[i,0]),int(L[i,1]);g=gcd(ar,br)
        A,B=ar//g,br//g;ep=e-model.vp(g,2)
        endpoint=F(A*2**K*twinbanks[-1],3**P)
        residual=F(A*C,3**P)-B
        need(A*u+B==endpoint-residual,'full original endpoint identity')
        need(model.vp(endpoint,2)>=ep and model.vp(residual,2)>=ep,'both residuals paid after whole primitive division')
        gain=ep-model.lg(max(abs(A),abs(B)))
        guard=A%3==0 and B%3!=0
        if A*u+B:
            need(F(2)**ep<=max(abs(A),abs(B))*(u+1),'exact fixed-source obstruction')
            need(gain<=3+1e-10,'no useful cofinal price at fixed seven')
        else:
            need((A,B) in [(1,-7),(-1,7)] and not guard,'short source-zero direction is excluded')
        output.append(dict(A=str(A),B=str(B),content=str(g),precision=ep,
                           gain=gain,guard=guard,source_zero=A*u+B==0,
                           endpoint_precision=model.vp(endpoint,2),residual_precision=model.vp(residual,2)))
    need(any(x['guard'] for x in output),'there is a guarded whole-module direction')
    result=dict(e=e,v=v,s=s,beta=beta,source_bits=source.bit_length(),
                native_phase=str(native_phase),twin_source=u,forms=output,
                native_hnf=[[str(x) for x in row] for row in rows],
                twin_hnf=[[str(twin_image[i,j]) for j in range(2)] for i in range(2)])
    print({k:result[k] for k in ('e','v','s','beta','source_bits')})
    print([{k:f[k] for k in ('gain','guard','source_zero')} for f in output])
    (HERE/'phase_barrier.json').write_text(json.dumps(result,indent=2))
    # Re-run the named negative-toll and multiplier-five chart controls.
    controls=model.control_charts()
    aa,rr=model.actual(3,1,21819,terminate=True)
    need(rr[:2]==[(2,1,3),(2,63,11)] and aa[0][2]==5455,'complete retained seed21819 prefix')
    pp,cc,kk=model.compose(3,rr[:2])
    need((pp,cc,kk)==(4,513,14) and 3**pp*5455+cc==2**kk*aa[2][2], 'whole native carry and both endpoints')
    f1=F(63*2**(3-1),3**(4-2-1))
    need(f1==84 and 1+f1*F(2,3)==F(9*cc,3**pp),'separate binary and ternary native profiles')
    need(f1!=63*F(2,3)**2,'equal-profile polynomial transfer is false at the retained seed')
    result['controls']=controls
    result['seed21819']=dict(u0=5455,rows=rr[:2],P=pp,C=cc,K=kk,f1=str(f1),u2=aa[2][2])
    (HERE/'phase_barrier.json').write_text(json.dumps(result,indent=2))


if __name__=='__main__':main()
