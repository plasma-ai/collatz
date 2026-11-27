"""Native translation crossing and return to the half profile, at fixed original price."""
import json
import sys
from pathlib import Path
from fractions import Fraction

HERE = Path(__file__).resolve().parents[1] / "output"
from terminal_panel import T, require, rho, kappa, affine, trace, words
from terminal_transport import replay


def guard(word, a=1, b=0):
    r=0
    d=1
    for c in word:
        new=((int(c=='O')*d-b)*pow(a,-1,2*d))%(2*d)
        require(new%d==r,'compatible native guard lift')
        r=new
        if c=='O':
            a,b=3*a,3*b+d
        d*=2
    return r,d,a,b


def main():
    k=725
    R=(2**(k+3)-4)//9
    z=(3**k+13)//32
    x=27*z-10
    xs=[x];zs=[z]
    for _ in range(17):
        xs.append(T(xs[-1]));zs.append(T(zs[-1]))
    W,V=words(xs),words(zs)
    gu,du,au,bu=guard(W,27,-10)
    gl,dl,al,bl=guard(V)
    require(gu==gl and du==dl,'joint native guard')
    require(3*au==al and 3*bu==bl+du,'swapped negative half profile')
    require(xs[4]==zs[4]-3 and xs[16]==zs[16]+1,'translation crosses sign')
    require(zs[17]==3*xs[17]-1,'known track is now the upper negative-half track')
    require(min(rho(n) for n in xs)>R and min(kappa(n+1) for n in xs)>R,
            'original price is not paid by normalization or direct candidates')
    lower=trace(z,100000)
    require(not any(n in set(lower) for n in xs),
            'finite original has no merger with its curve companion by return')
    # Preserve the same original power equation after the return.
    av,bv,dv=affine(V);p=V.count('O')
    C=13*av+32*bv
    require(2**22*zs[17]-C==3**(k+p),'transported power equation')
    require(kappa(xs[17]+1)>R,'a fresh canonical restart exceeds the original')
    B=17
    require(3**(128-B-1)>2**(128+B+5),'uniform direct-price bound base')
    Uguard=(32*gu-13)%(32*du)
    require(pow(3,725,32*du)==Uguard,'power-unit guard')
    require(32*du==2**22,'power modulus')
    classes=[725+j*2**20 for j in range(9) if (725+j*2**20)%72 in (5,29)]
    require(len(classes)==2,'both original exponent classes intersect')
    # Native sign-change identity already at a short exact guard.
    a0,b0,d0=affine(W[:16]);a1,b1,d1=affine(V[:16])
    require(a0*27==a1 and a0*(-10)+b0==b1+d0 and d0==d1,
            'clock16 translation +1 identity')
    # The requested repair cannot treat a small translation as payment.
    require(xs[4]>R and zs[4]>R,'equal slopes and displacement3 do not pay')
    # k101 supplies a separate sign crossing with a different native word.
    k2=101;R2=(2**(k2+3)-4)//9
    z2=(3**k2+13)//32;x2=27*z2-10
    X=[x2];Z=[z2]
    for _ in range(91):X.append(T(X[-1]));Z.append(T(Z[-1]))
    require(X[83]==Z[83]-1 and X[90]==Z[90]+1 and X[91]==3*Z[91]+2,
            'independent adjacent translation crossing')
    require(min(rho(n) for n in X)>R2,'k101 earlier original prices remain high')
    data={'k':k,'upper_word':W,'lower_word':V,'z_guard':gu,'modulus':du,
          'power_guard':Uguard,'power_modulus':32*du,'exponent_classes':classes,
          'exponent_period':9*2**20,'return_companion_odd_count':p,
          'return_power_offset':C,'return_relation':'known z=3*target x-1',
          'original_source_head_clock':'k+25','original_companion_head_clock':'k+20',
          'companion_first_hit_from_curve':len(lower)-1,
          'scope':'Native infinite guarded return, no payment or global occurrence assertion.'}
    (HERE/'chart_splice.json').write_text(json.dumps(data,indent=2)+'\n')
    print(json.dumps(data,indent=2))

    H=['EEOOOOOOOOOOEEEOOOEOEE','EEOOOOOOOOOEEOOEOOEOEE']
    D=['OOOOOOOOOOOOEOEEEEEEEO','OOOOOOOOOOOEOOEEEEEEEO']
    F='OEEOEEEEOEO';G='EOEEOEOOOEE'
    seedW='EOEOO';seedV='EOEEO'
    out=[]
    for code in [(),(0,),(1,),(0,1)]:
        # The unknown target takes driver words; the known companion takes upper words.
        SW=W+''.join(D[j] for j in code)+G
        KV=V+''.join(H[j] for j in code)+F
        r1,m1,a1,b1=guard(SW,27,-10)
        r2,m2,a2,b2=guard(KV)
        require((r1,m1,a1,b1)==(r2,m2,a2,b2),'swapped-code literal merger')
        strong,sm,_,_=guard(SW+'O',27,-10)
        strong2,sm2,_,_=guard(KV+'O')
        require((strong,sm)==(strong2,sm2),'strong odd-endpoint joint guard')
        # Recover the complete words on U-1,U/9-1, so no role or seed is implicit.
        UW=seedW+SW;UV=seedV+KV
        aw,bw,mw=affine(UW);av,bv,mv=affine(UV)
        require(mw==mv and av==9*aw and bw-aw==bv-av,'whole quarter identity')
        ug=(32*strong-13)%(32*sm)
        # Bit lifting in the odd exponent class: ord_(2^n)(3)=2^(n-2), n>=3.
        bits=(32*sm).bit_length()-1
        ell=1
        for n in range(4,bits+1):
            if pow(3,ell,2**n)!=ug%(2**n):ell+=2**(n-3)
            require(pow(3,ell,2**n)==ug%(2**n),'power exponent bit lift')
        period=2**(bits-2)
        candidates=[ell+j*period for j in range(9) if (ell+j*period)%72 in (5,29)]
        require(len(candidates)==2,'strong guard intersects actual original class')
        L=len(SW)
        require(min(candidates)>=5*L+32,'uniform price lower bound applies')
        # Check finite native paths at a small positive representative. Actual power
        # originals follow from the exact joint guard and displayed equations.
        sample=strong+3*sm
        st=replay(27*sample-10,SW);kt=replay(sample,KV)
        require(st[-1]==kt[-1] and st[-1]%2==1,'small exact native calibration')
        out.append({'code':list(code),'curve_source_word':SW,'curve_known_word':KV,
            'curve_length':L,'full_quarter_source_word':UW,'full_quarter_known_word':UV,
            'full_quarter_length':len(UW),'shifted_carry':bw-aw,
            'weak_z_guard':r1,'weak_modulus':m1,'strong_z_guard':strong,
            'strong_z_modulus':sm,'strong_U_guard':ug,'strong_U_modulus':32*sm,
            'exponent_classes':candidates,'exponent_period':9*period,
            'uniform_price_threshold_k':5*L+32})
    (HERE/'swapped_absorption.json').write_text(json.dumps({'clauses':out,
        'scope':'Each fixed finite code has one actual guarded original family; occurrence remains open.'},indent=2)+'\n')
    print('Swapped absorption classes:',[(r['code'],r['full_quarter_length'],r['exponent_classes']) for r in out])


if __name__=='__main__':main()
