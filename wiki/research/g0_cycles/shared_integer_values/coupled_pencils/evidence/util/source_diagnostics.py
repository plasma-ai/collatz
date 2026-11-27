"""Exact source tests plus explicitly exploratory real-profile diagnostics.

Outputs are disposable files under evidence/output/.
The finite positive-word domain is specified in the evidence contract; no uniform conclusion is made.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import gcd, prod, sin, pi
from pathlib import Path
import json
import sys

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "output"
OUT.mkdir(exist_ok=True)
sys.path.insert(0, str(HERE))
from lane_carries import A
numerators = A.numerators
normalize = A.normalize
forced_source = A.forced_source
source = A.ALGEBRA.source
prefixes = A.ALGEBRA.prefixes


def require(condition, message):
    if not condition:
        raise ArithmeticError(message)


def egcd(a, b):
    if not b:
        return a, 1, 0
    d, x, y = egcd(b, a % b)
    return d, y, x - a // b * y


def words(kmax):
    for k in range(3, kmax + 1):
        e0 = (3**k).bit_length()
        for total in (e0, e0 + 1):
            for cuts in combinations(range(1, total), k-1):
                pos = (0,) + cuts + (total,)
                w = tuple(pos[i+1] - pos[i] for i in range(k))
                if any(w[i:]+w[:i] <= w for i in range(1,k)):
                    continue
                d, ns = numerators(w)
                if min(ns) >= 3*d:
                    yield w, d, ns


def detector(w, d, ns):
    """Complete prefix collision test; differing sums in one bucket detect."""
    k = len(w)
    cut = ns.index(min(ns))
    w, ns = w[cut:]+w[:cut], ns[cut:]+ns[:cut]
    g = gcd(d, ns[0])
    q, zs = d//g, [n//g for n in ns]
    rr = next((r for r in range(1,k+1) if 4**r*q > 4*(zs[0]+q)*3**r), None)
    if rr is None:
        return dict(eligible=False)
    s = prefixes(w)
    H = sum(3**j * 2**(s[rr-1]-s[j]) for j in range(rr))
    modulus = 2**(rr-1)
    require(sum(zs[:rr]) < modulus*q, 'prefix sum bound')
    sums = [0]
    residues = {0:(0,0)}
    zero = False
    witness = None
    for j, z in enumerate(zs[:rr]):
        new = [v+z for v in sums]
        for index, value in enumerate(new):
            mask = index + len(sums)
            residue = value % modulus
            if residue in residues:
                old, oldmask = residues[residue]
                if old != value:
                    diff = value-old
                    require(diff % modulus == 0 and 0 < abs(diff) < modulus*q,
                            'nonzero dyadic detector')
                    witness = dict(c=[((mask>>i)&1)-((oldmask>>i)&1) for i in range(rr)],
                                   numerator=diff, denominator=q, modulus=modulus)
                    break
                zero = True
            else:
                residues[residue] = value, mask
        if witness is not None:
            break
        sums += new
    if q > H:
        require(witness is not None, 'L2187 large-denominator branch')
    return dict(eligible=True, r=rr, q=q, H=H, large=q>H, zero_seen=zero,
                detector=witness is not None, witness=witness, word=list(w))


def balanced(w, d, ns):
    """Construct and check the bounded balanced form, not just its value."""
    if 1 not in w or 2 not in w:
        return None
    cut = w.index(1)
    w, ns = w[cut:]+w[:cut], ns[cut:]+ns[:cut]
    k, j = len(w), w.index(2)
    g, p = gcd(d,ns[0]), ns[1]-ns[0]
    gg, a, b = egcd(p,2*d)
    require(gg == 2*g, 'balanced Bezout gcd')
    rows = []
    for t, e in enumerate(w):
        row = [0]*k
        row[t] += 3
        row[(t+1)%k] -= 2**e
        rows.append(row)
    c = [-b*(rows[0][i]+rows[j][i]) for i in range(k)]
    c[0] -= a
    c[1] += a
    s = prefixes(w)
    classes = {}
    betas = {}
    for t in range(k):
        if t in (0,j):
            continue
        betas[t] = F(b*2**s[t]*3**(k-t-1),p)
        classes.setdefault(w[t],[]).append(t)
    rounds = {t:v.numerator//v.denominator for t,v in betas.items()}
    for ids in classes.values():
        fracsum = sum((betas[t]-rounds[t] for t in ids),F(0))
        count = (fracsum + F(1,2)).numerator // (fracsum + F(1,2)).denominator
        choices = [t for t in ids if betas[t] != rounds[t]]
        require(0 <= count <= len(choices), 'class rounding')
        for t in choices[:count]:
            rounds[t] += 1
    for t, rt in rounds.items():
        aa, bb = 2-2**(w[t]-1), 2**(w[t]-1)-1
        for i in range(k):
            c[i] -= rt*(rows[t][i]-aa*rows[0][i]-bb*rows[j][i])
    require(sum(c)==0 and sum(ci*ni for ci,ni in zip(c,ns))==2*g,
            'bounded balanced exact value')
    require(max(map(abs,c)) <= 6*2**max(w), 'bounded balanced coefficients')
    return dict(word=list(w), c=c, q=d//g, value=str(F(2*g,d)),
                maximum_coefficient=max(map(abs,c)))


def profile(w, d, ns):
    """Floating diagnostics only; exact rational rechecks are a separate leg."""
    k = len(w)
    beta = 2**(sum(w)/k)
    s = prefixes(w)
    b = [2**s[i]/beta**i for i in range(k)]
    m = sum(b)/(k*(beta-3))
    v = [m/z for z in b]
    y = [n/d for n in ns]
    err = max(abs(a-z) for a,z in zip(y,v))
    # A genuinely a-priori Green-kernel radius: depends only on b and beta.
    h = [beta**(k-1-j)*3**j/d for j in range(k)]
    rad = (max(b)-min(b))/(2*min(b))*sum(abs(hh-1/(k*(beta-3))) for hh in h)
    require(err <= rad + 1e-7, 'Green radius')
    allowed = []
    for z in v:
        lo = int((z-rad-1)//2)-1
        allowed.append([2*t+1 for t in range(lo,lo+6+int(rad))
                        if abs(2*t+1-z) <= rad+1e-8])
    empty = any(not a for a in allowed)
    unique = all(len(a)==1 for a in allowed)
    repeated = unique and len({a[0] for a in allowed}) < k
    row_fail = unique and any(2**w[i]*allowed[(i+1)%k][0]-3*allowed[i][0] != 1
                             for i in range(k))
    return dict(error=err, radius=rad, empty=empty, repeated=repeated,
                unique=unique, row_fail=row_fail,
                excluded=empty or repeated or row_fail, allowed=allowed)


def audit():
    # Upper cofactor is not integral even on a physical integer source.
    w=(1,2,2)
    wn, eps, f=normalize(list(w))
    d, n, xx=forced_source([5*a for a in f],eps)
    require(all(x.denominator==1 for x in xx) and (xx[0]/3).denominator==3,
            'unscaled upper cofactor counterexample')
    # Literal return keeps a dyadic multiple, not the unscaled numerator.
    old=(2,5,1,1,1,1,1,1)
    new=(2,1,2,1,2,1,2,2)
    d, nn=numerators(old)
    dd, nt=numerators(new)
    require(d==dd and 4*nt[0]==nn[0]-13*d, 'scaled return residue')
    require(nt[0]%d != nn[0]%d, 'unscaled return residue fails')
    return dict(upper=dict(word=w,force=5,x0=str(xx[0]),top=str(xx[0]/3)),
                return_example=dict(word=old,target=new,D=d,N=nn[0],Nprime=nt[0],u0=13,
                                    multiplier=4,Nmod=nn[0]%d,Nprimemod=nt[0]%d))


def main(kmax):
    stats=Counter()
    examples={}
    profiles=[]
    for w,d,ns in words(kmax):
        stats['words']+=1
        det=detector(w,d,ns)
        if det['eligible']:
            for key in ('eligible','large','zero_seen','detector'):
                stats['prefix_'+key]+=det[key]
            if det['detector'] and 'detector' not in examples:
                examples['detector']=det
            if not det['detector'] and 'prefix_no_detector' not in examples:
                examples['prefix_no_detector']=det
        cut=balanced(w,d,ns)
        if cut:
            stats['balanced_constructed']+=1
            stats['balanced_value_subunit']+=cut['q']>2
            if 'balanced' not in examples:
                examples['balanced']=cut
        pr=profile(w,d,ns)
        for key in ('empty','unique','repeated','row_fail','excluded'):
            stats['profile_'+key]+=pr[key]
        stats['actual_error_below_half']+=pr['error']<0.5
        stats['green_radius_below_half']+=pr['radius']<0.5
        stats['green_radius_below_one']+=pr['radius']<1
        if pr['excluded']:
            profiles.append(dict(word=w,D=d,**pr))
        if min(ns)>len(w)*3**(len(w)-1):
            stats['old_minimum_bound_false']+=1
            if 'minimum_bound_counterexample' not in examples:
                examples['minimum_bound_counterexample']=dict(word=w,D=d,minN=min(ns),
                                                            claimed_numerator=len(w)*3**(len(w)-1))
        # Necessary product inequality from distinct positive odd integers.
        a=F(min(ns),d)
        spacing_rhs=prod(F(3)+1/(a+2*j) for j in range(len(w)))
        if F(2**sum(w))>spacing_rhs:
            stats['odd_spacing_exclusion']+=1
            if 'odd_spacing' not in examples:
                examples['odd_spacing']=dict(word=w,minimum=str(a),Q=2**sum(w),rhs=str(spacing_rhs))
    output=dict(stats=stats,examples=examples,audit=audit(),
                floating_profile_witnesses=profiles)
    (OUT/'source_diagnostics.json').write_text(json.dumps(output,indent=2)+'\n')
    print(json.dumps(dict(stats=stats,examples=examples,audit=output['audit']),indent=2),flush=True)

    return output


if __name__=='__main__':
    main(int(sys.argv[1]) if len(sys.argv)>1 else 13)
