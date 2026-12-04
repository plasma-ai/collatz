"""Closed transient family: exact identities, full-height envelopes, and gates."""

from fractions import Fraction as F
from math import gcd
from .core import (
    A,
    B,
    H,
    GP,
    GM,
    T,
    U,
    W,
    Z,
    J,
    affine,
    compose,
    fixed,
    prods,
    rational_cycle,
    bridge,
    source,
)
from .checks import require

R_PM = 'BBAABBBABBBBAAAAAB'
R_MP = 'BBBABABBB'
R_PH = 'BBAABBBABBBBAAA'
R_MH = 'BBBABABBAAAAABABA'


def at(p, x):
    return p[0] * x + p[1]


def combine(ps, state):
    return [compose(state, p) for p in ps]


def ordinary_window(s, t):
    n, E = (len(s), sum(s))
    numerator = int(affine(s)[1] * 2**E)
    modulus = 2 ** (E + 4)
    residue = (11 * 2**E - numerator) * pow(3**n, -1, modulus) % modulus
    x = residue + modulus * ((1141 - residue) * pow(modulus, -1, 1241) % 1241)
    if x < 139:
        x += modulus * 1241
    y = at(H, x)
    require(y.denominator == 1 and y > 0, 'ordinary window entry')

    def walk(z, word):
        maximum = 0
        for a in word:
            require(
                z.denominator == 1 and int(z) % 2 == 1 and (z > 0), 'positive odd phase'
            )
            p = 3 * z + 1
            require(
                (p.numerator & -p.numerator).bit_length() - 1 == a, 'native valuation'
            )
            maximum = max(maximum, p)
            z = p / 2**a
        return (z, maximum)

    endx, mx = walk(F(x), s)
    endy, my = walk(y, t)
    require(endy == at(H, endx), 'ordinary window endpoint')
    require(endx != x, 'window is not a source cycle')
    return (x, y, endx, mx, my)


def analyze():
    gp, gm = (GP, GM)
    tpm = bridge(gp, gm, source(R_PM))
    tmp = bridge(gm, gp, source(R_MP))
    tph = bridge(gp, H, source(R_PH))
    tmh = bridge(gm, H, source(R_MH))
    require(all((t is not None for t in (tpm, tmp, tph, tmh))), 'positive bridges')
    require(
        (tph, tmp, tmh, tpm) == (U, W, Z, U + (1, 1, 2, 1, 3)), 'retained target words'
    )
    for name, s, t, hin, hout in [
        ('plus-minus', source(R_PM), tpm, gp, gm),
        ('minus-plus', source(R_MP), tmp, gm, gp),
        ('plus-H', source(R_PH), tph, gp, H),
        ('minus-H', source(R_MH), tmh, gm, H),
    ]:
        require(compose(hin, affine(t)) == compose(affine(s), hout), 'identity ' + name)
        print(
            'bridge',
            name,
            'source type',
            (len(s), sum(s)),
            'target type',
            (len(t), sum(t)),
            'target',
            t,
        )
    ep = source('BABBBBBB')
    tp = bridge(H, gp, ep)
    em = source('BAAB')
    tm = bridge(H, gm, em)
    require(tp is not None and tm is not None, 'buffered entries')
    require(tp == J and tm == (2, 2, 2, 1, 1, 2, 1, 3), 'retained entry words')
    rs = source(R_PM + R_MP)
    rt = tpm + tmp
    require(compose(gp, affine(rt)) == compose(affine(rs), gp), 'recurring loop')
    require((len(rs), sum(rs)) == (len(rt), sum(rt)), 'loop counts')
    c = fixed(rs)
    require(c > 0 and affine(rs)[0] < 1, 'positive attracting source loop')
    loopterms = prods(rt, gp)
    exitterms = prods(tph, gp)
    entries = prods(tp, H)
    e_aff = affine(ep)
    linear = entries + combine(loopterms + exitterms, e_aff)
    constant = [at(p, c) for p in loopterms + exitterms]
    print(
        'entry plus', ep, tp, 'loop fixed point', str(c), 'fixed target', str(at(gp, c))
    )
    print('counts entry', (len(ep), sum(ep)), (len(tp), sum(tp)))
    print('counts loop', (len(rs), sum(rs)), (len(rt), sum(rt)))
    print('counts exit', (len(source(R_PH)), sum(source(R_PH))), (len(tph), sum(tph)))
    for label, terms, cs in [
        ('plus family', linear, constant),
        ('minus closed', prods(tm + tmh, H), []),
    ]:
        bad = [(str(a), str(b)) for a, b in terms if a >= F(9, 2)]
        require(not bad, 'slope ' + label + str(bad))
        cutoff = max(
            [F(0)]
            + [(b - F(5, 2)) / (F(9, 2) - a) for a, b in terms]
            + [(v - F(5, 2)) / F(9, 2) for v in cs]
        )
        print(
            'envelope',
            label,
            'terms',
            len(terms),
            'constant terms',
            len(cs),
            'max slope',
            str(max((a for a, b in terms))),
            'minimum strict entry cutoff',
            str(cutoff),
            'float',
            float(cutoff),
            'max constant',
            str(max(cs)) if cs else None,
            'gap at 139',
            str(
                min(
                    [F(9, 2) * 139 + F(5, 2) - at(p, 139) for p in terms]
                    + [F(9, 2) * 139 + F(5, 2) - v for v in cs]
                )
            ),
        )
        require(cutoff < 139, 'ordinary entry bound ' + label)
        gap = min(
            [F(9, 2) * 139 + F(5, 2) - at(p, 139) for p in terms]
            + [F(9, 2) * 139 + F(5, 2) - v for v in cs]
        )
        if label == 'plus family':
            require((len(terms), len(cs)) == (133, 111), 'loop envelope counts')
            require(max((a for a, b in terms)) == F(27639, 9928), 'loop envelope slope')
            require(gap == F(296304, 1241), 'loop envelope gap')
        else:
            require(len(terms) == 52, 'Q envelope count')
            require(
                max((a for a, b in terms)) == F(60446493, 20332544), 'Q envelope slope'
            )
            require(
                gap == F(1088343474362659686844323, 366278550327576856887296),
                'Q envelope gap',
            )
    for k in range(7):
        s = ep + rs * k + source(R_PH)
        t = tp + rt * k + tph
        require(compose(H, affine(t)) == compose(affine(s), H), 'whole family identity')
        require((len(s), sum(s)) == (len(t), sum(t)), 'whole family counts')
        require(
            (len(s), sum(s)) == (62 + 71 * k, 117 + 132 * k), 'family count formula'
        )
        for x in (F(139), F(10000)):
            require(
                max((at(p, x) for p in prods(t, H))) < F(9, 2) * x + F(5, 2),
                'full maximum',
            )
        if k in (0, 1, 3):
            x, y, endx, mx, my = ordinary_window(s, t)
            require(my < mx, 'ordinary window height')
            print(
                'ordinary native window',
                'k',
                k,
                'source bits',
                x.bit_length(),
                'strict height',
                my < mx,
                'closed',
                endx == x,
            )
        require(
            compose(H, affine(t, 5)) != compose(affine(s, 5), H),
            'coefficient-five control',
        )
    unbuffered = ep[len(B) :] + source(R_PH)
    unbuffered_target = tp[3:] + tph
    ux, uy, uend, umx, umy = ordinary_window(unbuffered, unbuffered_target)
    require(umy > umx, 'unbuffered height increase control')
    require(
        (ux, uy, umx, umy)
        == (
            8279100950662112073267954804679565435,
            7682852241987312503124261443947707127,
            41912948562726942370919021198690300020,
            51859252633414359396088764746647023112,
        ),
        'retained ordinary finite-path witness',
    )
    print(
        'unbuffered native height-increase witness',
        'source',
        ux,
        'target',
        str(uy),
        'source max',
        str(umx),
        'target max',
        str(umy),
        'source closes',
        uend == ux,
    )
    s = em + source(R_MH)
    t = tm + tmh
    require(compose(H, affine(t)) == compose(affine(s), H), 'minus closed identity')
    require((len(s), sum(s)) == (len(t), sum(t)), 'minus closed count')
    print('minus closed count', (len(s), sum(s)), 'source', 'BAAB' + R_MH)
    p = ep + source(R_PH)
    w = (A * 30 + p) * 6 + A * 6 + B * 2
    D = 2 ** sum(w) - 3 ** len(w)
    xs, ms = rational_cycle(w)
    print(
        'resonance language fixture',
        'type',
        (len(w), sum(w)),
        'gcd13',
        gcd(D, 13),
        'gcd1241',
        gcd(D, 1241),
        'source whole max approx',
        float(ms),
        'min approx',
        float(min(xs)),
    )
    old_target = (37 * xs[0] + 3) / 26
    print(
        'old uniform gate on fixture',
        'source denominator gcd13',
        gcd(xs[0].denominator, 13),
        'old target denominator gcd13',
        gcd(old_target.denominator, 13),
    )
    require(D > 0 and gcd(D, 13) == 13 and (gcd(D, 1241) == 1), 'resonance fixture')
    for tail in range(2, 13, 2):
        ww = (A * 30 + p) * 6 + A * 6 + B * tail
        dd = 2 ** sum(ww) - 3 ** len(ww)
        xx = fixed(ww)
        yy = (37 * xx + 3) / 26
        if (
            gcd(dd, 1241) == 1
            and gcd(xx.denominator, 13) == 1
            and (gcd(yy.denominator, 13) == 13)
        ):
            print(
                'locally ordinary at 13 fixture',
                'B tail',
                tail,
                'type',
                (len(ww), sum(ww)),
                'gcd D13',
                gcd(dd, 13),
                'gcd D1241',
                gcd(dd, 1241),
                'source denom gcd13',
                gcd(xx.denominator, 13),
                'old target denom gcd13',
                gcd(yy.denominator, 13),
            )
            break
    else:
        raise AssertionError('no locally ordinary 13 fixture in first test')
    resonant = (A * 30 + p) * 6 + A * 6
    Dr = 2 ** sum(resonant) - 3 ** len(resonant)
    xr = fixed(resonant)
    yr = at(H, xr)
    print(
        'fully resonant fixture',
        'type',
        (len(resonant), sum(resonant)),
        'gcd D 13',
        gcd(Dr, 13),
        'gcd D 1241',
        gcd(Dr, 1241),
        'source denominator gcd1241',
        gcd(xr.denominator, 1241),
        'target denominator gcd1241',
        gcd(yr.denominator, 1241),
    )
    require(gcd(Dr, 13) == 13 and gcd(Dr, 1241) == 1241, 'remaining resonance exists')
    require(
        gcd(xr.denominator, 1241) == 1 and gcd(yr.denominator, 1241) == 1241,
        'local integrality does not force the target gate',
    )
    w4 = (A * 30 + p) * 6 + A * 6 + B * 4
    d4 = 2 ** sum(w4) - 3 ** len(w4)
    x4 = fixed(w4)
    require(
        (len(w4), sum(w4)) == (756, 1284)
        and gcd(d4, 13) == 13
        and (gcd(d4, 1241) == 1),
        'retained resonance-repair fixture',
    )
    require(
        gcd(x4.denominator, 13) == 1
        and gcd(((37 * x4 + 3) / 26).denominator, 13) == 13,
        'old gate fails locally at 13',
    )
    print('PASS closed family identities, counts and every unhalved production')


def run():
    analyze()
