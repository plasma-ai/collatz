"""Exact checks of the one-charge residual bound and its tested supplier.

The fixed-dimensional Evertse constant is not a computational assertion.
All tests below are integer identities, content prices, or finite controls.
"""

from checks import require
from paths import OUT, ROOT, SHARED
import json
import math
from fractions import Fraction as F
from pathlib import Path

from reciprocal_products import build, chain, realizer, word_from_blocks, v2, v3, out, height

HERE = OUT
A=math.log2(3)


def primitive(U,V,D,K):
    aa,zz=3**D*U,(1 << K)*V
    rr=zz-aa
    require(aa>0 and zz>0 and rr, 'center_charge: aa>0 and zz>0 and rr')
    gg=math.gcd(aa,rr)
    pp,qq=aa//gg,rr//gg
    require(math.gcd(pp,qq)==1 and pp+qq==zz//gg, 'center_charge: math.gcd(pp,qq)==1 and pp+qq==zz//gg')
    require(2**v2(gg)*out(pp)<=U, 'center_charge: 2**v2(gg)*out(pp)<=U')
    require(F(2**v2(gg)*out(pp),2**v2(V))<=U, 'center_charge: F(2**v2(gg)*out(pp),2**v2(V))<=U')
    return gg,pp,qq


def combined_debt():
    count=0
    for u in range(1,49):
        for v in range(1,49):
            for d in range(1,5):
                for k in range(1,5):
                    if (1 << k)*v==3**d*u:
                        continue
                    primitive(u,v,d,k)
                    count+=1
    return dict(exact_cases=count,
                assertion='2^v2(g) out(P) <= U, with full common content')


def sharpness():
    rows=[]
    for j in [0,1,8,32,128]:
        edges=[(3,2,1),(2,7,65)]+[(1,2,1)]*j
        ms,ns,ss,us,ts=build(1,edges)
        require(ms[-1]==1 and ns[-1]==9+2*j and ss[-1]==5+j, 'center_charge: ms[-1]==1 and ns[-1]==9+2*j and ss[-1]==5+j')
        n,s=ns[-1],ss[-1]
        q0=F((1 << n)-3**s-1,3**s)
        require(q0>0 and q0.denominator==3**s, 'center_charge: q0>0 and q0.denominator==3**s')
        U=q0.denominator+q0.numerator
        V=q0.denominator
        g,p,q=primitive(U,V,s,n)
        require(p==(1 << n)-1 and q==1 and g==3**s, 'center_charge: p==(1 << n)-1 and q==1 and g==3**s')
        require(out(p)==p, 'center_charge: out(p)==p')
        rows.append(dict(cycle_repetitions=j,N=n,S=s,
                         center_height=height(q0),center_per_clock=height(q0)/n,
                         primitive_residual_outside=out(q),
                         full_word_seed_seven=True))
    return rows


def actual_raw(kind,j):
    ds=list(range(8,9+j)) if kind=='regular' else [10+6*i for i in range(j+1)]
    stretches=[[0]]*j if kind=='regular' else [[0]+[1,1,0]*((ds[i+1]-1)//3) for i in range(j)]
    word=word_from_blocks(ds,stretches+[[0]])
    seed=realizer(word)
    m=(seed+1)>>ds[0]
    shift=1 << (len(word)-ds[0])
    while m%3==0:
        m+=shift
    row=chain(ds,stretches,m)
    edges=list(zip(row['Dl'],row['Kl'],row['A']))
    require(shift==1 << (sum(row['Kl'])+1), "center_charge: shift==1 << (sum(row['Kl'])+1)")
    require(all(math.gcd(c,6)==1 and c**1000<=1 << (951*k) for d,k,c in edges), 'center_charge: all(math.gcd(c,6)==1 and c**1000<=1 << (951*k) for d,k,c in edges)')
    return m,edges,ds,stretches


def prices():
    results=[]
    for kind in ['regular','burst']:
        for j in [8,16,32,64,128]:
            M,edges,ds,stretches=actual_raw(kind,j)
            ms,ns,ss,us,ts=build(M,edges)
            Bj=((us[j]-M)*3**ss[j]).numerator
            for e in sorted(set([0,j//4,j//2,3*j//4,j-2])):
                ratio=ts[e+1]/ts[e]
                q0=us[e]-M+ts[e]/(1-ratio)
                L,u=q0.denominator,q0.numerator
                require(0<q0<1 and L%2, 'center_charge: 0<q0<1 and L%2')
                require(e==0 or v3(L)==ss[e], 'center_charge: e==0 or v3(L)==ss[e]')
                R=L*Bj-3**ss[j]*u
                require(R<0, 'center_charge: R<0')
                require(v2(abs(R))==ns[e]+2*edges[e][1], 'center_charge: v2(abs(R))==ns[e]+2*edges[e][1]')
                require(v3(abs(R))==v3(L), 'center_charge: v3(abs(R))==v3(L)')
                gg,p,q=primitive(L*M+u,L*ms[j],ss[j],ns[j])
                require(out(q)==out(R)//out(gg), 'center_charge: out(q)==out(R)//out(gg)')
                paid=(M+1)*L*out(q)
                require(paid>=2**(ns[e]+2*edges[e][1])*out(R), 'center_charge: paid>=2**(ns[e]+2*edges[e][1])*out(R)')
                # Every retained curvature is expanded and primitive before
                # its coefficient price is added.
                cores=[]
                for n in range(e+2,j):
                    curvature=ratio*ts[n-1]-ts[n]
                    require(curvature>0, 'center_charge: curvature>0')
                    core=out(curvature.numerator)
                    if kind=='regular':
                        require(core==3**(n-e-1)-2**(n-e-1), 'center_charge: core==3**(n-e-1)-2**(n-e-1)')
                    cores.append(core)
                coeff_product=math.prod(cores)
                crt_bits=None
                if kind=='regular':
                    Z=3**edges[e+1][0]-(1 << edges[e][1])
                    require(L==3**ss[e]*Z, 'center_charge: L==3**ss[e]*Z')
                    scale=3**(ss[j]-ss[e+2])
                    require(F(1,3)*(1-ratio)*scale<=out(R)<=scale, 'center_charge: F(1,3)*(1-ratio)*scale<=out(R)<=scale')
                    require(math.gcd(L,out(R))==1, 'center_charge: math.gcd(L,out(R))==1')
                    # This additional actual source pays its full height and
                    # forces the primitive outside gcd to one, without factoring.
                    if e==j//2:
                        mod=out(R)
                        shift=1 << (ns[j]+1)
                        t=((1-L*M-u)*pow(L*shift,-1,mod))%mod if mod>1 else 0
                        Mc=M+shift*t
                        while Mc%3==0:
                            Mc+=shift*mod
                        ctrl=chain(ds,stretches,Mc)
                        gc,pc,qc=primitive(L*Mc+u,L*ctrl['banks'][-1],ss[j],ns[j])
                        require(out(gc)==1 and out(qc)==out(R), 'center_charge: out(gc)==1 and out(qc)==out(R)')
                        crt_bits=Mc.bit_length()
                results.append(dict(kind=kind,j=j,e=e,N=ns[j],S=ss[j],
                    original_source_bits=M.bit_length(),center_height=height(q0),
                    curvature_product_height=math.log2(coeff_product),
                    unprimitive_residual_outside_height=math.log2(out(R)),
                    primitive_residual_outside_height=math.log2(out(q)),
                    outside_gcd_height=math.log2(out(gg)),
                    paid_charge=math.log2(paid),
                    coefficient_only_charge=height(q0)+math.log2(coeff_product),
                    paid_charge_per_clock=math.log2(paid)/ns[j],
                    gcd_free_control_source_bits=crt_bits))
    return results


if __name__=='__main__':
    result=dict(combined_debt=combined_debt(),sharpness=sharpness(),
                prices=prices(),
                limiting_paid_lower_coefficients=dict(
                    regular=A*A/(2*A-1),
                    burst=A*A/(1.2*(2*A-1.2))))
    (HERE/'center_charge_results.json').write_text(json.dumps(result,indent=2)+'\n')
    print(result['combined_debt'])
    print('sharpness',result['sharpness'])
    print('paid lower coefficients',result['limiting_paid_lower_coefficients'])
    for r in result['prices']:
        if r['j'] in [32,128] and r['e']==r['j']//2:
            print(r)
