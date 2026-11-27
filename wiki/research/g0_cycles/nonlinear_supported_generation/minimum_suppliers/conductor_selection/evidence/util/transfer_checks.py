"""Exact checks of closed affine transfer payment, with no graph truncation."""

from storage import output_path
from fractions import Fraction as F
from math import gcd
import json


def affine(w):
    a, b = (F(1), F(0))
    for e in w:
        a, b = (3 * a / 2**e, (3 * b + 1) / 2**e)
    return (a, b)


def compose(f, g):
    return (f[0] * g[0], f[0] * g[1] + f[1])


def cycle(w):
    a, b = affine(w)
    q = b / (1 - a)
    ans = []
    x = q
    for e in w:
        ans.append(x)
        x = (3 * x + 1) / 2**e
    if not x == q:
        raise RuntimeError('Failed obligation: x == q')
    return ans


def orbit(y, d, limit=100000):
    seen = {}
    seq = []
    while y not in seen:
        if not len(seq) < limit:
            raise RuntimeError((y, d, 'unresolved'))
        seen[y] = len(seq)
        t = 3 * y + d
        a = (t & -t).bit_length() - 1
        if not a >= 1:
            raise RuntimeError('Failed obligation: a >= 1')
        seq.append((y, a))
        y = t >> a
    return seq[seen[y] :]


def word_at_min(y, d):
    c = orbit(y, d)
    i = min(range(len(c)), key=lambda i: c[i][0])
    c = c[i:] + c[:i]
    w = tuple((a for _, a in c))
    if not min(cycle(w)) == F(c[0][0], d):
        raise RuntimeError('Failed obligation: min(cycle(w)) == F(c[0][0], d)')
    return w


def subgroup(d, signs=False):
    ans = {1}
    todo = [1]
    gens = (2, 3, -1) if signs else (2, 3)
    while todo:
        x = todo.pop()
        for g in gens:
            y = x * g % d
            if y not in ans:
                ans.add(y)
                todo.append(y)
    return ans


def main():
    records = []
    u, v = (word_at_min(73, 47), word_at_min(25, 47))
    qs, qt = (cycle(u)[0], cycle(v)[0])
    if not len(v) == 4 * len(u):
        raise RuntimeError('Failed obligation: len(v) == 4 * len(u)')
    ratio = qt.numerator * pow(qs.numerator, -1, 47) % 47
    if not ratio not in subgroup(47):
        raise RuntimeError('Failed obligation: ratio not in subgroup(47)')
    candidates = [
        (-(F(2) ** i) * F(3) ** j, i, j) for i in range(-10, 11) for j in range(-10, 11)
    ]
    candidates = [
        (l, i, j)
        for l, i, j in candidates
        if l.numerator * pow(l.denominator, -1, 47) % 47 == ratio
    ]
    lam, i, j = min(candidates, key=lambda t: (abs(t[1]) + abs(t[2]), abs(t[0])))
    mu = qt - lam * qs
    if not compose(affine(v), (lam, mu)) == compose((lam, mu), affine(u * 4)):
        raise RuntimeError(
            'Failed obligation: compose(affine(v), (lam, mu)) == compose((lam, mu), affine(u * 4))'
        )
    if not mu.denominator % 47 != 0:
        raise RuntimeError('Failed obligation: mu.denominator % 47 != 0')
    records.append(
        dict(
            test='signed-coset',
            source_word=u,
            target_word=v,
            source=str(qs),
            target=str(qt),
            lam=str(lam),
            mu=str(mu),
            i=i,
            j=j,
            ratio=ratio,
            unsigned_group_size=len(subgroup(47)),
        )
    )
    u, v = (word_at_min(187, 5), word_at_min(2585, 71))
    qs, qt = (cycle(u)[0], cycle(v)[0])
    if not (len(u) == len(v) == 17 and sum(u) == sum(v) == 27):
        raise RuntimeError(
            'Failed obligation: len(u) == len(v) == 17 and sum(u) == sum(v) == 27'
        )
    h = (F(5, 71), F(2398, 71))
    if not h[0] * qs + h[1] == qt < qs:
        raise RuntimeError('Failed obligation: h[0] * qs + h[1] == qt < qs')
    if not compose(affine(v), h) == compose(h, affine(u)):
        raise RuntimeError(
            'Failed obligation: compose(affine(v), h) == compose(h, affine(u))'
        )
    if not (qs.denominator % 71 and qt.denominator == 71):
        raise RuntimeError(
            'Failed obligation: qs.denominator % 71 and qt.denominator == 71'
        )
    records.append(
        dict(
            test='p-integral-input-is-not-payment',
            source_word=u,
            target_word=v,
            source=str(qs),
            target=str(qt),
            H=[str(x) for x in h],
            input_mod_71=qs.numerator * pow(qs.denominator, -1, 71) % 71,
            required_input_mod_71=-2398 * pow(5, -1, 71) % 71,
        )
    )
    u, v = (word_at_min(73, 47), word_at_min(25, 47))
    qs, qt = (cycle(u)[0], cycle(v)[0])
    lam = qt.numerator * pow(qs.numerator, -1, 47) % 47
    h = (F(lam), qt - lam * qs)
    if not (h[1].denominator == 1 and h[0] > 0):
        raise RuntimeError('Failed obligation: h[1].denominator == 1 and h[0] > 0')
    if not compose(affine(v), h) == compose(h, affine(u * 4)):
        raise RuntimeError(
            'Failed obligation: compose(affine(v), h) == compose(h, affine(u * 4))'
        )
    records.append(dict(test='free-converse', H=[str(x) for x in h]))
    print(json.dumps(records, indent=2))


if __name__ == '__main__':
    main()
