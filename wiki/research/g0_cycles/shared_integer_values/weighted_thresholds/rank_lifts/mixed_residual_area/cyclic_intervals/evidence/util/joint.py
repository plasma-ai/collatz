"""Joint adjacent-gap and prefix-gap residual area, with exact row incidences.

The two blocks use B=A*P and A*Q, respectively, where P=Q*C and C
is the cumulative-sum matrix in increasing rank. All checks are rational.
"""
from .checks import need
from fractions import Fraction as F
import importlib.util
import itertools
import json
import math
import random
from pathlib import Path
LP = Path(__file__).resolve().parents[3] / 'evidence/util/ledger.py'
SPEC = importlib.util.spec_from_file_location('kept_ledger', LP)
LEDGER = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(LEDGER)
rho = LEDGER.rho

def exact_source(name, word, m=3, c=1, lower=3):
    num, q = LEDGER.ROWS.reduced(*LEDGER.ROWS.cycle(word, m, c))
    y = [F(x, q) for x in num]
    need(min(y) > 0 and len(set(y)) == len(y), 'min(y) > 0 and len(set(y)) == len(y)')
    need(q % 2 and all((x % 2 for x in num)) and all((e >= 1 for e in word)), 'q % 2 and all((x % 2 for x in num)) and all((e >= 1 for e in word))')
    need(LEDGER.ROWS.apply_A(word, y, m) == [c] * len(y), 'LEDGER.ROWS.apply_A(word, y, m) == [c] * len(y)')
    order = sorted(range(len(y)), key=y.__getitem__)
    h0 = [0] * len(y)
    for j, i in enumerate(order):
        h0[i] = lower + 2 * j
    a = [(y[order[0]] - lower) / 2]
    a += [(y[j] - y[i]) / 2 - 1 for i, j in zip(order, order[1:])]
    u = [F(c - x, 2) for x in LEDGER.ROWS.apply_A(word, h0, m)]
    need(LEDGER.ROWS.apply_A(word, LEDGER.prefix(a, order), m) == u, 'LEDGER.ROWS.apply_A(word, LEDGER.prefix(a, order), m) == u')
    return dict(name=name, word=word, m=m, c=c, q=q, y=y, order=order, a=a, u=u)

def cumulative(a):
    return list(itertools.accumulate(a))

def quot(a, s):
    return [(x - rho(x, s)) / s for x in a]

def branch(v, w):
    if not any(v) or not any(w):
        return ('zero', None)
    j = next((i for i, x in enumerate(w) if x))
    lam = v[j] / w[j]
    if any((x != lam * y for x, y in zip(v, w))):
        return ('strict', None)
    return ('central' if lam == F(3, 2) else 'noncentral', lam)

def gram(v, w):
    return sum((x * x for x in v)) * sum((x * x for x in w)) - sum((x * y for x, y in zip(v, w))) ** 2

def normal_form(a, d, lam):
    beta = 2 * lam / (2 * lam - 3)
    r = [rho(x, d) for x in a]
    b = quot(a, d)
    u = [rho(x, 2) for x in b]
    t = [rho(x, 3) - rho(x, 2) for x in b]
    mass = sum((abs(x) for x in t))
    if not mass:
        need(all((x.denominator == 1 for x in a)), 'all((x.denominator == 1 for x in a))')
        need(beta == -2 and 3 * d <= sum(a) < 4 * d, 'beta == -2 and 3 * d <= sum(a) < 4 * d')
        need(all((x < 2 * d for x in a)), 'all((x < 2 * d for x in a))')
        return 'small_total'
    if beta < 0:
        need(mass == 1 and sum(r) < d, 'mass == 1 and sum(r) < d')
        j = t.index(-1)
        need(all((x == r[i] + (d * (1 - beta) if i == j else 0) for i, x in enumerate(a))), 'all((x == r[i] + (d * (1 - beta) if i == j else 0) for i, x in enumerate(a)))')
        return 'one_jump_negative'
    bg = [r[i] + d * u[i] for i in range(len(a))]
    need(mass in (1, 2), 'mass in (1, 2)')
    need(sum(bg) < (2 * d if mass == 1 else d), 'sum(bg) < (2 * d if mass == 1 else d)')
    need(a == [bg[i] + d * beta * t[i] for i in range(len(a))], 'a == [bg[i] + d * beta * t[i] for i in range(len(a))]')
    return 'one_jump_positive' if mass == 1 else 'two_units_positive'

def blocks(src, d, p):
    a, order = (src['a'], src['order'])
    adjacent = quot(a, p * d)
    prefix = quot(cumulative(a), p * d)
    vals = [0] * len(a)
    for i, x in zip(order, prefix):
        vals[i] = x
    left = LEDGER.ROWS.apply_A(src['word'], LEDGER.prefix(adjacent, order), src['m'])
    right = LEDGER.ROWS.apply_A(src['word'], vals, src['m'])
    need(all((x.denominator == 1 for x in left + right)), 'all((x.denominator == 1 for x in left + right))')
    ar = [rho(x, p * d) for x in a]
    cr = [rho(x, p * d) for x in cumulative(a)]
    rvals = [0] * len(a)
    for i, x in zip(order, cr):
        rvals[i] = x
    for obs, sub in ((left, LEDGER.ROWS.apply_A(src['word'], LEDGER.prefix(ar, order), src['m'])), (right, LEDGER.ROWS.apply_A(src['word'], rvals, src['m']))):
        need(obs == [(u - r) / (p * d) for u, r in zip(src['u'], sub)], "obs == [(u - r) / (p * d) for u, r in zip(src['u'], sub)]")
    return (left + right, adjacent + prefix)

def state(src, d):
    a = src['a']
    C = cumulative(a)
    G2, V2 = blocks(src, d, 2)
    G3, V3 = blocks(src, d, 3)
    kind, lam = branch(V2, V3)
    J = gram(G2, G3)
    need((J == 0) == (kind != 'strict'), "(J == 0) == (kind != 'strict')")
    old, _ = branch(V2[:len(a)], V3[:len(a)])
    survives = all((x >= rho(x, 6 * d) for x in a))
    R = sum((rho(x, 6 * d) for x in a))
    central_relation = all((x == F(3, 2) * y for x, y in zip(V2, V3)))
    need(central_relation == (R < 2 * d), 'central_relation == (R < 2 * d)')
    rec = dict(d=d, old=old, joint=kind, survives=survives, R=R, J=int(J))
    if survives and kind == 'noncentral':
        beta = 2 * lam / (2 * lam - 3)
        b = quot(a, d)
        t = [rho(x, 3) - rho(x, 2) for x in b]
        mass = sum((abs(x) for x in t))
        need(mass <= (2 if beta > 1 else 1), 'mass <= (2 if beta > 1 else 1)')
        need(src['q'] <= 2 * max(src['m'], 2 ** max(src['word'])), "src['q'] <= 2 * max(src['m'], 2 ** max(src['word']))")
        rec.update(beta=str(beta), t=t, mass=mass, normal_form=normal_form(a, d, lam))
        if src['m'] == 3 and src['c'] == 1 and (min(src['y']) > 1):
            need(min(src['y']) < 4 * len(a) + 8 * d + 8, "min(src['y']) < 4 * len(a) + 8 * d + 8")
    if survives and kind == 'central' and (src['m'] == 3) and (src['c'] > 0) and (min(src['y']) > src['c']) and (src['c'] % (12 * d) == 1):
        need(len(a) <= 4 * d - 5, 'len(a) <= 4 * d - 5')
    return rec

def first_loss(src):
    report = []
    d = 1
    limit = max(F(1), sum(src['a']))
    while d <= 2 * limit:
        rec = state(src, d)
        report.append(rec)
        if src['q'] != 1 and (not rec['survives']):
            break
        d *= 2
    return dict(name=src['name'], q=src['q'], K=len(src['a']), states=report, first_old=next((r['d'] for r in report if r['old'] != 'strict'), None), first_joint=next((r['d'] for r in report if r['joint'] != 'strict'), None))

def abstract_checks():
    states = 0
    noncentral = 0
    central = 0
    for K in range(1, 5):
        for aa in itertools.product(range(10), repeat=K):
            a = list(map(F, aa))
            C = cumulative(a)
            for d in (1, 2, 4):
                v = quot(a, 2 * d) + quot(C, 2 * d)
                w = quot(a, 3 * d) + quot(C, 3 * d)
                kind, lam = branch(v, w)
                states += 1
                R = sum((rho(x, 6 * d) for x in a))
                need(all((x == F(3, 2) * y for x, y in zip(v, w))) == (R < 2 * d), 'all((x == F(3, 2) * y for x, y in zip(v, w))) == (R < 2 * d)')
                if kind == 'central':
                    central += 1
                if kind == 'noncentral':
                    beta = 2 * lam / (2 * lam - 3)
                    b = quot(a, d)
                    t = [rho(x, 3) - rho(x, 2) for x in b]
                    need(sum((abs(x) for x in t)) <= (2 if beta > 1 else 1), 'sum((abs(x) for x in t)) <= (2 if beta > 1 else 1)')
                    normal_form(a, d, lam)
                    noncentral += 1
    rng = random.Random(2607)
    rational_states = 0
    rational_dependent = 0
    for q in (5, 7, 11):
        for K in range(2, 7):
            for d in (1, 2, 4):
                for _ in range(100):
                    a = [F(rng.randrange(6 * d)) + 6 * d * F(rng.randrange(12), q) for _ in range(K)]
                    C = cumulative(a)
                    v = quot(a, 2 * d) + quot(C, 2 * d)
                    w = quot(a, 3 * d) + quot(C, 3 * d)
                    kind, lam = branch(v, w)
                    need(all((x >= rho(x, 6 * d) for x in a)), 'all((x >= rho(x, 6 * d) for x in a))')
                    R = sum((rho(x, 6 * d) for x in a))
                    need(all((x == F(3, 2) * y for x, y in zip(v, w))) == (R < 2 * d), 'all((x == F(3, 2) * y for x, y in zip(v, w))) == (R < 2 * d)')
                    if kind == 'noncentral':
                        normal_form(a, d, lam)
                        rational_dependent += 1
                    rational_states += 1
    return dict(states=states, central=central, noncentral=noncentral, rational_states=rational_states, rational_noncentral=rational_dependent)

def main():
    sources = LEDGER.main()
    controls = [('congruent_small', [1, 1, 2, 4], 1225, 2), ('congruent_large', [1, 2, 2, 2, 2], 27179089921, 16777216), ('primitive_counter', [1, 1, 1, 3, 2, 2, 2, 2, 2, 1, 3], 871429, 72619)]
    report = [first_loss(src) for src in sources]
    counterstates = []
    for name, word, c, d in controls:
        src = exact_source(name, word, 3, c)
        counterstates.append(dict(name=name, **state(src, d)))
        report.append(first_loss(src))
    m = next((j for j in range(268) if 12 * 2 ** j % 269 == 65))
    d = 2 ** m
    M = 12 * d
    k = (1 + 120 * M) // 269
    need(269 * k == 1 + 120 * M, '269 * k == 1 + 120 * M')
    src = exact_source('joint_central_clearing', [1, 1, 1, 4, 2], 3, 269 * k)
    joint_control = state(src, d)
    need(joint_control['joint'] == 'central', "joint_control['joint'] == 'central'")
    need(joint_control['survives'] and src['q'] == 1, "joint_control['survives'] and src['q'] == 1")
    need(min(src['y']) > src['c'], "min(src['y']) > src['c']")
    need(math.gcd(src['c'], *[int(x) for x in src['y']]) == k, "math.gcd(src['c'], *[int(x) for x in src['y']]) == k")
    joint_control.update(m=m, c=src['c'], content=k)
    small = exact_source('joint_central_small', [1, 1, 1, 4, 2], 3, 362881)
    small_control = state(small, 252)
    need(small_control['joint'] == 'central' and small_control['survives'], "small_control['joint'] == 'central' and small_control['survives']")
    need(small_control['R'] == 453, "small_control['R'] == 453")
    need(math.gcd(small['c'], *[int(x) for x in small['y']]) == 1349, "math.gcd(small['c'], *[int(x) for x in small['y']]) == 1349")
    checks = abstract_checks()
    witness_a = list(map(F, (6, 0, 0)))
    need(branch(quot(witness_a, 2) + quot(cumulative(witness_a), 2), quot(witness_a, 3) + quot(cumulative(witness_a), 3))[0] == 'central', "branch(quot(witness_a, 2) + quot(cumulative(witness_a), 2), quot(witness_a, 3) + quot(cumulative(witness_a), 3))[0] == 'central'")
    out = dict(sources=report, old_central_controls=counterstates, abstract=checks, unconstrained_central_a=[6, 0, 0], new_joint_central_control=joint_control, new_joint_central_small=small_control)
    return out
