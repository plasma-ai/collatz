"""Finite certificate for cofinal three-zero banks on EC/EEC tapes.

This checks all words in the specified finite language. It makes no
claim that an ordinary divergent integer with such a tape exists.
"""
from fractions import Fraction as Q
from math import gcd, lcm
from pathlib import Path
import json
import sys
from sympy import Matrix
from sympy.matrices.normalforms import hermite_normal_form
from formal_stacks import matrix, prefixes, modular_rank, sccs, short_lift, representative, nearest, valuation
from integer_lattice import egcd, kernel, orbit

def allowed(length):
    words = ['']
    for _ in range(length):
        words = [w + c for w in words for c in 'EC' if not (w + c).endswith('CC') and (not (w + c).endswith('EEE'))]
    return words

def source_residue(word):
    y = 0
    for i, letter in enumerate(word):
        if orbit(y, i + 1)[2][-1] != letter:
            y += 2 ** i
    if not orbit(y, len(word))[2] == word:
        raise AssertionError('exact arithmetic obligation failed at source line 32')
    return y

def out(P, c, i):
    return tuple((sum((c[j] * P[j + i][k] for j in range(len(c)))) for k in (0, 1)))

def exponent(H):
    e = lcm(*(int(q.q) for q in H.inv()))
    if not all((q.q == 1 for q in e * H.inv())):
        raise AssertionError('exact arithmetic obligation failed at source line 43')
    return e

def prepare(word):
    n, S = (3, len(word) - 3)
    P = prefixes(word)
    M = matrix(word)
    pivots = M.rref()[1]
    minor = int(M[:, list(pivots)].det())
    if not minor:
        raise AssertionError('exact arithmetic obligation failed at source line 53')
    H = hermite_normal_form(M)
    Hi = H.inv()
    if not all((q.q == 1 for q in Hi * M)):
        raise AssertionError('exact arithmetic obligation failed at source line 56')
    formal = Matrix(kernel(M.tolist(), M.cols)).lll().tolist()
    R = Matrix.hstack(*(Matrix(short_lift(M, H.col(i), formal)) for i in range(8)))
    if not M * R == H:
        raise AssertionError('exact arithmetic obligation failed at source line 59')
    e = exponent(H)
    s, odd = (valuation(e), e // 2 ** valuation(e))
    if not s <= len(word):
        raise AssertionError('exact arithmetic obligation failed at source line 62')
    y = source_residue(word)
    evals = [[P[j + i][0] * y + P[j + i][1] for j in range(S + 1)] for i in range(n)]
    K = kernel(evals, S + 1)
    outputs = Matrix([out(P, c, n) for c in K]).T
    O = hermite_normal_form(outputs)
    if not O.rows == O.cols == 2:
        raise AssertionError('exact arithmetic obligation failed at source line 68')
    j = next((j for j in range(2) if O[0, j] % 2))
    r = valuation(int(O.det()))
    phase = int(O[1, j]) * pow(int(O[0, j]), -1, 2 ** r) % 2 ** r
    if not (phase + y) % 2 ** r == 0:
        raise AssertionError('exact arithmetic obligation failed at source line 72')
    if not all((q.q == 1 for q in O.inv() * outputs)):
        raise AssertionError('exact arithmetic obligation failed at source line 74')
    formal_output = Matrix(kernel(outputs.tolist(), outputs.cols)).tolist() if outputs.cols > 2 else []
    lifts = []
    for i in range(2):
        w = short_lift(outputs, O.col(i), formal_output)
        c = [sum((w[k] * K[k][j] for k in range(len(K)))) for j in range(S + 1)]
        if not out(P, c, n) == tuple(map(int, O.col(i))):
            raise AssertionError('exact arithmetic obligation failed at source line 80')
        if not all((out(P, c, i)[0] * y + out(P, c, i)[1] == 0 for i in range(n))):
            raise AssertionError('exact arithmetic obligation failed at source line 81')
        lifts.append(c)
    cert = dict(word=word, y=y, pivot_columns=pivots, minor=minor, H=H.tolist(), right_lifts=R.tolist(), annihilator=e, dyadic_exponent=s, odd_exponent=odd, output_H=O.tolist(), output_lifts=lifts, r=r, phase=phase)
    return dict(P=P, M=M, H=H, Hi=Hi, R=R, e=e, s=s, odd=odd, r=r, cert=cert)

def generic_lift(y, u, v, data):
    P, S, n = (data['P'], len(data['P']) - 4, 3)
    if not (u % 2 and (y * u + v) % 2 ** data['r'] == 0):
        raise AssertionError('exact arithmetic obligation failed at source line 92')
    rows = [[P[j + i][0] * y + P[j + i][1] for j in range(S + 1)] + [0] for i in range(n)]
    rows += [[P[j + n][0] for j in range(S + 1)] + [-u], [P[j + n][1] for j in range(S + 1)] + [-v]]
    K = kernel(rows, S + 2)
    g, c = (0, [0] * (S + 2))
    for w in K:
        gg, a, b = egcd(g, w[-1])
        c = [a * x + b * y for x, y in zip(c, w)]
        g = gg
    if not (g == c[-1] and g % 2):
        raise AssertionError('exact arithmetic obligation failed at source line 105')
    modulus = 2 ** data['s']
    inv = pow(g, -1, modulus)
    roots = [representative(out(P, c[:-1], i)[0] * inv, modulus) for i in range(3)]
    if not all((r % 2 for r in roots)):
        raise AssertionError('exact arithmetic obligation failed at source line 109')
    target = Matrix([q for r in roots for q in (r, -y * r)] + [u, v])
    q = data['Hi'] * (data['odd'] * target)
    if not all((x.q == 1 for x in q)):
        raise AssertionError('exact arithmetic obligation failed at source line 112')
    paid = list(map(int, data['R'] * q))
    if not all((out(P, paid, i) == (data['odd'] * roots[i], -y * data['odd'] * roots[i]) for i in range(3))):
        raise AssertionError('exact arithmetic obligation failed at source line 114')
    if not out(P, paid, 3) == (data['odd'] * u, data['odd'] * v):
        raise AssertionError('exact arithmetic obligation failed at source line 115')
    return (paid, roots)

def high_row(z, T, y, aT, ET, data, epsilon=Q(1, 4)):
    m = T + data['r']
    threshold = 2 * Q(z + 1) / epsilon
    while Q(2 ** m, aT * z) < threshold:
        m += 1
    a = Q(2 ** m, aT * z)
    u = 2 * nearest((a - 1) / 2) + 1
    v = 2 ** (m - T) - y * u
    c, roots = generic_lift(y, u, v, data)
    f = (aT * u, 2 ** m - z * aT * u)
    raw = (data['odd'] * f[0], data['odd'] * f[1])
    if not (gcd(*f) == 1 and gcd(*raw) == data['odd']):
        raise AssertionError('exact arithmetic obligation failed at source line 130')
    if not raw[0] * z + raw[1] == data['odd'] * 2 ** m:
        raise AssertionError('exact arithmetic obligation failed at source line 131')
    quality = Q(2 ** m, sum(map(abs, f)))
    if not quality >= (1 - epsilon) * z:
        raise AssertionError('exact arithmetic obligation failed at source line 133')
    return dict(z=z, T=T, y=y, word=data['cert']['word'], C_T=str(Q(ET, aT)), local_target=[u, v], roots=roots, c=c, price=sum(map(abs, c)), primitive=f, raw=raw, content=data['odd'], precision=m, quality=str(quality), ceiling_fraction=str(quality / z))

def occurrence_certificate(good):
    words = allowed(12)
    graph = {w[:-1]: [] for w in words}
    graph.update({w[1:]: [] for w in words})
    for w in words:
        if w not in good:
            graph[w[:-1]].append(w[1:])
    comps = sccs(graph)
    cidx = {v: i for i, c in enumerate(comps) for v in c}
    edges = [(v, w) for v in graph for w in graph[v]]
    cycles = []
    for i, c in enumerate(comps):
        internal = [(v, w) for v, w in edges if cidx[v] == cidx[w] == i]
        if len(c) > 1 or internal:
            if not len(internal) == len(c):
                raise AssertionError('exact arithmetic obligation failed at source line 154')
            if not all((sum((a == v for a, b in internal)) == 1 for v in c)):
                raise AssertionError('exact arithmetic obligation failed at source line 155')
            cycles.append(dict(vertices=sorted(c), edges=internal))
    if not sorted((len(c['vertices']) for c in cycles)) == [2, 3]:
        raise AssertionError('exact arithmetic obligation failed at source line 157')
    if not all((cidx[v] == cidx[w] or cidx[v] > cidx[w] for v, w in edges)):
        raise AssertionError('exact arithmetic obligation failed at source line 160')
    return dict(words=words, good=sorted(good), edges=edges, component_potential=cidx, recurrent_cycles=cycles)

def single_transition_tests():
    from sympy import symbols, simplify
    qsym = symbols('q')
    beta = [-16, -8, 0, 2, 1]
    rank_nine_minors = []
    for word in ('EC' * 3 + 'EEC' * 3, 'EEC' * 3 + 'EC' * 3):
        M = matrix(word, n=4)
        rows = list(M.T.rref()[1])
        cols = list(M.rref()[1])
        if not len(rows) == len(cols) == 9:
            raise AssertionError('exact arithmetic obligation failed at source line 174')
        minor = int(M.extract(rows, cols).det())
        if not minor:
            raise AssertionError('exact arithmetic obligation failed at source line 176')
        rank_nine_minors.append(dict(word=word, rows=rows, columns=cols, minor=minor))
    symbolic_boundaries = []
    for first, second in (('EC', 'EEC'), ('EEC', 'EC')):
        P = {0: (Q(1), 2 * qsym - 2 if first == 'EC' else 4 - 4 * qsym)}
        for j in range(-1, -5, -1):
            a, b = P[j + 1]
            letter = first[j % len(first)]
            P[j] = (a / 3, b / 3) if letter == 'E' else (a, b - qsym * Q(2) ** j)
        for j in range(4):
            a, b = P[j]
            P[j + 1] = (3 * a, 3 * b) if second[j % len(second)] == 'E' else (a, b + qsym * 2 ** j)
        alpha = [15 * qsym - 32, 9 * qsym - 16, 0, 4 - 3 * qsym, 2 - Q(5, 3) * qsym] if first == 'EC' else [64 - 81 * qsym, 32 - 39 * qsym, 0, -8 + 9 * qsym, -4 + Q(13, 3) * qsym]
        for j in range(-4, 0):
            value = simplify(sum((alpha[i] * P[j + i][0] + beta[i] * P[j + i][1] for i in range(5))))
            if not value == 0:
                raise AssertionError('exact arithmetic obligation failed at source line 192')
            symbolic_boundaries.append(dict(first=first, offset=j, value=str(value)))
    q1, q2 = symbols('q1 q2')
    gamma = Matrix([15, 9, 0, -3, -Q(5, 3)])
    delta = Matrix([-81, -39, 0, 9, Q(13, 3)])
    bvec = Matrix(beta)
    if not 6 * bvec + gamma == delta:
        raise AssertionError('exact arithmetic obligation failed at source line 198')
    alpha1 = 2 * bvec + q1 * gamma
    alpha2 = (2 - 6 * q1) * bvec + q1 * q2 * delta
    if not all((simplify(x) == 0 for x in alpha1 - alpha2 - q1 * (1 - q2) * delta)):
        raise AssertionError('exact arithmetic obligation failed at source line 201')
    records = []
    count = 0
    for first, second in (('EC', 'EEC'), ('EEC', 'EC')):
        for k in (2, 3, 5, 8, 13):
            q = Q(4, 3) ** k if first == 'EC' else Q(8, 9) ** k
            alpha = [15 * q - 32, 9 * q - 16, 0, 4 - 3 * q, 2 - Q(5, 3) * q] if first == 'EC' else [64 - 81 * q, 32 - 39 * q, 0, -8 + 9 * q, -4 + Q(13, 3) * q]
            word = first * k + second * (k + 3)
            M = matrix(word, n=4)
            rel = Matrix([q for pair in zip(alpha, beta) for q in pair])
            if not M.T * rel == Matrix.zeros(M.cols, 1):
                raise AssertionError('exact arithmetic obligation failed at source line 212')
            rank = M.rank()
            if not rank <= 9:
                raise AssertionError('exact arithmetic obligation failed at source line 214')
            count += M.cols
            records.append(dict(first=first, second=second, k=k, q=str(q), relation=[str(x) for x in rel], rank=rank))
    repaired = []
    for k in (2, 3, 5, 8, 13):
        word = 'EC' * k + 'EEC' * (2 * k) + 'EC' * (k + 1)
        M = matrix(word, n=4)
        if not M.rank() == 10:
            raise AssertionError('exact arithmetic obligation failed at source line 224')
        repaired.append(dict(k=k, length=len(word), rank=10))
    control = ''.join(('EC' * j + 'EEC' * (10 * j) for j in range(1, 9)))
    if not ('CC' not in control and 'EEE' not in control):
        raise AssertionError('exact arithmetic obligation failed at source line 230')
    if not Q(3, 4) * Q(9, 8) ** 10 > 1:
        raise AssertionError('exact arithmetic obligation failed at source line 231')
    return dict(column_identities=count, rank_nine_minors=rank_nine_minors, symbolic_boundary_identities=symbolic_boundaries, transversality='alpha1-alpha2=q1*(1-q2)*delta', relations=records, adaptive_two_transition_tests=repaired, control_prefix=control, scope='Formal growing-block control; no ordinary infinite realizer is asserted.')

def adaptive_paid_tests():
    records = []
    for k in (2, 3):
        word = 'EC' * k + 'EEC' * (2 * k) + 'EC' * (k + 1)
        y = source_residue(word)
        P = prefixes(word)
        n, S = (4, len(word) - 4)
        M = matrix(word, n=n)
        H = hermite_normal_form(M)
        e = exponent(H)
        zeros = [[P[j + i][0] * y + P[j + i][1] for j in range(S + 1)] for i in range(n)]
        K = kernel(zeros, S + 1)
        O = hermite_normal_form(Matrix([out(P, c, n) for c in K]).T)
        oddcol = next((j for j in range(2) if O[0, j] % 2))
        r = valuation(int(O.det()))
        phase = int(O[1, oddcol]) * pow(int(O[0, oddcol]), -1, 2 ** r) % 2 ** r
        if not (phase + y) % 2 ** r == 0:
            raise AssertionError('exact arithmetic obligation failed at source line 256')
        m = r
        while Q(2 ** m, y) < 8 * (y + 1):
            m += 1
        u = 2 * nearest((Q(2 ** m, y) - 1) / 2) + 1
        v = 2 ** m - y * u
        rows = [z + [0] for z in zeros] + [[P[j + n][0] for j in range(S + 1)] + [-u], [P[j + n][1] for j in range(S + 1)] + [-v]]
        J = kernel(rows, S + 2)
        g, c = (0, [0] * (S + 2))
        for w in J:
            gg, a, b = egcd(g, w[-1])
            c = [a * x + b * y for x, y in zip(c, w)]
            g = gg
        if not (g == c[-1] and g % 2):
            raise AssertionError('exact arithmetic obligation failed at source line 270')
        c = c[:-1]
        initial_price = sum(map(abs, c))
        affine_rows = zeros + [[P[j + n][0] for j in range(S + 1)], [P[j + n][1] for j in range(S + 1)]]
        basis = Matrix(kernel(affine_rows, S + 1)).lll().tolist()
        ortho = []
        for b in basis:
            orthogonal = list(map(Q, b))
            for w in ortho:
                mu = sum((x * y for x, y in zip(orthogonal, w))) / sum((x * x for x in w))
                orthogonal = [x - mu * y for x, y in zip(orthogonal, w)]
            ortho.append(orthogonal)
        for b, w in reversed(list(zip(basis, ortho))):
            mu = nearest(sum((x * y for x, y in zip(c, w))) / sum((x * x for x in w)))
            c = [x - mu * y for x, y in zip(c, b)]
        for _ in range(12):
            changed = False
            for b in basis:
                breaks = sorted(((Q(-x, y), abs(y)) for x, y in zip(c, b) if y))
                total = sum((weight for _, weight in breaks))
                acc = 0
                for x, weight in breaks:
                    acc += weight
                    if 2 * acc >= total:
                        floor = x.numerator // x.denominator
                        break
                candidates = [c] + [[x + t * y for x, y in zip(c, b)] for t in (floor, floor + 1)]
                best = min(candidates, key=lambda v: sum(map(abs, v)))
                if sum(map(abs, best)) < sum(map(abs, c)):
                    c = best
                    changed = True
            if not changed:
                break
        F = out(P, c, n)
        if not (F == (g * u, g * v) and gcd(*F) == g and (F[0] * y + F[1] == g * 2 ** m)):
            raise AssertionError('exact arithmetic obligation failed at source line 307')
        if not all((out(P, c, i)[0] * y + out(P, c, i)[1] == 0 for i in range(n))):
            raise AssertionError('exact arithmetic obligation failed at source line 308')
        quality = Q(2 ** m, abs(u) + abs(v))
        if not quality >= Q(3, 4) * y:
            raise AssertionError('exact arithmetic obligation failed at source line 310')
        records.append(dict(k=k, word=word, y=y, span=S, delay=n, formal_rank=M.rank(), formal_annihilator=e, formal_odd_exponent=e // 2 ** valuation(e), output_H=O.tolist(), precision_floor=r, c=c, price=sum(map(abs, c)), initial_Bezout_price=initial_price, primitive=[u, v], full_content=g, precision=m, quality=str(quality), scope='Exact charged lift; no minimal-price claim.'))
    return records

def adaptive_conductor_tests():
    beta = [-16, -8, 0, 2, 1]
    records = []
    for r in (2, 3, 4, 6):
        for s in (2, 3, 5, 8):
            word = 'EC' * r + 'EEC' * s + 'EC' * 3
            q = Q(4, 3) ** r
            alpha = [15 * q - 32, 9 * q - 16, 0, 4 - 3 * q, 2 - Q(5, 3) * q]
            rel = [int(3 ** (r + 1) * x) for pair in zip(alpha, beta) for x in pair]
            if not gcd(*rel) == 1:
                raise AssertionError('exact arithmetic obligation failed at source line 330')
            M = matrix(word, n=4)
            values = list(map(int, M.T * Matrix(rel)))
            content = gcd(*values)
            expected = 2 * 4 ** r * 3 ** (r + 1) * (9 ** s - 8 ** s)
            if not content == expected:
                raise AssertionError('exact arithmetic obligation failed at source line 335')
            e = exponent(hermite_normal_form(M))
            if not e % expected == 0:
                raise AssertionError('exact arithmetic obligation failed at source line 337')
            records.append(dict(r=r, s=s, functional_content=content, odd_functional_conductor=3 ** (r + 1) * (9 ** s - 8 ** s), formal_annihilator=e, odd_formal_annihilator=e // 2 ** valuation(e)))
    return records

def main():
    words = allowed(12)
    good = [w for w in words if w[0] == 'E' and modular_rank(matrix(w)) == 8]
    if not (len(words) == 49 and len(good) == 20):
        raise AssertionError('exact arithmetic obligation failed at source line 348')
    data = {w: prepare(w) for w in good}
    occurrence = occurrence_certificate(set(good))
    tests = []
    lift_count = 0
    for d in data.values():
        y0 = d['cert']['y']
        for shift in (0, 1, 7, 10 ** 6):
            y = y0 + 4096 * shift
            if not orbit(y, 12)[2] == d['cert']['word']:
                raise AssertionError('exact arithmetic obligation failed at source line 358')
            for u in (-9, -1, 1, 3, 17):
                for h in (-3, 0, 1, 4):
                    v = -y * u + 2 ** d['r'] * h
                    generic_lift(y, u, v, d)
                    lift_count += 1
    for z in (28, 61356, 69026, 704, 77032, 837800, 670617280, 9780657631):
        states, pref, tape = orbit(z, 800)
        available = [T for T in range(789) if tape[T:T + 12] in data]
        chosen = available[:2] + available[-2:] if len(available) > 4 else available
        for T in sorted(set(chosen)):
            d = data[tape[T:T + 12]]
            rec = high_row(z, T, int(states[T]), *pref[T], d)
            if not all((sum((rec['c'][j] * (pref[T + j + i][0] * z + pref[T + j + i][1]) for j in range(10))) == 0 for i in range(3))):
                raise AssertionError('exact arithmetic obligation failed at source line 373')
            raw = tuple((sum((rec['c'][j] * pref[T + j + 3][k] for j in range(10))) for k in (0, 1)))
            if not raw == tuple(rec['raw']):
                raise AssertionError('exact arithmetic obligation failed at source line 376')
            tests.append(rec)
    result = dict(templates=[d['cert'] for d in data.values()], occurrence=occurrence, finite_lift_tests=lift_count, original_source_rows=tests, single_transition=single_transition_tests(), adaptive_paid_rows=adaptive_paid_tests(), adaptive_conductor_tests=adaptive_conductor_tests())
    Path(sys.argv[1]).write_text(json.dumps(result, indent=2, default=int) + '\n')
    print(json.dumps(dict(templates=len(good), finite_lift_tests=lift_count, original_source_rows=len(tests), sources=sorted(set((t['z'] for t in tests))), precision_range=[min((t['precision'] for t in tests)), max((t['precision'] for t in tests))], sampled_prices=[(t['z'], t['T'], t['price'], t['content'], t['ceiling_fraction']) for t in tests[:4]], single_transition_column_tests=result['single_transition']['column_identities'], adaptive_paid=[(r['k'], r['y'], r['price'], r['full_content']) for r in result['adaptive_paid_rows']], adaptive_tests=result['single_transition']['adaptive_two_transition_tests']), indent=2, default=int))
if __name__ == '__main__':
    main()
