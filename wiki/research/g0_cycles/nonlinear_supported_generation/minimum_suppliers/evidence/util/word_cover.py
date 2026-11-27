"""Complete bounded free affine covers for two explicit source blocks.

The uniform-state filter follows from the two rational periodic points:
if their difference has v2=e, any finite universal cover must have
v2(lambda)>=1-e and H(q0) odd.  Every edge is an exact functional identity.
Completeness is only for the declared finite box and online quantifier.
The marked state is the period-tripling witness (x+145)/16.
"""

from storage import output_path
import argparse
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import json
import sys
import time
from finite_cover import carry, det, valuation2, compositions


def cyclic_vertices(adj):
    """Vertices lying on a directed cycle, by iterative Kosaraju."""
    N = len(adj)
    rev = [[] for _ in range(N)]
    for v, row in enumerate(adj):
        for w in row:
            rev[w].append(v)
    seen = set()
    order = []
    for start in range(N):
        if start in seen:
            continue
        stack = [(start, False)]
        while stack:
            v, done = stack.pop()
            if done:
                order.append(v)
                continue
            if v in seen:
                continue
            seen.add(v)
            stack.append((v, True))
            for w in adj[v]:
                if w not in seen:
                    stack.append((w, False))
    seen = set()
    cyclic = set()
    for start in reversed(order):
        if start in seen:
            continue
        stack = [start]
        seen.add(start)
        component = []
        while stack:
            v = stack.pop()
            component.append(v)
            for w in rev[v]:
                if w not in seen:
                    seen.add(w)
                    stack.append(w)
        if len(component) > 1 or start in adj[start]:
            cyclic.update(component)
    return cyclic


def run(a):
    start = time.monotonic()
    blocks = [tuple(map(int, w.split(','))) for w in a.blocks.split(';')]
    params = [(len(w), sum(w), carry(w), det(w)) for w in blocks]
    q0, q1 = [Q(t[2], t[3]) for t in params[:2]]
    diff = q1 - q0
    e = valuation2(diff.numerator) - valuation2(diff.denominator)
    if not e >= 1:
        raise RuntimeError('Requirement failed: e >= 1')
    center = q0.numerator * pow(q0.denominator, -1, 2**e) % 2**e
    if not all(((Q(c, d) - q0).numerator % 2**e == 0 for n, A, c, d in params)):
        raise RuntimeError(
            'Requirement failed: all(((Q(c, d) - q0).numerator % 2 ** e == 0 for n, A, c, d in params))'
        )
    L = 2**a.s * 3**a.r
    slopes = {}
    states = []
    for i, j in product(range(-a.ib, a.ib + 1), range(-a.jb, a.jb + 1)):
        lam = Q(3) ** i * Q(2) ** j
        scaled = lam * L
        if scaled.denominator != 1 or j < 1 - e:
            continue
        ll = int(scaled)
        slopes[i, j] = ll
        residue = (2**a.s - ll * center) % 2 ** (a.s + 1)
        first = -a.mb * L + (residue + a.mb * L) % 2 ** (a.s + 1)
        states.extend(((i, j, M) for M in range(first, a.mb * L + 1, 2 ** (a.s + 1))))

    def admissible(i, j, M):
        return (
            (i, j) in slopes
            and abs(M) <= a.mb * L
            and ((M + slopes[i, j] * center - 2**a.s) % 2 ** (a.s + 1) == 0)
        )

    def nexts(st, bi, witness=False):
        i, j, M = st
        n, A, cu, du = params[bi]
        num = slopes[i, j] * cu + M * du
        if not num % 2**a.s == 0:
            raise RuntimeError('Requirement failed: num % 2 ** a.s == 0')
        yn, yd = (num // 2**a.s, L // 2**a.s * du)
        if not (yn % 2 and yd % 2):
            raise RuntimeError('Requirement failed: yn % 2 and yd % 2')
        av = cv = 0
        word = []
        out = []
        for nv in range(1, n + a.charge + 1):
            yn = 3 * yn + yd
            if not yn:
                break
            ee = valuation2(yn)
            if not ee >= 1:
                raise RuntimeError('Requirement failed: ee >= 1')
            yn //= 2**ee
            cv = 3 * cv + 2**av
            av += ee
            word.append(ee)
            k, h = (nv - n, av - A)
            if abs(k) > a.charge or abs(h) > a.charge or (i + k, j - h) not in slopes:
                continue
            term = Q(slopes[i, j] * cu) * Q(3) ** k
            mm = (3**nv * M - term + L * cv) / 2**av
            if mm.denominator == 1 and admissible(i + k, j - h, int(mm)):
                st2 = (i + k, j - h, int(mm))
                out.append((st2, tuple(word)) if witness else st2)
        return out

    def brute(st, bi):
        i, j, M = st
        n, A, cu, du = params[bi]
        out = set()
        for k, h in product(range(-a.charge, a.charge + 1), repeat=2):
            nv, av = (n + k, A + h)
            if nv < 1 or av < nv or (i + k, j - h) not in slopes:
                continue
            for v in compositions(nv, av):
                mm = (
                    Q(3) ** nv * M - slopes[i, j] * Q(3) ** k * cu + L * carry(v)
                ) / 2**av
                if mm.denominator == 1 and admissible(i + k, j - h, int(mm)):
                    out.add(((i + k, j - h, int(mm)), v))
        return out

    if a.check:
        sample = states[:: max(1, len(states) // 80)]
        for st in sample:
            for bi in range(len(blocks)):
                if not set(nexts(st, bi, True)) == brute(st, bi):
                    raise RuntimeError(
                        'Requirement failed: set(nexts(st, bi, True)) == brute(st, bi)'
                    )
        print('brute check PASS', len(sample), flush=True)
    E = {}
    seed = (0, -4, 145 * L // 16)
    seed_data = dict(in_box=seed in states, immediate=[])
    for bi in range(len(blocks)):
        seed_data['immediate'].append(
            [
                dict(H=[str(Q(slopes[t[0], t[1]], L)), str(Q(t[2], L))], word=w)
                for t, w in nexts(seed, bi, True)
            ]
        )
    for st in states:
        row = []
        for bi in range(len(blocks)):
            outs = nexts(st, bi)
            if not outs:
                break
            row.append(outs)
        if len(row) == len(blocks):
            E[st] = row
    alive = set(E)
    counts = [len(states), len(alive)]
    seed_data['elimination_pass'] = None if seed in alive else 1
    while alive:
        kept = {
            st
            for st in alive
            if all((any((t in alive for t in outs)) for outs in E[st]))
        }
        if kept == alive:
            break
        alive = kept
        counts.append(len(alive))
        if seed_data['elimination_pass'] is None and seed not in alive:
            seed_data['elimination_pass'] = len(counts) - 1
    good = [
        st
        for st in alive
        if slopes[st[0], st[1]] <= L and (L - slopes[st[0], st[1]]) * a.floor > st[2]
    ]
    seed_data['survives'] = seed in alive
    result = dict(
        parameters=vars(a),
        complete=True,
        cylinder_exponent=e,
        counts=counts,
        survivors=len(alive),
        dip_states=len(good),
        seconds=time.monotonic() - start,
        seed=seed_data,
        good_sample=[
            [str(Q(slopes[i, j], L)), str(Q(M, L))] for i, j, M in sorted(good)[:20]
        ],
    )
    if a.recurrence:
        ordered = sorted(alive)
        idx = {st: i for i, st in enumerate(ordered)}
        N = len(ordered)
        tests = [(1,), (0,)] + [(0,) + (1,) * r for r in range(13, 21)]
        tests.append((0,) + (1,) * 13 + (0,) + (1,) * 14)
        recurrence = []
        for word in tests:
            n = len(word)
            adj = [[] for _ in range(N * n)]
            for phase, bi in enumerate(word):
                for i, st in enumerate(ordered):
                    adj[phase * N + i] = [
                        (phase + 1) % n * N + idx[t] for t in E[st][bi] if t in alive
                    ]
            cyc = cyclic_vertices(adj)
            recurrent = [st for st in good if idx[st] in cyc]
            recurrence.append(dict(source_symbols=word, good_recurrent=len(recurrent)))
        result['universal_subgraph_recurrence'] = recurrence
        si = {st: i for i, st in enumerate(states)}
        adj = [[si[t] for t in nexts(st, 1)] for st in states]
        cyc = cyclic_vertices(adj)
        result['seed_cyclic_on_Q_in_full_box'] = si[seed] in cyc
        if not result['seed_cyclic_on_Q_in_full_box']:
            raise RuntimeError(
                "Requirement failed: result['seed_cyclic_on_Q_in_full_box']"
            )
        result['seconds'] = time.monotonic() - start
    if a.output:
        Path(a.output).write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result), flush=True)
    return result


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--blocks', default='1,1,1,1,3;1,1,1,1,4')
    p.add_argument('--ib', type=int, default=2)
    p.add_argument('--jb', type=int, default=6)
    p.add_argument('--s', type=int, default=8)
    p.add_argument('--r', type=int, default=2)
    p.add_argument('--mb', type=int, default=128)
    p.add_argument('--charge', type=int, default=2)
    p.add_argument('--floor', type=int, default=17)
    p.add_argument('--check', action='store_true')
    p.add_argument('--recurrence', action='store_true')
    p.add_argument('--output')
    run(p.parse_args())
