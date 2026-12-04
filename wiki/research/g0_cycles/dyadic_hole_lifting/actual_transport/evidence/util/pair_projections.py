"""Exact first tests for quiet pair reductions, with actual normalizers.

This is a bounded test of projection identities, not a search for avoiding
sources or an estimate of the asymptotic probability of quietness.
"""
from collections import defaultdict
from itertools import combinations
import json
from types import SimpleNamespace
from affine_responses import Source, Q, Z, ASSETS, HERE, PERMS, need
from wrapped_responses import form, gamma_pair, wrapped


def pair(src, a, b):
    need(a < b, 'ordered distinct pair labels')
    f = form(src, (a, b))
    if f is None:
        return None
    # Orient x_b-x_a, retaining the actual sign in u.
    f['coeff'] = {a:-1, b:1}
    f['u'] = -f['u']
    return f


def pair_projection(src, f, g):
    a,b = f['labels']
    c,d = g['labels']
    if b > d:
        f,g = g,f
        a,b = f['labels']
        c,d = g['labels']
    r = d-b
    F = src.S[d]-src.S[b]
    P = src.mu(b,d)
    need(f['u'] == g['u']*P, 'exact upper slope match')
    need(f['s'] == g['s']+F and g['t'] == f['t']+r,
         'actual prime-content synchronization')
    need(tuple(src.w[a:a+r]) == tuple(src.w[b:d]), 'literal lower word forced')
    actual = f['value']-g['value']
    projected = g['u']*Q(src.nums[c]-src.nums[a+r], src.D)
    need(actual == projected, 'two upper endpoints project to an original pair')
    if c == a+r:
        need(actual == 0, 'coincident projected labels give an alias')
    return dict(labels=[list(f['labels']),list(g['labels'])],
                contents=[[f['s'],f['t']],[g['s'],g['t']]],
                word_length=r,projected_labels=[c,a+r],
                scalar=str(g['u']),zero=not actual)


def three_projection(src, f, g):
    # f is the pair wholly in the upper cluster; g crosses from the bottom.
    b,e = f['labels']
    c,d = g['labels']
    need(f['u']*(src.mu(0,e)-src.mu(0,b)) == g['u']*src.mu(0,d),
         'three-label upper cluster slope is zero')
    need(e == b+1 and src.w[b] == 1, 'only the one-letter exponent-one unit difference')
    actual = f['value']-g['value']
    if d >= b:
        r,F = d-b,src.S[d]-src.S[b]
        need(f['s']+1 == g['s']+F, 'forward actual binary amplitude')
        need(all(e == 1 for e in src.w[b:d]) and F == r,
             'actual contents force the intervening all-one word')
        need(src.w[c] == 1, 'projected lower original pair is literal')
        lab,scalar,branch = c,2*g['u'],'forward'
    else:
        r,F = b-d,src.S[b]-src.S[d]
        need(g['s'] == f['s']+F+1, 'backward actual binary amplitude')
        need(tuple(src.w[c:c+r]) == tuple(src.w[d:b]), 'backward lower word forced')
        lab,scalar,branch = c+r,f['u'],'backward'
        need(src.w[lab] == 1, 'backward projected original pair is literal')
    projected = scalar*Q(src.nums[lab+1]-src.nums[lab],src.D)
    need(actual == projected, 'three upper labels project with the actual unit')
    return dict(labels=[list(f['labels']),list(g['labels'])],
                contents=[[f['s'],f['t']],[g['s'],g['t']]],
                branch=branch,projected_labels=[lab,lab+1],scalar=str(scalar),
                zero=not actual)


def examine(word, lower, uppers):
    src=Source(word)
    two,three=[],[]
    for high in uppers:
        cross=[]
        buckets=defaultdict(list)
        for a in lower:
            for b in high:
                f=pair(src,a,b)
                if f:
                    cross.append(f)
                    buckets[f['u']*src.mu(0,b)].append(f)
        # Fixed bounded fixtures: all cross-pair upper-slope matches in these windows.
        for group in buckets.values():
            for f,g in combinations(group,2):
                two.append(pair_projection(src,f,g))
        for b,e in combinations(high,2):
            f=pair(src,b,e)
            if not f:
                continue
            key=f['u']*(src.mu(0,e)-src.mu(0,b))
            for g in buckets.get(key,[]):
                three.append(three_projection(src,f,g))
    return dict(K=src.K,E=src.E,lower=list(lower),uppers=[list(u) for u in uppers],
                two_upper_count=len(two),three_upper_count=len(three),
                two_upper_nonzero=sum(not r['zero'] for r in two),
                three_branches={b:sum(r['branch']==b for r in three) for b in ('forward','backward')},
                two_upper_examples=two[:6],
                three_upper_examples=[next((r for r in three if r['branch']==b),None)
                                      for b in ('forward','backward')])


def main():
    data=json.loads((ASSETS/'residual_inputs.json').read_text())
    literal=json.loads((ASSETS/'literal_inputs.json').read_text())
    d=literal['long_source']
    long=[]
    for t,p in zip(d['types'],d['permutations']):
        long += [1]*4 if t else list(PERMS[p])
    long += [1,d['closing']]
    fixtures=[(long,range(16),[range(144,160),range(276,292)]),
              (data['low'][1]['word'],range(16),[range(7784,7800),range(15560,15576)])]
    rows=[]
    for word,lower,upper in fixtures:
        row=examine(word,lower,upper)
        rows.append(row)
        print('pair projection',row['K'],row['two_upper_count'],row['three_upper_count'],
              row['three_branches'],flush=True)
    # The all-length proof uses congruences and a difference of squares.
    # This bounded check catches parity mistakes in the statement.
    hits=[]
    for n in range(1,201):
        for F in range(n,3*n//2+4):
            if F%2==n%2 and abs(3**n-2**F)==1:
                hits.append([n,F])
    need(hits == [[1,1]], 'unit-difference classification at finite test scope')
    controls=[]
    for q,c,seed,period in [(3,-1,5,[1,2]),(3,-1,17,[1,1,1,2,1,1,4]),
                             (5,1,13,[1,1,5]),(5,1,17,[1,3,3])]:
        word=period*3
        nums=[]
        x=Z(seed)
        S=[0]
        for e in word:
            nums.append(x)
            need(((q*x+c) & ((Z(1)<<e)-1))==0,'native literal division')
            x=(q*x+c)>>e
            need(x%2==1,'native exact valuation')
            S.append(S[-1]+e)
        need(x==seed,'native closure')
        src=SimpleNamespace(w=tuple(word),K=len(word),E=sum(word),D=Z(1),nums=nums,S=S)
        src.mu=lambda i,j,q=q,S=S: Q(Z(q)**(j-i),Z(1)<<(S[j]-S[i]))
        buckets=defaultdict(list)
        for a,b in combinations(range(len(word)),2):
            f=pair(src,a,b)
            if f:
                buckets[f['u']*src.mu(0,b)].append(f)
        tested=0
        for group in buckets.values():
            for f,g in combinations(group,2):
                # The projection proof is generic. Its exact content equalities
                # in the tester use 3, so q=5 matches necessarily have equal upper labels.
                if q==5:
                    need(f['labels'][1]==g['labels'][1], '5-adic slope separates distinct upper labels')
                pair_projection(src,f,g)
                need(f['value']==g['value'] or abs(f['value']-g['value'])>=2,
                     'native normalized integer spacing is preserved')
                tested+=1
        shift=Q(c,q-2)
        for x in nums:
            y=Q(q*x+c,2)
            need(y+shift==Q(q,2)*(x+shift),'native exponent-one fixed-point shift')
        controls.append(dict(multiplier=q,constant=c,seed=seed,projection_checks=tested,
                             shifted_coordinate='x'+('+' if shift>0 else '')+str(shift)))
    report=dict(sources=rows,unit_difference_hits=hits,controls=controls,
                scope='exact identities on bounded actual-pair fixtures; no uniform probability inferred')
    (HERE/'pair_projections.json').write_text(json.dumps(report,indent=2)+'\n')
    print('passed all actual pair projections',flush=True)


if __name__ == '__main__':
    main()
