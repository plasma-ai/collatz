"""First tests of nonlinear order envelopes of complete source cofactors.

All inputs are the retained finite source controls. This tests one explicit
construction, not an expanded cycle census. Integer/dyadic cofactor custody is
retained before testing literal powers, closure, and original primitive rank.
"""

from fractions import Fraction as Q
from itertools import combinations_with_replacement
from functools import reduce
from math import gcd
from pathlib import Path
import json

from cut_amplitudes import data, period, check

HERE = Path(__file__).resolve().parents[1]
OUTPUT = HERE / "output"
OUTPUT.mkdir(parents=True, exist_ok=True)


def power_exponent(q):
    q = Q(q)
    if q <= 0:
        return None
    n, d = q.numerator, q.denominator
    if n & (n - 1) or d & (d - 1):
        return None
    return n.bit_length() - d.bit_length()


def forcing(H, m, b, A):
    return [(H[i + 1] - m*H[i])/b for i in range(len(H) - 1)] + [
        ((1 << A)*H[0] - m*H[-1])/b]


def scale_to_band(H, M):
    a = Q(1)
    while a*H[0] > M:
        a /= 2
    while a*H[0] <= Q(M, 2):
        a *= 2
    return tuple(a*x for x in H)


def remove_odd_content(H):
    den = max(x.denominator for x in H)
    numerators = [int(x*den) for x in H]
    g = reduce(gcd,numerators)
    while g%2 == 0:
        g//=2
    return tuple(x/g for x in H)


def valuation(q):
    q=Q(q)
    n,d=abs(q.numerator),q.denominator
    return (n & -n).bit_length() - (d & -d).bit_length()


def construction(m, b, word):
    K, A = len(word), sum(word)
    D, _, xs = data(m,b,word)
    check(all(x.denominator == 1 for x in xs), 'input integrality')
    sigma = 1 if xs[0] > 0 else -1
    beff = sigma*b
    xs = [sigma*x for x in xs]
    M = max(xs)
    candidate_columns = [set() for _ in word]
    base = []
    for j in range(K):
        H = []
        pref = 0
        for i in range(K):
            H.append(xs[(j+i)%K]*(1 << pref))
            pref += word[(j+i)%K]
        base.append(tuple(H))
    results = []
    for normalization in ('raw','band','raw_content','band_content'):
        vectors = base if normalization.startswith('raw') else [scale_to_band(H,M) for H in base]
        families = {'single': vectors}
        families['positive_pairs'] = [tuple(x+y for x,y in zip(vectors[j],vectors[k]))
                                      for j,k in combinations_with_replacement(range(K),2)]
        signed = []
        base_forcing = [forcing(H,m,beff,A) for H in vectors]
        base_exponents = [[power_exponent(q) for q in F] for F in base_forcing]
        for j in range(K):
            for k in range(K):
                if j == k:
                    continue
                exponent = 1 + max(v-u for u,v in zip(base_exponents[j],base_exponents[k]))
                a = Q(2)**exponent
                signed.append(tuple(a*x-y for x,y in zip(vectors[j],vectors[k])))
        families['signed_pairs'] = signed
        for family, rays in families.items():
            if not rays:
                continue
            if normalization.endswith('content'):
                rays = [remove_odd_content(H) for H in rays]
            rays = sorted(set(scale_to_band(H,M) for H in rays))
            for H in rays:
                check(all(x>0 and x.denominator & (x.denominator-1) == 0 for x in H),
                      'positive dyadic source-cofactor ray')
                check(all(f>0 for f in forcing(H,m,beff,A)), 'positive forcing ray')
                for i,h in enumerate(H):
                    candidate_columns[i].add(h)
            columns = [sorted(H[i] for H in rays) for i in range(K)]
            stats = dict(normalization=normalization,family=family,rays=len(rays),
                         envelopes=len(rays),all_power=0,literal=0,descents=[],
                         best_power_rows=0,first_nonpower=None,switches=0)
            for r in range(len(rays)):
                unscaled_H = tuple(column[r] for column in columns)
                H = remove_odd_content(unscaled_H)
                for i,h in enumerate(H):
                    candidate_columns[i].add(h)
                F = forcing(H,m,beff,A)
                check(all(q>0 for q in F), 'order envelope preserves forcing sign')
                exps = [power_exponent(q) for q in F]
                npower = sum(x is not None for x in exps)
                stats['best_power_rows'] = max(stats['best_power_rows'],npower)
                if unscaled_H not in rays:
                    stats['switches'] += 1
                if npower != K:
                    if stats['first_nonpower'] is None:
                        stats['first_nonpower'] = dict(rank=r,H=list(map(str,H)),F=list(map(str,F)))
                    continue
                stats['all_power'] += 1
                target = [exps[i+1]-exps[i] for i in range(K-1)] + [A+exps[0]-exps[-1]]
                if min(target)<1:
                    continue
                ys = [h/f for h,f in zip(H,F)]
                check(all(y.denominator==1 and y.numerator%2 for y in ys),
                      'dyadic cofactor and literal powers imply odd integers')
                check(all(m*ys[i]+beff == (1 << target[i])*ys[(i+1)%K] for i in range(K)),
                      'full literal return')
                stats['literal'] += 1
                if family == 'single':
                    check(any(ys==xs[j:]+xs[:j] for j in range(K)),
                          'coordinate selector yields only an original rotation')
                if (period(target),max(ys)) < (period(word),M):
                    stats['descents'].append(dict(envelope_rank=r,word=target,
                                                  values=list(map(str,ys)),
                                                  cofactor=list(map(str,H)),
                                                  forcing=list(map(str,F))))
            results.append(stats)
    graph_returns=[]
    graph_descents=[]
    for initial in sorted(candidate_columns[0]):
        current=initial
        H=[]
        for i in range(K):
            if current <= 0 or current not in candidate_columns[i]:
                break
            H.append(current)
            current = m*current + beff*Q(2)**valuation(current)
        if len(H)!=K or current != (1 << A)*initial:
            continue
        heights=[valuation(h) for h in H]
        target=[heights[i+1]-heights[i] for i in range(K-1)] + [A+heights[0]-heights[-1]]
        check(min(target)>=1,'adaptive graph exact positive letters')
        ys=[h/Q(2)**v for h,v in zip(H,heights)]
        record=dict(initial=str(initial),word=target,values=list(map(str,ys)),
                    rank=[period(target),str(max(ys))])
        graph_returns.append(record)
        if (period(target),max(ys)) < (period(word),M):
            graph_descents.append(record)
    return dict(m=m,b=b,e=word,D=D,rank=[period(word),str(M)],families=results,
                adaptive_graph=dict(column_sizes=list(map(len,candidate_columns)),
                                    returns=graph_returns,descents=graph_descents))


def main():
    inputs = json.loads((HERE/'assets/inputs.json').read_text())
    results=[]
    for src in inputs:
        result=construction(src['m'],src['b'],src['e'])
        results.append(result)
        print(src['m'],src['b'],len(src['e']),
              [(f['family'],f['rays'],f['switches'],f['literal'],len(f['descents']))
               for f in result['families']],flush=True)
        print('adaptive graph',result['adaptive_graph']['column_sizes'],
              len(result['adaptive_graph']['returns']),result['adaptive_graph']['descents'],flush=True)
    (OUTPUT/'cofactor_envelopes.json').write_text(json.dumps(results,indent=2)+'\n')


if __name__ == "__main__":
    main()
