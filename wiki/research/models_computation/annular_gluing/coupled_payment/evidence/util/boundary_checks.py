"""First test of a local left-boundary induction for the base-72 CA."""
from fractions import Fraction as F
import json
from window_checks import windows, need


def rule(a,b,c,p,q):
    def g(u,v):
        return p*(u % q)+v//q
    return g(g(a,b),g(b,c))


def left_digit(u,v,w):
    r8 = (w//9-v//8) % 8
    r9 = (v//9-u//8) % 9
    return r8+8*((r8-r9) % 9)


def outer_alphabet(k):
    return {a for a in range(72) if any(F(a,72) <= hi and F(a+1,72) >= lo
                                       for lo,hi in windows(k))}


def feasible_triples():
    result = {}
    for a in range(72):
        for v in range(72):
            for c in range(72):
                u = rule(a,v,c,8,9)
                w = rule(a,v,c,9,8)
                need(left_digit(u,v,w) == a, 'exact lateral CRT')
                key = (u,v,w)
                if key in result:
                    need(result[key][0] == a, 'lateral uniqueness')
                else:
                    result[key] = (a,c)
    return result


def boundary_alphabets(k, triples):
    allowed = outer_alphabet(k)
    sizes = [len(allowed)]
    sets = [sorted(allowed)]
    first_expansion = []
    for step in range(1,8):
        witnesses = [(u,v,w,a,c) for (u,v,w),(a,c) in triples.items()
                     if u in allowed and v in allowed and w in allowed]
        nxt = {a for u,v,w,a,c in witnesses}
        if step == 1:
            first_expansion = [row for row in witnesses if row[3] not in allowed][:10]
        sizes.append(len(nxt))
        sets.append(sorted(nxt))
        if nxt == allowed:
            break
        allowed = nxt
    return {'k':k, 'sizes':sizes, 'sets':sets, 'first_outside_witnesses':first_expansion}


def correlated(k, triples, max_depth=8, cap=200000):
    """Retain all time correlations in the finite left-pointing triangle.

    This is a necessary local constraint, not asserted to be sufficient for
    a bi-infinite spacetime extension or a positive-real infinite survivor.
    """
    initial = outer_alphabet(k)
    states = [((a,),) for a in initial]
    rows = [{'length':1, 'count':len(states), 'left_alphabet':sorted(initial)}]
    for length in range(2,2*max_depth+2):
        grown = []
        for state in states:
            for a in initial:
                new = [state[0]+(a,)]
                valid = True
                depth = 0
                while len(new[depth]) >= 3:
                    triple = new[depth][-3:]
                    if triple not in triples:
                        valid = False
                        break
                    left = triples[triple][0]
                    prefix = state[depth+1] if depth+1 < len(state) else ()
                    new.append(prefix+(left,))
                    if depth >= 1:
                        right = new[depth-1][-3]
                        center = new[depth][-2]
                        if (rule(left,center,right,9,8) != new[depth][-1]
                                or rule(left,center,right,8,9) != new[depth][-3]):
                            valid = False
                            break
                    depth += 1
                if valid:
                    grown.append(tuple(new))
        states = grown
        left_alphabet = sorted({state[-1][0] for state in states}) if length % 2 else None
        rows.append({'length':length, 'count':len(states), 'left_alphabet':left_alphabet})
        if length % 2:
            # Save one actual retained triangular word for each resulting digit.
            rows[-1]['witnesses'] = {a:list(next(state[0] for state in states if state[-1][0] == a))
                                    for a in left_alphabet}
        if len(states) > cap:
            return {'k':k, 'censored':True, 'rows':rows}
    return {'k':k, 'censored':False, 'rows':rows}


def main():
    triples = feasible_triples()
    print(json.dumps({'feasible_triples':len(triples),
                      'boundary':[boundary_alphabets(k,triples) for k in (1,2,3)],
                      'correlated':[correlated(k,triples) for k in (2,3)]}, indent=2))


if __name__ == '__main__':
    main()
