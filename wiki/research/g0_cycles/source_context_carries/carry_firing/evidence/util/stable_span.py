"""Whole stable-carry span, then actual-rotation repairs, on complete sources."""
from pathlib import Path
from fractions import Fraction
import json
import time
import sympy as sp
import z3
from stable_carries import require, source

from locations import ASSETS, OUTPUT as HERE
def rational(z):
    return Fraction(z.numerator_as_long(),z.denominator_as_long())


def inverse_start(word,charges):
    n,p=0,1
    for e,c in zip(word,charges):
        n=3*n+p*c
        p*=2**e
    return Fraction(n,p-3**len(word))


def columns(row,extra):
    word=row['word']
    xs=source(word)[1]
    cols=[([1]*len(word),'source'),([2**e-3 for e in word],'constant_state')]
    cols.extend((p['charges'],f"stable_{p['start']}") for p in row['fixed'])
    for shift in extra:
        k=len(word)
        # Direct periodic height for y_i=x_{i+shift}; normalize its minimum.
        if shift>0:
            hs=[sum(word[(i+j)%k] for j in range(shift)) for i in range(k)]
        else:
            hs=[-sum(word[(i-j-1)%k] for j in range(-shift)) for i in range(k)]
        lo=min(hs)
        hs=[h-lo for h in hs]
        cs=[2**h-1 for h in hs]
        us=[2**h*xs[(i+shift)%k]-xs[i] for i,h in enumerate(hs)]
        require(us[0]==inverse_start(word,cs),'rotation carry')
        cols.append((cs,f'rotation_{shift}'))
    mat=sp.Matrix([[c[i] for c,_ in cols] for i in range(len(word))])
    pivots=mat.rref()[1]
    return [cols[i] for i in pivots]


def run(row,extra=(),timeout=20000, cap=None):
    begin=time.monotonic()
    word=row['word']
    cols=columns(row,extra)
    coeff=z3.Reals(' '.join(f'v{j}' for j in range(len(cols))))
    forms=[1+sum(c[i]*v for (c,_),v in zip(cols,coeff)) for i in range(len(word))]
    cap=len(set(tuple(c[i] for c,_ in cols) for i in range(len(word))))-1 if cap is None else cap
    solver=z3.Solver()
    solver.set(timeout=timeout)
    for f in forms:
        solver.add(z3.Or(*[f==2**h for h in range(cap+1)]))
    solver.add(z3.Or(*[f==1 for f in forms]))
    for i,e in enumerate(word):
        solver.add(forms[i]<=2**(e-1)*forms[(i+1)%len(word)])
    m=Fraction(row['minimum'])
    starts=[inverse_start(word,c) for c,_ in cols]
    u0=sum(z3.RealVal(z.numerator)/z.denominator*v for z,v in zip(starts,coeff))
    native_c=m.denominator
    native_x=m.numerator
    y=z3.Int('target_minimum')
    solver.add(y>0,y<native_x)
    for h in range(cap+1):
        solver.add(z3.Implies(forms[0]==2**h,native_x+native_c*u0==2**h*y))
    status=solver.check()
    result={'name':row['name'],'extra_rotations':list(extra),'rank':len(cols),
            'height_cap':cap,'status':str(status),'seconds':round(time.monotonic()-begin,3)}
    if status==z3.sat:
        model=solver.model()
        values=[rational(model.eval(v,model_completion=True)) for v in coeff]
        hs=[]
        for f in forms:
            v=rational(model.eval(f))
            require(v.denominator==1 and not v.numerator&(v.numerator-1),'Mersenne')
            hs.append(v.numerator.bit_length()-1)
        target=[e+hs[(i+1)%len(word)]-hs[i] for i,e in enumerate(word)]
        require(min(target)>=1,'legal')
        d,xs=source(word)
        _,ys=source(target)
        require(ys[0]<xs[0],'strict rational minimum')
        require((native_c*ys[0]).denominator==1,'native admission')
        for i in range(len(word)):
            c_i=sum(c[i]*v for (c,_),v in zip(cols,values))
            require(c_i==2**hs[i]-1,'exact coefficient replay')
        require(xs[0]+sum(z*v for z,v in zip(starts,values))==2**hs[0]*ys[0], 'target replay')
        result.update(coefficients={label:str(v) for (_,label),v in zip(cols,values) if v},
                      height=hs,target_word=target,
                      native_target_minimum=str(native_c*min(ys)),native_forcing=native_c)
    elif status==z3.unknown:
        result['reason']=solver.reason_unknown()
    return result


def main():
    rows=json.loads((HERE/'stable_carries.json').read_text())
    results=[]
    for row in rows:
        if row['name'] not in ('one7_two10','bad40','relation40'):
            continue
        for extra in ((),(-1,),(-1,2),(-1,2,-2,3,-3)):
            result=run(row,extra)
            results.append(result)
            print(json.dumps({k:v for k,v in result.items() if k not in ('height','target_word')}),flush=True)
            (HERE/'stable_span.json').write_text(json.dumps(results,indent=2)+'\n')
            if result['status']=='sat':
                break


if __name__=='__main__':
    main()
