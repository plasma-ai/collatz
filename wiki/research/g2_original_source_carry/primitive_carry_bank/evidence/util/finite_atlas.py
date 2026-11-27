"""Bounded exact affine atlas experiment; no unrestricted supplier claim.

Lookahead states are k future block labels, and each edge emits a word with
the input block's exact length and odd count. Rational guards and original
payment are separate from feasibility of these affine equations.
"""
from .core import require
from itertools import product, combinations
from fractions import Fraction as F
from math import gcd, lcm
import json
import z3

def dep(w):
    e = 0
    for j, b in enumerate(w):
        e = 3 * e if b == '1' else e + 2 ** j
    return e

def words(length, ones):
    out = {}
    for inds in combinations(range(length), ones):
        w = ''.join(('1' if j in inds else '0' for j in range(length)))
        out[dep(w)] = w
    return out

def rational(v):
    return F(v.numerator_as_long(), v.denominator_as_long())

def solve(alphabet, k, timeout):
    states = list(product(range(len(alphabet)), repeat=k))
    bs = {s: z3.Real('b_' + '_'.join(map(str, s))) for s in states}
    a = z3.Real('a')
    solver = z3.Solver()
    solver.set(timeout=timeout)
    solver.add(a > 0, a < 1)
    rows = []
    for s in states:
        for nxt in range(len(alphabet)):
            i = s[0] if k else nxt
            target = s[1:] + (nxt,) if k else ()
            u = alphabet[i]
            options = words(len(u), u.count('1'))
            e = a * dep(u) + 2 ** len(u) * bs[target] - 3 ** u.count('1') * bs[s]
            solver.add(z3.Or(*[e == d for d in options]))
            rows.append((s, nxt, target, u, options, e))
    result = solver.check()
    answer = dict(alphabet=alphabet, lookahead=k, result=str(result), states=len(states))
    if result == z3.sat:
        model = solver.model()
        av = rational(model.eval(a))
        bv = {s: rational(model.eval(b)) for s, b in bs.items()}
        answer['slope'] = str(av)
        answer['offsets'] = {str(s): str(b) for s, b in bv.items()}
        answer['edges'] = []
        for s, nxt, t, u, options, e in rows:
            ev = rational(model.eval(e))
            require(ev.denominator == 1 and ev in options, 'ev.denominator == 1 and ev in options')
            v = options[ev]
            require(av * dep(u) + 2 ** len(u) * bv[t] - 3 ** u.count('1') * bv[s] == dep(v), "av * dep(u) + 2 ** len(u) * bv[t] - 3 ** u.count('1') * bv[s] == dep(v)")
            answer['edges'].append([list(s), nxt, list(t), u, v])
    return answer

def changing_counts(u1, v1, timeout, half=False):
    """Two lookahead states, exact clock/count potentials, no source refresh."""
    alphabet = ('110', '101')
    us, vs = ((0, u1), (0, v1))
    a = z3.Real('a')
    b = [z3.Real('b0'), z3.Real('b1')]
    slopes = [a * z3.Q((F(3) ** us[i] / F(2) ** vs[i]).numerator, (F(3) ** us[i] / F(2) ** vs[i]).denominator) for i in range(2)]
    solver = z3.Solver()
    solver.set(timeout=timeout)
    solver.add(a > 0, a < 1)
    if half:
        solver.add(a == z3.Q(1, 2), b[0] == 0)
    rows = []
    for i, j in product(range(2), repeat=2):
        length, ones = (3 + vs[j] - vs[i], 2 + us[j] - us[i])
        if length < 0 or ones < 0 or ones > length:
            return dict(potential=[u1, v1], half=half, result='invalid')
        options = words(length, ones)
        e = 2 ** length * (slopes[j] * z3.Q(dep(alphabet[i]), 8) + b[j]) - 3 ** ones * b[i]
        solver.add(z3.Or(*[e == d for d in options]))
        rows.append((i, j, length, ones, options, e))
    result = solver.check()
    out = dict(potential=[u1, v1], half=half, result=str(result))
    if result == z3.sat:
        mod = solver.model()
        av = [rational(mod.eval(s)) for s in slopes]
        bv = [rational(mod.eval(s)) for s in b]
        out.update(slopes=list(map(str, av)), offsets=list(map(str, bv)), edges=[])
        for i, j, length, ones, options, e in rows:
            ev = rational(mod.eval(e))
            require(ev in options, 'ev in options')
            require(av[j] * F(9, 8) == av[i] * F(3 ** ones, 2 ** length), 'av[j] * F(9, 8) == av[i] * F(3 ** ones, 2 ** length)')
            require(av[j] * F(dep(alphabet[i]), 8) + bv[j] == (3 ** ones * bv[i] + ev) / 2 ** length, 'av[j] * F(dep(alphabet[i]), 8) + bv[j] == (3 ** ones * bv[i] + ev) / 2 ** length')
            out['edges'].append([i, j, options[ev]])
    return out

def integer_lattice(a, b):
    D = lcm(a.denominator, b.denominator)
    A = int(D * a)
    B = int(D * b)
    return B % gcd(A, D) == 0

def one_state_lattice(alphabet):
    L = len(alphabet[0])
    O = alphabet[0].count('1')
    require(all((len(u) == L and u.count('1') == O for u in alphabet)), "all((len(u) == L and u.count('1') == O for u in alphabet))")
    P, Q = (3 ** O, 2 ** L)
    c0, c1 = map(dep, alphabet)
    opts = words(L, O)
    rows = []
    rational_count = 0
    for e0, e1 in product(opts, repeat=2):
        a = F(e1 - e0, c1 - c0)
        if not 0 < a < 1:
            continue
        b = (a * c0 - e0) / (P - Q)
        rational_count += 1
        if not integer_lattice(a, b):
            continue
        D = lcm(a.denominator, b.denominator)
        A = int(D * a)
        B = int(D * b)
        cylinders = []
        for u in alphabet:
            r = -dep(u) * pow(P, -1, Q) % Q
            cylinders.append((A * r + B) % gcd(A * Q, D) == 0)
        if not all(cylinders):
            continue
        rows.append(dict(slope=str(a), offset=str(b), words=[opts[e0], opts[e1]], integer_guard=[A, B, D]))
    return dict(alphabet=alphabet, rational_count=rational_count, nonempty_both_original_guards=len(rows), maps=rows)

def main():
    alphabets = [('110', '101'), ('1101110', '1110110'), ('11110111000', '11110110100')]
    for alphabet, expected in zip(alphabets, ((0, 0), (23, 3), (1073, 35))):
        row = one_state_lattice(alphabet)
        require((row['rational_count'], row['nonempty_both_original_guards']) == expected, "(row['rational_count'], row['nonempty_both_original_guards']) == expected")
        print(json.dumps(row), flush=True)
    for alphabet in [('110', '1110'), ('110', '101'), ('1101110', '1110110')]:
        for k in range(5):
            row = solve(alphabet, k, 15000)
            if alphabet == ('110', '101'):
                require(row['result'] == 'unsat', "row['result'] == 'unsat'")
            elif k <= 3:
                require(row['result'] == 'sat', "row['result'] == 'sat'")
            print(json.dumps(row), flush=True)
    checked = 0
    for half in (True, False):
        for u, v in product(range(-2, 3), repeat=2):
            row = changing_counts(u, v, 15000, half)
            if row['result'] == 'invalid':
                continue
            require(row['result'] == 'unsat', "row['result'] == 'unsat'")
            checked += 1
            print(json.dumps(row), flush=True)
    require(checked == 26, 'checked == 26')
    print('Finite rational atlas scopes only; unknown solver outcomes are never infeasibility proofs.', flush=True)
