"""Exact affine Mersenne interpolation with all-height legality and native admission."""
from pathlib import Path
from fractions import Fraction
import json
import time
import z3

from locations import ASSETS, OUTPUT as HERE
def value(q):
    return Fraction(q.numerator_as_long(), q.denominator_as_long())


def fit(row, pair, integer_target=False, timeout=5000):
    word = row['word']
    ps = {p['start']: p for p in row['fixed']}
    left, right = [ps[n] for n in pair['starts']]
    types = sorted(set(zip(word, left['charges'], right['charges'])))
    # Every intermediate height occurs: a cyclic drop is at most one.
    height_cap = len(types) - 1
    a,b,q,s = z3.Reals('a b q s')
    phi = {t: a*t[1]+b*t[2]+q+s*(2**t[0]-3)+1 for t in types}
    solver = z3.Solver()
    solver.set(timeout=timeout)
    for f in phi.values():
        solver.add(z3.Or(*[f==2**h for h in range(height_cap+1)]))
    solver.add(z3.Or(*[f==1 for f in phi.values()]))
    seq = [phi[t] for t in zip(word,left['charges'],right['charges'])]
    for i,e in enumerate(word):
        solver.add(seq[i] <= 2**(e-1)*seq[(i+1)%len(word)])
    x = Fraction(row['minimum'])
    ratx = z3.RealVal(x.numerator)/x.denominator
    u0 = a*left['start']+b*right['start']+q*ratx+s
    solver.add(ratx+u0 < seq[0]*ratx)
    if integer_target:
        y = z3.Int('native_target_minimum')
        c = x.denominator
        solver.add(y>0)
        for h in range(height_cap+1):
            solver.add(z3.Implies(seq[0]==2**h, c*(ratx+u0)==2**h*y))
    begin = time.monotonic()
    status = solver.check()
    result = {'starts':pair['starts'], 'integer_target':integer_target,
              'height_cap':height_cap, 'status':str(status),
              'seconds':round(time.monotonic()-begin,3)}
    if status == z3.sat:
        model = solver.model()
        result['coefficients'] = [str(value(model.eval(z,model_completion=True))) for z in (a,b,q,s)]
        powers = [value(model.eval(f)) for f in seq]
        heights=[]
        for f in powers:
            if f.denominator!=1 or f.numerator & (f.numerator-1):
                raise RuntimeError('not a power of two')
            heights.append(f.numerator.bit_length()-1)
        result['height']=heights
        result['target_word']=[e+heights[(i+1)%len(word)]-heights[i] for i,e in enumerate(word)]
        target=(x+value(model.eval(u0)))/powers[0]
        result['target_minimum']=str(target)
        result['native_target_minimum']=str(target*x.denominator)
    elif status == z3.unknown:
        result['reason']=solver.reason_unknown()
    return result


def main():
    rows={r['name']:r for r in json.loads((HERE/'stable_carries.json').read_text())}
    pairs=json.loads((HERE/'stable_pair_types.json').read_text())
    results=[]
    for group in pairs:
        if group['name'] not in ('bad40','relation40','one7_two10'):
            continue
        for pair in group['surviving_pairs']:
            row=rows[group['name']]
            result=fit(row,pair,False)
            result['name']=group['name']
            print(json.dumps({k:v for k,v in result.items() if k not in ('height','target_word')}),flush=True)
            results.append(result)
            if result['status']=='sat' and Fraction(result['native_target_minimum']).denominator!=1:
                actual=fit(row,pair,True)
                actual['name']=group['name']
                print(json.dumps({k:v for k,v in actual.items() if k not in ('height','target_word')}),flush=True)
                results.append(actual)
            (HERE/'affine_pairs.json').write_text(json.dumps(results,indent=2)+'\n')


if __name__=='__main__':
    main()
