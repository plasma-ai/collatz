"""First tests of geometric-stack separation with actual large divisors."""
from collections import defaultdict
from itertools import combinations,product
import json
from affine_responses import Source,Q,Z,ASSETS,HERE,need
from wrapped_responses import form,height


def bits(x):
    x=Q(x)
    return max(abs(x.numerator).bit_length(),x.denominator.bit_length(),1)


def stack_value(a,N,exponents):
    return a*sum((Z(1)<<(N*j) for j in exponents),Z(0))


def check_stack(A,N,ee,B,M,ff):
    H=max(bits(A),bits(B),1)
    e=sorted([N*j for j in ee],reverse=True)
    f=sorted([M*j for j in ff],reverse=True)
    total=A*sum((Z(1)<<j for j in e),Z(0))-B*sum((Z(1)<<j for j in f),Z(0))
    applicable=min(N,M)>8*H+16 and e[0]>=min(N,M) and f[0]>=min(N,M)
    small=abs(total)<=(Z(1)<<H)
    first=A*(Z(1)<<e[0])-B*(Z(1)<<f[0])
    if applicable and small:
        need(first==0,'highest terms of separated stacks cancel exactly')
        # A second LARGE term, rather than the exponent-zero middle term.
        e2=e[1] if len(e)>1 and e[1]>=min(N,M) else None
        f2=f[1] if len(f)>1 and f[1]>=min(N,M) else None
        if e2 is not None and f2 is not None:
            need(A*(Z(1)<<e2)==B*(Z(1)<<f2),'second separated terms cancel exactly')
            need(N==M,'two cancellations force the same step')
        elif (e2 is None)!=(f2 is None):
            raise ArithmeticError('one unmatched large second term cannot be small')
    return dict(applicable=applicable,small=small,zero=not total,first_zero=not first,H=H)


def main():
    word=json.loads((ASSETS/'residual_inputs.json').read_text())['low'][1]['word']
    src=Source(word)
    byheight=defaultdict(list)
    for i in range(src.K):
        byheight[height(src,i)].append(i)
    reports=[]
    for p,q in ((1,1),(1,2),(2,1)):
        fs=[]
        for a,N in product((0,2,5,9),(1024,1025)):
            ha=height(src,a)
            for b,c in product(byheight[ha+q*N][:2],byheight[ha+(p+q)*N][:2]):
                f=form(src,(a,b,c))
                if not f:
                    continue
                sg=1 if f['coeff'][c]>0 else -1
                f['u']*=sg
                f['N']=N
                need(f['div']==(Z(1)<<N)-1,'actual huge primitive divisor retained')
                fs.append(f)
        counts=dict(comparisons=0,applicable=0,small_top=0,small_middle=0)
        examples=[]
        for f,g in combinations(fs,2):
            a,b,c=f['labels']; ap,bp,cp=g['labels']
            # mu with a signed local exponent is represented from the common root.
            Pc=src.mu(0,cp)/src.mu(0,c)
            Pb=src.mu(0,bp)/src.mu(0,b)
            top=check_stack(f['u'],f['N'],range(p,p+q),g['u']*Pc,g['N'],range(p,p+q))
            middle=check_stack(f['u'],f['N'],range(p+q),g['u']*Pb,g['N'],range(p+q))
            counts['comparisons']+=1
            counts['applicable']+=top['applicable'] and middle['applicable']
            counts['small_top']+=top['applicable'] and top['small']
            counts['small_middle']+=middle['applicable'] and middle['small']
            if len(examples)<3 and top['applicable'] and top['small']:
                examples.append(dict(labels=[list(f['labels']),list(g['labels'])],
                    divisor_exponents=[f['N'],g['N']],units=[str(f['u']),str(g['u'])],
                    top=top,middle=middle))
        reports.append(dict(p=p,q=q,forms=len(fs),counts=counts,examples=examples))
        print('large actual divisors',p,q,len(fs),counts,flush=True)
    # Exact algebraic countertest to replacing an unmatched tail by zero.
    algebra=[]
    for p,q in ((1,1),(1,2),(2,1),(2,3)):
        N=1024; M=N+1
        # Match the highest top terms; the next bit must be retained.
        shift=p+q-1
        top=check_stack(Q(Z(1)<<shift),N,range(p,p+q),Q(1),M,range(p,p+q))
        mid=check_stack(Q(Z(1)<<shift),N,range(p+q),Q(1),M,range(p+q))
        need(top['first_zero'],'declared leading-term match')
        if q>=2:
            need(not top['small'],'a nonmatching second top bit is large')
        if q==1 and p>=2:
            need(top['zero'] and not mid['small'],'pure-power top leaves a large middle bit')
        if p==q==1:
            need(top['zero'] and mid['small'],'unit-bottom exception retained')
        algebra.append(dict(p=p,q=q,top=top,middle=mid))
    need(any(r['counts']['small_top'] for r in reports),'actual small-stack branch tested')
    (HERE/'large_divisors.json').write_text(json.dumps(dict(actual=reports,algebraic=algebra),indent=2)+'\n')
    print('geometric-stack first tests passed',flush=True)


if __name__=='__main__':
    main()
