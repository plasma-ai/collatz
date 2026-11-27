"""Exact four-context, varying-slope first test on the A image.

Composes a prospective image map with A. The resulting map is
y=lambda_(d,e)*x+beta_(d,e), integral on the entire two-return input
cylinder. All slopes are in (0,13/16); all fixed output edge clocks
and odd counts compatible with the graph cycles are included.
This is a finite model test, not a classification at larger context.
"""
from collections import deque
from fractions import Fraction as Q
from itertools import product
GUARD = ()
STATES = tuple(product((2, 3), repeat=2))
EDGES = [(s, (s[1], c)) for s in STATES for c in (2, 3)]

def word(ds):
    return tuple((b for d in ds for b in (1,) * d + (0,)))

def residue(w):
    c, p = (0, 1)
    for i, bit in enumerate(w):
        if bit:
            c = 3 * c + (1 << i)
            p *= 3
    return -c * pow(p, -1, 1 << len(w)) % (1 << len(w))
RES = {s: residue(word(s) + GUARD) for s in STATES}
EDGE_RES = {(s, t): residue(word(s + (t[1],)) + GUARD) for s, t in EDGES}

def units23(x):
    exps = []
    n, d = (x.numerator, x.denominator)
    for p in (3, 2):
        a = 0
        while n % p == 0:
            n //= p
            a += 1
        while d % p == 0:
            d //= p
            a -= 1
        exps.append(a)
    return (exps[0], -exps[1]) if n == d == 1 else None

def branch(x, ell):
    bits = []
    for _ in range(ell):
        bit = x % 2
        bits.append(bit)
        x = (3 * x + 1) // 2 if bit else x // 2
    return (x, ''.join(map(str, bits)))

def check_rule(lam, uv, c0):
    clocks = {}
    for s, t in EDGES:
        ell = s[0] + 1 + uv[t][1] - uv[s][1]
        ones = s[0] + uv[t][0] - uv[s][0]
        if not 0 <= ones <= ell:
            return None
        period = lam[s] * 2 ** (len(word(s + (t[1],))) + len(GUARD))
        if period.denominator != 1 or int(period) % (1 << ell):
            return None
        clocks[s, t] = (ell, ones)
    beta = {(2, 2): 5 * lam[2, 2] - c0}
    code = {}
    todo = deque([(2, 2)])
    while todo:
        s = todo.popleft()
        if (lam[s] * RES[s] + beta[s]).denominator != 1:
            return None
        for t in (t for ss, t in EDGES if ss == s):
            ell, ones = clocks[s, t]
            x = EDGE_RES[s, t]
            y = lam[s] * x + beta[s]
            if y.denominator != 1:
                return None
            y1, bits = branch(int(y), ell)
            if bits.count('1') != ones:
                return None
            x1, _ = branch(x, s[0] + 1)
            b1 = y1 - lam[t] * x1
            if t in beta:
                if beta[t] != b1:
                    return None
            else:
                beta[t] = b1
                todo.append(t)
            code[s, t] = bits
    return (beta, code)

def image_nfa(kind):
    if kind == 'A':
        words = {(2, 2): '110', (2, 3): '101', (3, 2): '1110', (3, 3): '1101'}
    else:
        words = {(2, 2): '110', (2, 3): '011', (3, 2): '1110', (3, 3): '1011'}
    edges = {}
    for (s, t), w in words.items():
        prev = (s,)
        for i, bit in enumerate(w):
            nxt = (t,) if i == len(w) - 1 else (s, t, i)
            edges.setdefault((prev, bit), set()).add(nxt)
            prev = nxt
    return (edges, frozenset(((2,), (3,))))

def contained(code, start, kind):
    if kind == 'D23':
        initial = frozenset((0,))

        def step(states, bit):
            out = set()
            for d in states:
                if bit == '1' and d < 3:
                    out.add(d + 1)
                elif bit == '0' and d in (2, 3):
                    out.add(0)
            return frozenset(out)
    else:
        edges, initial = image_nfa(kind)

        def step(states, bit):
            return frozenset((t for s in states for t in edges.get((s, bit), ())))
    todo = [(start, initial)]
    seen = set(todo)
    while todo:
        s, target = todo.pop()
        for t in (t for ss, t in EDGES if ss == s):
            target1 = target
            for bit in code[s, t]:
                target1 = step(target1, bit)
                if not target1:
                    return False
            pair = (t, target1)
            if pair not in seen:
                seen.add(pair)
                todo.append(pair)
    return True

def run(guard=0, cap_text='13/16'):
    global GUARD, RES, EDGE_RES
    GUARD = (1,) * guard
    RES = {s: residue(word(s) + GUARD) for s in STATES}
    EDGE_RES = {(s, t): residue(word(s + (t[1],)) + GUARD) for s, t in EDGES}
    cap = Q(cap_text)
    grid = {s: [Q(n, 2 ** (len(word(s)) + len(GUARD))) for n in range(1, (cap * 2 ** (len(word(s)) + len(GUARD))).__ceil__())] for s in STATES}
    tested = 0
    records = []
    for a0 in grid[2, 2]:
        choices = {}
        for s in STATES[1:]:
            choices[s] = [(a, units23(a / a0)) for a in grid[s] if units23(a / a0) is not None]
        for options in product(*(choices[s] for s in STATES[1:])):
            lam, uv = ({(2, 2): a0}, {(2, 2): (0, 0)})
            for s, (a, exps) in zip(STATES[1:], options):
                lam[s], uv[s] = (a, exps)
            tested += 1
            for c0 in (5, 7, 10):
                result = check_rule(lam, uv, c0)
                if result is None:
                    continue
                beta, code = result
                smaller_A = all((lam[s] * RES[s] + beta[s] > 0 and lam[s] * RES[s] + beta[s] < Q(13, 16) * RES[s] + Q(-15 if s[0] == 2 else -11, 16) for s in STATES))
                rec = dict(slopes=[str(lam[s]) for s in STATES], beta=[str(beta[s]) for s in STATES], code=[code[e] for e in EDGES], smaller_than_A=smaller_A, contained={k: [list(s) for s in STATES if contained(code, s, k)] for k in ('D23', 'A', 'B')})
                records.append(rec)
    result = dict(states=STATES, edges=EDGES, guard=guard, cap=cap_text, slope_tuples=tested, records=records)
    return result
