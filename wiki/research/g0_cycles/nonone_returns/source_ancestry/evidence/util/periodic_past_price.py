"""A ternary price for repeated mixed inverse motifs, with exact controls.

No repetition supplier or ordinary cycle closure is inferred.
"""
from itertools import product
import json
from mixed_ancestry import ternary_class, phase_class, vp, dyadic_selected, levels, predecessors
from closed_source_tests import OUT, require, GO
from past_closure_repair import rho
from fractions import Fraction as F


def closed_words(k):
    out=[]
    def visit(w,p):
        if len(w)==k:
            if p==0:
                out.append(w)
            return
        for a in (1,2):
            if (p,a) in GO:
                visit(w+(a,),GO[p,a])
    visit((),0)
    return out


def fixed_families():
    rows=[]
    for s,N in product((1,2),range(1,13)):
        if s==1:
            r=1 if N%2 else 2
            precision=3*N+r
            a,b=50,-553
        else:
            precision=4*N+2
            a,b=2,-7
        mc=ternary_class(a,b,precision)
        require(mc is not None,'nonempty exact parameter class')
        m=dyadic_selected(mc)
        require(m%128==70,'same forward interface survives')
        require((a*pow(2,24*m+3,3**precision)+b)%3**precision==0,'exact ancestry price')
        k=s+2
        z=F(23,5) if s==1 else F(-73,17)
        rate=F(2**(s+4),3**(s+2))**N
        alpha=-F(2)**(-s*N)+rate*F(20,17)
        beta=z+rate*(F(-143,17)-z)
        p=3 if (k*N)%2 else 0
        state=(-s*N,alpha,beta,p,0)
        require(phase_class(state)==mc,'phase price matches explicit divisibility')
        e=24*m+3
        require((e+5)//4<e and e//3+1<e,'price does not reach zero')
        rows.append(dict(s=s,N=N,m_residue=mc[0],m_modulus=mc[1],
                         minimum_joint_m=m,ordinary_debt=e,
                         required_v3=precision,debt_drop=s*N,
                         ternary_and_dyadic_classes_compatible=True))
    return rows


def motif_tests():
    data=[]
    count=0
    for k in range(2,15):
        ww=closed_words(k)
        pairs=[(a,b) for a,b in product(ww,repeat=2) if sum(a)>sum(b)]
        if not pairs:
            continue
        worst=None
        checked=0
        for m in (1,2,3,10):
            e=24*m+3
            if e<3*k+8:
                continue
            Q=2**e
            L=(3*Q-143)//17
            for al,be in pairs:
                A,B=sum(al),sum(be)
                Da,Db=2**A-3**k,2**B-3**k
                ra,rb=rho(al),rho(be)
                J=Da*Db*L+Q*ra*Db-rb*Da
                require(J!=0,'no resonant motif in claimed range')
                require(abs(J)<2*Q*16**k,'absolute numerator bound')
                nu=vp(abs(J),3)
                N=nu//k
                partial=0
                peak=0
                for a,b in zip(al[::-1],be[::-1]):
                    partial+=a-b
                    peak=max(peak,partial)
                drop=N*(A-B)+peak
                require(drop<e,'repeated motif cannot reach zero debt')
                require(2*(A-B)<=k and 2*peak<=k+2,'grammar count prices')
                row=dict(m=m,e=e,k=k,left=''.join(map(str,al)),
                         right=''.join(map(str,be)),v3_J=nu,
                         max_complete_repeats=N,conservative_max_drop=drop)
                if worst is None or drop>worst['conservative_max_drop']:
                    worst=row
                checked+=1
        count+=checked
        data.append(dict(k=k,closed_words=len(ww),ordered_motifs=len(pairs),
                         checked=checked,largest_drop=worst))
    return dict(checked=count,by_length=data)


def switch_packet():
    """One inverse 222/122 block, then N inverse 2222/1122 blocks."""
    rows=[]
    for N in range(1,13):
        precision=4*N+4
        mc=ternary_class(160,-749,precision)
        require(mc is not None,'mixed packet class')
        require(mc[0]%9==2,'same first mixed branch')
        m=dyadic_selected(mc)
        modulus=3**(precision+1)
        q=pow(2,24*m+3,modulus)
        old=(50*q-553)%modulus
        require(old%3**6==0 and old%3**7!=0,'original frozen invariant has v3 six')
        require((160*q-749)%3**precision==0,'new invariant arbitrarily divisible')
        rate=F(64,81)**N
        state=(-1-2*N,-F(2)**(-1-2*N)+rate*F(640,459),
               F(-73,17)-rate*F(2996,459),3,0)
        require(phase_class(state)==mc,'switched endpoint phase residue')
        e=24*m+3
        require(1+2*((e+3)//6)<e,'whole switched packet has original-debt price')
        rows.append(dict(N=N,m_residue=mc[0],m_modulus=mc[1],
                         minimum_joint_m=m,original_invariant_v3=6,
                         next_invariant_v3_at_least=4*N+1,
                         debt_drop=1+2*N))
    return rows


def changing_forms():
    motifs=[((2,)*6,(1,2,2)*2),((2,)*4,(1,1,2,2))]
    coeff=[]
    for al,be in motifs:
        da,db=2**sum(al)-3**len(al),2**sum(be)-3**len(be)
        coeff.append((da*db,rho(al)*db,-rho(be)*da))
    def form(s,z):
        c,q,r=z
        return (c*s[1]+q*F(2)**s[0],c*s[2]+r)
    _,ll=levels(7)
    rows=resets=0
    for layer in ll:
        for s,mc,path in layer:
            for old,cc,a,b in predecessors(s,mc):
                for c,q,r in coeff:
                    j=form(s,(c,q,r))
                    jo=form(old,(c,q,r))
                    expect=(2**b*j[0]+F(2)**(s[0]+b-a)*(c+(3-2**a)*q),
                            2**b*j[1]+(3-2**b)*r-c)
                    require((3*jo[0],3*jo[1])==expect,'exact inverse row form')
                    rows+=1
            (c1,q1,r1),(c2,q2,r2)=coeff
            j1,j2=form(s,coeff[0]),form(s,coeff[1])
            expect=(c2*j1[0]+F(2)**s[0]*(c1*q2-c2*q1),
                    c2*j1[1]+c1*r2-c2*r1)
            require((c1*j2[0],c1*j2[1])==expect,'same-cut motif change')
            resets+=1
    return dict(symbolic_row_checks=rows,symbolic_switch_checks=resets)


def main():
    result=dict(fixed_families=fixed_families(),arbitrary_motifs=motif_tests(),
                switched_packet=switch_packet(),changing_forms=changing_forms())
    (OUT/'periodic_past_price.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))


if __name__=='__main__':
    main()
