"""Whole-stage repair of the local two-place test, at exact finite scope."""
from __future__ import annotations

from bisect import bisect_left
from fractions import Fraction
from math import gcd, log2

from .hankel import local_form, need, stage, v2
from .words import affine, square_word


def canonical_period_test(m, multiplier=3, offset=1):
    j = m*m
    before = [e for k in range(j) for e in stage(k, "L4902")]
    word = stage(j, "L4902")
    D, R = m+8, 2*m+1
    A0, B0, mod0 = affine(before, multiplier, offset)
    p, c, q = affine(word, multiplier, offset)
    ell, odd = len(word), sum(word)
    need(q == 1 << ell and p > q, "expanding whole stage")
    # The plateau lasts R complete identical stages. Its next stage starts
    # with one more odd bit, hence first disagreement is at R*ell+D.
    tail = [e for k in range(j, (m+1)**2+1) for e in stage(k, "L4902")]
    first_difference = next(i for i, e in enumerate(tail) if e != word[i % ell])
    need(first_difference == R*ell+D, "exact whole-stage mismatch")
    t, M = len(before), len(before)+first_difference
    whole = before + tail[:first_difference+1]
    Aw, Bw, qw = affine(whole, multiplier, offset)
    seed = (-Bw*pow(Aw, -1, qw)) % qw
    A, B = (p-q)*A0, (p-q)*B0+mod0*c
    need(v2(A*seed+B) == M, "raw whole-stage source form exact valuation")
    g = gcd(A, B)
    aa, bb = A//g, B//g
    need(v2(aa*seed+bb) == M, "odd primitive content preserves precision")
    if m >= 1:
        times = [i for i,e in enumerate(tail) if e]
        form = local_form(times, 0, 2, odd, multiplier, offset)
        need(form[0]*c == form[1]*(p-q), "strided Hankel is whole-period closure")
    raw = M-log2(abs(A)+abs(B))
    primitive = M-log2(abs(aa)+abs(bb))
    if multiplier == 3:
        need(abs(A)+abs(B) < 1 << (M-(7*m*m+143*m-6)),
             "explicit all-m lower estimate, exact integer comparison")
    return dict(multiplier=multiplier, offset=offset,
                m=m, j=j, D=D, repeats=R, period_length=ell, period_odd=odd,
                t=t, M=M, raw_surplus=raw, primitive_surplus=primitive,
                log2_prefix_multiplier=log2(A0)-t,
                content_bits=log2(g), lower_bound=7*m*m+143*m-6)


def sums(terms, modulus):
    rows = [(0, 0)]
    for j,t in enumerate(terms):
        rows += [((x+t) % modulus, w | (1 << j)) for x,w in rows]
    return rows


def two_choice_minimum(m):
    D, R = m+8, 2*m+1
    word0, word1 = square_word(D, True), square_word(D, False)
    p, c, q = affine(word0)
    p1,c1,q1 = affine(word1)
    need((p,q) == (p1,q1), "two macro branches have common multiplier")
    mod = q**R
    inv = pow(p, -1, mod)
    base = 0
    terms = []
    for j in range(R):
        factor = q**j * pow(inv,j+1,mod)
        base = (base-c*factor) % mod
        terms.append((-(c1-c)*factor) % mod)
    split = R//2
    left = [((x+base) % mod,w) for x,w in sums(terms[:split],mod)]
    right = sorted(sums(terms[split:],mod))
    keys = [x for x,w in right]
    best = None
    for x,w in left:
        k = bisect_left(keys,mod-x)
        candidates = [0] + ([k] if k<len(right) else [])
        for k in candidates:
            value = (x+right[k][0]) % mod
            if best is None or value < best[0]:
                best = value, w | (right[k][1] << split)
    n,w = best
    x = n
    for j in range(R):
        branch = word1 if (w >> j)&1 else word0
        for bit in branch:
            need((x&1) == bit, "least positive source replays the entire plateau")
            x = (3*x+1)//2 if bit else x//2
    need(n > 0, "positive minimum")
    if R <= 9:
        values=[]
        for w0 in range(1 << R):
            value = (base+sum(terms[j] for j in range(R) if (w0>>j)&1)) % mod
            values.append(value)
        need(n == min(values), "independent exhaustive small minimum")
    # A complete literal history of this one finite realizer is calibration;
    # it does not turn the sequence of minima into one fixed source.
    post = x
    for extra in range(100000):
        if post == 1:
            break
        post = (3*post+1)//2 if post&1 else post//2
    else:
        extra = None
    need(extra is not None, "selected fixed least realizer reaches one within the declared cap")
    return dict(m=m,D=D,repeats=R,period_length=len(word0),choices=1 << R,
                log2_minimum=log2(n),log2_prefix_cap=7*m*m,
                excess_over_prefix_cap=log2(n)-7*m*m,
                choice_word="".join(str((w>>j)&1) for j in range(R)),
                tail_steps_to_one=extra,minimum=str(n))


def run():
    result = dict(period=[canonical_period_test(m) for m in (1,2,3,4,6,8,12)],
                  two_choice=[two_choice_minimum(m) for m in (1,2,3,4,6,8,12)],
                  controls=[canonical_period_test(m,p,b)
                            for p,b in ((3,-1),(5,1)) for m in (1,4,8,12)])
    # A genuine signed cycle has zero closure form, not an exclusion witness.
    for n in (5,17):
        x=n; word=[]
        for _ in range(100):
            bit=x&1;word.append(bit)
            x=(3*x-1)//2 if bit else x//2
            if x==n:
                break
        else:
            raise ArithmeticError("signed cycle replay did not close")
        p,c,q=affine(word,3,-1)
        need((p-q)*n+c == 0, "signed cycle closure survives")
    # Dropping nonzero Lambda from grand-orbit synchronization is invalid.
    x,y,s=5,7,0
    for j in range(20):
        need(x != y, "same-clock signed histories never synchronize")
        q=(y << -s)-x if s < 0 else Fraction(y,1 << s)-x
        need(q == (2 if j%2==0 else 3), "signed bounded carry cycle")
        a,e=v2(3*x-1),v2(3*y-1)
        x,y=(3*x-1)>>a,(3*y-1)>>e
        s += a-e
    return result
