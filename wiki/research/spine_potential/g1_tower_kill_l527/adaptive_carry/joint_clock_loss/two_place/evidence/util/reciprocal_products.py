"""Exact tests of alternating products and signed geometric extrapolation.

All chains are finite controls. No infinite integer realization is asserted.
Output is disposable; no cached result is consumed.
"""

from checks import require
from paths import OUT, ROOT, SHARED
import json
import math
import sys
from fractions import Fraction as F
from pathlib import Path

HERE = OUT
from two_place_tests import ASSET, log2rat, replay, v2
sys.path.append(str(SHARED))
from chain import chain, realizer, word_from_blocks


def v3(n):
    require(n, 'reciprocal_products: n')
    n = abs(n)
    e = 0
    while n % 3 == 0:
        n //= 3
        e += 1
    return e


def height(q):
    return math.log2(max(abs(q.numerator), q.denominator))


def out(n):
    n = abs(n)
    n >>= v2(n)
    return n//3**v3(n)


def build(source, edges, check_units=True):
    ms, ns, ss, us, ts = [source], [0], [0], [F(source)], []
    for d, k, c in edges:
        numerator = 3**d*ms[-1]+c
        m, remainder = divmod(numerator, 1 << k)
        require(remainder == 0 and m > 0 and m % 2, 'reciprocal_products: remainder == 0 and m > 0 and m % 2')
        if check_units:
            require(math.gcd(m*c, 6) == 1, 'reciprocal_products: math.gcd(m*c, 6) == 1')
        ts.append(F((1 << ns[-1])*c, 3**(ss[-1]+d)))
        ms.append(m)
        ns.append(ns[-1]+k)
        ss.append(ss[-1]+d)
        us.append(F((1 << ns[-1])*m, 3**ss[-1]))
        require(us[-1]-us[-2] == ts[-1], 'reciprocal_products: us[-1]-us[-2] == ts[-1]')
    return ms, ns, ss, us, ts


def actual(kind, size):
    ds = list(range(8, 9+size)) if kind == 'regular' else [10+6*i for i in range(size+1)]
    stretches = [[0]]*size if kind == 'regular' else [[0]+[1,1,0]*((ds[i+1]-1)//3) for i in range(size)]
    seed = realizer(word_from_blocks(ds, stretches+[[0]]))
    source = (seed+1) >> ds[0]
    row = chain(ds, stretches, source)
    raw = list(zip(row['Dl'], row['Kl'], row['A']))
    # These actual controls need not have all raw banks prime to three.
    # Normalize each edge, retaining every ternary bank adjustment.
    valuations = [v3(m) for m in row['banks']]
    edges = []
    for i, (d,k,c) in enumerate(raw):
        require(c % 3**valuations[i+1] == 0, 'reciprocal_products: c % 3**valuations[i+1] == 0')
        edges.append((d+valuations[i]-valuations[i+1], k, c//3**valuations[i+1]))
    source //= 3**valuations[0]
    require(all(d >= 2 and k >= 2 and c > 0 for d,k,c in edges), 'reciprocal_products: all(d >= 2 and k >= 2 and c > 0 for d,k,c in edges)')
    require(all(c**1000 <= 1 << (951*k) for d,k,c in edges), 'reciprocal_products: all(c**1000 <= 1 << (951*k) for d,k,c in edges)')
    return source, edges, raw, row['banks'][0]


def products(source, edges):
    ms, ns, ss, us, ts = build(source, edges)
    rs = [1/u for u in us]
    gaps = [rs[i]-rs[i+1] for i in range(len(edges))]
    ordinary, alternating, toll_alt = F(1), F(1), F(1)
    reports = []
    for i, ((d,k,c), gap) in enumerate(zip(edges, gaps)):
        require(gap == F(3**ss[i]*c, (1 << ns[i+1])*ms[i]*ms[i+1]), 'reciprocal_products: gap == F(3**ss[i]*c, (1 << ns[i+1])*ms[i]*ms[i+1])')
        # Direct rational products are an independent check only through 16
        # edges. Beyond that use the exact prime-separated product formula;
        # it avoids repeated gcds of million-bit smooth factors.
        if i < 16:
            ordinary *= gap
        sign = 1 if i % 2 == 0 else -1
        alternating *= gap**sign
        toll_alt *= ts[i]**sign
        j = i+1
        endpoint = us[j]/source if j % 2 == 0 else 1/(source*us[j])
        require(alternating == toll_alt*endpoint, 'reciprocal_products: alternating == toll_alt*endpoint')
        if j <= 16 or j in {32,64,128,256}:
            denominator_banks = ms[0]*ms[j]*math.prod(m*m for m in ms[1:j])
            toll_product = math.prod(e[2] for e in edges[:j])
            g = math.gcd(denominator_banks,toll_product)
            outside_denominator = denominator_banks//g
            if j <= 16:
                expected = F(3**sum(ss[:j])*toll_product,
                             (1 << sum(ns[1:j+1]))*denominator_banks)
                require(ordinary == expected, 'reciprocal_products: ordinary == expected')
                require(ordinary.denominator >> v2(ordinary.denominator) == outside_denominator, 'reciprocal_products: ordinary.denominator >> v2(ordinary.denominator) == outside_denominator')
        if j in {2, 8, 16, 32, 64, 128, 256}:
            charged = None
            if j % 2 == 0:
                smooth = F(1 << sum(edges[l][1] for l in range(1,j,2)),
                           3**sum(edges[l][0] for l in range(0,j,2)))
                ce = math.prod(edges[l][2] for l in range(0,j,2))
                co = math.prod(edges[l][2] for l in range(1,j,2))
                require(alternating == smooth*F(ce*ms[j],co*source), 'reciprocal_products: alternating == smooth*F(ce*ms[j],co*source)')
                gco=math.gcd(ce,co)
                denominator_toll=co//gco
                residual=alternating-toll_alt
                b=((us[j]-source)*3**ss[j]).numerator
                require((us[j]-source)*3**ss[j] == b, 'reciprocal_products: (us[j]-source)*3**ss[j] == b')
                residual_out=out(residual.numerator)
                scalar_height=max(abs(toll_alt.numerator),toll_alt.denominator)
                require(residual_out*source*denominator_toll >= b, 'reciprocal_products: residual_out*source*denominator_toll >= b')
                require(scalar_height >= denominator_toll, 'reciprocal_products: scalar_height >= denominator_toll')
                theta=ts[0]/us[1]
                require(b >= theta*(1 << ns[j])*ms[j], 'reciprocal_products: b >= theta*(1 << ns[j])*ms[j]')
                require(residual_out*source*scalar_height >= b, 'reciprocal_products: residual_out*source*scalar_height >= b')
                charged=math.log2(residual_out)+height(toll_alt)
            # Cancel the toll scalar before extracting the genuine source
            # increment. The result is exactly the old composed toll.
            if j % 2 == 0:
                require(alternating/toll_alt-1 == (us[j]-source)/source, 'reciprocal_products: alternating/toll_alt-1 == (us[j]-source)/source')
            reports.append(dict(j=j,N=ns[j],S=ss[j],source_bits=source.bit_length(),
                product_height=max(math.log2(3)*sum(ss[:j])+math.log2(toll_product//g),
                                   sum(ns[1:j+1])+math.log2(outside_denominator)),
                product_outside_denominator_height=math.log2(outside_denominator),
                ordinary_bank_height=math.log2(denominator_banks),
                alternating_height=height(alternating),
                relative_toll_scalar_height=height(toll_alt),
                residual_outside_plus_scalar_height=charged,
                toll_product_height=math.log2(toll_product),
                increment_height=height(us[j]-source)))
    return reports


def extrapolation(source, edges, all_pairs=False):
    ms, ns, ss, us, ts = build(source, edges)
    q = [us[e]+ts[e]*ts[e]/(ts[e]-ts[e+1]) for e in range(len(edges)-1)]
    stats, examples = [], []
    high_ratio, upward_ratio = [], []
    for e, center in enumerate(q):
        r = ts[e+1]/ts[e]
        if r > 1:
            high_ratio.append(e)
        if e+2 < len(ts) and ts[e+2]/ts[e+1] > r:
            upward_ratio.append(e)
        # Two valuations independently certify the charged construction.
        if center:
            require(v2(abs(center.numerator))-v2(center.denominator) >= ns[e+1]+1, 'reciprocal_products: v2(abs(center.numerator))-v2(center.denominator) >= ns[e+1]+1')
            bound = ss[e]+max(edges[e][0]-edges[e+1][0],0)
            require(v3(center.denominator) <= bound, 'reciprocal_products: v3(center.denominator) <= bound')
            require(height(center) >= ns[e+1]+1, 'reciprocal_products: height(center) >= ns[e+1]+1')
        endpoints = range(e+2,len(us)) if all_pairs else sorted(set([e+2,len(us)-1]))
        for j in endpoints:
            y,z = (1 << ns[j])*ms[j], 3**ss[j]
            value = center.denominator*y-center.numerator*z
            require(value != 0, 'reciprocal_products: value != 0')
            primitive_gcd = math.gcd(center.denominator,center.numerator)
            require(primitive_gcd == 1, 'reciprocal_products: primitive_gcd == 1')
            hp = math.log2(y)
            surplus = ns[j]+height(center)-math.log2(abs(value))
            stat = dict(e=e,j=j,target_height=height(center),point_height=hp,
                        target_ratio=height(center)/hp,
                        surplus=surplus,
                        surplus_ratio=surplus/hp,
                        small_target_5_percent=max(abs(center.numerator),center.denominator)**20<=y,
                        positive_surplus=abs(value)<(1 << ns[j])*max(abs(center.numerator),center.denominator),
                        center_positive=center>0,ratio_below_one=r<1)
            stats.append(stat)
            if e in [0,1,2,4,8,16,32,64] and j == len(us)-1:
                examples.append(stat)
    low = [s for s in stats if s['small_target_5_percent']]
    positive = [s for s in stats if s['positive_surplus']]
    return dict(centers=len(q),pairs=len(stats),
                zero_centers=[i for i,c in enumerate(q) if c==0],
                ratios_above_one=high_ratio,
                adjacent_ratio_increases=upward_ratio,
                positive_surplus_count=len(positive),
                low_height_pairs=len(low),
                all_low_height_nonpositive=all(not s['positive_surplus'] for s in low),
                best_low_height_surplus=max(low,key=lambda s:s['surplus_ratio']) if low else None,
                best_surplus=max(stats,key=lambda s:s['surplus_ratio']),
                endpoint_examples=examples)


def source_free_cross_ratio(source, edges):
    ms,ns,ss,us,ts=build(source,edges)
    rs=[1/u for u in us]
    shift = 6*(1 << (ns[-1]+1))
    shifted = build(source+shift,edges)[3]
    shifted_rs=[1/u for u in shifted]
    reports=[]
    for a,b,c,d in [(0,1,2,3),(0,2,4,8),(0,8,16,32)]:
        if d >= len(us):
            continue
        def value(v):
            return (v[a]-v[b])*(v[c]-v[d])/((v[a]-v[c])*(v[b]-v[d]))
        cross=value(rs)
        require(cross==value(shifted_rs)==value(us), 'reciprocal_products: cross==value(shifted_rs)==value(us)')
        require(0 < cross < 1, 'reciprocal_products: 0 < cross < 1')
        require((us[c]-us[a])*(us[d]-us[b]) == (us[b]-us[a])*(us[d]-us[c])+(us[d]-us[a])*(us[c]-us[b]), 'reciprocal_products: (us[c]-us[a])*(us[d]-us[b]) == (us[b]-us[a])*(us[d]-us[c])+(us[d]-us[a])*(us[c]-us[b])')
        reports.append(dict(indices=[a,b,c,d],height=height(cross),
                            shifted_source_bits=(source+shift).bit_length(),
                            identical_under_source_shift=True))
    return reports


def run():
    data=json.loads(ASSET.read_text())
    source=int(data['source'])
    edges=[tuple(int(e[k]) for k in ['D','K','C']) for e in data['sequence']]
    cases=[('source_one',source,edges)]
    for kind in ['regular','burst']:
        for size in [8,32]:
            m,es,raw,raw_m=actual(kind,size)
            cases.append((f'{kind}_{size}',m,es))
    # A genuine actual seed-seven reset, and a repeated floor loop.
    cases.append(('seed_seven',1,[(3,2,1),(2,7,65)]))
    cases.append(('floor_loop',1,[(2,4,7)]*32))
    results={}
    for name,m,es in cases:
        print('checking',name,flush=True)
        results[name]=dict(products=products(m,es),
                           extrapolation=extrapolation(m,es,all_pairs=name=='source_one'),
                           cross_ratios=source_free_cross_ratio(m,es))
    (HERE/'reciprocal_product_results.json').write_text(json.dumps(results,indent=2)+'\n')
    for name,r in results.items():
        e=r['extrapolation']
        print(name,'pairs',e['pairs'],'zero_centers',len(e['zero_centers']),
              'r>1',len(e['ratios_above_one']),'ratio_increases',len(e['adjacent_ratio_increases']),
              'low_height_best',e['best_low_height_surplus'])
        print('  final product:',r['products'][-1])


if __name__=='__main__':
    run()
