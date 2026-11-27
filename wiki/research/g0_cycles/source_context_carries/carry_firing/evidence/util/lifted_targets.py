"""Construct exact legal firing schedules for already-admitted profiles.

The three larger fixtures are reconstructed inputs from the retained profile
experiment. Cached success is not used: every source, profile and output is
recomputed here. This is an author replay, not an independent examination.
"""
from pathlib import Path
from fractions import Fraction
import json
from stable_carries import source, require

from locations import ASSETS, OUTPUT as HERE
FIXTURES = [(r["name"], r["word"], r["profile"], r["multiplier"])
            for r in json.loads((ASSETS / "profiles.json").read_text())]


def ceil_fraction(x):
    return (x.numerator+x.denominator-1)//x.denominator


def realize(name,word,hs,multiplier=3):
    k=len(word)
    d,xs=source(word,multiplier)
    require(d>0 and min(xs)>0,'positive inverse domain')
    target=[e+hs[(i+1)%k]-hs[i] for i,e in enumerate(word)]
    require(min(target)>=1,'legal target heights')
    dt,ys=source(target,multiplier)
    require(dt==d and ys[0]<xs[0],'strict same-count target')
    c=xs[0].denominator
    require(all((c*y).denominator==1 for y in ys),'full native conductor')
    us=[2**h*y-x for h,y,x in zip(hs,ys,xs)]
    require(min(us)>=0 and all((c*u).denominator==1 for u in us),'native forcing script')
    q0=(int(c*us[0])*pow(xs[0].numerator,-1,c))%c if c>1 else 0
    require(all((q0*x-u).denominator==1 for x,u in zip(xs,us)), 'load congruence at every phase')
    lift=0
    while True:
        vs=[2**lift*(u+x)-x for u,x in zip(us,xs)]
        if all(v>1+(multiplier-1)*x for v,x in zip(vs,xs)):
            break
        lift+=1
    lifted=[h+lift for h in hs]
    load_class=(2**lift*(q0+1)-1)%c
    minimum_load=max(ceil_fraction(v/x) for v,x in zip(vs,xs))
    q=load_class+c*max(0,ceil_fraction(Fraction(minimum_load-load_class,c)))
    firing=[q*x-v for x,v in zip(xs,vs)]
    require(all(f>=0 and f.denominator==1 for f in firing),'nonnegative integral firing script')
    remain=[int(firing[(i+1)%k]) for i in range(k)]
    chips=[q]*k
    bulk=[]
    while any(remain):
        changed=False
        for i,e in enumerate(word):
            n=min(remain[i],chips[i]//2**e)
            if not n:
                continue
            chips[i]-=2**e*n
            chips[(i+1)%k]+=multiplier*n
            remain[i]-=n
            bulk.append((i,n))
            changed=True
        require(changed,'reachable positive checkpoint')
        require(len(bulk)<1000000,'explicit replay operation budget')
    require(chips==[2**h-1 for h in lifted],'exact checkpoint')
    # A second pass checks legality against the full recorded bulk schedule.
    check=[q]*k
    totals=[0]*k
    for i,n in bulk:
        require(n>0 and check[i]>=2**word[i]*n,'legal bulk firing')
        check[i]-=2**word[i]*n
        check[(i+1)%k]+=multiplier*n
        totals[i]+=n
    require(check==chips and totals==[int(firing[(i+1)%k]) for i in range(k)],'schedule accounting')
    for i,e in enumerate(target):
        require(2**e*ys[(i+1)%k]==multiplier*ys[i]+1,'literal target row')
        require((c*ys[i]).denominator==1 and int(c*ys[i])%2==1,'odd native target')
    return {'name':name,'word':word,'original_profile':hs,'lift':lift,
            'load_class':load_class,'load':q,'native_forcing':c,
            'native_source_minimum':int(c*min(xs)),'native_target_minimum':int(c*min(ys)),
            'native_source_maximum':int(c*max(xs)),'native_target_maximum':int(c*max(ys)),
            'target_word':target,'lifted_profile':lifted,'bulk_operations':len(bulk),
            'total_unit_firings':sum(totals),'schedule':bulk}


def main():
    results=[]
    for name,w,h,g in FIXTURES:
        result=realize(name,w,h,g)
        results.append(result)
        print(json.dumps({k:v for k,v in result.items() if k not in ('word','target_word','original_profile','lifted_profile','schedule')}),flush=True)
    (HERE/'lifted_targets.json').write_text(json.dumps(results,indent=2)+'\n')


if __name__=='__main__':
    main()
