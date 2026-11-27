"""Exact replay of fixed-axis and tail cone forms; no optimization claims."""
import json
from fractions import Fraction as Q

from .common import ASSETS, need
from .lattice import I_value, Source, integer_source, normal_basis, wnorm
from .literal_words import literal, realize
from .pd_density import bursts, depth

RHO = Q(2, 3)


def evaluate(poly, rho=RHO):
    return sum(Q(x) * rho**a for a, x in enumerate(poly))


def coordinates(form, mass=Q(0), rho=RHO):
    p0, p1, p2 = (evaluate(p, rho) for p in form)
    return (p0 + mass * p1 + mass * mass * p2, -p1 - 2 * mass * p2, p2)


def in_cone(point):
    return all(x >= 0 for x in point) and any(point)


def checked_form(form, caps, source, contact):
    need(len(form) == 3, 'three complete coefficient polynomials')
    for j, poly in enumerate(form):
        need(all(type(x) is int for x in poly), 'all original coefficients integral')
        need(not any(poly[caps[j] + 1:]), 'complete degree cap')
    need(not any(source.series(form, contact)), 'all contact rows vanish')


def paths():
    word, starts, _, _ = bursts(5)
    c, C = literal(word), realize(word) + 1
    actual, actual_C, _ = integer_source(C - 1, sum(word))
    need(actual_C == C and actual == c[:sum(word)], 'one unchanged ordinary literal realizer')
    rows = json.loads((ASSETS / 'positive_cone_paths.json').read_text())
    need([r['m'] for r in rows] == [5, 14, 26, 56], 'three complete endpoint paths and C28 native form')
    ds = depth(word)
    for pos, row in enumerate(rows):
        m, source_C = row['m'], int(row['C'])
        if pos < 3:
            need(source_C == C and C.bit_length() == 295, 'same finite C at every P10 cut')
            U = sum(word[:starts[pos] + ds[starts[pos]]])
            need(2 * (m - 1) == 2 * (U // 2), 'pd odd endpoint to normal order')
            source_c = c
            M = evaluate(c[:m - 1])
            D = sum(bool(x) for x in c[:2 * m - 2])
            allowance = (1 + M)**2 * Q(4, 3)**D
            need((Q(row['M']), row['D'], Q(row['allowance'])) == (M, D, allowance), 'complete endpoint allowance')
            need([r['o'] for r in row['stages']] == list(range(m - 2, -1, -1)), 'every cap stage retained')
        else:
            need(source_C == 28, 'original C28 source')
            source_c = integer_source(27, 2 * m + 2)[0]
            need(len(row['stages']) == 1, 'one C28 native cone witness')
        source = Source(source_c, source_C)
        for rec in row['stages']:
            need(rec['found'], 'a concrete cone representative is present')
            caps = tuple(rec['caps'])
            o = rec.get('o', 0)
            need(caps == (m - 1 + o, m - 2, m - 2 - o), 'specified full cap stage')
            form = rec['form']
            checked_form(form, caps, source, 2 * m - 2)
            point = coordinates(form)
            need(in_cone(point), 'fixed-axis point image has all required signs')
            need(wnorm(form) == Q(rec['norm']), 'full weighted coefficient price')
            need(sum(point) == Q(rec['pi']), 'separate evaluated price')
            value = I_value(form, source_C, max(caps) + 1)
            need(value == int(rec['I']) and value > 0, 'complete original source integer is positive')
        if pos < 3:
            need(Q(row['stages'][-1]['norm']) <= allowance, 'native endpoint is within the proposed allowance')
    return c, C


def tail_lifts(c, C):
    rows = json.loads((ASSETS / 'tail_cone_lifts.json').read_text())
    need([r['m'] for r in rows] == [14, 26, 36], 'all retained full tail-cone lifts')
    rows += [json.loads((ASSETS / 'tail_cone_witness.json').read_text())]
    for row in rows:
        m, form = row['m'], row['form']
        mass = evaluate(c[:m - 1])
        need(int(row['C']) == C and Q(row['M']) == mass, 'unchanged source and complete prefix mass')
        checked_form(form, (m - 1, m - 2, m - 2), Source(c, C), 2 * m - 2)
        point = coordinates(form, mass)
        need(in_cone(point) and list(map(str, point)) == row['cone'], 'complete tail-cone signs')
        price = row.get('cone_price', row.get('pi'))
        need(sum(point) == Q(price), 'exact evaluated tail-cone price')
        need(wnorm(form) == Q(row['norm']), 'full integer tail-cone lift price')
        need(I_value(form, C, m) == int(row['I']) and int(row['I']) > 0, 'retained positive original tail-cone value')
    # A direct repair of the tail sign restriction, requiring no solver.
    form = [[0] * 14, [0] * 14, [0] * 12 + [1, 0]]
    checked_form(form, (13, 12, 12), Source(c, C), 26)
    need(in_cone(coordinates(form)) and not in_cone(coordinates(form, evaluate(c[:13]))), 'z^12 X^2 separates the two cones')
    need(wnorm(form) == RHO**12, 'exact full monomial price')


def controls():
    m, N, C = 4, 6, 3 + 2**12
    c, actual_C, _ = integer_source(C - 1, N + 2)
    need(actual_C == C and c[:N] == [2**k for k in range(N)], 'ordinary finite cycle-prefix source')
    basis = normal_basis(Source(c, C), m)
    need(all(I_value(A, 3, m) == 0 for A in basis), 'entire point image has the negative root -3')
    form = [[-1, 0, 0, 0], [1, -2, 0, 0], [0] * 4]
    checked_form(form, (3, 2, 2), Source(c, C), N)
    need(wnorm(form) == Q(10, 3) and I_value(form, C, m) == 9 * 2**12, 'selected finite source despite empty positive cone')
    for m, q, C, c in [
        (5, RHO, 3, [2**k for k in range(20)]),
        (7, RHO, -9, [2**(k // 2) if k % 2 == 0 else 0 for k in range(24)]),
        (7, Q(2, 5), 4, [0 if k < 2 or k % 2 else 7 * 8**((k - 2) // 2) for k in range(24)]),
    ]:
        basis = normal_basis(Source(c, None), m)
        need(all(sum(evaluate(p, q) * (-C)**j for j, p in enumerate(A)) == 0 for A in basis), 'entire cycle-root source image remains zero')
    derived = [[-193, 288], [1], [0]]
    need(sum(coordinates(derived)[j] * 63**j for j in range(3)) == -64, 'C63 derivative retains its full source factor')
    need(in_cone(coordinates([[193, -288], [-1], [0]])), 'changing sign does not create additional contact')


def main():
    c, C = paths()
    tail_lifts(c, C)
    controls()
    print('43 full coefficient axis-cone forms, tail lifts and original-source controls passed')
