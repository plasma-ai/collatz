"""Source-only rounded returns with K visited states and the source maximum.

All pairs/cuts, no count-parity assumption. Every admitted return reconstructs
the entire original source from the target, transient, source word, cut and
rounding branch. Failure at either finite cap means rejection, not divergence.
"""
import json
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path

from finite_mean_graph import SOURCES, edge, require
from convolution import canonical, literal, numerator


def arc_carry(word, m):
    return numerator(tuple(word),m) if word else 0


def run(name, word, m, d):
    X = tuple(map(int,literal(word,m,d)))
    K,M = len(X),max(map(abs,X))
    sign = 1 if X[0] > 0 else -1
    counts,outputs = Counter(),{}
    for i,j in combinations(range(K),2):
        mu = (X[i]+X[j])//2
        for r in ((0,) if mu%2 else (-1,1)):
            seed,x = mu+r,mu+r
            seen,values,exps = {},[],[]
            reason = None
            while x not in seen:
                if not 0 < sign*x <= M:
                    reason = 'leaves_source_maximum'
                    break
                if len(values) == K:
                    reason = 'exceeds_K_visited_states'
                    break
                seen[x] = len(values)
                values.append(x)
                x,e = edge(x,m,d)
                exps.append(e)
            if reason:
                counts[reason] += 1
                continue
            t = seen[x]
            target = tuple(values[t:])
            target_word = tuple(exps[t:])
            require(literal(target_word,m,d)==target, 'complete target fixed-point rows')
            # Exact source-conditioned inverse for an arbitrary cut.
            recovered_seed = Q(2**sum(exps[:t])*target[0]-d*arc_carry(exps[:t],m),m**t)
            arc = word[i:j]
            a,k = sum(arc),len(arc)
            recovered_source = Q(2**(a+1)*(recovered_seed-r)-d*arc_carry(arc,m),2**a+m**k)
            require(recovered_seed==seed and recovered_source==X[i], 'full unbalanced cut inverse')
            require(literal(word[i:]+word[:i],m,d)[0]==recovered_source, 'entire source recovered')
            nontrivial = len(target)>1 and all(abs(z)!=1 for z in target)
            strict = (len(target),max(map(abs,target)))<(K,M)
            if not nontrivial:
                counts['trivial_return'] += 1
            elif not strict:
                counts['original_rank_not_lower'] += 1
            else:
                counts['accepted'] += 1
                key = canonical(target)
                if key not in outputs:
                    normalized = literal(target_word,m,1)
                    outputs[key] = {'target':target,'target_word':target_word,'pair':[i,j],
                                    'rounding':r,'seed':seed,'transient':values[:t],
                                    'transient_word':exps[:t],
                                    'source_inverse':str(recovered_source),
                                    'primitive_period':len(target),
                                    'maximum':max(map(abs,target)),
                                    'normalized_denominator':normalized[0].denominator}
    return {'name':name,'source':word,'m':m,'d':d,'K':K,'M_abs':M,
            'outcomes':dict(counts),'outputs':list(outputs.values())}


if __name__=='__main__':
    results = [run(*source) for source in SOURCES]
    output = Path(__file__).resolve().parents[1] / 'output'
    output.mkdir(exist_ok=True)
    (output / (Path(__file__).stem+'.json')).write_text(json.dumps(results,indent=2)+'\n')
    for row in results:
        print(json.dumps(row),flush=True)
