"""Complete two-site compensated test under necessary positive Green bounds.

The upper bounds come from Theta'_i < Theta_i and the positive diagonal of
the closed Green matrix. They are not arbitrary cutoffs. This does not cover
three or more changed coefficients or a different total pair/chart.
"""
from arithmetic import OUTPUT
from collections import defaultdict
from math import gcd
import json
from downward_words import (HERE, ASSETS, data_and_options, word_from_depth,
                            field, pair, controls, require)


def trial(word,mu,c):
    data,nus,lowers,M=data_and_options(word,mu,c)
    out=dict(word=data['word'],mu=mu,c=c,D=data['D'],modulus=M,lowerings=len(lowers),
             congruent_pairs=0,admissible_pairs=0,positive_carries=0,witnesses=[])
    if min(data['theta_numerator'])<0:
        out['scope']='negative source; positive coordinate-mass test not applied'
        return out
    K,A=data['n'],sum(word)
    coefficient=abs(c)*mu**(K-1)
    upper=[]
    for numerator in data['theta_numerator']:
        # Largest nu' with 2**nu' * coefficient < numerator.
        if numerator<=coefficient:
            upper.append(-1)
        else:
            v=max(0,numerator.bit_length()-coefficient.bit_length())
            while 2**v*coefficient>=numerator:v-=1
            while 2**(v+1)*coefficient<numerator:v+=1
            upper.append(v)
    out['necessary_upper_depths']=upper
    from downward_words import bezout
    u,v=bezout(K,A)
    r=(pow(2,u,M)*pow(mu,v,M))%M if M>1 else 0
    buckets=defaultdict(list)
    for i,low,residue in lowers:buckets[residue].append((i,low))
    raising_count=0
    for j in range(1,K):
        for raised in range(nus[j]+1,upper[j]+1):
            raising_count+=1
            delta=2**raised-2**nus[j]
            residue=(delta*pow(r,j,M))%M if M>1 else 0
            for i,low in buckets[residue]:
                if i==j:continue
                out['congruent_pairs']+=1
                after=nus[:];after[i]=low;after[j]=raised
                w=word_from_depth(after,A)
                if w is None:continue
                out['admissible_pairs']+=1
                target=field(w,mu,c,2)
                rec=pair(data,target)
                if all(q>0 for q in rec['Q']):
                    out['positive_carries']+=1
                    require(all(t<s for s,t in zip(data['theta_numerator'],target['theta_numerator'])),
                            'strict actual coordinate descent')
                    if len(out['witnesses'])<4:
                        rec.update(lower=[i,low],raise_depth=[j,raised])
                        out['witnesses'].append(rec)
    out['raisings']=raising_count
    out['scope']='all positive-carry two-site changes with one lowered and one raised depth'
    return out


def main():
    out=dict(sources=[],controls=[])
    for s in json.loads((ASSETS/'selected_jets.json').read_text()):
        r=next(r for r in s['fields'] if r['p']==2)
        result=trial(r['word'],3,1);result['name']=s['name']
        out['sources'].append(result)
        print(s['name'],'lower',result['lowerings'],'raise',result.get('raisings'),
              'congruent',result['congruent_pairs'],'valid',result['admissible_pairs'],
              'positive',result['positive_carries'],flush=True)
    for name,w,mu,c in controls():
        if gcd(len(w),sum(w))!=1:continue
        result=trial(w,mu,c);result['name']=name
        out['controls'].append(result)
    (OUTPUT/'compensated_words.json').write_text(json.dumps(out,indent=2)+'\n')
    print('CONTROL COUNTS',[(r['name'],r.get('raisings'),r['positive_carries'])
                            for r in out['controls']],flush=True)


if __name__=='__main__':main()
