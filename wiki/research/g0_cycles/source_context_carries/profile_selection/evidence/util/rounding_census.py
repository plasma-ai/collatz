"""First test of native affine-corridor compression, with exact scope."""
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
from time import monotonic
import json
from triple_spans import source, require
from rounding_profiles import parameters, profiles, carry, corridor, test

from locations import ASSETS, OUTPUT

HERE = OUTPUT


def necklaces(n):
    a=[0]*(n+1)
    def gen(t,p):
        if t>n:
            if p==n:
                yield [v+1 for v in a[1:]]
        else:
            a[t]=a[t-p]
            yield from gen(t+1,p)
            for j in range(a[t-p]+1,2):
                a[t]=j
                yield from gen(t+1,t)
    yield from gen(1,1)


def main():
    stats=Counter(); failures=[]; absent=[]; start=monotonic()
    for k in range(2,20):
        for ww in necklaces(k):
            stats['primitive_necklaces']+=1
            a=sum(ww); d=2**a-3**k
            if d<=0: continue
            word,x,c,d=source(ww)
            if x[0]<=c: continue
            stats['unit_minimum_above_one']+=1
            if d//c>2000000:
                stats['modulus_cap']+=1; continue
            data=parameters(word)
            order=sorted(range(k),key=x.__getitem__)
            pairs=[(i,j) for ai,i in enumerate(order) for j in order[ai+1:]]
            pairs.sort(key=lambda ij:x[ij[1]]-x[ij[0]],reverse=True)
            count=0; found=False
            for h,total in profiles(data):
                count+=1
                u=carry(word,h,total,c,d,3)
                if corridor(x,u,c,pairs)[0] is not None:
                    found=True; break
            if found: stats['corridor_exists']+=1
            elif count:
                stats['binary_without_corridor']+=1
                row=test('census_failure',word,3)
                failures.append(row)
                print(json.dumps({'failure_word':word,'forcing':c,'modulus':d//c,
                                  'source_unit_minimum':str(F(x[0],c)),
                                  'admitted_profiles':count}),flush=True)
            else:
                stats['no_binary_profile']+=1
                absent.append({'word':word,'source':x,'forcing':c,'modulus':d//c,
                               'unit_minimum':str(F(x[0],c))})
            if len(failures)>=3: break
        print(json.dumps({'through_length':k,'counts':dict(stats),'seconds':monotonic()-start}),flush=True)
        if len(failures)>=3: break
    (HERE/'rounding_census.json').write_text(json.dumps({'counts':dict(stats),
        'through_length':k,'failures':failures,'no_binary':absent,
        'seconds':monotonic()-start},indent=2)+'\n')


if __name__=='__main__':main()
