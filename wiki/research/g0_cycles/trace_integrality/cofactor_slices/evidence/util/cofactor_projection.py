"""Source-cofactor splicing and full cyclic defect repair, on fixed inputs.

No new source census. Every candidate comes from arithmetic on the thirteen
retained source cycles. The two consumers check literal integer return and
primitive rank independently of a target's formal representation.
"""

from fractions import Fraction as Q
from functools import reduce
from itertools import combinations_with_replacement
from math import gcd
from pathlib import Path
import json

from cut_amplitudes import check, data, period
from cofactor_envelopes import forcing, scale_to_band, valuation

HERE = Path(__file__).resolve().parents[1]
OUTPUT = HERE / "output"
OUTPUT.mkdir(parents=True, exist_ok=True)


def oddpart(q):
    q = Q(q)
    return q / Q(2)**valuation(q)


def content(H):
    den = max(q.denominator for q in H)
    g = reduce(gcd, (abs(int(q*den)) for q in H))
    if not g:
        return None
    g >>= (g & -g).bit_length()-1
    return tuple(q/g for q in H)


def canonical(xs):
    xs = tuple(xs)
    return min(xs[j:]+xs[:j] for j in range(len(xs)))


def full_return(m, b, word):
    D, _, xs = data(m, b, word)
    check(all(x>0 and x.denominator == 1 and x.numerator%2 for x in xs),
          'positive odd integer return')
    check(all(m*xs[i]+b == (1 << word[i])*xs[(i+1)%len(xs)]
              for i in range(len(xs))), 'literal rows')
    t = period(word)
    key = canonical(tuple(int(x) for x in xs[:t]))
    return dict(word=list(word), values=list(map(int,xs)),
                rank=[t,int(max(xs))], key=key, D=D)


def rotated_cofactors(xs, word):
    K = len(word)
    out = []
    for j in range(K):
        pref = 0
        H = []
        for i in range(K):
            H.append(Q(xs[(j+i)%K])*(1 << pref))
            pref += word[(j+i)%K]
        out.append(tuple(H))
    return out


def positive_envelopes(m, b, word, xs):
    K, A, M = len(word), sum(word), max(xs)
    raw = rotated_cofactors(xs,word)
    all_H = {}
    for mode in ('raw','band'):
        base = raw if mode == 'raw' else [scale_to_band(H,M) for H in raw]
        F = [forcing(H,m,b,A) for H in base]
        fexp = [[valuation(q) for q in f] for f in F]
        families = {'single':base}
        families['sum'] = [tuple(x+y for x,y in zip(base[j],base[k]))
                            for j,k in combinations_with_replacement(range(K),2)]
        families['difference'] = []
        for j in range(K):
            for k in range(K):
                if j != k:
                    a = Q(2)**(1+max(v-u for u,v in zip(fexp[j],fexp[k])))
                    families['difference'].append(tuple(a*x-y for x,y in zip(base[j],base[k])))
        for family, raw_rays in families.items():
            for before in (False,True):
                rays = sorted(set(scale_to_band(content(H) if before else H,M) for H in raw_rays))
                if not rays:
                    continue
                columns = [sorted(H[i] for H in rays) for i in range(K)]
                for kind, vectors in [('ray',rays),('envelope',[tuple(col[r] for col in columns) for r in range(len(rays))])]:
                    for index,H in enumerate(vectors):
                        H = content(H)
                        check(all(h>0 for h in H), 'positive cofactor candidate')
                        check(all(f>0 for f in forcing(H,m,b,A)), 'positive normalized forcing')
                        all_H.setdefault(H,dict(mode=mode,family=family,before=before,kind=kind,index=index))
    return all_H


def oddpart_graph(m,b,word,xs):
    """Phase-free repair using normalized pair traces at forcing alignments.

    For every ordered pair C_j,C_k use the finite, source-defined set of
    shifts equal to a forcing-exponent difference at some phase, plus its
    two immediate neighbors. Retain both arithmetic signs. Odd content is
    cancelled only from the full vector, before selecting positive entries.
    """
    K,A = len(word),sum(word)
    base = rotated_cofactors(xs,word)
    exps = [[valuation(q) for q in forcing(H,m,b,A)] for H in base]
    candidates = {int(x):dict(kind='source') for x in xs}
    traces = 0
    for j in range(K):
        for k in range(K):
            shifts = {v-u+d for u,v in zip(exps[j],exps[k]) for d in (-1,0,1)}
            for u in sorted(shifts):
                for sign in (1,-1):
                    H = content(tuple(Q(2)**u*x+sign*y for x,y in zip(base[j],base[k])))
                    if H is None:
                        continue
                    traces += 1
                    for i,h in enumerate(H):
                        if h>0:
                            n = oddpart(h)
                            check(n.denominator == 1 and n.numerator%2, 'integer candidate odd part')
                            candidates.setdefault(int(n),dict(j=j,k=k,u=u,sign=sign,i=i,H=list(map(str,H))))
    edges = {}
    for x in candidates:
        z=m*x+b
        if z>0:
            e=(z & -z).bit_length()-1
            check(e>=1, 'odd source candidate has positive Collatz letter')
            y=z >> e
            if y in candidates:
                edges[x]=(y,e)
    visited=set()
    cycles={}
    for x in candidates:
        trail=[]
        index={}
        current=x
        while current not in visited and current not in index and current in edges:
            index[current]=len(trail)
            trail.append(current)
            current=edges[current][0]
        if current in index:
            orbit=trail[index[current]:]
            letters=[edges[v][1] for v in orbit]
            rec=full_return(m,b,letters)
            check(rec['key']==canonical(tuple(orbit)), 'graph cycle matches carry reconstruction')
            rec['origins']=[candidates[v] for v in orbit]
            cycles[rec['key']]=rec
        visited.update(trail)
    descents=[rec for rec in cycles.values() if tuple(rec['rank'])<(period(word),max(xs)) and rec['rank'][0]>1]
    return dict(traces=traces,candidates=len(candidates),edges=len(edges),
                cycles=list(cycles.values()),nonfixed_descents=descents)


def defect_projection(m,b,word,xs):
    K,A=len(word),sum(word)
    D=(1 << A)-m**K
    E=abs(D)//gcd(abs(D),abs(b))
    source_rank=(period(word),max(xs))
    candidates=positive_envelopes(m,b,word,xs)
    profiles={}
    valid_H=0
    first_fractional=None
    for H, origin in candidates.items():
        v=[valuation(h) for h in H]
        h=tuple(x-v[0] for x in v)
        e=tuple(h[i+1]-h[i] for i in range(K-1))+(A-h[-1],)
        if min(e)<1:
            continue
        valid_H+=1
        _, _, ys=data(m,b,e)
        J=tuple(y*Q(2)**p for y,p in zip(ys,v))
        # T(T(H))=T(H): every positive word is a rational fixed point.
        check([valuation(j) for j in J]==v, 'quantization preserves every dyadic valuation')
        target_F=forcing(J,m,b,A)
        check(target_F==[Q(2)**p for p in v], 'whole cyclic defect correction')
        hF=forcing(H,m,b,A)
        correction=tuple(j-u for j,u in zip(J,H))
        check(forcing(correction,m,b,A)==[q-r for q,r in zip(target_F,hF)],
              'all defect correction rows, including closure')
        if any(y.denominator!=1 for y in ys) and first_fractional is None:
            first_fractional=dict(H=list(map(str,H)),forcing=list(map(str,hF)),
                                  heights=list(h),word=list(e),projection=list(map(str,J)),
                                  values=list(map(str,ys)),origin=origin)
        profiles.setdefault(h,dict(H=list(map(str,H)),origin=origin))
    checked=0
    baseline={}
    repaired={}
    first_obstruction=None
    all_words=set()
    for h, origin in profiles.items():
        w=[m**(K-1-i)*(1 << h[i]) for i in range(K)]
        residue=sum(w)%E
        if residue==0:
            e=tuple(h[i+1]-h[i] for i in range(K-1))+(A-h[-1],)
            rec=full_return(m,b,e)
            baseline[rec['key']]=rec
        for i in range(K if K>1 else 0):
            rhs=(1-residue*pow(w[i],-1,E))%E
            lo=(h[i-1] if i else h[-1]-A)+1-h[i]
            hi=(h[i+1] if i+1<K else A)-1-h[i]
            powers=[]
            for z in range(lo,hi+1):
                if z==0:
                    continue
                checked+=1
                hz=list(h)
                hz[i]+=z
                hz=[v-hz[0] for v in hz]
                e=tuple(hz[j+1]-hz[j] for j in range(K-1))+(A-hz[-1],)
                powers.append(pow(2,z,E))
                direct_residue=sum(m**(K-1-j)*(1 << hz[j]) for j in range(K))%E
                modular_admission=(pow(2,z,E)==rhs)
                check(modular_admission==(direct_residue==0), 'full-modulus one-row repair')
                if not modular_admission:
                    continue
                all_words.add(e)
                rec=full_return(m,b,e)
                rec.update(repair=dict(index=i,height=z,residue=residue,rhs=rhs,E=E,profile=list(h),origin=origin))
                repaired.setdefault(rec['key'],rec)
            if powers and rhs not in powers and first_obstruction is None:
                first_obstruction=dict(profile=list(h),index=i,rhs=rhs,
                                       allowed=[lo,hi],power_residues=sorted(set(powers)),E=E)
    return dict(cofactors=len(candidates),valid_cofactors=valid_H,profiles=len(profiles),
                first_fractional=first_fractional,baseline=list(baseline.values()),
                repair_tests=checked,repaired_words=len(all_words),repaired=list(repaired.values()),
                descents=[r for r in repaired.values() if tuple(r['rank'])<source_rank and r['rank'][0]>1],
                first_missing_power=first_obstruction)


def main():
    inputs=json.loads((HERE/'assets/inputs.json').read_text())
    results=[]
    for src in inputs+[dict(m=3,b=1,e=[2])]:
        m,b,word=src['m'],src['b'],src['e']
        _,_,xs=data(m,b,word)
        check(all(x.denominator==1 for x in xs), 'actual integer source')
        sign=1 if xs[0]>0 else -1
        b_eff=sign*b
        xs=list(map(lambda x:int(sign*x),xs))
        graph=oddpart_graph(m,b_eff,word,xs)
        repair=defect_projection(m,b_eff,word,xs)
        rec=dict(m=m,b=b,e=word,sign=sign,source_rank=[period(word),max(xs)],graph=graph,repair=repair)
        results.append(rec)
        print(m,b,len(word),'graph',graph['candidates'],[r['rank'] for r in graph['nonfixed_descents']],
              'projection',repair['cofactors'],repair['profiles'],repair['repair_tests'],
              'descents',[r['rank'] for r in repair['descents']],flush=True)
    (OUTPUT/'cofactor_projection.json').write_text(json.dumps(results,indent=2)+'\n')


if __name__ == "__main__":
    main()
