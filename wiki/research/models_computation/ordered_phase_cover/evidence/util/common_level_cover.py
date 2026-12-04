"""Exact common-level covers using both native radices and complete closure.

No proper prime factor replaces D.  A node retains one partial lift set and
one ordinary integer h.  Its unresolved coefficients have an exact common
2,3-divisor; the congruence and the real interval constrain that same h.
"""
import json
import math
import time
from fractions import Fraction as F
from pathlib import Path

from .band_language import EVIDENCE, numerators, req
from .residue_lifts import word

HERE = Path(__file__).resolve().parent.parent / 'output'


def band_data(r, A, c=1):
    req(r < A < 2*r and math.gcd(r, A) == 1, 'coprime binary mechanical cell')
    D = (1 << A)-3**r
    req(c in (-1, 1) and c*D > 0, 'positive native unit profile')
    T = []
    power = 3**(r-1)
    for j in range(r):
        T.append(power << (j*A//r))
        power //= 3
    indices = [j for j in range(1, r) if 0 < j*A % r < A-r]
    co = [T[j]//2 for j in indices]
    req(all(T[j] % 2 == 0 for j in indices), 'integer level increments')
    ps = [j*A//r-1 for j in indices]
    qs = [r-1-j for j in indices]
    req(all(c == (1 << p)*3**q for c,p,q in zip(co,ps,qs)), 'exact native-radix coefficients')
    return D, sum(T), indices, co, ps, qs


def completion(h, D, C, ids, co, ps, qs, fixed, m=3):
    """Distinct native-radix valuations uniquely recover remaining bits."""
    target = C-D*h-sum(co[i]*v for i,v in fixed.items())
    bits = dict(fixed)
    for i in range(len(ids)-1, -1, -1):
        if i in bits:
            continue
        # co[i] = m**q times a unit modulo m. No other unresolved term
        # has this valuation, since variables are processed right to left.
        div = m**qs[i]
        if target % div:
            return None, dict(kind='missing_native_radix_digit', index=ids[i])
        bit = (target//div)*pow(pow(2,ps[i],m), -1, m) % m
        if bit > 1:
            return None, dict(kind='forbidden_native_radix_digit', index=ids[i])
        bits[i] = bit
        target -= co[i]*bit
    if target:
        return None, dict(kind='nonzero_full_conductor_remainder', sign=(target > 0)-(target < 0))
    return bits, None


def run(r, A, policy='both', node_cap=1000000, c=1, m=3, base_word=None):
    started = time.monotonic()
    if base_word is None:
        req(m == 3, 'mechanical band family uses multiplier three')
        native_D, C, ids, co, ps, qs = band_data(r, A, c)
        family = 'band'
    else:
        base_word = list(base_word)
        req(len(base_word) == r and sum(base_word) == A, 'complete source word retained')
        native_D, original_C = numerators(base_word,m)
        C = original_C[0]
        req(c*native_D > 0, 'positive native source profile')
        prefix = [0]
        for a in base_word:
            prefix.append(prefix[-1]+a)
        ids = [j for j in range(1,r) if base_word[j-1] >= 2]
        ps = [prefix[j]-1 for j in ids]
        qs = [r-1-j for j in ids]
        co = [(1 << p)*m**q for p,q in zip(ps,qs)]
        family = 'one_level_perturbations'
    D = c*native_D
    n = len(ids)
    # The removal order is independent of values of the shared bits. All
    # unassigned variables remain a consecutive interval in time order.
    left, right = 0, n-1
    order, moduli, unresolved_sums = [], [], []
    total = sum(co)
    while left <= right:
        g = (1 << ps[left])*m**qs[right]
        req(g == math.gcd(co[left],co[right]), 'full common coefficient divisor')
        moduli.append(g)
        unresolved_sums.append(total)
        if left == right:
            pick = left
        elif policy == 'left':
            pick = left
        elif policy == 'right':
            pick = right
        else:
            # Alternate the two ends, so both radices remain active.
            pick = left if len(order) % 2 == 0 else right
        order.append(pick)
        total -= co[pick]
        if pick == left:
            left += 1
        else:
            right -= 1
    lo0, hi0 = max(3, -(-(C-sum(co))//D)), C//D
    counts = dict(nodes=0, residue_empty=0, interval_empty=0, singleton=0,
                  completed=0, max_depth=0)
    conflicts, cycles, unresolved = {}, [], []
    stack = [(0, 0, lo0, hi0, ())]
    inverse = {}
    while stack:
        depth, S, lo, hi, values = stack.pop()
        counts['nodes'] += 1
        counts['max_depth'] = max(counts['max_depth'], depth)
        if counts['nodes'] > node_cap:
            unresolved.append(dict(depth=depth, lo=lo, hi=hi, cause='node_cap'))
            unresolved.extend(dict(depth=x[0],lo=x[2],hi=x[3],cause='node_cap') for x in stack)
            break
        tail = unresolved_sums[depth] if depth < n else 0
        lo = max(lo, -(-(C-S-tail)//D))
        hi = min(hi, (C-S)//D)
        if lo > hi:
            counts['interval_empty'] += 1
            continue
        if depth == n:
            candidates = [lo] if lo == hi and D*lo == C-S and lo % 2 else []
        else:
            g = moduli[depth]
            if depth not in inverse:
                inverse[depth] = pow(D, -1, g) if g > 1 else 0
            res = ((C-S)*inverse[depth]) % g
            if g % 2:
                res += g*(1-res % 2)
                g *= 2
            elif res % 2 == 0:
                counts['residue_empty'] += 1
                continue
            first = lo+(res-lo) % g
            last = hi-(hi-res) % g
            if first > last:
                counts['residue_empty'] += 1
                continue
            if first == last:
                counts['singleton'] += 1
                candidates = [first]
            else:
                pick = order[depth]
                stack.append((depth+1, S+co[pick], first, last, values+(1,)))
                stack.append((depth+1, S, first, last, values+(0,)))
                continue
        for h in candidates:
            fixed = dict(zip(order[:depth], values))
            bits, conflict = completion(h, D, C, ids, co, ps, qs, fixed,m)
            if bits is None:
                conflicts[conflict['kind']] = conflicts.get(conflict['kind'], 0)+1
                continue
            counts['completed'] += 1
            selected = [ids[i] for i,v in bits.items() if v]
            J = [j*A % r for j in selected]
            if base_word is None:
                w = word(r, A, J)
            else:
                w = [a+int(j in selected)-int((j+1) % r in selected)
                     for j,a in enumerate(base_word)]
            req(min(w) >= 1, 'all common choices preserve positive native letters')
            dd, cc = numerators(w,m)
            req(dd == native_D and cc[0] == D*h, 'full original conductor closure')
            req(all(v % D == 0 and (v//D) % 2 for v in cc), 'all original phases odd integers')
            phases = [v//D for v in cc]
            req(all((m*phases[i]+c) == (1 << a)*phases[(i+1) % r]
                    for i,a in enumerate(w)), 'every native unit equation')
            cycles.append(dict(J=J if base_word is None else None,
                               selected_times=selected,word=w,h=h,phases=phases,D=str(native_D)))
    return dict(r=r,A=A,c=c,m=m,family=family,policy=policy,variables=n,lo=lo0,hi=hi0,
                counts=counts,conflicts=conflicts,cycles=cycles,unresolved=unresolved,
                seconds=time.monotonic()-started)


def closure_audit(w, m=3, c=1):
    w = list(w)
    D, C = numerators(w, m)
    X = [F(c*v,D) for v in C]
    req(min(X) > 0, 'positive original profile')
    rotation = min(range(len(w)), key=X.__getitem__)
    w = w[rotation:]+w[:rotation]
    D1, C = numerators(w, m)
    req(D1 == D, 'phase change retains complete conductor')
    X = [F(c*v,D) for v in C]
    req(X[0] == min(X), 'positive profile anchored at actual minimum')
    # Exact normalization, retaining rational phases without integer floors.
    h = X[0]
    ks = []
    for x in X:
        k = 0
        while x >= (2 << k)*h:
            k += 1
        ks.append(k)
    b = [a+ks[(j+1) % len(w)]-ks[j] for j,a in enumerate(w)]
    P = 0
    C0 = 0
    for j in range(len(w)):
        req(P-ks[j] >= 0, 'actual integer native prefix exponent')
        C0 += m**(len(w)-1-j)*(1 << (P-ks[j]))
        P += b[j]
    req(P == sum(w) and C0 == C[0], 'complete level-polynomial numerator identity')
    den = abs(D)//math.gcd(abs(D),C0)
    return dict(r=len(w),m=m,c=c,rotation=rotation,word=w,levels=ks,effective=b,D=str(D),
                C=[str(v) for v in C],denominator=str(den),integral=den == 1,
                h=str(h),M=str(max(X)))


def first_tests():
    out = {'covers': [], 'controls': [], 'witnesses': {}, 'native_covers': [], 'wide_covers': {}}
    for r,A in [(3,5),(5,8),(8,13),(17,27),(29,46),(41,65),(306,485)]:
        for policy in ('left','right','both'):
            z = run(r,A,policy)
            req(not z['cycles'] and not z['unresolved'], 'complete finite common-level cover empty')
            out['covers'].append(z)
    z = run(2,3,c=-1)
    req([x['phases'] for x in z['cycles']] == [[5,7]], 'same exact cover preserves minus-sign cycle')
    out['minus_cover'] = z
    for w,m,c in [([2],3,1),([1,2],3,-1),([1,1,1,2,1,1,4],3,-1),
                  ([1,1,5],5,1),([1,3,3],5,1)]:
        z = closure_audit(w,m,c)
        req(z['integral'], 'native ordinary control retained')
        out['controls'].append(z)
        if len(w) > 1:
            cover = run(len(w),sum(w),c=c,m=m,base_word=w)
            req(any(x['word'] == w for x in cover['cycles']), 'common-level cover retains native control')
            req(not cover['unresolved'], 'native family fully checked')
            out['native_covers'].append(cover)
    for name,w in [('19/5',[1,1,3]),('5/7',[1,3])] + [
        (name,json.load((EVIDENCE/'assets'/f'{name}.json').open())['word'])
        for name in ('wide_word','prime_word')]:
        z = closure_audit(w)
        req(not z['integral'], 'proper rational witness remains distinct')
        out['witnesses'][name] = z
        if name in ('wide_word','prime_word'):
            r,A = z['r'],sum(z['word'])
            req(z['effective'] == [(j+1)*A//r-j*A//r for j in range(r)],
                'actual minimum rotation has the stated mechanical effective word')
            req(math.gcd(abs(int(z['D'])),int(z['C'][0])) == (1 if name == 'wide_word' else 929),
                'complete original source gcd retained')
            req(max(z['levels']) == (22 if name == 'wide_word' else 17),
                'all larger source levels retained')
            cover = run(z['r'],sum(z['word']),base_word=z['word'])
            req(not cover['cycles'] and not cover['unresolved'], 'wide common-level family fully excluded')
            out['wide_covers'][name] = cover

    return out
