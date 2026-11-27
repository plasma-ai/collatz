"""Band then closed source-clock, with the ORIGINAL conductor and rank.

The target native modulus need not divide the intermediate band's conductor.
This avoids imposing a false intermediate-admission condition. All final
returns are reconstructed exactly; no target word or target seed is supplied.
"""
import json
from fractions import Fraction as F

from quotient_recovery import cycle, require, rots
from band_seeds import band
from scalar_rounding import ceilf, floorf
from dyadic_clocks import clock_loop


def composed(name, original, m, b, cancel=1):
    xs=cycle(original,m,b)
    original_q=xs[0].denominator
    require(original_q % cancel == 0, 'original denominator guard')
    Q=original_q//cancel
    K,M=len(original),max(xs)
    w=original
    seen={min(rots(w))}
    stages=[]
    for stage in range(1,5):
        v,_=band(w,m,b)
        key=min(rots(v))
        if key in seen:
            break
        seen.add(key)
        ys=cycle(v,m,b)
        anchor=min(range(len(v)),key=lambda i:ys[i])
        v=v[anchor:]+v[:anchor]
        ys=ys[anchor:]+ys[:anchor]
        scale=[Q*y for y in ys]
        require(len(v)<=K, 'original primitive-period upper bound')
        tests=[]
        for width in (2,4):
            found={}
            for root in range(ceilf(scale[0]),floorf(width*scale[0])+1):
                r=clock_loop(v,Q,m,b,root,M,scale,1,width)
                if r:
                    key=min(rots(tuple(r['target_word'])[:r['period']]))
                    require(original_q % r['q'] == 0, 'final full conductor containment')
                    require(r['period']<=K and F(r['max'])<M, 'original rank')
                    if cancel>1:
                        require(r['q']%cancel!=0, 'retained p removed')
                    found.setdefault(key,r)
            tests.append({'width':width,'roots':[ceilf(scale[0]),floorf(width*scale[0])],
                          'accepted':list(found.values())})
        stages.append({'stage':stage,'word':v,'band_q':ys[0].denominator,
                       'band_max':str(max(ys)), 'target_native_modulus':Q,
                       'tests':tests})
        w=v
    return {'name':name,'original':original,'original_q':original_q,
            'original_rank':[K,str(M)],'stages':stages}


def main():
    out=[]
    for args in [
        ('retained',(1,)*12+(2,3,7),3,1,186793),
        ('five13',(1,1,5),5,1,1),
        ('five17',(1,3,3),5,1,1),
        ('five1',(1,4),5,1,1),
        ('minus5',(1,2),3,-1,1),
        ('minus17',(1,1,1,2,1,1,4),3,-1,1),
        ('offset59',(1,2,1,2,1,3),3,59,1),
        ('offset281',(5,1,2,3),3,281,1),
    ]:
        out.append(composed(*args))
    retained=out[0]
    require(len(retained['stages'])==2
            and len(retained['stages'][0]['tests'][0]['accepted'])==8
            and len(retained['stages'][1]['tests'][0]['accepted'])==7,
            'original-conductor band repair')
    five13=out[1]['stages'][0]['tests'][0]['accepted']
    require(len(five13)==1 and five13[0]['q']==1 and five13[0]['max']=='43',
            'ordinary band-clock repair')
    for row in out:
        if row['name'] in ('five17','five1','offset59'):
            require(all(not test['accepted'] for stage in row['stages']
                        for test in stage['tests']), 'terminal controls stay terminal')
    last=out[-1]['stages'][-1]['tests'][1]['accepted']
    require({r['max'] for r in last}=={'125','173'} and all(r['q']==1 for r in last),
            'original-rank recovery beyond the rational band maximum')
    print(json.dumps(out,indent=2))


if __name__=='__main__':
    main()
