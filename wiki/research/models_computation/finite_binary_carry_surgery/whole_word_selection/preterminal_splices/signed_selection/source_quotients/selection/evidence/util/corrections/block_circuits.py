"""Two-piece permutations and positive affine commutator circuits."""
from .word_arithmetic import *
from collections import Counter
from pathlib import Path
import json

def md(w, m=3):
    a, s, q = (1, 0, 1)
    for e in w:
        if e:
            a, s = (m * a, m * s + q)
        q *= 2
    return (a, s, q)

def mp(w, m=3, d=1):
    a, s, q = md(w, m)
    x = F(d * s, q - a)
    xs = []
    for e in w:
        xs.append(x)
        x = (m * x + d) / 2 if e else x / 2
    if not x == xs[0]:
        raise RuntimeError('x == xs[0]')
    return xs

def meta_words(r):
    for inds in combinations(range(2 * r), r):
        w = [1] * (2 * r)
        for i in inds:
            w[i] = 0
        yield w

def two_factor_tests():
    fixtures = [('11010101', 3, 13), ('11100', 3, 235), ('0000111111101', 3, 233), ('10', 3, 1), ('11100', 3, 1), ('1100', 3, 1), ('110', 3, -1), ('11110111000', 3, -1), ('1110000', 5, 1), ('1100100', 5, 1)]
    rows = []
    for s, m, d in fixtures:
        w = w_(s)
        xs = mp(w, m, d)
        M = max(xs)
        a, sw, q = md(w, m)
        D = q - a
        tests = 0
        strict = 0
        integer_outputs = 0
        for cut in range(1, len(w)):
            u, v = (w[:cut], w[cut:])
            au, su, qu = md(u, m)
            av, sv, qv = md(v, m)
            X = (qv - av) * su - (qu - au) * sv
            delta = xs[cut] - xs[0]
            if not d * X == D * delta:
                raise RuntimeError('d * X == D * delta')
            for r in (2, 3):
                H = (q ** r - a ** r) // D
                for mw in meta_words(r):
                    W = sum((u if b == 0 else v for b in mw), [])
                    ys = mp(W, m, d)
                    S = md(W, m)[1]
                    tests += 1
                    if not max(ys) >= M:
                        raise RuntimeError('max(ys) >= M')
                    alternating = all((mw[i] != mw[(i + 1) % len(mw)] for i in range(len(mw))))
                    if delta and (not alternating):
                        if not max(ys) > M:
                            raise RuntimeError('max(ys) > M')
                        strict += 1
                    if all((x.denominator == 1 for x in xs)):
                        if not (d * S).denominator == 1:
                            raise RuntimeError('(d * S).denominator == 1')
                        if not d * S % D == 0:
                            raise RuntimeError('d * S % D == 0')
                        integer_outputs += all((y.denominator == 1 for y in ys))
                    heights = [0]
                    for b in mw:
                        heights.append(heights[-1] + (1 if b == 0 else -1))
                    if not delta:
                        if not max(ys) == M:
                            raise RuntimeError('max(ys) == M')
                        continue
                    if delta > 0:
                        pivot = max(range(2 * r), key=lambda i: heights[i])
                        if not (mw[pivot] == 1 and mw[pivot - 1] == 0):
                            raise RuntimeError('mw[pivot] == 1 and mw[pivot - 1] == 0')
                    else:
                        pivot = min(range(2 * r), key=lambda i: heights[i])
                        if not (mw[pivot] == 0 and mw[pivot - 1] == 1):
                            raise RuntimeError('mw[pivot] == 0 and mw[pivot - 1] == 1')
                    offsets = [0]
                    for b in mw:
                        offsets.append(offsets[-1] + len(u if b == 0 else v))
                    at = ys[offsets[pivot]]
                    prev = ys[offsets[(pivot - 1) % (2 * r)]]
                    if delta > 0:
                        if not (at >= xs[cut] and prev >= xs[0]):
                            raise RuntimeError('at >= xs[cut] and prev >= xs[0]')
                    elif not (at >= xs[0] and prev >= xs[cut]):
                        raise RuntimeError('at >= xs[0] and prev >= xs[cut]')
        rows.append(dict(source=s, m=m, d=d, tests=tests, strict_tests=strict, integral_displays=integer_outputs, M=str(M)))
    return rows

def free_reduce(w):
    out = []
    for c in w:
        if out and out[-1] == c.swapcase():
            out.pop()
        else:
            out.append(c)
    return ''.join(out)

def inv(w):
    return ''.join((c.swapcase() for c in reversed(w)))

def relator_reduce(w):
    """Delete cyclic abc relators; keep the actual resulting positive word."""
    while len(w) >= 3:
        found = False
        for i in range(len(w)):
            r = w[i:] + w[:i]
            if r[:3] in ('abc', 'bca', 'cab'):
                w = r[3:]
                found = True
                break
        if not found:
            break
    return w

def old_coeff(w):
    """Laurent U,V coefficients for a,b,c with F_c F_b F_a=id.

    F_a(z)=a*z+U, F_b(z)=b*z+V,
    F_c(z)=z/(a*b)-U/a-V/(a*b).
    """
    U, V = (Counter(), Counter())
    for c in w:
        shift = {'a': (1, 0), 'b': (0, 1), 'c': (-1, -1)}[c]
        U = Counter({(i + shift[0], j + shift[1]): n for (i, j), n in U.items() if n})
        V = Counter({(i + shift[0], j + shift[1]): n for (i, j), n in V.items() if n})
        if c == 'a':
            U[0, 0] += 1
        if c == 'b':
            V[0, 0] += 1
        if c == 'c':
            U[-1, 0] -= 1
            V[-1, -1] -= 1
    return ({str(k): v for k, v in U.items() if v}, {str(k): v for k, v in V.items() if v})

def metabelian_circuit():
    C = 'abAB'
    C_a = free_reduce('a' + C + 'A')
    g = free_reduce(C + C_a + inv(C) + inv(C_a))
    positive = ''.join(({'a': 'a', 'b': 'b', 'A': 'bc', 'B': 'ca'}[c] for c in g))
    reduced = relator_reduce(positive)
    if not reduced:
        raise RuntimeError('reduced')
    if not old_coeff(reduced) == ({}, {}):
        raise RuntimeError('old_coeff(reduced) == ({}, {})')
    if not len(set(Counter(reduced).values())) == 1:
        raise RuntimeError('len(set(Counter(reduced).values())) == 1')
    return dict(group_word=g, positive=positive, reduced=reduced, counts=dict(Counter(reduced)), coefficients=old_coeff(reduced))

def circuit_coeff(parts, meta, m=3):
    """Exact d*S_out coefficients on the actual three source boundary labels."""
    blocks = [md(p, m) for p in parts]
    A, Q = (1, 1)
    B = [0, 0, 0]
    for c in meta:
        i = 'abc'.index(c)
        a, s, q = blocks[i]
        B = [a * b for b in B]
        B[i] -= Q * a
        B[(i + 1) % 3] += Q * q
        A *= a
        Q *= q
    aa, ss, qq = md(sum(parts, []), m)
    D = qq - aa
    H = (Q - A) // D
    if not all((b % D == 0 for b in B)):
        raise RuntimeError('all((b % D == 0 for b in B))')
    R = [b // D for b in B]
    if not sum(R) == H:
        raise RuntimeError('sum(R) == H')
    return (R, H)

def circuit_tests(meta):
    fixtures = [('11010101', 3, 13), ('11100', 3, 235), ('0000111111101', 3, 233), ('1010', 3, 1), ('11100', 3, 1), ('1100', 3, 1), ('110', 3, -1), ('11110111000', 3, -1), ('1110000', 5, 1), ('1100100', 5, 1)]
    rows = []
    for source, m, d in fixtures:
        word = w_(source)
        M = max(mp(word, m, d))
        source_integral = all((x.denominator == 1 for x in mp(word, m, d)))
        count = 0
        cap = 0
        ints = 0
        accepted = []
        best = None
        for start in range(len(word)):
            w = word[start:] + word[:start]
            xs = mp(w, m, d)
            for i, j in combinations(range(1, len(w)), 2):
                parts = [w[:i], w[i:j], w[j:]]
                W = sum((parts['abc'.index(c)] for c in meta), [])
                ys = mp(W, m, d)
                R, H = circuit_coeff(parts, meta, m)
                v = [xs[0], xs[i], xs[j]]
                rhs = sum((r * x for r, x in zip(R, v)))
                if not ys[0] == rhs / H:
                    raise RuntimeError('ys[0] == rhs / H')
                aa, ss, qq = md(W, m)
                aw, sw, qw = md(w, m)
                if source_integral:
                    if not d * ss % (qw - aw) == 0:
                        raise RuntimeError('d * ss % (qw - aw) == 0')
                    if not rhs.denominator == 1:
                        raise RuntimeError('rhs.denominator == 1')
                is_int = all((y.denominator == 1 for y in ys))
                capped = 0 < min(ys) and max(ys) < M
                count += 1
                ints += is_int
                cap += capped
                row = dict(start=start, cuts=[i, j], parts=list(map(s_, parts)), word=s_(W), R=R, H=H, source_boundary=list(map(str, v)), quotient=str(rhs), remainder=str(rhs % H), minimum=str(min(ys)), maximum=str(max(ys)), integral=is_int, capped=capped)
                if best is None or max(ys) < F(best['maximum']):
                    best = row
                if is_int and capped:
                    accepted.append(row)
        rows.append(dict(source=source, m=m, d=d, M=str(M), tests=count, capped=cap, integral=ints, accepted=accepted, best=best))
    return rows
