"""Exact paid lifts in a bounded-C cylinder and first tests of occurrence.

All coefficients are unweighted original-prefix coefficients. Finite words
and varying integer lifts are controls, not hypothetical divergent sources.
"""
from fractions import Fraction as Q
from itertools import product
from math import gcd
from pathlib import Path
import json
import sys
from integer_lattice import egcd, kernel, orbit
from sympy import Matrix, ZZ
from sympy.matrices.normalforms import hermite_normal_form, smith_normal_form
WORD = 'EECECECEECEC'
N, S, n = (12, 9, 3)

def prefixes(word, p=3, beta=1):
    P = [(1, 0)]
    for t, letter in enumerate(word):
        a, b = P[-1]
        P.append((p * a, p * b) if letter == 'E' else (a, b + beta * 2 ** t))
    return P

def matrix(word, n=3, p=3, beta=1):
    P = prefixes(word, p, beta)
    S = len(word) - n
    return Matrix([[P[j + i][k] for j in range(S + 1)] for i in range(n + 1) for k in (0, 1)])

def out(P, c, i):
    return tuple((sum((c[j] * P[j + i][k] for j in range(len(c)))) for k in (0, 1)))

def nearest(q):
    return int((q + Q(1, 2)).numerator // (q + Q(1, 2)).denominator)

def short_lift(M, target, formal):
    """An exact integer preimage, shortened only by formal zero rows."""
    rows = [list(map(int, M.row(i))) + [-int(target[i])] for i in range(M.rows)]
    K = kernel(rows, M.cols + 1)
    g, c = (0, [0] * (M.cols + 1))
    for v in K:
        gg, a, b = egcd(g, v[-1])
        c = [a * x + b * y for x, y in zip(c, v)]
        g = gg
    if not g == c[-1] == 1:
        raise AssertionError('exact arithmetic obligation failed at source line 54')
    c = c[:-1]
    for _ in range(8):
        changed = False
        for v in formal:
            q = nearest(Q(sum((x * y for x, y in zip(c, v))), sum((x * x for x in v))))
            if q:
                c = [x - q * y for x, y in zip(c, v)]
                changed = True
        if not changed:
            break
    if not M * Matrix(c) == target:
        raise AssertionError('exact arithmetic obligation failed at source line 67')
    return c

def prepare():
    M = matrix(WORD)
    H = hermite_normal_form(M)
    if not H == Matrix([[6, 0, 0, 0, 0, 0, 4, 1], [0, 4, 0, 0, 0, 0, 0, 0], [0, 0, 1296, 810, 0, 0, 822, 3], [0, 0, 0, 8, 0, 0, 4, 0], [0, 0, 0, 0, 18, 0, 0, 9], [0, 0, 0, 0, 0, 4, 0, 0], [0, 0, 0, 0, 0, 0, 36, 9], [0, 0, 0, 0, 0, 0, 0, 4]]):
        raise AssertionError('exact arithmetic obligation failed at source line 74')
    Hi = H.inv()
    if not all((t.q == 1 for t in Hi * M)):
        raise AssertionError('exact arithmetic obligation failed at source line 85')
    formal = Matrix(kernel(M.tolist(), M.cols)).lll().tolist()
    R = Matrix.hstack(*(Matrix(short_lift(M, H.col(i), formal)) for i in range(8)))
    if not M * R == H:
        raise AssertionError('exact arithmetic obligation failed at source line 88')
    return (M, H, Hi, R, formal)

def representative(u, modulus):
    r = u % modulus
    return r - modulus if r > modulus // 2 else r

def lift(y, u, v, Hi, R):
    if not (y % 256 == 172 and u % 2 and ((y * u + v) % 256 == 0)):
        raise AssertionError('exact arithmetic obligation failed at source line 98')
    r0, r1, r2 = (representative(u, 6), representative(3 * u, 162), 9)
    target = Matrix([r0, -y * r0, r1, -y * r1, r2, -y * r2, 9 * u, 9 * v])
    q = Hi * target
    if not all((t.q == 1 for t in q)):
        raise AssertionError('exact arithmetic obligation failed at source line 102')
    c = list(map(int, R * q))
    return (c, (r0, r1, r2))

def valuation(a):
    if not a:
        raise AssertionError('exact arithmetic obligation failed at source line 108')
    return (abs(a) & -abs(a)).bit_length() - 1

def high_row(z, T, y, aT, ET, Hi, R, epsilon=Q(1, 4)):
    M = T + 8
    threshold = 2 * Q(z + 1) / epsilon
    while Q(2 ** M, aT * z) < threshold:
        M += 1
    a = Q(2 ** M, aT * z)
    u = 2 * nearest((a - 1) / 2) + 1
    v = 2 ** (M - T) - y * u
    c, roots = lift(y, u, v, Hi, R)
    P = prefixes(WORD)
    if not all((out(P, c, i)[0] * y + out(P, c, i)[1] == 0 for i in range(3))):
        raise AssertionError('exact arithmetic obligation failed at source line 123')
    if not out(P, c, 3) == (9 * u, 9 * v):
        raise AssertionError('exact arithmetic obligation failed at source line 124')
    F = (9 * aT * u, 9 * (ET * u + 2 ** T * v))
    primitive = (aT * u, 2 ** M - z * aT * u)
    if not F == tuple((9 * x for x in primitive)):
        raise AssertionError('exact arithmetic obligation failed at source line 127')
    if not (gcd(*primitive) == 1 and gcd(*F) == 9):
        raise AssertionError('exact arithmetic obligation failed at source line 128')
    if not F[0] * z + F[1] == 9 * 2 ** M:
        raise AssertionError('exact arithmetic obligation failed at source line 129')
    quality = Q(2 ** M, sum(map(abs, primitive)))
    if not quality >= (1 - epsilon) * z:
        raise AssertionError('exact arithmetic obligation failed at source line 131')
    return dict(z=z, T=T, y=y, C_T=str(Q(ET, aT)), local_target=[u, v], roots=roots, c=c, price=sum(map(abs, c)), raw=F, primitive=primitive, content=9, precision=M, quality=str(quality), ceiling_fraction=str(quality / z))

def fixed_word_tests(Hi, R):
    P = prefixes(WORD)
    count = 0
    samples = []
    for h in (0, 1, 2, 7, 14, 81, 10 ** 12):
        y = 4012 + 4096 * h
        _, PP, word = orbit(y, N)
        if not (word == WORD and PP == P):
            raise AssertionError('exact arithmetic obligation failed at source line 145')
        for u in (-163, -81, -3, -1, 1, 3, 9, 81, 163, 1000001):
            for t in (-19, -1, 0, 1, 23):
                v = -y * u + 256 * t
                c, roots = lift(y, u, v, Hi, R)
                if not all((out(P, c, i) == (roots[i], -y * roots[i]) for i in range(3))):
                    raise AssertionError('exact arithmetic obligation failed at source line 150')
                if not out(P, c, 3) == (9 * u, 9 * v):
                    raise AssertionError('exact arithmetic obligation failed at source line 151')
                if not sum(c) % 2 == 1:
                    raise AssertionError('exact arithmetic obligation failed at source line 152')
                count += 1
    for z in (28, 61356, 69026, 704, 77032, 837800, 670617280, 9780657631):
        st, pref, word = orbit(z, 1000)
        found = 0
        for T in range(1000 - N + 1):
            if word[T:T + N] == WORD:
                y = int(st[T])
                rec = high_row(z, T, y, *pref[T], Hi, R)
                if not all((sum((rec['c'][j] * (pref[T + j + i][0] * z + pref[T + j + i][1]) for j in range(S + 1))) == 0 for i in range(3))):
                    raise AssertionError('exact arithmetic obligation failed at source line 163')
                if not tuple((sum((rec['c'][j] * pref[T + j + 3][k] for j in range(S + 1))) for k in (0, 1))) == tuple(rec['raw']):
                    raise AssertionError('exact arithmetic obligation failed at source line 165')
                samples.append(rec)
                found += 1
        if z == 61356:
            if not found >= 1:
                raise AssertionError('exact arithmetic obligation failed at source line 170')
    return (count, samples)

def modular_rank(M, p=1000003):
    a = [[int(x) % p for x in row] for row in M.tolist()]
    r = 0
    for j in range(M.cols):
        k = next((k for k in range(r, M.rows) if a[k][j]), None)
        if k is None:
            continue
        a[r], a[k] = (a[k], a[r])
        inv = pow(a[r][j], -1, p)
        a[r] = [v * inv % p for v in a[r]]
        for k in range(r + 1, M.rows):
            q = a[k][j]
            if q:
                a[k] = [(x - q * y) % p for x, y in zip(a[k], a[r])]
        r += 1
        if r == M.rows:
            return r
    return M.rank()

def sccs(graph):
    index, stack, on, inds, lows, components = (0, [], set(), {}, {}, [])

    def visit(v):
        nonlocal index
        inds[v] = lows[v] = index
        index += 1
        stack.append(v)
        on.add(v)
        for w in graph[v]:
            if w not in inds:
                visit(w)
                lows[v] = min(lows[v], lows[w])
            elif w in on:
                lows[v] = min(lows[v], inds[w])
        if lows[v] == inds[v]:
            comp = []
            while True:
                w = stack.pop()
                on.remove(w)
                comp.append(w)
                if w == v:
                    break
            components.append(comp)
    for v in graph:
        if v not in inds:
            visit(v)
    return components

def occurrence_test(length=12, n=3):
    words = [''.join(w) for w in product('EC', repeat=length) if 'CC' not in ''.join(w) and 'EEE' not in ''.join(w)]
    records = [(w, modular_rank(matrix(w, n=n))) for w in words]
    graph = {w[:-1]: [] for w in words}
    graph.update({w[1:]: [] for w in words})
    for w, rank in records:
        if rank < 2 * (n + 1):
            graph[w[:-1]].append(w[1:])
    recurrent = []
    for comp in sccs(graph):
        cset = set(comp)
        edges = [(v, w) for v in comp for w in graph[v] if w in cset]
        if len(comp) > 1 or edges:
            recurrent.append(dict(vertices=sorted(comp), edges=edges, branching=any((sum((w in cset for w in graph[v])) > 1 for v in comp))))
    macro = ''.join(('EEC' * 3 + 'EC' if k.bit_count() % 2 == 0 else 'EEC' * 4 for k in range(32)))
    if not (WORD not in macro and 'CC' not in macro and ('EEE' not in macro)):
        raise AssertionError('exact arithmetic obligation failed at source line 246')
    return dict(length=length, delay=n, words=len(records), full_rank=sum((r == 2 * (n + 1) for _, r in records)), ranks=records, bad_recurrent_components=recurrent, selected_template_avoiding_macro=macro)

def controls():
    fixed = matrix('E' * 12, p=3, beta=-1)
    if not fixed.rank() == 1:
        raise AssertionError('exact arithmetic obligation failed at source line 255')
    source = next((y for y in range(1, 3 * 2 ** N + 1) if y % 3 == 1 and orbit(y, N, p=5)[2] == WORD))
    states, P, tape = orbit(source, N, p=5)
    M = matrix(WORD, p=5)
    if not P == prefixes(WORD, p=5):
        raise AssertionError('exact arithmetic obligation failed at source line 260')
    H = hermite_normal_form(M)
    D = smith_normal_form(M, domain=ZZ)
    return dict(signed_vanishing_fixed_point_stack_rank=fixed.rank(), quinary_source=source, native_lattice_remainder=source % 3, quinary_stack_rank=M.rank(), quinary_HNF=H.tolist(), quinary_Smith=[D[i, i] for i in range(8)])

def main():
    M, H, Hi, R, formal = prepare()
    count, rows = fixed_word_tests(Hi, R)
    result = dict(word=WORD, source_class='4012 modulo 4096', M=M.tolist(), H=H.tolist(), right_lifts=R.tolist(), formal_kernel=formal, exact_lift_tests=count, original_source_rows=rows, occurrence=occurrence_test(), controls=controls())
    Path(sys.argv[1]).write_text(json.dumps(result, indent=2, default=int) + '\n')
    print(json.dumps(dict(exact_lift_tests=count, original_rows=len(rows), samples=[{k: v for k, v in r.items() if k not in ('c', 'raw', 'primitive')} for r in rows[:4]], occurrence={k: v for k, v in result['occurrence'].items() if k not in ('ranks', 'selected_template_avoiding_macro')}, controls=result['controls']), indent=2, default=int))
if __name__ == '__main__':
    main()
