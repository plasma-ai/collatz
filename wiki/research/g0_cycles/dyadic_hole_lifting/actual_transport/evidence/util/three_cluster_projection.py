"""Three-cluster first tests: full constants and the nonunit long scalar."""
from functools import reduce
from math import gcd
import json
from affine_responses import Source,Q,Z,PERMS,ASSETS,HERE,need
from wrapped_responses import form,gamma_pair,height


def affine(word):
    P,C=Q(1),Q(0)
    for e in word:
        P,C=3*P/(Z(1)<<e),(3*C+1)/(Z(1)<<e)
    return P,C


def main():
    data=json.loads((ASSETS/'literal_inputs.json').read_text())['long_source']
    word=[]
    for t,p in zip(data['types'],data['permutations']):
        word += [1]*4 if t else list(PERMS[p])
    word += [1,data['closing']]
    src=Source(word)
    f,g=[form(src,l) for l in ((9,153,283),(5,154,284))]
    a,b,c=f['labels']; ap,bp,cp=g['labels']
    gamma=gamma_pair(f,g)
    need(sum(gamma[i]*src.mu(0,i) for i in (b,bp))==0,'middle whole slope zero')
    need(sum(gamma[i]*src.mu(0,i) for i in (c,cp))==0,'upper whole slope zero')
    need([f['coeff'][i] for i in f['labels']]==[g['coeff'][i] for i in g['labels']],
         'same primitive long vector in temporal order')
    r=bp-b
    P,Cv=affine(src.w[b:bp])
    Pc,Cw=affine(src.w[c:cp])
    need(P==Pc and r==cp-c,'same upper multipliers and lengths')
    need(src.w[a:a+r]==src.w[b:bp],'actual lower word retained')
    ca,cc=f['coeff'][a],f['coeff'][c]
    full=g['u']*(ca*Q(src.nums[a+r]-src.nums[ap],src.D)+cc*(Cv-Cw))
    need(full==f['value']-g['value'],'complete three-cluster residual with both constants')
    need(Cv==Cw,'retained long witness has matching full constants')
    scalar=g['u']*ca
    need(scalar==Q(25185954575304774473045,486),'actual nonunit long scalar unchanged')
    need(ca==(Z(1)<<76)-1,'actual lower primitive coefficient unchanged')
    primitive_patterns=[]
    for N in (3,5,17,77,999):
        vectors=[]
        for d in (N+1,N+2):
            vec=[(Z(1)<<N)-1,-((Z(1)<<(N+d))-1),(Z(1)<<N)*((Z(1)<<d)-1)]
            need(reduce(gcd,vec)==1 and sum(vec)==0,'primitive canonical coefficient pattern')
            vectors.append(vec)
        residual=[2*x-y for x,y in zip(*vectors)]
        need(residual==[(Z(1)<<N)-1,Z(1),-(Z(1)<<N)],
             'small middle residual leaves a large other packet')
        primitive_patterns.append(dict(N=N,middle_residual=1,
            bottom_residual_bits=int(residual[0].bit_length()),top_residual_bits=int(abs(residual[2]).bit_length())))
    report=dict(long=dict(K=src.K,labels=[list(f['labels']),list(g['labels'])],
                          primitive_divisors=[str(f['div']),str(g['div'])],
                          units=[str(f['u']),str(g['u'])],scalar=str(scalar),
                          projected_labels=[a+r,ap],full_constants_equal=Cv==Cw),
                primitive_pattern_counterexamples=primitive_patterns,
                scope='canonical coefficient obstruction only; no actual BOD unit realization asserted for that family')
    (HERE/'three_cluster_projection.json').write_text(json.dumps(report,indent=2)+'\n')
    print('three-cluster long projection and five near-repunit tests passed',flush=True)


if __name__=='__main__':
    main()
