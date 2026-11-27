"""Affine identities, full witnesses and stated finite concatenation domains."""

from itertools import product
from math import gcd

from arithmetic import (C, E, F, G, H, J, P, PP, Q, R, RP, S, T, U, V, Z,
                        actual, compose, conductor, lines, literal, need,
                        phases, primitive)


def pair(sw, tw):
    need((len(sw), sum(sw)) == (len(tw), sum(tw)), 'global counts')
    sp, tp = phases(sw), phases(tw)
    need(tp[0] == T[0] * sp[0] + T[1], 'boundary chart')
    need(min(sp) > 0 and min(tp) > 0 and max(tp) < max(sp), 'strict maximum')
    d = conductor(sp)
    need(conductor(tp) == d, 'unchanged full conductor')
    literal([d * x for x in sp], sw, d)
    literal([d * x for x in tp], tw, d)
    need(primitive(tw) <= primitive(sw), 'original primitive rank')
    return sp, tp, d


def identities():
    for label, left, right in [
        ('expanding entry', compose(S, lines(P)[-1]), compose(lines(PP)[-1], T)),
        ('expanding loop', compose(S, lines(U)[-1]), compose(lines(V)[-1], S)),
        ('expanding exit', compose(T, lines(R)[-1]), compose(lines(RP)[-1], S)),
        ('common context', compose(T, lines(C)[-1]), compose(lines(C)[-1], T)),
        ('two entry', compose(J, lines((4,))[-1]), compose(lines((3, 2))[-1], T)),
        ('two loop', compose(J, lines((2,))[-1]), compose(lines((2,))[-1], J)),
        ('two exit', compose(T, lines((1, 1))[-1]), compose(lines((1,))[-1], J)),
    ]:
        need(left == right, label)
    need(lines(P)[-1] == (Q(729, 2048), Q(5701, 2048)), 'entry source map')
    need(lines(PP)[-1] == (Q(6561, 4096), Q(11575, 4096)), 'entry target map')
    end = lines(E(0))[-1]
    need(end == (Q(19683, 16384), Q(192839, 16384)), 'expanding map')
    need(all(end[0] > a and end[1] > b
             for a, b in (compose(g, T) for g in lines(PP))), 'all entry prefixes')
    need(lines(P)[-1][1] > Q(3, 5), 'interior positivity threshold')
    need(lines(U)[-1] == (Q(9, 8), Q(7, 8)), 'increasing interior')
    need(lines(R)[-1] == (Q(27, 8), Q(19, 8)), 'source exit comparison')
    entry = [compose(g, T) for g in lines((3, 2))]
    need(entry == [T, (Q(1, 12), Q(7, 12)), (Q(1, 16), Q(11, 16))],
         'two entry phases')
    need(all(a < 1 and (1 - a) * Z - b >= 0 for a, b in entry), 'entry half-line')
    weights = [Q(a, 144) for a in (-388, 199, 189, 144)]
    need(sum(weights) == 1 and all(weights), 'four nonzero normalized weights')
    need(tuple(sum(w * p[j] for w, p in zip(weights, lines(P)[:4]))
               for j in (0, 1)) == T, 'four actual source phases')
    for n in range(41):
        for sw, tw, counts in [(E(n), F(n), (9 + 2*n, 14 + 3*n)),
                               (G(n), H(n), (n + 3, 2*n + 6))]:
            need((len(sw), sum(sw)) == counts == (len(tw), sum(tw)), 'packet counts')
            need(compose(T, lines(sw)[-1]) == compose(lines(tw)[-1], T),
                 'instantiated return identity')
        gm = lines(G(n))[-1]
        r = Q(3, 4)**n
        need(gm[0] == Q(27, 64)*r, 'two multiplier')
        need(gm[0]*Z + gm[1] - Z == Q(27, 56)*(4 - 3*r), 'boundary displacement')
        cc = 1
        while lines(E(n))[-1][0] * Q(9, 16)**cc >= 1:
            cc += 1
        pair(E(n) + C*cc, F(n) + C*cc)


def witnesses(data):
    for fixture in data['small']:
        sw, tw = tuple(fixture['source_word']), tuple(fixture['target_word'])
        sp, tp, d = pair(sw, tw)
        need(d == fixture['conductor'], 'native witness conductor')
        for values, word, expected in [(sp, sw, fixture['source_native']),
                                       (tp, tw, fixture['target_native'])]:
            need([d*x for x in values] == expected, 'exact retained native phases')
            literal(expected, word, d)
            need(primitive(word) == len(word), 'native original period')
        need(gcd(len(sw), sum(sw)) == 1, 'native coprime counts')
    for m, n, second in data['high']:
        sw, tw = E(0)*m + C*n, F(0)*m + C*n
        if second:
            sw, tw = E(0)*m + G(1) + C*n, F(0)*m + H(1) + C*n
        need((len(sw), sum(sw)) == (4443, 7042), 'high witness counts')
        sp, tp = phases(sw), phases(tw)
        need(primitive(sw) == primitive(tw) == 4443, 'high original primitive periods')
        need(tp[0] == T[0]*sp[0] + T[1], 'high chart')
        need(783 < min(sp) < 784 and min(tp) > 0 and max(tp) < max(sp),
             'exact high minimum and descent')
        need(conductor(sp) == conductor(tp), 'high conductor equality')


def finite_words():
    alphabet = [(C, C), (E(0), F(0)), (E(1), F(1)),
                (G(0), H(0)), (G(1), H(1)), (G(3), H(3))]
    total = coprime = 0
    for k in range(1, 6):
        for word in product(range(len(alphabet)), repeat=k):
            if word != min(word[i:] + word[:i] for i in range(k)):
                continue
            if not any(i >= 3 for i in word):
                continue
            sw = sum((alphabet[i][0] for i in word), ())
            tw = sum((alphabet[i][1] for i in word), ())
            if 2**sum(sw) <= 3**len(sw) or primitive(sw) != len(sw):
                continue
            pair(sw, tw)
            total += 1
            coprime += gcd(len(sw), sum(sw)) == 1
    need((total, coprime) == (1867, 965), 'complete finite mixed domain')
    return total, coprime


def parsed(word):
    blocks = [C] + [E(n) for n in range(len(word)//2 + 1)]
    blocks += [G(n) for n in range(len(word) + 1)]
    for r in range(len(word)):
        v = word[r:] + word[:r]
        reach = {0}
        for i in range(len(v)):
            if i in reach:
                reach.update(i + len(p) for p in blocks if v[i:i + len(p)] == p)
        if len(v) in reach:
            return True
    return False


def controls(data):
    for m, b, anchor in data['controls']:
        values, word = actual(anchor, m, b)
        literal(values, word, b, m)
        need(primitive(word) == len(word) and not parsed(word), 'control outside grammar')
    need(len(data['controls']) == 19, 'retained control domain')
    for sw, tw, expected in [(C, C, Q(-95, 72)),
                             (E(0), F(0), Q(-12675163, 73728))]:
        left, right = compose(T, lines(sw, 5)[-1]), compose(lines(tw, 5)[-1], T)
        need(tuple(x-y for x, y in zip(left, right)) == (0, expected), '5x+1 defect')
    defect = tuple(a-b for a, b in zip(compose(J, lines((4,), 5)[-1]),
                                      compose(lines((3, 2), 5)[-1], T)))
    need(defect == (Q(-5, 72), Q(-97, 144)), '5x+1 second entry defect')
