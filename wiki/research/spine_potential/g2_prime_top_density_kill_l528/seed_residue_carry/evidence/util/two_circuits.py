"""Exact unanchored two-circuit lifting, with explicit content and price.

All checks use exceptions, including under python -O.  No asymptotic
supplier, optimal price, or anchored q[0]=1 claim is made.
"""
from fractions import Fraction as F
from math import gcd
from .words import orbit_tape, stage
from .checks import require as check
from .nested_support import load


def v2(z):
    check(z != 0, 'v2 zero')
    z = abs(z)
    return (z & -z).bit_length() - 1


def data(n, a, b, tape, actual):
    x = F(n)
    xs, ps, bs = [x], [1], [0]
    p, bb = 1, 0
    for j, bit in enumerate(tape):
        if actual:
            check(x.denominator == 1 and x.numerator % 2 == bit, 'actual parity')
        x = (a*x+b)/2 if bit else x/2
        p, bb = a**bit*p, a**bit*bb + b*bit*2**j
        check(p*n+bb == 2**(j+1)*x, 'prefix affine')
        xs.append(x)
        ps.append(p)
        bs.append(bb)
    return xs, ps, bs


def lift(n, a, b, tape, dat, t, s, form, actual):
    xs, ps, bs = dat
    A, B = form
    kappa = v2(a-1)
    check(a-1 == 2**kappa, 'control multiplier')
    check(t >= kappa and tape[t-2:t+1] == [1,1,0], 'left circuit')
    check(s > t and tape[s-2:s+1] == [1,1,0], 'right circuit')
    M, m = s-kappa, s-t
    pt, pp = ps[t], ps[s]
    bt, bp = bs[t]+b*2**(t-kappa), bs[s]+b*2**(s-kappa)
    ratio = pp//pt
    check(pp == ratio*pt, 'power ratio')
    delta = bp-ratio*bt
    check(delta % 2**(t-kappa) == 0, 'forcing divisibility')
    C = delta//2**(t-kappa)
    # Independently regenerate the constant-forcing prefix between t and s.
    cc = 0
    for j, bit in enumerate(tape[t:s]):
        cc = a**bit*cc+b*2**j
    check(C == cc and C % 2 and C*b > 0, 'signed forcing')
    check(gcd(pt,bt) == gcd(pp,bp) == 1, 'local primitive forms')
    residue = (-bs[s]*pow(pp,-1,2**M)) % 2**M
    check(gcd(A,B) == 1 and (A*residue+B) % 2**M == 0, 'input primitive congruence')
    rn, qn = bp*A-pp*B, pt*B-bt*A
    check(rn % 2**M == 0 and qn % 2**(t-kappa) == 0, 'integer inverse')
    r, q = rn//2**M, qn//2**(t-kappa)
    D = pt*C
    check(r*2**m*pt+q*pp == D*A, 'inverse first coordinate')
    check(r*2**m*bt+q*bp == D*B, 'inverse second coordinate')
    if D < 0:
        r, q = -r, -q
    coefficient_content = gcd(r,q)
    check(coefficient_content > 0 and coefficient_content % 2 == 1
          and abs(D) % coefficient_content == 0, 'odd coefficient reduction')
    r, q = r//coefficient_content, q//coefficient_content
    S, L = s-1, s+1
    coeff = {t-2:a*r, t-1:-2*r, s-2:a*q, s-1:-2*q}
    z = [(a-2)*x+b for x in xs]
    check(sum(c*z[j] for j,c in coeff.items()) == 0, 'R0')
    check(sum(c*z[j+1] for j,c in coeff.items()) == 0, 'R1')
    E = sum(c*z[j+2] for j,c in coeff.items())
    raw = [sum(2**(S-j)*c*(a-2)*ps[j+2] for j,c in coeff.items()),
           sum(2**(S-j)*c*((a-2)*bs[j+2]+b*2**(j+2)) for j,c in coeff.items())]
    factor = (a-2)*2**(kappa+1)*(abs(D)//coefficient_content)
    check(raw == [factor*A,factor*B], 'raw image')
    check(gcd(*raw) == factor and L-v2(factor) == M, 'full content and precision')
    check(raw[0]*n+raw[1] == 2**L*E, 'original source identity')
    H = sum(F(abs(c),2**j) for j,c in coeff.items())
    check(H == (a+1)*(F(abs(r),2**(t-2))+F(abs(q),2**(s-2))), 'literal price')
    height = abs(A)+abs(B)
    quality = F(2**M,height)
    safe = A > 0 and (A > 1 or B >= 0)
    if actual and n > 0 and safe:
        check(A*n+B != 0 and quality <= n, 'integer cap')
    # The finite inequality is tested only on positive ternary histories.
    bound_checked = (actual and n > 0 and a == 3 and b == 1
                     and all(tape[j-2:j+1] != [1,1,0] for j in range(t+1,s)))
    if bound_checked:
        xt, xx = xs[t], xs[s]
        check(xt.denominator == xx.denominator == 1 and (xx+1)**5 <= xt**8, 'successive eligible height')
        check(abs(r) <= 5*xx*height and abs(q) <= 5*xt*height, 'inverse cost bound')
        check((H/height)**25*2**t <= (160*(n+1)**2)**25, 'exponential price bound')
    local_quality = F(2**(t-kappa),pt+abs(bt))
    check(local_quality <= F(2**t,2**kappa*pt), 'local vanishing bound')
    return dict(t=t,s=s,M=M,form=[A,B],safe=safe,quality=str(quality),
                normalized_price=str(H),price_per_height=str(H/height),
                coefficient_dict=coeff,full_content=factor,selected=str(E),
                removed_coefficient_content=coefficient_content,
                C=C,local_quality=str(local_quality),source_value=str(A*n+B),
                source_cap_checked=bool(actual and n>0 and safe),
                exponential_price_bound_checked=bound_checked)


def run():
    cases = [('one',1,3,1),('three',3,3,1),('ternary27',27,3,1),
             ('shallow21845',(4**8-1)//3,3,1),('halving',2**30,3,1),
             ('signed5',-5,3,1),('signed17',-17,3,1),
             ('minus5',5,3,-1),('minus17',17,3,-1),('quinary7',7,5,1),
             ('L4901_k1',3,3,1),('L4901_k2',3,3,1),('L4902',3,3,1),
             ('rational1over5',F(1,5),3,1)]
    candidates = {}
    for row in load('integer_direction_witnesses'):
        for w in row['witnesses']:
            candidates.setdefault(row['label'],[]).append(w)
    result=[]
    for label,n,a,b in cases:
        formal=label.startswith('L49')
        rational=label=='rational1over5'
        tape=(sum((stage(j,label) for j in range(6)),[]) if formal else
              [int(c) for c in '100'*180] if rational else orbit_tape(n,500,a,b)[0])
        dat=data(n,a,b,tape,not formal and not rational)
        ends=[t for t in range(2,len(tape)) if tape[t-2:t+1]==[1,1,0]]
        # The rational 1/5 control has isolated odd steps, so the circuit's
        # availability hypothesis is absent.  Do not fabricate an eligible pair.
        pairs=list(zip(ends,ends[1:]))
        selected=set([0,1,2,len(pairs)//2,len(pairs)-1]) if pairs else set()
        # Include the latest eligible pair below each retained candidate's
        # precision, so the comparison does not discard its large quality.
        for w in candidates.get(label,[]):
            eligible=[i for i,(_,s) in enumerate(pairs) if s-v2(a-1)<=w['guaranteed_precision']]
            if eligible:
                selected.add(eligible[-1])
        selected=sorted(selected)
        records=[]
        for ix in selected:
            if not 0 <= ix < len(pairs):
                continue
            t,s=pairs[ix];kappa=v2(a-1);M=s-kappa
            residue=(-dat[2][s]*pow(dat[1][s],-1,2**M))%2**M
            B=(-3*residue)%2**M
            while B%3 == 0:
                B+=2**M
            forms=[[3,B],[3,B-3*2**M]]
            if n in (-5,-17):
                forms.append([1,-int(n)])
            matches=[w for w in candidates.get(label,[]) if w['guaranteed_precision']>=M]
            if matches:
                w=max(matches,key=lambda w:F(2**M,sum(map(abs,w['primitive']))))
                forms.append(w['primitive'])
            for form in forms:
                records.append(lift(n,a,b,tape,dat,t,s,form,not formal and not rational))
        item=dict(label=label,n=str(n),eligible_end_count=len(ends),pair_count=len(pairs),records=records)
        result.append(item)
    # Retain both signs of a noninteger rational; the positive root form
    # (7,-1) is allowed and must survive the integer-only nonvanishing test.
    for n in (F(-5,7),F(1,7)):
        tape=[];x=n
        for _ in range(300):
            bit=(x.numerator*pow(x.denominator,-1,2))%2
            tape.append(bit);x=(3*x+1)/2 if bit else x/2
        dat=data(n,3,1,tape,False)
        ends=[t for t in range(2,len(tape)) if tape[t-2:t+1]==[1,1,0]]
        rec=[]
        for t,s in list(zip(ends,ends[1:]))[-3:]:
            rec.append(lift(n,3,1,tape,dat,t,s,[n.denominator,-n.numerator],False))
        result.append(dict(label='rational_'+str(n),n=str(n),eligible_end_count=len(ends),records=rec))
    # Explicit failure of the ternary successive-end height estimate for 5x+1.
    n=1993;tape=orbit_tape(n,30,5,1)[0];dat=data(n,5,1,tape,True)
    t,s=2,11
    check(dat[0][t]==12458 and dat[0][s]==9505208,'quinary counterexample endpoints')
    check(dat[0][s]**5>dat[0][t]**8,'quinary height estimate fails')
    ends=[j for j in range(t,s+1) if tape[j-2:j+1]==[1,1,0]]
    check(ends==[t,s],'successive quinary eligible ends')
    rec=lift(n,5,1,tape,dat,t,s,[3,677],True)
    result.append(dict(label='quinary1993',n=str(n),records=[rec],
                       height_counterexample=dict(t=t,s=s,xt=12458,xs=9505208)))
    check(sum(len(row['records']) for row in result) == 273, 'declared lift domain')
    return dict(cases=result, comparisons=compare_lifts())


def compare_lifts():
    """Keep the old literal supports, endpoints and fixed-T normalization."""
    from math import log2

    output = []
    rows = load('integer_direction_witnesses')
    for label, n in [('ternary27', 27), ('L4901_k1', 3),
                     ('L4901_k2', 3), ('L4902', 3)]:
        formal = label.startswith('L49')
        old = max((r for r in rows if r['label'] == label),
                  key=lambda r: max(F(w['quality']) for w in r['witnesses']))
        w = max(old['witnesses'], key=lambda w: F(w['quality']))
        tape = (sum((stage(j, label) for j in range(6)), []) if formal
                else orbit_tape(n, 500, 3, 1)[0])
        dat = data(n, 3, 1, tape, not formal)
        columns = set(old['columns'])
        ends = [t for t in range(2, len(tape)) if tape[t-2:t+1] == [1,1,0]
                and t-2 in columns and t-1 in columns
                and t-1 <= w['guaranteed_precision']]
        check(len(ends) >= 2, 'comparison circuits available')
        t, s = ends[-2:]
        new = lift(n, 3, 1, tape, dat, t, s, w['primitive'], not formal)
        check(set(new['coefficient_dict']) <= columns, 'same original support')
        anchor = new['coefficient_dict'].get(old['T'], 0)
        check(anchor != 1, 'relaxed original first coefficient')
        price = 2**old['T'] * F(new['normalized_price'])
        literal = price * 2**old['S']
        check(literal.denominator == 1, 'literal integer price')
        gap = old['L'] - (s+1)
        check(gap >= 0 and old['L']-v2(new['full_content']*2**gap) == new['M'],
              'same-endpoint embedding')
        item = dict(label=label, T=old['T'], S=old['S'], L=old['L'],
                    old_precision=w['guaranteed_precision'], new_precision=new['M'],
                    old_quality=w['quality'], new_quality=new['quality'],
                    same_primitive=w['primitive'], original_first_coefficient=anchor,
                    new_original_price=int(literal), old_original_price=w['price'],
                    new_normalized_price=str(price), old_normalized_price=w['normalized_price'],
                    log2_new_price=log2(price), log2_old_price=log2(F(w['normalized_price'])),
                    coefficients=new['coefficient_dict'])
        if label == 'L4902':
            extra = lift(n, 3, 1, tape, dat, 350, 381, w['primitive'], False)
            check(extra['M'] == w['guaranteed_precision'], 'additional-support precision')
            item['additional_support'] = extra
            item['additional_log2_fixed_T_price'] = log2(F(extra['normalized_price'])) + old['T']
        output.append(item)
    return output
