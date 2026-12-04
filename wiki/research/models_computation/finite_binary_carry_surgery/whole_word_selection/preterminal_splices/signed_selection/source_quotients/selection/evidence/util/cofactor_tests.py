"""Exact first tests for periodic embedding and the geometric cofactor.

This is a word transducer, not a native cycle search. Its inputs and every
returned word remain explicit; arithmetic and height are checked separately.
"""
from collections import deque
from fractions import Fraction
from itertools import combinations
from math import gcd
from pathlib import Path
import json
from .insertion_arcs import data, phases, scc
from .insertion_checks import general_certificate
from .insertion_checks import core

def embedding(source, target, require_insert=True):
    p, q = (len(source), len(target))
    vertices = [(i, j) for i in range(p) for j in range(q)]
    ids = {v: t for t, v in enumerate(vertices)}
    adj = [[] for _ in vertices]
    for t, (i, j) in enumerate(vertices):
        if source[i] == target[j]:
            adj[t].append((ids[(i + 1) % p, (j + 1) % q], 's'))
        if target[(j + 1) % q] == '1':
            adj[t].append((ids[i, (j + 2) % q], 'i'))
    comp = scc(adj)
    for t, (i, j) in enumerate(vertices):
        for u, kind in adj[t]:
            if kind != ('i' if require_insert else 's') or comp[t] != comp[u]:
                continue
            if not any((k != kind and comp[v] == comp[t] == comp[z] for v in range(len(vertices)) for z, k in adj[v])):
                continue
            start_state = (u, kind == 's')
            end_state = (t, True)
            previous = {start_state: None}
            queue = deque([start_state])
            while end_state not in previous:
                v, has_source = queue.popleft()
                for z, k in adj[v]:
                    state = (z, has_source or k == 's')
                    if comp[z] == comp[t] and state not in previous:
                        previous[state] = ((v, has_source), k)
                        queue.append(state)
            edges = []
            state = end_state
            while previous[state] is not None:
                old, k = previous[state]
                edges.append((old[0], state[0], k))
                state = old
            edges = [(t, u, kind)] + list(reversed(edges))
            if not all((any((k == wanted for _, _, k in edges)) for wanted in ('s', 'i'))):
                continue
            source_count, slots, W = (0, [], '')
            for v, z, k in edges:
                ii, jj = vertices[v]
                if k == 's':
                    W += target[jj]
                    source_count += 1
                else:
                    pair = target[jj] + target[(jj + 1) % q]
                    if not pair in ('01', '11'):
                        raise AssertionError("pair in ('01', '11')")
                    slots.append((source_count, pair))
                    W += pair
            if not (source_count % p == 0 and len(W) % q == 0):
                raise AssertionError('source_count % p == 0 and len(W) % q == 0')
            return dict(start=[i, j], word=W, source_letters=source_count, slots=slots, n=source_count // p, r=len(W) // q)
    return None

def cofactor_tests():
    rows = []
    for c in range(3):
        cert = general_certificate([1, 0], 1, 1, [(c, [0, 1])])
        ys = phases(list(map(int, cert['word'])), 1)
        rows.append(dict(c=c, **cert, phases=list(map(str, ys))))
    if not [r['start'] for r in rows] == ['10/7', '1', '11/7']:
        raise AssertionError("[r['start'] for r in rows] == ['10/7', '1', '11/7']")
    if not [r['N'] for r in rows] == ['-3', '0', '-4']:
        raise AssertionError("[r['N'] for r in rows] == ['-3', '0', '-4']")
    return rows

def explicit_embedding_rank():
    """A short independently checkable certificate for the 11100 failure."""
    w = '11100'
    p = len(w)
    vertices = [(i, j) for i in range(p) for j in range(p)]
    edges = []
    for i, j in vertices:
        if w[i] == w[j]:
            edges.append(((i, j), ((i + 1) % p, (j + 1) % p), 0))
        if w[(j + 1) % p] == '1':
            edges.append(((i, j), (i, (j + 2) % p), 1))
    rank = {v: 0 for v in vertices}
    for _ in range(len(vertices)):
        rank = {v: max([rank[v]] + [rank[z] + cost for u, z, cost in edges if u == v]) for v in vertices}
    if not all((rank[u] >= rank[v] + cost for u, v, cost in edges)):
        raise AssertionError('all((rank[u] >= rank[v] + cost for u, v, cost in edges))')
    return dict(word=w, rank=[[rank[i, j] for j in range(p)] for i in range(p)], source_edges=sum((cost == 0 for _, _, cost in edges)), insert_edges=sum((cost == 1 for _, _, cost in edges)))

def two_block_cofactor():
    """First test of forced Q+A payment by a collision of whole half-words."""
    rows = []
    for p, k, d, M in [(5, 3, 235, 3572), (8, 5, 13, 986)]:
        Q, A = (2 ** p, 3 ** k)
        words = []
        buckets = {}
        for inds in combinations(range(p), k):
            w = ['0'] * p
            for i in inds:
                w[i] = '1'
            w = ''.join(w)
            _, S, _ = data(list(map(int, w)))
            words.append((w, S))
            buckets.setdefault(S % (Q + A), []).append((w, S))
        nontrivial = []
        for bucket in buckets.values():
            for (u, su), (v, sv) in combinations(bucket, 2):
                if not (u != v and su != sv and ((su - sv) % (Q + A) == 0)):
                    raise AssertionError('u != v and su != sv and ((su - sv) % (Q + A) == 0)')
                W = u + v
                ys = phases(list(map(int, W)), d)
                aa, ss, qq = data(list(map(int, W)))
                if not (ss == A * su + Q * sv and ss % (Q + A) == 0):
                    raise AssertionError('ss == A * su + Q * sv and ss % (Q + A) == 0')
                if ys[0].denominator == 1:
                    if not all((y.denominator == 1 for y in ys)):
                        raise AssertionError('all((y.denominator == 1 for y in ys))')
                    i = min(range(len(ys)), key=ys.__getitem__)
                    canon = W[i:] + W[:i]
                    nontrivial.append(dict(U=u, V=v, Su=su, Sv=sv, difference=su - sv, word=canon, minimum=str(min(ys)), maximum=str(max(ys)), strictly_capped=max(ys) < M, least_period=next((j for j in range(1, len(W) + 1) if W == W[:j] * (len(W) // j)))))
        distinct = {r['word']: r for r in nontrivial}
        ordered = sorted(distinct.values(), key=lambda x: Fraction(x['maximum']))
        rows.append(dict(p=p, k=k, d=d, M=M, QplusA=Q + A, half_words=len(words), collisions=sum((len(v) * (len(v) - 1) // 2 for v in buckets.values())), native_cycles=len(ordered), cycles=ordered))
    return rows

def neighboring_placements():
    w = list(map(int, '11010101'))
    base = [(1, [0, 1]), (5, [1, 1]), (5, [0, 1]), (8, [0, 1])]
    rows = []
    for j in range(len(base)):
        for shift in [-1, 1]:
            c, u = base[j]
            if not 0 <= c + shift <= len(w):
                continue
            slots = base.copy()
            slots[j] = (c + shift, u)
            slots.sort(key=lambda x: x[0])
            cert = general_certificate(w, 13, 1, slots)
            ys = phases(list(map(int, cert['word'])), 13)
            N = int(cert['N'])
            rows.append(dict(moved=j, shift=shift, **cert, Nmod13=N % 13, Nmod499=N % 499, minimum=str(min(ys)), maximum=str(max(ys)), strictly_capped=0 < min(ys) <= max(ys) < 986))
    return rows

def collision_repair():
    """The first distinct half-word collision; no larger-period census."""
    U, V = ('1111101000', '0111100011')
    p, k = (10, 6)
    A, Su, Q = data(list(map(int, U)))
    Av, Sv, Qv = data(list(map(int, V)))
    if not (A, Q) == (Av, Qv) == (3 ** k, 2 ** p):
        raise AssertionError('(A, Q) == (Av, Qv) == (3 ** k, 2 ** p)')
    if not (Su, Sv, Q + A) == (697, 2450, 1753):
        raise AssertionError('(Su, Sv, Q + A) == (697, 2450, 1753)')
    if not Sv - Su == Q + A:
        raise AssertionError('Sv - Su == Q + A')
    d = Q - A
    xs = phases(list(map(int, V)), d)
    ys = phases(list(map(int, U + V)), d)
    if not all((x.denominator == 1 for x in xs + ys)):
        raise AssertionError('all((x.denominator == 1 for x in xs + ys))')
    if not len(set(ys)) == 20:
        raise AssertionError('len(set(ys)) == 20')
    max_source_numerator = 2 ** (p - k) * (3 ** k - 2 ** k)
    if not max_source_numerator == 10640 < max(ys):
        raise AssertionError('max_source_numerator == 10640 < max(ys)')
    M = max(xs)
    witness = embedding(V, U + V)
    if witness:
        i, j = witness['start']
        w = V[i:] + V[:i]
        cert = general_certificate(list(map(int, w)), d, witness['n'], [(c, list(map(int, u))) for c, u in witness['slots']])
        if not cert['word'] == witness['word']:
            raise AssertionError("cert['word'] == witness['word']")
        if not Fraction(cert['start']) == ys[j]:
            raise AssertionError("Fraction(cert['start']) == ys[j]")
        witness['certificate'] = cert
    cost = core.splice_cost(V, d, list(map(int, ys))) if max(ys) < M else None
    halves = []
    for j in range(20):
        W = (U + V)[j:] + (U + V)[:j]
        v = W[:10]
        if v.count('1') != 6:
            continue
        source = phases(list(map(int, v)), d)
        if max(source) > max(ys):
            emb = embedding(v, U + V)
            if emb:
                i, off = emb['start']
                rotated = v[i:] + v[:i]
                emb['certificate'] = general_certificate(list(map(int, rotated)), d, emb['n'], [(c, list(map(int, u))) for c, u in emb['slots']])
            halves.append(dict(cut=j, word=v, source=list(map(int, source)), source_M=int(max(source)), embedding=emb, cost=core.splice_cost(v, d, list(map(int, ys)))))
    cut = min(range(len(ys)), key=ys.__getitem__)
    target_word = (U + V)[cut:] + (U + V)[:cut]
    if not target_word[-1] == '0':
        raise AssertionError("target_word[-1] == '0'")
    seed_prefix = target_word[:-1]
    return dict(U=U, V=V, d=d, D=d, H=Q + A, Su=Su, Sv=Sv, source=list(map(int, xs)), target=list(map(int, ys)), source_M=int(M), target_M=int(max(ys)), all_same_type_source_M_bound=max_source_numerator, strictly_capped=max(ys) < M, embedding=witness, cost=cost, accepted_halves=halves, rejected_target_prefix=seed_prefix, rejected_seed_native=core.seed_cost(seed_prefix, d), rejected_seed_unit=core.seed_cost(seed_prefix, 1))

def main():
    pairs = [('11010101', '11010101'), ('11100', '11100'), ('11010101', '10110101'), ('11100', '11010'), ('1111000', '1111000'), ('111110000', '111110000'), ('10', '10'), ('1100', '1100')]
    rows = []
    for source, target in pairs:
        v = embedding(source, target)
        if v:
            i, j = v['start']
            w = source[i:] + source[:i]
            cert = general_certificate(list(map(int, w)), 1, v['n'], [(c, list(map(int, u))) for c, u in v['slots']])
            if not cert['word'] == v['word']:
                raise AssertionError("cert['word'] == v['word']")
            v['certificate'] = cert
        rows.append(dict(source=source, target=target, witness=v))
    result = dict(embeddings=rows, cofactor_tests=cofactor_tests(), explicit_embedding_rank=explicit_embedding_rank(), two_block_cofactor=two_block_cofactor(), neighboring_placements=neighboring_placements(), collision_repair=collision_repair())
    return result
    print(json.dumps(result, indent=2))
