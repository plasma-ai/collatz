"""Exact proof-support for the buffered binary family, and fixed first tests.

The arbitrary-length argument is in the accompanying proof; these are its symbolic affine
identities, prefix inequalities, and finite literal instances. No cycle search
or conjectural threshold is imported.
"""
from reach import F,HERE,ASSETS,aff,comp,data,check,parses
from itertools import product
from math import gcd
import json

T=(F(125,108),F(-71,108))
S=(F(125,128),F(3,128))
U=tuple(map(int,'11221211'))
V=tuple(map(int,'12112311121'))


def packet(n):
    return U+(2,)*(n+4),V+(2,)*n+(3,)


def literal(w):
    D,N,xs=data(w)
    check(D>0,'positive full determinant')
    check(all(x>0 and x.numerator%2 and x.denominator%2 for x in xs),'positive literal odd phases')
    for i,e in enumerate(w):
        check(2**e*xs[(i+1)%len(w)]==3*xs[i]+1,'every row and seam')
    return D,N,xs


def main():
    check(comp(S,aff(U)[-1])==comp(aff(V)[-1],T),'entry')
    check(comp(S,aff((2,))[-1])==comp(aff((2,))[-1],S),'loop')
    check(comp(T,aff((2,)*4)[-1])==comp(aff((3,))[-1],S),'exit')
    a,c=aff(U)[-1]
    differences=[]
    for j,p in enumerate(aff(V)[:-1]):
        z=comp(p,T); diff=(a-z[0],c-z[1])
        check(diff[0]>0 and diff[1]>0,'entry domination for all X>0')
        differences.append(dict(j=j,difference=list(map(str,diff))))
    coeff=tuple(F(n,216) for n in (331,27,210,-352))
    check(sum(coeff)==1,'mass one')
    pfx=aff(U[:3])
    check(tuple(sum(ci*pi[j] for ci,pi in zip(coeff,pfx)) for j in (0,1))==T,'four actual phases')
    fixtures=[]
    for indices in [(1,),(2,),(0,1),(0,)*20+(1,),(0,1,2),(0,0,2,1),(1,4,2)]:
        pairs=[packet(n) for n in indices]
        w=sum((p[0] for p in pairs),()); v=sum((p[1] for p in pairs),())
        D,N,x=literal(w); Dt,Nt,y=literal(v)
        check((len(w),sum(w))==(len(v),sum(v)),'same counts')
        check(comp(T,aff(w)[-1])==comp(aff(v)[-1],T),'full functional seam')
        check(T[0]*x[0]+T[1]==y[0] and max(y)<max(x),'positive complete maximum descent')
        fixtures.append(dict(parameters=indices,K=len(w),A=sum(w),coprime=gcd(len(w),sum(w))==1,
                             minimum=str(min(x)),maximum=str(max(x)),target_maximum=str(max(y)),
                             minimum_bounds=(int(min(x)),int(min(x))+1),conductor=x[0].denominator))
    # Each new identity is multiplier-three-specific, checked separately.
    defects=[]
    for name,left,right in [
        ('entry',comp(S,aff(U,5)[-1]),comp(aff(V,5)[-1],T)),
        ('loop',comp(S,aff((2,),5)[-1]),comp(aff((2,),5)[-1],S)),
        ('exit',comp(T,aff((2,)*4,5)[-1]),comp(aff((3,),5)[-1],S))]:
        defects.append(dict(name=name,difference=[str(left[0]-right[0]),str(left[1]-right[1])]))
    # Arbitrarily long buffers cannot fit a finite control word, so this parse
    # checks every possible packet length within each control's full primitive word.
    ctr=json.loads((ASSETS/'controls.json').read_text())
    controls=[]
    for c in ctr:
        w=tuple(c['word'])
        blocks=[packet(n)[0] for n in range(max(0,len(w)-11))]
        controls.append(dict(name=c['name'],covered=parses(w,blocks)))
    check(not any(c['covered'] for c in controls),'control-language exclusion')
    out=dict(T=list(map(str,T)),S=list(map(str,S)),entry_source=U,entry_target=V,
             entry_maximum_differences=differences,four_phase_coefficients=list(map(str,coeff)),
             fixtures=fixtures,multiplier5_defects=defects,controls=controls)
    (HERE/'buffers.json').write_text(json.dumps(out,indent=2)+'\n')
    for f in fixtures:
        print('fixture',len(f['parameters']),f['K'],f['A'],'coprime',f['coprime'],'min bounds',f['minimum_bounds'])
    print('multiplier5 defects',defects)
    print('all buffer identities, maximum bounds, literal fixtures and controls passed')


if __name__=='__main__':
    main()
