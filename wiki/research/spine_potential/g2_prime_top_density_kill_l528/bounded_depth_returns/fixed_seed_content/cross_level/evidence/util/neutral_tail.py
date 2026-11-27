"""Exact first tests of arithmetic contact retained by a neutral zero tail.

These are finite positive realizations, not a forced-occurrence theorem.
The accompanying argument constructs one infinite formal tape separately.
"""
from fractions import Fraction as Q
from math import gcd, log2
from pathlib import Path
import json

from .content import word_data, require


def de_bruijn(order):
    a = [0] * (2 * order + 1)
    out = []
    def rec(t, p):
        if t > order:
            if order % p == 0:
                out.extend(a[1:p + 1])
        else:
            a[t] = a[t - p]
            rec(t + 1, p)
            for j in range(a[t - p] + 1, 2):
                a[t] = j
                rec(t + 1, t)
    rec(1, 1)
    return out


def universal_symbols():
    order = 1
    while True:
        cycle = de_bruijn(order)
        yield from cycle
        yield from cycle[:order - 1]
        order += 1


def compose(left, right):
    a, b, e = left
    c, d, f = right
    return a * c, b * d, c * e + b * f


def test(prefix):
    ap, bp, ep, *_ = word_data(prefix)
    t, r = len(prefix), prefix.count('1')
    require(r >= 2 and ap >= bp, 'admissible source prefix')
    require(prefix.startswith('1') and prefix.endswith('0'), 'boundary branches')
    f = 2 * 3 ** (r - 1)
    require(pow(2, f, 3 ** r) == 1, 'neutral zero tail')
    av, bv, ev = 1, 1, 0
    blocks = []
    for symbol in universal_symbols():
        w = '110' if symbol == 0 else '1110'
        aa, bb, ee, *_ = word_data(w)
        av, bv, ev = compose((av, bv, ev), (aa, bb, ee))
        blocks.append(w)
        if ap * av >= (bp * bv) << (f + 4):
            break
    filler = ''.join(blocks)
    aw, bw, ew = compose((av, bv, ev), (ap, bp, ep))
    aw, bw, ew = compose((aw, bw, ew), (1, 1 << f, (1 << f) - 1))
    w = filler + prefix + '0' * f
    s = t + len(w)
    lam = Q(aw, bw)
    require(Q(16) <= lam < Q(27), 'bounded net expanding multiplier')
    require(ev <= 4 * (av - bv), 'uniform filler deposit bound')
    require(word_data(w)[:3] == (aw, bw, ew), 'literal/compressed composition')
    aa, bb = (aw - bw) * ap, (aw - bw) * ep + bp * ew
    gw = gcd(aw - bw, ew)
    content = gcd(aa, bb)
    require(content == gw * 3 ** r, 'complete original-prefix content')
    A, B = aa // content, bb // content
    h = abs(A) + abs(B)
    require(A > 0 and B > 0, 'positive primitive form')
    require(h <= 1 << (s - t + 12), 'proved full-budget bound')
    suffix = 0
    while suffix < t and prefix[-1 - suffix] == w[-1 - suffix]:
        suffix += 1
    require(prefix[-suffix:].count('1') == 0, 'no matched odd suffix')
    # Three extra zeros then a two-run make the right cut pd on the infinite
    # depth-three completion. The positive finite lift is checked separately.
    tail = '000110'
    tape = prefix + w + tail
    a, b, e = compose((ap, bp, ep), (aw, bw, ew))
    a, b, e = compose((a, b, e), word_data(tail)[:3])
    seed = (-e * pow(a, -1, b)) % b
    if seed < 2:
        seed += b
    z = seed
    zt = zs = None
    pa, pb = 1, 1
    for j, bit in enumerate(tape):
        if j == t:
            zt = z
        if j == s:
            zs = z
        require((z % 2 == 0) == (bit == '1'), 'literal positive realization', j)
        z = 3 * z // 2 if bit == '1' else (z + 1) // 2
        require(z >= 2, 'positive original shortcut state')
        pa *= 3 if bit == '1' else 1
        pb *= 2
        require(pa >= pb, 'formal multiplier never below one')
    value = A * seed + B
    require(value == (1 << s) * (zs - zt) // content, 'evaluated pullback')
    require(value % (1 << s) == 0 and (value >> s) % 2 == 1,
            'exact nonzero first-mismatch precision')
    require(value <= seed * h, 'same-seed integer consumer')
    row = dict(prefix=prefix, t=t, odd_count=r, neutral_zeros=f, extra_zeros=3,
               filler_blocks=len(blocks), filler_bits=len(filler), s=s,
               lambda_log2=log2(lam),
               numerical_content_bits=gw.bit_length(), backward_contact=r,
               literal_suffix_bits=suffix, literal_suffix_ones=0,
               forward_contact=0, primitive_height_bits=h.bit_length(),
               surplus=s-log2(h), seed_bits=seed.bit_length())
    # Huge exact integers are reconstructible from this script and the prefix;
    # retain the compact literal fixture as well.
    if s < 700:
        from .seed_lattice import cone_minimum
        cone_h, cone_a, cone_b = cone_minimum(seed % (1 << s), 1 << s)
        def pd_certificate(zstart, depth):
            zcur = zstart
            for j in range(100000):
                # For every z>=2, later z is at most (3/2)^k z.
                # Since (3/2)^8 < 2^5, this envelope proves the entire
                # remaining cone once the displayed integer inequality holds.
                if 3*zcur.bit_length() <= 2*j+3*depth:
                    return dict(verified_steps=j, envelope_bits=zcur.bit_length())
                dd = (zcur & -zcur).bit_length()-1
                require(3*dd-2*j <= 3*depth, 'literal positive pd cone', j)
                zcur = 3*zcur//2 if zcur%2 == 0 else (zcur+1)//2
            raise AssertionError('pd certification cap')
        row.update(filler=filler, A=A, B=B, g=gw, seed_z=seed,
                   z_t=zt, z_s=zs, height=h, precision=s,
                   reconstruction_height=cone_h,
                   reconstruction_A=cone_a, reconstruction_B=cone_b,
                   reconstruction_surplus=s-log2(cone_h),
                   pd_t=pd_certificate(zt, 2), pd_s=pd_certificate(zs, 0))
    return row


def unit_gap_contact():
    # Exact backward separation at a run-length mismatch, with macro-inputs
    # coming from the unit-gap system (hence equal to 2 modulo 3).
    count = 0
    for d in range(1, 7):
        for e in range(1, 7):
            if d == e:
                continue
            for u in (Q(2), Q(5), Q(11, 2), Q(8, 7)):
                for v in (Q(2), Q(5), Q(11, 2), Q(8, 7)):
                    if u.numerator * pow(u.denominator, -1, 3) % 3 != 2:
                        continue
                    if v.numerator * pow(v.denominator, -1, 3) % 3 != 2:
                        continue
                    x = (3 ** d * u + 2 ** d) / 2 ** (d + 1)
                    y = (3 ** e * v + 2 ** e) / 2 ** (e + 1)
                    n = (x - y).numerator
                    c = 0
                    while n % 3 == 0:
                        c += 1
                        n //= 3
                    require(c == min(d, e), 'unit-gap backward separation')
                    count += 1
    return count


def controls():
    rows = []
    for base, sign in ((3, -1), (5, 1)):
        p = '110'
        ap, bp, ep, *_ = word_data(p, base, sign)
        r, f = 2, (base-1)*base
        require(pow(2, f, base**r) == 1, 'control neutral modulus')
        av, bv, ev = 1, 1, 0
        blocks = []
        for symbol in universal_symbols():
            block = '110' if symbol == 0 else '1110'
            av, bv, ev = compose((av,bv,ev), word_data(block,base,sign)[:3])
            blocks.append(block)
            if av*ap >= (bv*bp) << (f+4):
                break
        w = ''.join(blocks)+p+'0'*f
        aw,bw,ew,*_ = word_data(w,base,sign)
        A,B = (aw-bw)*ap,(aw-bw)*ep+bp*ew
        g = gcd(aw-bw,ew)
        G = gcd(A,B)
        require(G == g*base**r, 'control full prefix content')
        A,B = A//G,B//G
        tape = p+w+'000110'
        a,b,e,*_ = word_data(tape,base,sign)
        seed = -e*pow(a,-1,b)%b
        while seed < 4 or (base == 5 and seed%3 != 1):
            seed += b
        z = seed
        for bit in tape:
            require((z%2 == 0) == (bit == '1'), 'control literal branches')
            if base == 5:
                require(z%3 == 1, 'quinary shifted lattice')
            z = base*z//2 if bit == '1' else (z+sign)//2
            require(z >= 2, 'control positive finite realization')
        s = len(p)+len(w)
        value = A*seed+B
        require(value != 0 and value%(1 << s) == 0 and (value >> s)%2 == 1,
                'control nonvanishing and precision')
        cycle = '110' if base == 3 else '11000'
        _,_,_,_,_,k,n = word_data(cycle,base,sign)
        require(k*4+n == 0, 'control positive cycle null form')
        rows.append(dict(base=base,sign=sign,neutral_zeros=f,precision=s,
                         c=r,g=g,A=A,B=B,seed_z=seed,
                         constant_sign=(B>0)-(B<0),
                         cycle_word=cycle,cycle_form=[k,n],cycle_seed_z=4))
    return rows
