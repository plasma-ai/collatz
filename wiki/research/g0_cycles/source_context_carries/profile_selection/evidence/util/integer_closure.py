"""Source-conditioned least integer closure followed by height repair.

This is a constructive test, not a complete target search. Premature height
promotion can discard a possible completion; no completeness is claimed.
"""
from collections import Counter
from pathlib import Path
import json
from triple_spans import source, charge, require, power_height, fixtures

from locations import ASSETS, OUTPUT

HERE = OUTPUT


def ceil_div(a,b):
    return -(-a//b)


def close(word,g,c,residues,lower,start=None):
    """Least nonnegative integral supersolution in one source residue class."""
    u = residues.copy() if start is None else start.copy()
    require(all((v-r)%c == 0 for v,r in zip(u,residues)), 'residue start')
    require(all(v%c == 0 for v in charge(word,residues,g)), 'closed residue class')
    updates = 0
    for sweep in range(100000):
        changed = False
        for i,e in enumerate(word):
            j = (i+1)%len(word)
            needed = ceil_div(g*u[i]+c*lower[i],1 << e)
            needed = residues[j] + c*ceil_div(needed-residues[j],c)
            if needed > u[j]:
                u[j] = needed
                updates += 1
                changed = True
        if not changed:
            cs = charge(word,u,g)
            require(all(v%c == 0 and v//c >= a for v,a in zip(cs,lower)), 'supersolution')
            return u,[v//c for v in cs],sweep+1,updates
    raise RuntimeError('integer closure exceeded explicit safety bound')


def legalize(word,hs):
    hs = hs.copy()
    changes = 0
    while True:
        changed = False
        for i,e in enumerate(word):
            j = (i+1)%len(word)
            if hs[j] < hs[i]-e+1:
                hs[j] = hs[i]-e+1
                changes += 1
                changed = True
        if not changed:
            return hs,changes


def construct(word,xs,c,g,q,policy,max_height=24,max_rounds=100):
    residues = [(q*x)%c for x in xs]
    hs = [1]+[0]*(len(word)-1)
    hs,_ = legalize(word,hs)
    u = None
    trace = []
    for step in range(max_rounds):
        required = [(1 << h)-1 for h in hs]
        u,cs,sweeps,updates = close(word,g,c,residues,required,u)
        powers = [power_height(a+1) for a in cs]
        f = None if None in powers else [e+powers[(i+1)%len(word)]-powers[i] for i,e in enumerate(word)]
        row = {'round':step,'height':hs.copy(),'charge':cs,'carry_at_minimum':u[0],
               'sweeps':sweeps,'coordinate_updates':updates,'nonpower_rows':[i for i,h in enumerate(powers) if h is None]}
        if f is not None and min(f) >= 1:
            nums = [x+v for x,v in zip(xs,u)]
            require(all(v%(1 << h) == 0 for v,h in zip(nums,powers)), 'dyadic admission')
            ys = [v >> h for v,h in zip(nums,powers)]
            require(min(ys)>0 and all(y%2 for y in ys), 'literal positive odd states')
            require(charge(f,ys,g) == [c]*len(word), 'literal target')
            row['target_minimum'] = min(ys)
            trace.append(row)
            return {'outcome':'strict' if min(ys)<min(xs) else 'nonstrict',
                    'height':powers,'target_word':f,'target_states':ys,'trace':trace}
        # Each policy is a deterministic first test, not a feasibility solver.
        promotions = []
        for i,a in enumerate(cs):
            h = a.bit_length()  # smallest h with 2^h-1 >= a, including a=0.
            if h > hs[i]:
                promotions.append((i,h))
        if policy == 'one' and promotions:
            promotions = promotions[:1]
        elif policy == 'smallest' and promotions:
            promotions = [min(promotions,key=lambda p:(p[1]-hs[p[0]],p[0]))]
        for i,h in promotions:
            hs[i] = h
        hs,legal_changes = legalize(word,hs)
        row['promotions'] = promotions
        row['legal_raises'] = legal_changes
        trace.append(row)
        if max(hs)>max_height:
            return {'outcome':'height_cap','next_height':hs,'trace':trace}
        require(promotions or legal_changes,'progress or a complete candidate')
    return {'outcome':'round_cap','next_height':hs,'trace':trace}


def main():
    result = []
    for name,word,g,sign in fixtures():
        word,xs,c,d = source(word,g,sign)
        classes = {0,1%c,(-1)%c,2%c,(-2)%c,pow(2,-1,c),pow(3,-1,c)}
        counts = Counter()
        trials = []
        for q in sorted(classes):
            for policy in ('all','one','smallest'):
                row = construct(word,xs,c,g,q,policy)
                counts[row['outcome']] += 1
                trace = row.pop('trace')
                row['trace_length'] = len(trace)
                row['trace_boundary'] = trace[:2] + trace[-2:]
                trials.append({'class_multiplier':q,'policy':policy,**row})
        record = {'name':name,'word':word,'forcing':c,'multiplier':g,
                  'source_minimum':min(xs),'counts':dict(counts),'trials':trials}
        result.append(record)
        print(json.dumps({k:v for k,v in record.items() if k not in ('word','trials')}),flush=True)
        (HERE/'integer_closure.json').write_text(json.dumps(result,indent=2)+'\n')


if __name__ == '__main__':
    main()
