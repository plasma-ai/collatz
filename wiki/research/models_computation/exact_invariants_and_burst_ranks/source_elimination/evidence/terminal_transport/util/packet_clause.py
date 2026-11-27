"""Exact guarded terminal-chart merger and its original-price table."""
from fractions import Fraction
from pathlib import Path
import json
from terminal_panel import affine,require,v
from terminal_repairs import dlog3
from terminal_transport import replay,native_residue

HERE = Path(__file__).resolve().parents[1] / "output"
F='EEEEEOEEEO';G='EOOOOEEOEE'
W='EOEOO'+F;V='EOEEO'+G


def price_table():
    rows=[]
    extension=W+'O'
    for t in range(len(W)+1):
        a,C,den=affine(W[:t]);p=W[:t].count('O');D=C-a
        b=0
        while extension[t+b]=='E':b+=1
        for mode,binary in [('forward',b),('direct',0)]:
            carry=D+2**(t+binary)
            if carry==0:
                require(t==0 and mode=='direct','only original pure-power price')
                rows.append({'clock':t,'mode':mode,'price':'K=2^k'})
                continue
            require(carry>0,'positive price intercept')
            ternary=v(carry,3)
            if mode=='direct' and b>0 and ternary==0:continue
            alpha=Fraction(2**ternary*a,3**ternary*2**(t+binary))
            beta=Fraction(2**ternary*carry,3**ternary*2**(t+binary))
            rows.append({'clock':t,'mode':mode,'p':p,'ternary':ternary,
                         'alpha':[alpha.numerator,alpha.denominator],
                         'beta':[beta.numerator,beta.denominator]})
    priced=[r for r in rows if 'alpha' in r]
    amin=min(Fraction(*r['alpha']) for r in priced)
    threshold=max(3,max(r['ternary']-r['p']+1 for r in priced))
    while amin*Fraction(3,2)**threshold<1:threshold+=1
    return rows,amin,threshold


def main():
    require(affine(F)==(9,608,1024) and affine(G)==(243,518,1024),'chart affine data')
    require(native_residue(G)==(158,1024),'driver native guard')
    for z in (158,1182,2206):
        require(replay(27*z-10,F)[-1]==replay(z,G)[-1]==(243*z+518)//1024,
                'literal chart merger')
    aw,cw,dw=affine(W);av,cv,dv=affine(V)
    require((aw,cw-aw,dw)==(243,19735,32768),'source composed affine map')
    require(av==9*aw and cv-av==19735 and dv==dw,'quarter composed identity')
    require(native_residue(W)==(5042,32768),'composed source guard')
    require(native_residue(W+'O')==(37810,65536),'odd endpoint guard')
    guards=[]
    for residue,bits in ((5043,15),(37811,16)):
        k0,period=dlog3(residue,bits)
        ks=[k0+j*period for j in range(9) if (k0+j*period)%18 in (5,11)]
        require(k0==5589 and len(ks)==2 and all(k%8==5 for k in ks),
                'complete exponent restriction')
        guards.append({'U_residue':residue,'bits':bits,'exponent_residue':k0,
                       'exponent_period':period,'family_classes':ks,'joint_period':9*period})
    table,amin,threshold=price_table()
    # Independently materialize one moderate large-exponent representative.
    k=min(guards[1]['family_classes']);U=3**k;K=2**k;R=(8*K-4)//9;q=K//4
    require(q<R<K and k>=threshold,'unchanged original price')
    us=replay(U-1,W);ls=replay(U//9-1,V)
    require(us[-1]==ls[-1] and us[-1]%2==1,'composed physical merger')
    from terminal_panel import rho,kappa
    for t,y in enumerate(us):
        require(rho(y)>K,'finite direct forward-price crosscheck')
        kk=K if t==0 else kappa(y+1)
        if kk%2==0:require(kk>=K and (t==0 or kk>K),'direct odd-only crosscheck')
    fixtures=[]
    for i in (3,14,21):
        w=(37811*pow(3**i,-1,65536))%65536
        while w%3==0:w+=65536
        U0=3**i*w;R0=2**i*w;Q0=R0//4
        source=replay(R0-1,'O'*i+W)
        donor=replay(Q0-1,'O'*(i-2)+V)
        require(source[-1]==donor[-1],'general-reserve quarter merger')
        if i>=threshold:
            for t,y in enumerate(source[i:]):
                require(rho(y)>R0,'general-reserve forward price')
                kk=kappa(y+1)
                if kk%2==0:require(kk>=R0,'general-reserve direct price')
        fixtures.append({'i':i,'w':w,'R':R0,'Q':Q0,'meeting':source[-1]})
    out={'source_chart_word':F,'companion_chart_word':G,'source_full_word':W,
         'quarter_full_word':V,'guards':guards,'price_rows':table,
         'minimum_alpha':[amin.numerator,amin.denominator],
         'auxiliary_reserve_threshold':threshold,'materialized_exponent':k,
         'general_reserve_fixtures':fixtures,
         'standing':'Author re-derivation of a supplied guarded clause; no universal coverage.'}
    (HERE/'packet_clause.json').write_text(json.dumps(out,indent=2)+'\n')
    print('guards',guards)
    print('price threshold',threshold,'minimum alpha',str(amin))


if __name__=='__main__':main()
