"""Complete exact phase and strand rounding tests; author checks only.

All checks remain active under python -O.  Only standard-library, single-threaded
arithmetic is used.  The large family here has exactly 2**12 input assignments.
"""
from fractions import Fraction as Q
from itertools import product
from math import gcd
from pathlib import Path
import json

from .core import need


def fl2(z):
    z = Q(z)
    need(z > 0, 'positive logarithm input')
    k = z.numerator.bit_length() - z.denominator.bit_length()
    if z < Q(2)**k:
        k -= 1
    need(Q(2)**k <= z < Q(2)**(k+1), 'exact floor logarithm')
    return k


def prefixes(e):
    B = [0]
    for a in e[:-1]:
        B.append(B[-1]+a)
    return B


def numerators(e, g=3):
    K, A = len(e), sum(e)
    B = prefixes(e)
    D = 2**A-g**K
    rho = sum(g**(K-1-i)*2**B[i] for i in range(K))
    rows = [rho]
    for a in e[:-1]:
        value = g*rows[-1]+D
        need(value % 2**a == 0, 'integer cofactor update')
        rows.append(value//2**a)
    need(g*rows[-1]+D == 2**e[-1]*rows[0], 'full cofactor wrap')
    return rows, D


def primitive(e):
    e = tuple(e)
    return next(e[:d] for d in range(1,len(e)+1)
                if len(e) % d == 0 and e[:d]*(len(e)//d) == e)


def rank(e):
    p = primitive(e)
    return (sum(p)-len(p), sum(a > 1 for a in p))


def necklace(e):
    e = tuple(e)
    return min(e[i:]+e[:i] for i in range(len(e)))


def shift(v, A):
    return list(v[1:])+[2**A*v[0]]


def word(heights, A):
    K = len(heights)
    return tuple(heights[(i+1)%K]-heights[i]+A*(i==K-1) for i in range(K))


def phase_family(Z, A):
    low = [fl2(z) for z in Z]
    thresholds = {Q(2)**(h+1)/z for h,z in zip(low,Z)}
    alphas = sorted({Q(1)} | {a for a in thresholds if a < 2})
    rows = {}
    for alpha in alphas:
        f = word([fl2(alpha*z) for z in Z],A)
        rows.setdefault(f, str(alpha))
    need(len(rows) <= len(Z), 'at most K distinct phase words')
    return rows, len(alphas)


def components(e):
    K = len(e)
    parent = list(range(K))
    def root(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i
    for i,a in enumerate(e):
        if a == 2:
            parent[root(i)] = root((i+1)%K)
    roots = sorted({root(i) for i in range(K)})
    return [roots.index(root(i)) for i in range(K)], len(roots)


def strand_family(e,V):
    A = sum(e)
    low = [fl2(z) for z in V]
    comp, count = components(e)
    need(count == sum(a == 1 for a in e), 'one strand per old one')
    # At an exact power the next strictly larger power is also included. This
    # is the larger adjacent-power family. The usual floor/ceil family is
    # retained separately by suppressing upward choices at exact powers.
    exact = [Q(2)**h == z for h,z in zip(low,V)]
    family = {}
    usual = set()
    legal_assignments = 0
    for bits in product((0,1),repeat=count):
        heights = [h+bits[c] for h,c in zip(low,comp)]
        f = word(heights,A)
        need(all(f[i] == 1 for i,a in enumerate(e) if a == 2), 'strand rounding preserves old twos')
        if min(f) < 1:
            continue
        legal_assignments += 1
        family.setdefault(f,list(bits))
        if all(not exact[i] or bits[comp[i]] == 0 for i in range(len(e))):
            usual.add(f)
    return family, usual, dict(strands=count,assignments=2**count,
        legal_assignments=legal_assignments,usual_floor_ceil_unique=len(usual),
        exact_power_rows=sum(exact))


def summary(e,b,G,source,family, metadata=None):
    K,A=len(e),sum(e)
    oldrank=rank(e)
    oldneck=necklace(e)
    rows=[]
    for f, witness in family.items():
        ns,D=numerators(f)
        ys=[Q(b*r,D) for r in ns]
        admitted=ns[0] % G == 0
        need(admitted == all(y.denominator == 1 for y in ys), 'full-source G admission equivalent to all rows')
        need(all(y > 0 for y in ys), 'positive rational target')
        if admitted:
            need(all(y.numerator % 2 for y in ys), 'admitted target oddness')
        need(sum(f)==A and len(f)==K and min(f)>=1, 'literal target counts')
        rows.append(dict(target=list(f), witness=witness, primitive=list(primitive(f)),
            primitive_rank=list(rank(f)), exits=sum(a>1 for a in f),
            admitted=admitted, rotation=necklace(f)==oldneck,
            cofactor_remainder=ns[0]%G, target_min=str(min(ys)),target_max=str(max(ys)),
            strict_rank=rank(f)<oldrank, strict_min=min(ys)<min(source),
            strict_max=max(ys)<max(source)))
    admitted=[r for r in rows if r['admitted']]
    best_admitted=sorted(admitted,key=lambda r:(tuple(r['primitive_rank']),Q(r['target_max']),Q(r['target_min']),r['target']))[:4]
    best_rational=sorted(rows,key=lambda r:(tuple(r['primitive_rank']),Q(r['target_max']),Q(r['target_min']),r['target']))[:2]
    result=dict(unique_targets=len(rows),rotation_classes=len({necklace(r['target']) for r in rows}),
        admitted=len(admitted),admitted_rotation_classes=len({necklace(r['target']) for r in admitted}),
        rotations=sum(r['rotation'] for r in rows), admitted_rotations=sum(r['rotation'] for r in admitted),
        admitted_strict_rank=sum(r['strict_rank'] for r in admitted),
        admitted_strict_max=sum(r['strict_max'] for r in admitted),
        admitted_strict_min=sum(r['strict_min'] for r in admitted),
        best_admitted=best_admitted,best_rational=best_rational,targets=rows)
    if metadata:
        result.update(metadata)
    return result


def scan(name,e, forced=None):
    e=tuple(e)
    K,A=len(e),sum(e)
    b2,O=A-K,2*K-A
    ns,D=numerators(e)
    G=gcd(D,ns[0]); b=D//G if forced is None else forced
    need(D>0 and O>0 and set(e)=={1,2} and b>0, 'mixed positive binary scope')
    need(b==D//G,'minimal changed-forcing fixture')
    source=[Q(b*r,D) for r in ns]
    need(all(x.denominator==1 and x>0 and x.numerator%2 for x in source),'positive odd source')
    B=prefixes(e);W=[2**v for v in B];C=[w*x for w,x in zip(W,source)]
    E=2**b2-1;S2=sum(2**(B[i]-i) for i in range(K))
    H=[Q(S2,2)]
    for i in range(K-1):
        H.append(2*H[-1]+E*W[i])
    need(2**A*H[0]==2*H[-1]+E*W[-1], 'H cyclic wrap')
    V=[2*h-E*w for h,w in zip(H,W)]
    need(V[0]==sum(2**(B[i]-i) for i,a in enumerate(e) if a==1),'exact exit-shadow initial content')
    need(all(v>0 for v in V),'positive exit shadow')
    HV=shift(H,A);VV=shift(V,A)
    for i,a in enumerate(e):
        need(2*H[i]<HV[i]<4*H[i],'strict H ratios')
        need(VV[i]==2*V[i]+(2*E*W[i] if a==1 else 0),'exact exit-shadow update')
    J=[E*c-b*h for c,h in zip(C,H)]
    YJ=shift(J,A)
    normalized=[j/h for j,h in zip(J,H)]
    need(all(YJ[i]-3*J[i]==b*H[i] for i in range(K)),'H cofactor identity')
    need(all(j>0 for j in J),'positive H cofactor')
    need(max(normalized)<max(source),'strict nonliteral H maximum descent')
    JV=[E*c-2*b*h for c,h in zip(C,H)]
    YJV=shift(JV,A)
    need(all(j>0 and j.denominator==1 for j in JV),'positive integral V cofactor')
    need(all(YJV[i]-3*JV[i]==b*V[i] for i in range(K)),'V cofactor identity')
    need(O<b2,'strict exit-count room')
    hf,hphase=phase_family(H,A)
    vf,vphase=phase_family(V,A)
    sf,usual,sm=strand_family(e,V)
    need(set(vf)<=set(sf),'global V phase family is within strand family')
    for f in sf:
        need(sum(a>1 for a in f)<=O,'exit count bound for every strand target')
        need(rank(f)<rank(e),'fixture primitive rank descent')
    need(all(set(f)<={1,2} for f in hf),'global H rounding stays binary')
    out=dict(word=list(e),K=K,A=A,D=D,G=G,forcing=b,source_states=list(map(str,source)),
        source_min=str(min(source)),source_max=str(max(source)),primitive=list(primitive(e)),
        primitive_rank=list(rank(e)),E=E,H=list(map(str,H)),V=list(map(str,V)),
        H_cofactor=list(map(str,J)),H_normalized=list(map(str,normalized)),
        V_cofactor=list(map(str,JV)),
        H_normalized_max=str(max(normalized)),
        H_global=summary(e,b,G,source,hf,dict(phase_samples=hphase)),
        V_global=summary(e,b,G,source,vf,dict(phase_samples=vphase)),
        V_strands=summary(e,b,G,source,sf,sm))
    out['V_strands']['usual_floor_ceil_admitted']=sum(row['admitted'] and tuple(row['target']) in usual for row in out['V_strands']['targets'])
    return out


def compositions(total,length):
    if length==1:
        yield (total,)
    else:
        for first in range(1,total-length+2):
            for tail in compositions(total-first,length-1):
                yield (first,)+tail


def counterexamples():
    rows=[]
    for H,C in [((10,35,100),(59,187,596)),((11,32,100),(59,188,596))]:
        YH=shift(H,5);YC=shift(C,5)
        need(all(YC[i]-3*C[i]==H[i] for i in range(3)),'generic forcing integer cofactor')
        need(all(2*H[i]<YH[i]<4*H[i] for i in range(3)),'generic forcing strict ratios')
        rows.append(dict(forcing=H,cofactor=C,forcing_gcd=gcd(*H)))
    words=[]
    for e in compositions(5,3):
        ns,D=numerators(e)
        need(D==5,'generic counterexample determinant')
        need(ns[0]%D!=0,'no admitted unit-forcing literal word')
        words.append(dict(word=e,cofactor=ns[0],remainder=ns[0]%D))
    need(len(words)==6,'all six positive compositions checked')
    return dict(integer_forcings=rows,all_literal_words=words)


def controls():
    out=[]
    for name,e,g,b in [('unit_minus1',(1,2),3,-1),
                        ('unit_minus1_long',(1,1,1,2,1,1,4),3,-1),
                        ('unit_five13',(1,1,5),5,1),
                        ('unit_five17',(1,3,3),5,1),
                        ('all_two',(2,),3,1)]:
        ns,D=numerators(e,g)
        xs=[Q(b*r,D) for r in ns]
        need(all(x>0 and x.denominator==1 and x.numerator%2 for x in xs),'positive integer control retained')
        out.append(dict(name=name,word=e,multiplier=g,forcing=b,D=D,states=list(map(str,xs)),
            shadow_scope=False,reason=('all-2 gives V=0 and equality in H maximum' if name=='all_two' else 'outside positive-b, multiplier-3, mixed-binary hypotheses')))
    return out
