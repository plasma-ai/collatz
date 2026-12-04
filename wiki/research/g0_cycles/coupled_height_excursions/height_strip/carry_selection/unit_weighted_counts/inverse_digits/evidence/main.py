"""Check unit inverse digits, exact local failures and complete weighted cells.

The default checks all retained witnesses and finite controls. --quick omits
only the bounded collection and the period-400 forcing-seven census. Neither
mode supplies a nonzero half-target identity for a hypothetical unit source.
"""

import json
from fractions import Fraction
from math import gcd, isqrt
from pathlib import Path

from tools import evidence_parser
from util.characters import weight
from util.digits import digit_check, general_inverse, weighted_cell, witness
from util.exact import (
    CHECKER, bound, cycles, fixed_cell, inspect, path, require, rho, step,
)


def local_witnesses(inputs):
    require(digit_check() == 5604, 'complete coding word/map domain')
    rows = []
    for x, y, t, a, X, Y, delta in inputs['pairs']:
        row = witness(x, y, t, a)
        require(3**t < 2**a < 4**t, 'strict source slope')
        require((row['X'], row['Y'], row['delta']) == (X, Y, delta),
                'explicit ordinary endpoints and nonzero closing defect')
        require(row['k'] == row['l'] == 0 and row['all_noadd'],
                'zero half quotients and inverse additions')
        rows.append(row)
    expand, contract, order, interact = rows
    require([expand['e'], expand['f']] == inputs['expansion_words'],
            'exact expansion itineraries')
    require(expand['expansion'] and contract['contraction'], 'both gap directions')
    require(expand['all_positional_multisets_preserved'], 'every positional pair preserved')
    require(expand['pair_carries_input'] == expand['pair_carries_output'] == [0,0,0,1,1],
            'identical ternary addition carries')
    require(order['trit_order_input'][1:] == (0,0,2)
            and order['trit_order_output'][1:] == (0,2,0), 'unit low-trit order reverses')
    require(list(expand['potential_changes'].values()) == [8,4,8,888],
            'positive interaction changes')
    require(list(interact['potential_changes'].values()) == [-24,-10,-2,-81216],
            'negative interaction changes')
    switched = [path(x,17,1) for x in (433,593)]
    require([(v[-1],sum(w)) for v,w in switched] == [(1,40),(577,27)],
            'trit swap exits the word and seam domain')
    B, targets = fixed_cell(17,27,1)
    require(B == 146 and not targets, 'complete empty half cell of the expansion witness')
    print('coding and four ordinary unit witnesses checked; half cell (17,27) empty')


def weighted_controls(inputs):
    for t,a,d,n,raw,norm in inputs['weighted_cells']:
        row = weighted_cell(t,a,d)
        require((row['full_count'],row['half_count'],row['fixed_count'],
                 row['raw_weighted_count'],row['normalized_weighted_count'])
                == (n,0,0,raw,norm), 'complete raw and recoded weighted cells')
        require(all(r['raw_energy'] % 2 == 0 for r in row['rows']), 'even energy')
        unit = weighted_cell(t,a,1)
        require(unit['full_count'] == unit['half_count'] == unit['raw_weighted_count'] == 0,
                'empty complete unit controls, without a universal inference')
        for vals,w in fixed_cell(2*t,2*a,d)[1]:
            require(weight(vals,w,d)['reciprocal_twist'] == 1, 'character twist collapses')
        print(f'cell {(t,a,d)}: full={n}, raw weight={raw}, half=0')
    # Nonempty fixed locus, outside the strict-slope primitive source class.
    fixed = weighted_cell(2,4,1)
    require((fixed['full_count'],fixed['half_count'],fixed['fixed_count'],
             fixed['raw_weighted_count']) == (1,1,1,0), 'fixed word has zero digit energy')
    for m,d,x,n,K in inputs['native']:
        root, vals, word = x, [], []
        for _ in range(n):
            vals.append(x)
            z = m*x+d
            b = (z & -z).bit_length()-1
            x = z >> b
            word.append(b)
        require(x == root and len(set(vals)) == n and sum(word) == K, 'native primitive cycle')
        require(n % 2 or K % 2, 'native primitive totals outside even-even')
        for i in range(n):
            r,R,digits = general_inverse(word[i:]+word[:i],m,d)
            require(r == R == vals[i] and not any(z['wrap'] for z in digits),
                    'native unit digit transport')


def pinned_controls(inputs):
    for d,t,a,x,n,wraps,least_bound in inputs['controls'] + inputs['larger_controls']:
        _,full = fixed_cell(2*t,2*a,d)
        require(sum(len(w) for _,w in full) == n, 'complete full rooted count')
        require(not fixed_cell(t,a,d)[1] and not fixed_cell(t,a,1)[1],
                'complete empty changed-forcing and unit half cells')
        matches = [(v,w) for v,w in full if v[0] == x]
        require(len(matches) == 1, 'specified coprime control exists uniquely')
        vals,w = matches[0]
        row = inspect(vals,w,d)
        require(len(w) == 2*t and gcd(x,d) == 1 and 3**t < 2**a < 4**t,
                'primitive coprime strict-slope control')
        require(row['abs_height_nonconstant'] and row['bound_all'] and row['zero_half'],
                'nonconstant absolute height, endpoint bounds and zero half quotients')
        require(row['inverse_additions'] == wraps and wraps > 0,
                'inverse additions do not vanish')
        require(row['gcdD'] == 1 or row['gcdM'] == 1, 'one full normalized conductor')
        B = max(bound(k,(3**k).bit_length(),d) for k in range(1,2*t))
        require(B == least_bound and not cycles(d,2*t-1,B,True),
                'certified leastness among coprime cycles')
        if d in (49,67,149,191,245):
            shorter = [(v,w) for v,w in cycles(d,2*t-1,B)
                       if not (len(w) == 1 and v[0] == d)]
            require(bool(shorter) == (d in (49,245)), 'ordinary versus coprime leastness')
        if d == 67:
            require((row['gcdD'],row['gcdM']) == (1,67), 'full D but shortened M')
        if d == 191:
            require((row['gcdD'],row['gcdM']) == (191,1), 'shortened D but full M')
    print('ten pinned controls, quotient identities, inverse additions and leastness checked')


def denominator_and_size(inputs):
    for d,t,a,p in inputs['denominators']:
        D = 2**a-3**t
        require(p > 1 and all(p % q for q in range(2,isqrt(p)+1)), 'prime denominator')
        require(D % p == 0 and not fixed_cell(t,a,1)[1], 'divisor and absence of denominator one')
        if p == D:
            w = [1]*(t-1)+[a-t+1]
            require(rho(w) % D != 0, 'prime denominator is attained by a legal word')
        else:
            require(all(D % q for q in range(2,p)) and bool(fixed_cell(t,a,p)[1]),
                    'least prime divisor is attained')
    w,vals = inputs['size_word'],inputs['size_values']
    d,t,a = 1753,6,10
    U,G = [],[]
    for i in range(12):
        require(3*vals[i]+d == 2**w[i]*vals[(i+1)%12], 'exact rational control transition')
        h = sum((w+w)[i:i+t])-a
        left,right = 2**max(-h,0)*vals[i],2**max(h,0)*vals[(i+t)%12]
        s,u = Fraction(left+right,d),Fraction(left-right,d)
        require(s.denominator == 1, 'ordinary sum in the size control')
        U.append(u)
        G.append((2**a+3**t)*u)
    require(Fraction(min(vals),d) == Fraction(2599,1753)
            and min(map(abs,U)) == Fraction(2355,1753)
            and min(map(abs,G)) == 2355, 'exact size minima')
    require(not fixed_cell(t,a,1)[1], 'empty unit half cell of the size control')


def finite_extensions():
    rows = []
    for d in range(1,1002,2):
        if d % 3 == 0:
            continue
        for vals,w in cycles(d,80,4000,True):
            n,K = len(w),sum(w)
            if n % 2 or K % 2:
                continue
            t,a = n//2,K//2
            H = [sum((w+w)[i:i+t])-a for i in range(n)]
            if len(set(map(abs,H))) <= 1 or not 3**t < 2**a < 4**t:
                continue
            A,T = 3**t,2**a
            bounded = zero = digits = True
            for i,h in enumerate(H):
                if h < 0:
                    continue
                e,f = (w+w)[i:i+t],(w+w)[i+t:i+2*t]
                q,P,Q = 2**h,2**(a+h),2**(a-h)
                x,y = vals[i],vals[(i+t)%n]
                k,l = x//(2*P),y//(2*Q)
                r,s = x%(2*P),y%(2*Q)
                R,V = (A*r+d*rho(e))//P,(A*s+d*rho(f))//Q
                j = l-q*k
                require(R-s == 2*(T-A)*k+2*Q*j and V-r == 2*(T-A)*q*k-2*A*j,
                        'pinned quotient equations across the bounded collection')
                good = 0 < R < 2*A and 0 < V < 2*A
                require(not good or 0 <= j < q, 'endpoint bound implies digit range')
                bounded &= good
                zero &= k == l == 0
                digits &= 0 <= j < q
            rows.append((bounded,digits,bounded and zero,d == 1 or (d == 7 and 2 not in w)))
    require((len(rows),*[sum(r[i] for r in rows) for i in range(4)]) == (205,143,161,142,0),
            'exact declared bounded collection, absolute-height filter')
    N = 400
    B = max(bound(n,(3**n).bit_length(),7) for n in range(1,N+1))
    found = []
    for root in range(1,B+1,2):
        if gcd(root,7) > 1:
            continue
        x,w = root,[]
        for _ in range(N):
            x,b = step(x,7)
            if b == 2 or x < root:
                break
            w.append(b)
            if x == root:
                found.append((root,len(w),sum(w),w))
                break
    require(B == 698465 and found == [(5,2,4,[1,3])], 'certified no-two range through period 400')
    print('bounded collection and certified forcing-seven range checked')


def main():
    args = evidence_parser(__doc__).parse_args()
    inputs = json.loads((Path(__file__).parent/'assets/inputs.json').read_text())
    local_witnesses(inputs)
    weighted_controls(inputs)
    pinned_controls(inputs)
    denominator_and_size(inputs)
    if args.quick:
        print('QUICK: bounded collection and period-400 no-two census omitted.')
    else:
        finite_extensions()
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
