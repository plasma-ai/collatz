"""Two exact bounded local-law first tests; no all-law conclusion."""

from collections import defaultdict
from math import gcd, lcm
import itertools
import json

from arithmetic import Q, core6, need, phases


def canonical(word):
    return min(word[i:]+word[:i] for i in range(len(word)))


def verify(word, target, weights):
    k=len(word)
    need(len(target)==k and sum(word)==sum(target), 'local-law counts')
    sp,tp=phases(word),phases(target)
    transported=weights[:]
    for t in range(k):
        need(sum(transported)==1, 'local-law normalized mass')
        need(sum(transported[i]*sp[(i+t)%k] for i in range(k))==tp[t],
             'local-law literal phase')
        transported=[w*Q(2**word[(i+t)%k],2**target[t])
                     for i,w in enumerate(transported)]
    need(transported==weights, 'local-law full seam')
    return {'source':word,'target':target,'weights':[str(x) for x in weights],
            'source_min':str(min(sp)),'target_min':str(min(tp)),
            'source_max':str(max(sp)),'target_max':str(max(tp)),
            'nonnegative':min(weights)>=0,
            'denominator_core':core6(lcm(*(x.denominator for x in weights)))}


def v2(n):
    return (n & -n).bit_length()-1


def cycle_words(edges, maxlen):
    out = []
    adj = defaultdict(list)
    for a, b in edges:
        adj[a].append(b)
    for start in sorted(adj):
        def visit(w):
            if len(w) > maxlen:
                return
            if len(w) > 1 and start in adj[w[-1]] and w == canonical(w):
                if not any(len(w) % p == 0 and w == w[:p]*(len(w)//p) for p in range(1, len(w))):
                    yield w
            if len(w) < maxlen:
                for z in adj[w[-1]]:
                    if z >= start:
                        yield from visit(w+(z,))
        yield from visit((start,))


def positive_search(cap, letter_cap):
    tested = laws = 0
    retained = []
    seen_graphs = set()
    for aa in itertools.product(range(1, cap+1), repeat=3):
        if gcd(*aa) != 1 or aa[0] % 2:
            continue
        tested += 1
        groups = defaultdict(dict)
        for e, f in itertools.product(range(1, letter_cap+1), repeat=2):
            n = aa[0]+aa[1]*2**e+aa[2]*2**(e+f)
            h = v2(n)
            core = n >> h
            if core6(core) == 1:
                groups[core][e, f] = h
        for core, hh in groups.items():
            signature = tuple(sorted(hh.items()))
            if len(hh) < 2 or signature in seen_graphs:
                continue
            seen_graphs.add(signature)
            # An actual nonconstant cyclic source must use a varying height.
            if len(set(hh.values())) < 2:
                continue
            for w in cycle_words(hh, 10):
                k = len(w)
                a = sum(w)
                if not 3**k < 2**a < 4**k:
                    continue
                hs = [hh[w[i], w[(i+1) % k]] for i in range(k)]
                f = tuple(w[i]+hs[(i+1) % k]-hs[i] for i in range(k))
                if min(f) < 1 or canonical(f) == canonical(w):
                    continue
                z = core*2**hs[0]
                c = [Q(aa[0], z), Q(aa[1]*2**w[0], z), Q(aa[2]*2**(w[0]+w[1]), z)]+[Q(0)]*(k-3)
                if k < 3:
                    continue
                r = verify(w, f, c)
                if Q(r['source_min']) <= 1:
                    continue
                need(r['nonnegative'] and r['denominator_core'] == 1, 'three phase payment')
                need(Q(r['target_max']) < Q(r['source_max']), 'three phase rank')
                r.update(coefficients=aa, common_odd_part=core, allowed_edges=[[*pair, h] for pair, h in hh.items()])
                retained.append(r)
                laws += 1
                print(json.dumps(r), flush=True)
                break
    return {'coefficient_cap': cap, 'letter_cap': letter_cap, 'primitive_coefficients_tested': tested,
            'distinct_window_graphs': len(seen_graphs), 'successful_laws': laws, 'examples': retained}



def signed_search(cap, letter_cap):
    tested = 0
    seen = set()
    retained = []
    nums = list(range(-cap, 0))+list(range(1, cap+1))
    for aa in itertools.product(nums, repeat=3):
        if gcd(*aa) != 1 or aa[0] % 2:
            continue
        U = aa[0]+3*aa[1]+9*aa[2]
        if U <= 0:
            continue
        tested += 1
        groups = defaultdict(dict)
        for e, f in itertools.product(range(1, letter_cap+1), repeat=2):
            G = aa[0]+aa[1]*2**e+aa[2]*2**(e+f)
            V = aa[1]+aa[2]*(3+2**e)
            if G <= U or not G < 3*U+V < 3*G:
                continue
            h = v2(G)
            core = G >> h
            if core6(core) == 1:
                groups[core][e, f] = h
        for core, hh in groups.items():
            signature = tuple(sorted(hh.items()))
            if len(hh) < 2 or signature in seen:
                continue
            seen.add(signature)
            for w in cycle_words(hh, 12):
                k, a = len(w), sum(w)
                if k < 3 or not 3**k < 2**a < 4**k:
                    continue
                hs = [hh[w[i], w[(i+1) % k]] for i in range(k)]
                f = tuple(w[i]+hs[(i+1) % k]-hs[i] for i in range(k))
                if min(f) < 1 or canonical(f) == canonical(w):
                    continue
                z = core*2**hs[0]
                c = [Q(aa[0], z), Q(aa[1]*2**w[0], z), Q(aa[2]*2**(w[0]+w[1]), z)]+[Q(0)]*(k-3)
                r = verify(w, f, c)
                if Q(r['source_min']) <= 3:
                    continue
                need(Q(r['target_min']) > 1 and Q(r['target_max']) < Q(r['source_max']), 'signed local rank')
                r.update(coefficients=aa, common_odd_part=core, U=U,
                         allowed_edges=[[*pair, h] for pair, h in hh.items()])
                retained.append(r)
                print(json.dumps(r), flush=True)
                break
    return {'cap': cap, 'letter_cap': letter_cap, 'tested': tested,
            'graphs': len(seen), 'examples': retained}



def finite_local_laws():
    positive=positive_search(128,6)
    need((positive['primitive_coefficients_tested'],positive['distinct_window_graphs'],
          positive['successful_laws'])==(749934,2167,0), 'positive local-law finite domain')
    signed=signed_search(48,6)
    need((signed['tested'],signed['graphs'],len(signed['examples']))==(158147,556,0),
         'signed local-law finite domain')
