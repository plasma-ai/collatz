"""First test of local binary packets as a long-arc coefficient repair.

For a fixed number of signed 2,3-unit terms whose ternary exponents have
local range V, binary gaps exceeding log2(2*n*3**V) separate their sums.
This lemma controls a surviving packet, not the full ratio of two cluster
slopes and not the discarded affine constants.
"""
from fractions import Fraction as F
import json
import sys
from affine_responses import Source, ASSETS, HERE, PERMS, need
from tagged_expansion import valuation
sys.path.insert(0,str(ASSETS.parent/'util'))
import residual_arithmetic as ra

def packets(vals):
    if not vals:
        return dict(arity=0,zero=True,packets=[])
    ps=[valuation(v,2) for v in vals]
    qs=[valuation(v,3) for v in vals]
    qmin=min(qs)
    V=max(qs)-qmin
    n=len(vals)
    B=(2*n*3**V).bit_length()
    groups=[]
    for j in sorted(range(n),key=lambda j:ps[j]):
        if not groups or ps[j]-ps[groups[-1][-1]]>B:
            groups.append([j])
        else:
            groups[-1].append(j)
    sums=[sum(vals[j] for j in group) for group in groups]
    nonzero=[i for i,v in enumerate(sums) if v]
    out=dict(arity=n,ternary_range=V,B=B,zero=not sum(vals),
             packets=[dict(p_min=min(ps[j] for j in group),p_max=max(ps[j] for j in group),
                           arity=len(group),zero=not total)
                      for group,total in zip(groups,sums)])
    if nonzero:
        top=nonzero[-1]
        u=min(ps[j] for j in groups[top])
        floor=F(2)**u*F(3)**qmin/2
        need(abs(sum(vals))>=floor,'surviving local packet dominates all lower packets')
        need(max(ps[j] for j in groups[top])-u <= (n-1)*B,'packet has local binary span')
        out['surviving_packet']=top
        out['ratio_to_floor']=str(abs(sum(vals))/floor)
    else:
        need(sum(vals)==0,'all packets vanish')
    return out

def examine(word,labels):
    xs,D=ra.prefix_states(word,max(max(x) for x in labels)+1)
    fs=[ra.exact_form(xs,D,tuple(l)) for l in labels]
    a=min(min(f['coeff']) for f in fs)
    mu={a:F(1)}
    for i in range(a,len(xs)-1):
        mu[i+1]=3*mu[i]/2**word[i]
    terms=[]
    for sg,f,other in ((1,fs[0],fs[1]),(-1,fs[1],fs[0])):
        multipliers=[1] if other['g']==1 else [other['g']+1,-1]
        for i,c in f['terms']:
            terms += [(i,sg*f['u']*c*m*mu[i]) for m in multipliers]
    active=sorted(set(i for i,v in terms))
    clusters=[]
    for i in active:
        if not clusters or i-clusters[-1][-1]>8:
            clusters.append([i])
        else:
            clusters[-1].append(i)
    return dict(K=len(word),labels=labels,divisors=[f['g'] for f in fs],
                clusters=[dict(labels=cl,**packets([v for i,v in terms if i in cl])) for cl in clusters])

def main():
    data=json.loads((ASSETS/'residual_inputs.json').read_text())
    rows=[]
    for src in data['low']:
        for c in src['comparisons']:
            rows.append(examine(src['word'],c['labels']))
    for c in data['adaptive_large']['comparisons']:
        rows.append(examine(data['adaptive_large']['word'],c['labels']))
    literal=json.loads((ASSETS/'literal_inputs.json').read_text())
    d=literal['long_source']
    word=[]
    for t,p in zip(d['types'],d['permutations']):
        word += [1]*4 if t else list(PERMS[p])
    word += [1,d['closing']]
    rows.append(examine(word,[[9,153,283],[5,154,284]]))
    report=dict(examples=len(rows),clusters=sum(len(r['clusters']) for r in rows),rows=rows)
    (HERE/'binary_packets.json').write_text(json.dumps(report,indent=2)+'\n')
    print('packet checks',report['examples'],'examples',report['clusters'],'clusters')
    print(json.dumps(rows[-1],indent=2))

if __name__=='__main__':
    main()
