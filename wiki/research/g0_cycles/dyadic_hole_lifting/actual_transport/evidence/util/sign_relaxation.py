"""Refute a sign rule after dropping just the actual second normalizer."""
import json
from affine_responses import Source,Q,Z,PERMS,ASSETS,HERE,need
from wrapped_responses import height
from local_ratio import triangle


def unit23(x):
    for n in (abs(Q(x).numerator),Q(x).denominator):
        for p in (2,3):
            while n and n%p==0:
                n//=p
        if n!=1:
            return False
    return True


def main():
    d=json.loads((ASSETS/'literal_inputs.json').read_text())['long_source']
    word=[]
    for t,p in zip(d['types'],d['permutations']):
        word += [1]*4 if t else list(PERMS[p])
    word += [1,d['closing']]
    src=Source(word)
    fixture=json.loads((ASSETS/'cluster_inputs.json').read_text())['relaxed_sign']
    f,g=[triangle(src,tuple(labels)) for labels in fixture['labels']]
    need(f is not None and g is not None,'both retained presentations are genuine triangles')
    need(g['m']==f['m']+1 and g['d']==f['d'],'declared height carry')
    required_u2=f['U']*g['g']/3
    need(unit23(required_u2),'proposed replacement is a signed 2,3-unit')
    a,ap=f['labels'][0],g['labels'][0]
    beta=src.mu(0,a)-Q(2,3)*src.mu(0,ap)
    R=-2*beta
    need(R>0,'positive target in the relaxed amplitude recipe')
    need(required_u2!=g['u'],'actual second normalization rejects the relaxed recipe')
    ratio=required_u2/g['u']
    need(all(x==ratio*y for x,y in zip(f['key'],g['key'])),
         'all three leading amplitudes match with the stated wrong unit')
    out=dict(K=src.K,labels=[list(f['labels']),list(g['labels'])],
             divisors=[str(f['g']),str(g['g'])],actual_units=[str(f['u']),str(g['u'])],
             required_second_unit=str(required_u2),delta=1,beta=str(beta),target=str(R),
             scope=fixture['scope'])
    need(out==fixture,'exact retained sign counterexample is reconstructed')
    (HERE/'sign_relaxation.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2),flush=True)


if __name__=='__main__':
    main()
