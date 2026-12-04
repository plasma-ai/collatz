"""Exact finite obligations for L9770; no private input or cached result.

The closed-set certificate proves an all-depth exclusion. Family and local
price panels test the symbolic proof on explicit finite domains only.
"""

from itertools import product
import json
from pathlib import Path

from .blocks import block, require, v2
from .native_selection import (
    CONTROLS, ORIGINALS, WORDS, coeff, inverse_below, native_source,
    replay, walk,
)


def valuation(n, prime=3):
    require(n > 0, 'valuation domain')
    result = 0
    while n % prime == 0:
        result += 1
        n //= prime
    return result


def carry_word(d):
    n, vals = d, []
    while n != 1:
        require(len(vals) < 1000, 'carry path exhausted replay limit')
        a = v2(3*n+1)
        vals.append(a)
        n = (3*n+1) >> a
    return tuple(vals)


def reserve_s(d, delta, r, H):
    s = 1
    while ((1 << (H+delta+s)) >= 3**(r+s)
           or (d+1)*(1 << s) >= 3**s):
        s += 1
    return s


def family(d, delta, r, bits, lift):
    vals = carry_word(d)
    t, E = len(vals), sum(vals)
    require(r >= t, 'original divisibility covers the carry word')
    H = E+2*(r-t)
    s = reserve_s(d, delta, r, H)
    word = sum((WORDS[b] for b in bits), ())
    A, _ = coeff(word)
    mod2, mod3 = 1 << (A+1), 3**s
    X2 = native_source(word)*pow(3**r, -1, mod2) % mod2
    X3 = -(d+1)*pow(1 << (H+delta), -1, mod3) % mod3
    X = X3+mod3*((X2-X3)*pow(mod3, -1, mod2) % mod2)
    X += lift*mod2*mod3
    x = 3**r*X
    u = (X << (H+delta))+d
    require(valuation(x) == r and (u+1) % mod3 == 0, 'native ternary class')
    p = ((u+1) << s)//mod3-1
    require(0 < p < x and p % 2 == 1, 'strict original-source price')
    incoming = (1,)*s+vals+(2,)*(r-t)
    require(len(incoming) == r+s, 'initial reserve fixed once')
    require(replay(p, incoming) == (x << delta)+1, 'complete native carry lift')
    replay(x, word)
    meeting = 1 if delta == 2 else (3 if bits[0] == 0 else 4)
    require(walk((x << delta)+1, meeting)[0] == replay(x, word[:meeting]),
            'actual meeting with the original')
    w = block(x)
    require(meeting <= w.t, 'meeting at or before the actual first boundary')
    require(walk(p, w.t+r+s)[0] == w.end, 'incoming budget at actual boundary')
    return r+s, x, p


def family_checks():
    require(carry_word(1) == (), 'carry 1')
    expected = (1,2,1,1,1,1,2,2,1,2,1,1,2,1,1,1,2,3,1,1,2,
                1,2,1,1,1,1,1,3,1,1,1,4,2,2,4,3,1,1,5,4)
    require(carry_word(27) == expected and sum(expected) == 70, 'carry 27')
    count = 0
    for d, rr in ((1, (0, 1, 2, 6, 12, 24, 64)),
                  (27, (41, 48, 64, 96))):
        for delta in (1, 2):
            for r in rr:
                for bits in ((0,), (1,), (0, 1), (1, 0), (0, 1, 1), (1, 0, 0)):
                    for lift in (0, 1, 1 << 30):
                        family(d, delta, r, bits, lift)
                        count += 1
    require(count == 396, 'complete stated family panel')
    require([r+reserve_s(27, 1, r, 2*r-12) for r in (41,48,64,96)]
            == [52,64,91,146], 'stated carry-27 reserve values')
    require(64+reserve_s(1, 1, 64, 128) == 112, 'carry-1 comparison')
    outside = 0
    for d, rr in ((1, (0, 2, 12, 64)), (27, (41, 64))):
        vals = carry_word(d)
        for r in rr:
            H = sum(vals)+2*(r-len(vals))
            s = reserve_s(d, 2, r, H)
            mod3 = 3**s
            X0 = -(d+1)*pow(1 << (H+2), -1, mod3) % mod3
            if X0 % 2 == 0:
                X0 += mod3
            for lift in range(16):
                X = X0+2*mod3*lift
                x = 3**r*X
                p = (((X << (H+2))+d+1) << s)//mod3-1
                incoming = (1,)*s+vals+(2,)*(r-len(vals))
                require(0 < p < x and replay(p, incoming) == 4*x+1,
                        'unrestricted delta-2 source class')
                w = block(x)
                require(walk(p, w.t+r+s)[0] == w.end,
                        'delta-2 payment needs no binary reference word')
                outside += walk(x, 5)[1] not in WORDS
    require(outside > 0, 'nonbinary source classes explicitly tested')


def local_price_checks():
    cases = 0
    for k in range(1, 6):
        for bits in product((0, 1), repeat=k):
            word = sum((WORDS[b] for b in bits), ())
            A, _ = coeff(word)
            mod = 1 << (A+1)
            x2 = native_source(word)
            x = x2+mod*((-x2)*pow(mod, -1, 3) % 3)
            require(x % 3 == 0, 'local obstruction original')
            n, c = x, 0
            for a in word:
                n = replay(n, (a,))
                c = c+1 if a == 1 else 0
                require(valuation(n+1) == c, 'exact run valuation')
                for delta in (1, 2):
                    u = (n << delta)+1
                    for s in range(1, valuation(u+1)+1):
                        p = ((u+1) << s)//(3**s)-1
                        require(p >= 2*x+1, 'unchanged original price excludes local branch')
                        cases += 1
    require(cases == 2322, 'complete local branch panel')


def closed_set_checks():
    path = Path(__file__).resolve().parent.parent/'assets'/'adaptive_closed_base.json'
    data = json.loads(path.read_text())
    require(data['source_bound'] == 603 and data['excluded_endpoint'] == 1291,
            'closed-set certificate subject')
    rows = data['states']
    require(len(rows) == 459 and len(set(rows)) == 459, 'closed-set certificate size')
    require(all(type(n) is int and n > 0 and n % 2 for n in rows), 'positive odd domain')
    states = set(rows)
    require(set(range(1, 603, 2)) <= states, 'all smaller sources covered')
    require(1291 not in states, 'excluded target absent')
    require(all(walk(n, 1)[0] in states for n in states), 'exact forward closure')
    w = block(603)
    require((w.end, w.t, w.A, w.vals) == (1291, 7, 10, (1,2,1,1,2,1,2)),
            'actual first boundary and attaining original')
    require(block(w.end).end == 461, 'later original boundary descends')


def calibration_checks():
    for x, first in zip(ORIGINALS, (7,8,12,3,3,4,14), strict=True):
        r = valuation(x)
        s = reserve_s(1, 1, r, 2*r)
        _, word = walk(x, 5)
        member = word in WORDS and ((x//3**r << (2*r+1))+2) % 3**s == 0
        require(not member, 'calibration is outside the stated delta-1 carry-1 class')
        n, first_hit, T, A, C = x, None, 0, 0, 0
        for j in range(1, 17):
            w = block(n)
            C = 3**w.t*C+(w.C << A)
            n, T, A = w.end, T+w.t, A+w.A
            require((n << A) == 3**T*x+C, 'full original affine carry')
            if first_hit is None and n < x:
                first_hit = j
        require(first_hit == first, 'retained original first boundary descent')
    for mult, sign, x in CONTROLS:
        w = block(x, mult, sign)
        q = 2*valuation(x, mult)+4
        p, word, _ = inverse_below(w.end, w.t+q, x, mult, sign)
        expected = mult == 5 and x in (13, 27)
        require((p is not None) == expected, 'native control acceptance')
        if p is not None:
            require(replay(p, word, mult, sign) == w.end and p < x,
                    'control acceptance is only a smaller-source merger')


def phases():
    return [
        ('native source-dependent carry families', family_checks),
        ('local branches retain the original price obstruction', local_price_checks),
        ('all-depth first-boundary exclusion by a closed integer set', closed_set_checks),
        ('adaptive reserve calibrations and native controls', calibration_checks),
    ]
