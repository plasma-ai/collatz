"""Complete-word tests of the geometric predictor's curvature premise."""

from checks import require
from paths import OUT, ROOT, SHARED
import json
import math
from fractions import Fraction as F
from pathlib import Path

from reciprocal_products import actual, build, chain, realizer, word_from_blocks, v3, extrapolation

HERE = OUT


def regular_burst():
    results=[]
    for kind,theta in [('regular',F(2,3)),('burst',F(2**12,3**10))]:
        source,edges,raw,raw_source=actual(kind,32)
        ms,ns,ss,us,ts=build(source,edges)
        ratios=[ts[i+1]/ts[i] for i in range(len(ts)-1)]
        for i,r in enumerate(ratios):
            if kind=='regular':
                expected=F(2**10,3**9)*F(2,3)**i
            else:
                u=F(8,9)**(6+2*i)
                expected=F(2**32,3**26)*F(2**12,3**10)**i*(1-F(8,9)**2*u)/(1-u)
            require(r==expected and 0<r<1, 'curvature_tests: r==expected and 0<r<1')
            if i+1<len(ratios):
                require(ratios[i+1]<=theta*r, 'curvature_tests: ratios[i+1]<=theta*r')
        count=0
        smallest=None
        for e,r in enumerate(ratios):
            center=us[e]+ts[e]/(1-r)
            bound=(1-theta)*ts[e]*r*r
            for j in range(e+2,len(us)):
                require(center-us[j]>=bound, 'curvature_tests: center-us[j]>=bound')
                ratio=(center-us[j])/bound
                smallest=ratio if smallest is None or ratio<smallest else smallest
                count+=1
        results.append(dict(kind=kind,source_bits=source.bit_length(),
                            exact_curvature_checks=count,
                            minimal_error_over_bound=float(smallest),
                            theta_numerator=theta.numerator,theta_denominator=theta.denominator))
    return results


def bump():
    depths=[10,11,100,101,102,103]
    stretches=[[0],[0]*100,[0],[0],[0]]
    seed=realizer(word_from_blocks(depths,stretches+[[0]]))
    source=(seed+1)>>depths[0]
    row=chain(depths,stretches,source)
    vals=[v3(m) for m in row['banks']]
    edges=[(d+vals[i]-vals[i+1],k,c//3**vals[i+1])
           for i,(d,k,c) in enumerate(zip(row['Dl'],row['Kl'],row['A']))]
    source//=3**vals[0]
    require(all(c**1000<=1 << (951*k) for d,k,c in edges), 'curvature_tests: all(c**1000<=1 << (951*k) for d,k,c in edges)')
    require(all(d>=2 and k>=2 for d,k,c in edges), 'curvature_tests: all(d>=2 and k>=2 for d,k,c in edges)')
    require(all(3*depths[i+1]-2*len(stretches[i])>=1 for i in range(len(edges))), 'curvature_tests: all(3*depths[i+1]-2*len(stretches[i])>=1 for i in range(len(edges)))')
    ms,ns,ss,us,ts=build(source,edges)
    ratios=[ts[i+1]/ts[i] for i in range(len(ts)-1)]
    require(ratios[0]>1, 'curvature_tests: ratios[0]>1')
    require(ratios[2]>ratios[1], 'curvature_tests: ratios[2]>ratios[1]')
    centers=[us[i]+ts[i]/(1-ratios[i]) for i in range(len(ratios))]
    require(centers[0]<us[0]<us[-1], 'curvature_tests: centers[0]<us[0]<us[-1]')
    return dict(depths=depths,stretch_lengths=list(map(len,stretches)),
                original_bank=str(source),source_bits=source.bit_length(),
                normalized_edges=[dict(D=d,K=k,C=str(c)) for d,k,c in edges],
                complete_word_verified=True,all_floors=True,
                coarse_pd_exit_inequality=True,
                ratio_logs=[math.log2(r.numerator)-math.log2(r.denominator) for r in ratios],
                ratio_increase_at=1,
                qualification='Finite positive integer realizer only; no cofinal pd or infinite H1 assertion.',
                extrapolation=extrapolation(source,edges,all_pairs=True))


if __name__=='__main__':
    output=dict(monotone_families=regular_burst(),bump=bump())
    (HERE/'curvature_results.json').write_text(json.dumps(output,indent=2)+'\n')
    print(json.dumps(output,indent=2))
