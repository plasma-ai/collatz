"""Exact first tests for fixed-offset repairs; no cycle exclusion is asserted.

Checks quantifier controls, the native coast embedding, and the response of
one complete cycle to a block-intercept change with both endpoint phases.
All arithmetic is integral or Fraction. No radius census is performed.
"""
from .checks import require
from fractions import Fraction as F
from itertools import product
from math import gcd
from pathlib import Path
import json

K = 1551848006402113504948370330097145984603738386486617026684794267558205
A, B, C = 3**266, 2**422, K//5



def data(word, s0=422, r0=266):
    p, q, ss = 1, 1, 0
    for x in word:
        aa, bb = 3**(r0+x), 2**(s0+x)
        p, q, ss = aa*p, bb*q, aa*ss+bb*q
    return p, q, ss


def phases(word, c=C, s0=422, r0=266):
    p, q, ss = data(word, s0, r0)
    require(q > p, 'fixed-source control: q > p')
    z = F(c*ss, q-p)
    result = []
    for x in word:
        result.append(z)
        z = F(3**(r0+x), 2**(s0+x))*z+c
    require(z == result[0], 'fixed-source control: z == result[0]')
    return result


def residue(word, center, radius, c, s0, r0):
    future = [word[(center+j) % len(word)] for j in range(radius+1)]
    rr, ee = 2**(s0+future[-1]), s0+future[-1]+1
    for x in reversed(future[:-1]):
        rr = ((rr-c)*pow(3, -(r0+x), 2**ee) % 2**ee) << (s0+x)
        ee += s0+x
    m2 = 2**ee
    m3 = 3**r0
    r3 = c % m3
    for j in range(-radius, 0):
        x = word[(center+j) % len(word)]
        m3 *= 3**(r0+x)
        r3 = (c+3**(r0+x)*r3*pow(2, -(s0+x), m3)) % m3
    return rr+m2*((r3-rr)*pow(m2, -1, m3) % m3), m2*m3


def qstr(x):
    return str(x.numerator) if x.denominator == 1 else f'{x.numerator}/{x.denominator}'


def quantifier_controls():
    # An integer offset-5 toy cycle scaled UP to offset 7. Its word, height
    # ratios and same-context distance bounds scale. Canonical sources do not.
    w = (0, 1)
    low = phases(w, 5, 2, 1)
    high = phases(w, 7, 2, 1)
    require(low == [F(68), F(56)], 'fixed-source control: low == [F(68), F(56)]')
    rows = []
    for i in range(2):
        lo, mm = residue(w, i, 1, 5, 2, 1)
        hi, nn = residue(w, i, 1, 7, 2, 1)
        require(mm == nn and lo == low[i], 'fixed-source control: mm == nn and lo == low[i]')
        require(high[i] == F(7, 5)*low[i] and high[i] != hi, 'fixed-source control: high[i] == F(7, 5)*low[i] and high[i] != hi')
        rows.append(dict(phase=i, offset5_value=qstr(low[i]), offset5_source=lo,
                         offset7_value=qstr(high[i]), offset7_source=hi, modulus=mm))
    # Imprimitive words invalidate N == 0 mod m unless roots are removed.
    # This uses the actual slopes but a changed offset, explicitly.
    d = B-A
    require(phases((0, 0), d) == [F(B), F(B)], 'fixed-source control: phases((0, 0), d) == [F(B), F(B)]')
    count = sum((data(w)[1]-data(w)[0]) > 0 and
                (d*data(w)[2]) % (data(w)[1]-data(w)[0]) == 0
                for w in product((0, 1), repeat=2) if sum(w) == 0)
    require(count == 1 and count % 2 != 0, 'fixed-source control: count == 1 and count % 2 != 0')
    # A primitive ordinary AB control has two rotations but one minimum cut.
    p, q, ss = data((0, 1))
    require(gcd(q-p, ss) == 1, 'fixed-source control: gcd(q-p, ss) == 1')
    zz = phases((0, 1), q-p)
    require(all(z.denominator == 1 for z in zz) and zz[0] != zz[1], 'fixed-source control: all(z.denominator == 1 for z in zz) and zz[0] != zz[1]')
    cutoff = min(zz)
    require(sum(z <= cutoff for z in zz) == 1, 'fixed-source control: sum(z <= cutoff for z in zz) == 1')
    return dict(source_scaling=rows, imprimitive_count=count,
                minimum_cut=dict(changed_offset=str(q-p),
                                 cycle=[qstr(z) for z in zz],
                                 rotations=2, phases_at_minimum=1))


def v2(z):
    require(z != 0, 'fixed-source control: z != 0')
    z = abs(z)
    return (z & -z).bit_length()-1


def native_coast_checks():
    # H=s0-r0. An integer z-cycle at odd offset d embeds in ordinary 3x+d:
    # x=(2^H-1)z/2^H-d; a letter has r-1 exponents 1, then H+1.
    cases = [(5, 3, (0,)), (8, 5, (0,)), (422, 266, (0, 1)),
             (422, 266, (0, 0, 1, 1, 0, 1, 1))]
    report = []
    for s0, r0, w in cases:
        p, q, ss = data(w, s0, r0)
        d = (q-p)//gcd(q-p, ss)
        zz = phases(w, d, s0, r0)
        H, M = s0-r0, 2**(s0-r0)-1
        xx = [F(M*z, 2**H)-d for z in zz]
        require(all(z.denominator == x.denominator == 1 and z > 0 and x > 0
                   for z, x in zip(zz, xx)), 'fixed-source control: all(z.denominator == x.denominator == 1 and z > 0 and x > 0 for z, x in zip(zz, xx))')
        steps = 0
        for i, bit in enumerate(w):
            z, x = int(zz[i]), int(xx[i])
            require(v2(z) == s0+bit and x % 2 == 1, 'fixed-source control: v2(z) == s0+bit and x % 2 == 1')
            r = r0+bit
            exponents = [1]*(r-1)+[H+1]
            for exponent in exponents:
                y = 3*x+d
                require(v2(y) == exponent, 'fixed-source control: v2(y) == exponent')
                x = y//2**exponent
                require(x > 0 and x % 2 == 1, 'fixed-source control: x > 0 and x % 2 == 1')
                steps += 1
            require(x == xx[(i+1) % len(w)], 'fixed-source control: x == xx[(i+1) % len(w)]')
        report.append(dict(s0=s0, r0=r0, word=''.join(map(str,w)),
                           offset_bits=d.bit_length(), macro_steps=len(w),
                           native_steps=steps, last_exponent=H+1))
    # Native negative/multiplier controls, without an unproved extension.
    controls=[]
    for mult, off, cyc in [(3,-1,(5,7)),(5,1,(13,33,83)),(5,1,(17,43,27))]:
        exps=[]
        for i, x in enumerate(cyc):
            v=mult*x+off
            e=v2(v)
            require(v//2**e == cyc[(i+1) % len(cyc)], 'fixed-source control: v//2**e == cyc[(i+1) % len(cyc)]')
            exps.append(e)
        controls.append(dict(multiplier=mult,offset=off,cycle=cyc,exponents=exps))
    return dict(coast_embeddings=report,native_controls=controls)


def intercept_response():
    # Replace AB by BA at a marked block while keeping the complete return.
    # T_B o T_A has intercept C*(beta+1), T_A o T_B C*(alpha+1).
    # The new block decreases the intercept by C*a/(2b); its multiplier is
    # unchanged. Verify all phase responses and all pair differences.
    prefix = (0,1,1,0,1,1,0,1,1)
    tail = (0,0,1,0,1,1,0,1,1,0,1)
    w = prefix+(0,1)+tail
    wp = prefix+(1,0)+tail
    p, q, _ = data(w)
    pp, qq, _ = data(wp)
    require((p,q) == (pp,qq) and q > p, 'fixed-source control: (p,q) == (pp,qq) and q > p')
    before, after = phases(w), phases(wp)
    R = F(p,q)
    k = len(prefix)
    exit_index = k+2
    delta = -F(C*A,2*B)
    # Treat the replaced two-letter piece as one affine block. The phase
    # between its letters is excluded because the internal slope changed.
    eligible = [i for i in range(len(w)) if i != k+1]
    def from_exit_to(i):
        factor=F(1)
        h=exit_index % len(w)
        while h != i:
            factor *= F(3**(266+w[h]),2**(422+w[h]))
            h=(h+1)%len(w)
        return factor
    response={i:delta*from_exit_to(i)/(1-R) for i in eligible}
    for i in eligible:
        require(after[i]-before[i] == response[i], 'fixed-source control: after[i]-before[i] == response[i]')
    signs={-1:0,1:0}
    absolute_signs={-1:0,0:0,1:0}
    common_context_signs={-1:0,0:0,1:0}
    full_context_signs={str(j):{-1:0,0:0,1:0} for j in (1,2,3)}
    full_context_witnesses={}
    absolute_witnesses={}
    pair_count=0
    sample=[]
    for n,i in enumerate(eligible):
        for j in eligible[n+1:]:
            change=(after[j]-after[i])-(before[j]-before[i])
            require(change == response[j]-response[i] and change != 0, 'fixed-source control: change == response[j]-response[i] and change != 0')
            signs[1 if change>0 else -1]+=1
            abschange=abs(after[j]-after[i])-abs(before[j]-before[i])
            sg=(abschange>0)-(abschange<0)
            absolute_signs[sg]+=1
            if w[i] == w[j] == wp[i] == wp[j]:
                # Both pairs have the same future-one-letter context; the
                # base past residue is part of that full context.
                common_context_signs[sg]+=1
                if str(sg) not in absolute_witnesses:
                    absolute_witnesses[str(sg)] = dict(i=i,j=j,letter=w[i],
                                                       old_gap=qstr(abs(before[j]-before[i])),
                                                       new_gap=qstr(abs(after[j]-after[i])))
            for radius in (1,2,3):
                contexts=[tuple(ww[(ii+t)%len(ww)] for t in range(-radius,radius+1))
                          for ww,ii in ((w,i),(w,j),(wp,i),(wp,j))]
                if len(set(contexts)) == 1:
                    full_context_signs[str(radius)][sg]+=1
                    full_context_witnesses.setdefault(f'{radius}:{sg}',dict(
                        i=i,j=j,context=''.join(map(str,contexts[0])),
                        old_gap=qstr(abs(before[j]-before[i])),
                        new_gap=qstr(abs(after[j]-after[i]))))
            pair_count+=1
            if len(sample)<6:
                sample.append(dict(i=i,j=j,sign=1 if change>0 else -1,
                                   numerator_bits=abs(change.numerator).bit_length(),
                                   denominator_bits=change.denominator.bit_length()))
    require(signs[-1] and signs[1], 'fixed-source control: signs[-1] and signs[1]')
    require(common_context_signs[-1] and common_context_signs[1], 'fixed-source control: common_context_signs[-1] and common_context_signs[1]')
    return dict(word=''.join(map(str,w)),new_word=''.join(map(str,wp)),
                changed_block=k,complete_phases_checked=len(eligible),
                complete_pair_differences=pair_count,sign_counts=signs,
                absolute_sign_counts=absolute_signs,
                common_context_absolute_signs=common_context_signs,
                full_context_absolute_signs=full_context_signs,
                full_context_witnesses=full_context_witnesses,
                absolute_witnesses=absolute_witnesses,samples=sample,
                denominator_bits=(q-p).bit_length(),
                standing='Exact response and sign failure only; not a uniform supplier')


def check_all():
    asset = json.loads((Path(__file__).resolve().parents[1]/'assets/reference_witnesses.json').read_text())
    quantifiers = quantifier_controls()
    require(quantifiers['source_scaling'] == asset['source_scaling'], 'retained scale-control inputs')
    coast = native_coast_checks()
    response = intercept_response()
    for key in ('word','new_word','changed_block'):
        require(response[key] == asset['block_response'][key], 'retained complete response word: '+key)
    for sign, key in (('1','increasing_pair'),('-1','decreasing_pair')):
        witness = response['full_context_witnesses']['1:'+sign]
        require([witness['i'],witness['j']] == asset['block_response'][key], 'retained full-context response pair')
        require(witness['context'] == asset['block_response']['context'], 'retained response context')
    require(response['complete_pair_differences'] == 210, 'complete response-pair coverage')
    require(response['full_context_absolute_signs']['1'] == {-1:1,0:0,1:31}, 'full radius-one response signs')
    return quantifiers, coast, response
