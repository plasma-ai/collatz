"""Exact sparse rotation defects and original-unit denominator certificates."""
from checks import require
import json
from fractions import Fraction as F
from itertools import product
from math import gcd, prod
from pathlib import Path

from signed_tests import carry_test, rational

OUT = Path(__file__).resolve().parents[1] / 'output'


def rotate(w, j):
    return w[j:]+w[:j]


def numerator(w, m=3):
    C,P=0,1
    for a in w:
        C=m*C+P
        P*=2**a
    return C,P


def primitive(w):
    return all(rotate(w,j)!=w for j in range(1,len(w)))


def signed_swap_flux(w, shift, m=3):
    """Construct a signed local boundary sum without testing fixed points."""
    current=w[:]
    target=rotate(w,shift)
    C0,P=numerator(current,m)
    terms=[]
    for i in range(len(w)):
        if current[i]==target[i]:
            continue
        j=next(j for j in range(i+1,len(w)) if current[j]==target[i])
        while j>i:
            k=j-1
            a,b=current[k:k+2]
            term=(2**b-2**a)*2**sum(current[:k])*m**(len(w)-k-2)
            before,_=numerator(current,m)
            current[k],current[k+1]=current[k+1],current[k]
            after,_=numerator(current,m)
            require(after-before==term, 'after-before==term')
            terms.append({'position':k,'before':[a,b],'term':str(term)})
            j-=1
    require(current==target, 'current==target')
    C1,P1=numerator(current,m)
    require(P1==P and C1-C0==sum(int(t['term']) for t in terms), "P1==P and C1-C0==sum(int(t['term']) for t in terms)")
    D=abs(P-m**len(w))
    flux=C1-C0
    return {'shift':shift,'terms':terms,'term_count':len(terms),
            'positive_terms':sum(int(t['term'])>0 for t in terms),
            'negative_terms':sum(int(t['term'])<0 for t in terms),
            'flux':str(flux),'gcd_D_flux':str(gcd(D,flux)),
            'all_terms_coprime_D':all(gcd(D,int(t['term']))==1 for t in terms)}


def sparse_edit_flux(base, edits, shift, m=3):
    r=len(base)
    bad={0}
    for i in edits:
        bad.add((i+1)%r)
        bad.add((i+1-shift)%r)
    cut=next(i for i in range(r) if i not in bad)
    other=(cut+shift)%r
    source,target=rotate(base,cut),rotate(base,other)
    diff=[i for i in range(r) if source[i]!=target[i]]
    require(len(diff)==2 and diff[1]==diff[0]+1, 'len(diff)==2 and diff[1]==diff[0]+1')
    k=diff[0]
    first=(2**source[k+1]-2**source[k])*2**sum(source[:k])*m**(r-k-2)
    require(numerator(target,m)[0]-numerator(source,m)[0]==first, 'numerator(target,m)[0]-numerator(source,m)[0]==first')
    terms=[{'kind':'mechanical_pair','term':str(first)}]
    w=base[:]
    for i in edits:
        before=w[:]
        w[i],w[i+1]=w[i+1],w[i]
        for current_cut,sign in ((cut,-1),(other,1)):
            u,v=rotate(before,current_cut),rotate(w,current_cut)
            k=(i-current_cut)%r
            require(k<r-1, 'k<r-1')
            require(u[k]==v[k+1] and u[k+1]==v[k], 'u[k]==v[k+1] and u[k+1]==v[k]')
            delta=(2**u[k+1]-2**u[k])*2**sum(u[:k])*m**(r-k-2)
            require(numerator(v,m)[0]-numerator(u,m)[0]==delta, 'numerator(v,m)[0]-numerator(u,m)[0]==delta')
            terms.append({'kind':'edited_pair','cut':current_cut,'original_position':i,
                          'term':str(sign*delta)})
    flux=sum(int(t['term']) for t in terms)
    require(flux==numerator(rotate(w,other),m)[0]-numerator(rotate(w,cut),m)[0], 'flux==numerator(rotate(w,other),m)[0]-numerator(rotate(w,cut),m)[0]')
    _,P=numerator(base,m)
    D=abs(P-m**r)
    return {'cuts':[cut,other],'terms':terms,'term_count':len(terms),
            'positive_terms':sum(int(t['term'])>0 for t in terms),
            'negative_terms':sum(int(t['term'])<0 for t in terms),
            'flux':str(flux),'gcd_D_flux':str(gcd(D,flux)),
            'all_terms_coprime_D':all(gcd(D,int(t['term']))==1 for t in terms)}


def defects(w, m=3):
    r=len(w)
    C,P=numerator(w,m)
    D=abs(P-m**r)
    g=gcd(C,D)
    divisor=D
    edges=[]
    min_hamming=r
    for j in range(1,r):
        v=rotate(w,j)
        diff=[i for i in range(r) if w[i]!=v[i]]
        min_hamming=min(min_hamming,len(diff))
        if len(diff)!=2:
            continue
        i,k=diff
        require(w[i]==v[k] and w[k]==v[i], 'w[i]==v[k] and w[k]==v[i]')
        d=abs(w[i]-w[k])
        U=w[i+1:k]
        V=w[k+1:]+w[:i]
        CU,PU=numerator(U,m)
        CV,PV=numerator(V,m)
        bounds=[(2**d-1)*(m*CU+PU),(2**d-1)*(m*CV+PV)]
        require(all(b%g==0 for b in bounds), 'all(b%g==0 for b in bounds)')
        divisor=gcd(divisor,*bounds)
        # Direct adjacent-block numerator identity, before removal of units.
        a,b=w[i],w[k]
        first=[a]+U+[b]
        second=[b]+U+[a]
        CF,_=numerator(first,m)
        CS,_=numerator(second,m)
        require(CF-CS==(2**a-2**b)*(m*CU+PU), 'CF-CS==(2**a-2**b)*(m*CU+PU)')
        edges.append({'shift':j, 'positions':[i,k], 'exponent_gap':d,
                      'arc_lengths':[len(U),len(V)],
                      'reduced_defects':list(map(str,bounds))})
    require(divisor%g==0, 'divisor%g==0')
    return {'length':r,'total_exponent':sum(w),'D':str(D),
            'numerator_gcd':str(g),'original_unit_denominator':str(D//g),
            'sparse_defect_bound':str(divisor),'two_mismatch_shifts':len(edges),
            'minimum_rotation_hamming':min_hamming,'edges':edges}


def mechanical(r,b,t=1,d=1):
    require(0<b<r and gcd(r,b)==1, '0<b<r and gcd(r,b)==1')
    return [t+d*((j+1)*b//r-j*b//r) for j in range(r)]


def mechanical_check(r,b,t=1,d=1,m=3):
    w=mechanical(r,b,t,d)
    shift=(-pow(b,-1,r))%r
    v=rotate(w,shift)
    require(v[0]==t+d and v[-1]==t, 'v[0]==t+d and v[-1]==t')
    require(w[0]==t and w[-1]==t+d, 'w[0]==t and w[-1]==t+d')
    require(w[1:-1]==v[1:-1], 'w[1:-1]==v[1:-1]')
    # Rotate the cut so the two changed letters are adjacent at the front.
    wa=rotate(w,r-1)
    va=rotate(v,r-1)
    C,P=numerator(w,m)
    Ca,Pa=numerator(wa,m)
    Cb,Pb=numerator(va,m)
    require(Pa==Pb==P, 'Pa==Pb==P')
    require(Ca-Cb==2**t*(2**d-1)*m**(r-2), 'Ca-Cb==2**t*(2**d-1)*m**(r-2)')
    D=abs(P-m**r)
    g=gcd(C,D)
    require((2**d-1)%g==0, '(2**d-1)%g==0')
    if d in (1,2) and m==3:
        require(g==1, 'g==1')
        # These nonconstant words cannot have positive D=1: elementary
        # factorization gives 2^A-3^r=1 only at r=1,A=2.
        if P>m**r:
            require(D>1, 'D>1')
    if d in (1,2,3,5,7) and m==3 and P>m**r:
        # d=1 or 2^d-1 prime: the proved divisor/factorization corollary.
        require(g<D, 'g<D')
    return {'r':r,'b':b,'t':t,'d':d,'m':m,'shift':shift,
            'D':str(D),'gcd':str(g),'denominator':str(D//g)}


def perturbed_balanced():
    w=mechanical(306,179)
    edits=[]
    for target in (3,39,78,117,156,195,234,273):
        i=next(i for i in range(target,target+8) if w[i]!=w[i+1])
        w[i],w[i+1]=w[i+1],w[i]
        edits.append(i)
    x=rational([2**a for a in w])
    require(primitive(w), 'primitive(w)')
    require(min(x)>1025, 'min(x)>1025')
    cert=defects(w)
    require(cert['minimum_rotation_hamming']>2, "cert['minimum_rotation_hamming']>2")
    require(cert['two_mismatch_shifts']==0, "cert['two_mismatch_shifts']==0")
    require(int(cert['original_unit_denominator'])>1, "int(cert['original_unit_denominator'])>1")
    cert.update({'word':w,'adjacent_swaps':edits,
                 'minimum':str(min(x)),'maximum':str(max(x)),
                 'spread':str(max(x)/min(x))})
    flux=signed_swap_flux(w,253)
    require(flux['gcd_D_flux']=='1', "flux['gcd_D_flux']=='1'")
    cert['signed_flux']=flux
    sparse=sparse_edit_flux(mechanical(306,179),edits,253)
    require(sparse['term_count']==17, "sparse['term_count']==17")
    require(sparse['gcd_D_flux']=='1', "sparse['gcd_D_flux']=='1'")
    cert['sparse_signed_flux']=sparse
    carry=carry_test('unbalanced306',[2**a for a in w],steps=20)
    cert['first_negative_ternary_tail']=carry['first_negative_tail']
    cert['certified_exit_depth']=carry['certified_exit_depth']
    return cert


def primitive_binary_counterexample():
    # Refute extrapolation of the full-denominator theorem from mechanical
    # words to all primitive binary exponent words. Stop at the first witness.
    for r in range(3,15):
        for bits in product((1,2),repeat=r):
            w=list(bits)
            C,P=numerator(w)
            D=P-3**r
            if D<=1 or gcd(C,D)==1 or not primitive(w):
                continue
            result=defects(w)
            result['word']=w
            result['phases']=list(map(str,rational([2**a for a in w])))
            flux=signed_swap_flux(w,1)
            require(flux['all_terms_coprime_D'], "flux['all_terms_coprime_D']")
            require(int(flux['gcd_D_flux'])>1, "int(flux['gcd_D_flux'])>1")
            result['signed_flux']=flux
            return result
    raise AssertionError('No witness in the stated finite test; no failure inferred')


def one_edit_counterexample():
    for r in range(3,26):
        for b in range(1,r):
            if gcd(r,b)!=1:
                continue
            base=mechanical(r,b)
            for i in range(r-1):
                if base[i]==base[i+1]:
                    continue
                w=base[:]
                w[i],w[i+1]=w[i+1],w[i]
                C,P=numerator(w)
                D=P-3**r
                if D<=1 or gcd(C,D)==1 or not primitive(w):
                    continue
                return {'base':base,'word':w,'edit_position':i,
                        'D':str(D),'numerator':str(C),'gcd':str(gcd(C,D)),
                        'denominator':str(D//gcd(C,D)),
                        'sparse_signed_flux':sparse_edit_flux(base,[i],(-pow(b,-1,r))%r)}
    return {'found':False,'maximum_length_tested':25}


def main():
    checks=[]
    for r in range(2,26):
        for b in range(1,r):
            if gcd(r,b)!=1:
                continue
            for d in (1,2,3,4,5,7):
                for m in (3,5):
                    checks.append(mechanical_check(r,b,1,d,m))
    large=mechanical_check(306,179)
    controls=[]
    for name,w,m,c in [('terminal',[2],3,1),('rat_19_5',[1,1,3],3,1),
                       ('rat_5_7',[1,3],3,1),('plus5_13',[1,1,5],5,1),
                       ('plus5_17',[1,3,3],5,1),('minus3_1',[1],3,-1),
                       ('minus3_5',[1,2],3,-1),
                       ('minus3_17',[1,1,1,2,1,1,4],3,-1)]:
        row=defects(w,m)
        row.update({'name':name,'word':w,'m':m,'c':c})
        controls.append(row)
    # Threshold ten has no exponent word. Check the unremoved threshold
    # swap identity instead of replacing ten by a dyadic threshold.
    q=[2,2,2,2,4,4,2,4,10]
    require(all(t.denominator==1 for t in rational(q)), 'all(t.denominator==1 for t in rational(q))')
    threshold={'q':q,'D':prod(q)-3**len(q),'full_dyadic_hypothesis':False,
               'two_mismatch_rotation_shifts':sum(sum(a!=b for a,b in zip(q,rotate(q,j)))==2
                                                for j in range(1,len(q)))}
    result={'mechanical_cases_checked':len(checks),'mechanical_checks':checks,
            'balanced306':large,'controls':controls,'threshold10':threshold,
            'unbalanced_high_profile':perturbed_balanced(),
            'primitive_binary_counterexample':primitive_binary_counterexample(),
            'one_edit_full_denominator_counterexample':one_edit_counterexample()}
    (OUT/'rotation_defect.json').write_text(json.dumps(result,indent=2)+'\n')
    summary={k:v for k,v in result.items() if k!='mechanical_checks'}
    summary['unbalanced_high_profile']={k:v for k,v in result['unbalanced_high_profile'].items()
                                       if k not in ('word','minimum','maximum','spread','signed_flux',
                                                    'sparse_signed_flux')}
    summary['unbalanced_high_profile']['signed_flux']={k:v for k,v in
        result['unbalanced_high_profile']['signed_flux'].items() if k not in ('terms','flux')}
    summary['unbalanced_high_profile']['sparse_signed_flux']={k:v for k,v in
        result['unbalanced_high_profile']['sparse_signed_flux'].items() if k not in ('terms','flux')}
    summary['unbalanced_high_profile']['min_gt_1025']=True
    print(json.dumps(summary,indent=2))


if __name__=='__main__':
    main()
