"""First test of the repaired local ratio after simultaneous leading elimination."""
from collections import defaultdict
from itertools import product,combinations
from math import gcd
import json
from affine_responses import Source,Q,Z,PERMS,ASSETS,HERE,need,log2
from wrapped_responses import form,height


def triangle(src,labs):
    a,b,c=labs
    m=height(src,c)-height(src,b)
    d=height(src,b)-height(src,a)
    need(m>0 and d>0,'ordered height clusters')
    f=form(src,labs)
    if not f:
        return None
    sg=1 if f['coeff'][c]>0 else -1
    u=sg*f['u']
    g=(Z(1)<<gcd(m,d))-1
    U=u/g
    A=U*(Z(1)<<(m+d)); B=U*(Z(1)<<m)
    f.update(m=m,d=d,g=g,U=U,u=u,
             key=(A*src.mu(0,b),A*src.mu(0,c),B*src.mu(0,c)))
    return f


def examine(src,low,mid,high):
    groups=defaultdict(list)
    for labs in product(low,mid,high):
        f=triangle(src,labs)
        if f:
            groups[f['key']].append(f)
    counts={};examples=[];identities=0
    targets={'positive':0,'negative':0,'zero_beta':0,'zero_carry':0}
    for group in groups.values():
        for f,g in combinations(group,2):
            if f['labels'][1]>g['labels'][1]:
                f,g=g,f
            a,b,c=f['labels']; ap,bp,cp=g['labels']
            P=src.mu(b,bp)
            delta=g['m']-f['m']
            need(f['d']==g['d'],'simultaneous leading cancellation gives equal lower height gaps')
            need(P==src.mu(c,cp) and bp-b==cp-c,'same upper length and multiplier')
            need(g['U']==f['U']/P/Q(2)**delta,'actual amplitude with the height carry')
            counts[str(delta)]=counts.get(str(delta),0)+1
            beta=src.mu(0,a)-src.mu(0,ap)/P
            beta0=src.mu(0,a)-src.mu(0,ap)/(P*Q(2)**delta)
            v=1-Q(2)**(-delta)
            lambdas=[f['U']*((Z(1)<<f['m'])*beta-beta0),
                     f['U']*v*src.mu(0,b),Q(0)]
            raw=[]
            for row in (f,g):
                aa,bb,cc=row['labels']; m,d=row['m'],row['d']
                raw.append({aa:row['U']*((Z(1)<<m)-1),
                            bb:-row['U']*((Z(1)<<(m+d))-1),
                            cc:row['U']*(Z(1)<<m)*((Z(1)<<d)-1)})
            actual_clusters=[]
            for inds in ((a,ap),(b,bp),(c,cp)):
                actual_clusters.append(sum((raw[0].get(i,0)-raw[1].get(i,0))*src.mu(0,i)
                                           for i in set(inds)))
            need(lambdas==actual_clusters,'all three exact residual slopes')
            w=src.P*sum(lambdas)+lambdas[1]/3
            expanded=src.P*f['U']*((Z(1)<<f['m'])*beta-beta0+v*src.mu(0,b)/src.rho)
            need(w==expanded,'rho is retained in the first-gap response')
            identities+=1
            if not delta:
                targets['zero_carry']+=1
            elif not beta:
                targets['zero_beta']+=1
            if delta and beta:
                V=src.mu(0,b)/(src.rho*(Z(1)<<f['m']))
                R=-beta/v
                targets['positive' if R>0 else 'negative']+=1
                error=beta0/(v*(Z(1)<<f['m']))+w/(src.P*f['U']*v*(Z(1)<<f['m']))
                need(V-R==error,'complete local-target error identity')
                if len(examples)<5 or (R>0 and not any(Q(ex['target'])>0 for ex in examples)):
                    examples.append(dict(labels=[list(f['labels']),list(g['labels'])],
                        delta=delta,divisors=[str(f['g']),str(g['g'])],
                        units=[str(f['u']),str(g['u'])],beta=str(beta),beta0=str(beta0),
                        target=str(R),target_height_bits=max(abs(R.numerator).bit_length(),R.denominator.bit_length()),
                        p=src.E-src.S[b]-f['m'],q=src.K-b,
                        log2_response=log2(w),log2_gap=log2(f['value']-g['value'])))
    return dict(K=src.K,low=list(low),middle=list(mid),high=list(high),
                leading_matches=identities,height_carries=counts,target_signs=targets,local_target_examples=examples)


def main():
    d=json.loads((ASSETS/'literal_inputs.json').read_text())['long_source']
    word=[]
    for t,p in zip(d['types'],d['permutations']):
        word += [1]*4 if t else list(PERMS[p])
    word += [1,d['closing']]
    rows=[]
    fixtures=[(word,range(4,12),range(150,158),range(278,286))]
    changed=list(word)
    for start in (148,276):
        old=sum(changed[start:start+16])
        changed[start:start+16]=sum((list(p) for p in PERMS),[])
        changed[-1]-=24-old
    need(changed[-1]>0 and sum(changed)==sum(word),'declared three-cluster perturbation stays BOD')
    fixtures.append((changed,range(4,12),range(150,158),range(278,286)))
    # A fixed nonperiodic retained source tests the sign branch outside the
    # engineered all-one upper intervals. This is an identity/refuter fixture.
    other=json.loads((ASSETS/'residual_inputs.json').read_text())['low'][1]['word']
    fixtures.append((other,range(24),range(7784,7792),range(15560,15568)))
    for w,lo,mi,hi in fixtures:
        row=examine(Source(w),lo,mi,hi)
        rows.append(row)
        print('local-ratio test',row['leading_matches'],row['height_carries'],
              row['target_signs'],flush=True)
    (HERE/'local_ratio.json').write_text(json.dumps(dict(sources=rows),indent=2)+'\n')
    need(any(row['local_target_examples'] for row in rows),'nonzero local-ratio branch received a first test')


if __name__=='__main__':
    main()
