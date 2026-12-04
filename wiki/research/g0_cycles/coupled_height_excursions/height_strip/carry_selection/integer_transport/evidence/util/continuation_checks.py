"""Replay modular paths and source-conditioned counting controls exactly."""

import json
from collections import Counter
from math import gcd
from pathlib import Path

from .model import profile, legal_heights, numerator, rho, replay, valuation2
from .modular_transport import setup, literal, target
from .residue import solve


def predecessors(p, S, forcing, state):
    """All predecessors under the original two forward operations."""
    i, V = state
    modulus = S[i]
    if modulus % 2:
        R = V * pow(2, -1, modulus) % modulus
        if R:
            yield (i, R), 'double'
    elif V % 2 == 0:
        for R in (V // 2, V // 2 + modulus // 2):
            if 0 < R < modulus:
                yield (i, R), 'double'
    j = (i - 1) % p['t']
    for q in range(p['H'][j] + 1):
        value = 2**p['alpha'][j] * V - forcing * 2**q
        if value > 0 and value % 3 == 0:
            R = value // 3
            if R < S[j] and valuation2(R) == q and literal(p, S, forcing, (j, R)) == state:
                yield (j, R), 'literal'


def forward(p, S, forcing, state):
    i, R = state
    V = 2 * R % S[i]
    if V:
        yield (i, V), 'double'
    other = literal(p, S, forcing, state)
    if other is not None:
        yield other, 'literal'


def check_continuation(need):
    assets = Path(__file__).resolve().parents[1] / 'assets'
    data = json.loads((assets / 'transport_continuation.json').read_text())
    need(len(data['traces']) == 24, '24 exact forward construction inputs')
    for row in data['traces']:
        p, S, B = setup(row['word'], row['forcing'])
        need(all(u.denominator == 1 for u in p['U']), 'construction source has full U')
        state = (0, B[0])
        for before, operation, after in row['trace']:
            before, after = tuple(before), tuple(after)
            need(state == before, 'construction trace is contiguous')
            need((after, operation) in list(forward(p, S, row['forcing'], before)), 'original forward operation')
            need((before, operation) in list(predecessors(p, S, row['forcing'], after)), 'exact reverse edge')
            state = after
        path = target(p, S, row['forcing'], state)
        need(path is not None and len(path) == p['t'] + 1 and path[-1] == path[0], 'unedited literal half-period acceptance')
    need([len(r['trace']) for r in data['traces'][-6:]] == [60, 51, 37, 43, 56, 46], 'six retained reverse-search repairs')

    native = json.loads((assets / 'controls.json').read_text())['sources']
    need(len(native) == 13, 'all thirteen closed native controls')
    for row in native.values():
        f = row['forcing']
        p, S, _ = setup(row['word'], f)
        d, fd = gcd(f, p['M']), gcd(f, p['D'])
        need(f == fd*d, 'same-source conductor factorization')
        need({u.denominator for u in p['U']} == {d}, 'full U denominator')
        need({s.denominator for s in p['S']} == {fd}, 'full S denominator')
        for i in range(p['t']):
            endpoints = [int(f*(p['S'][i]+sign*p['U'][i])/2) for sign in (-1, 1)]
            for R in endpoints:
                state = (i, R)
                need(gcd(R, d) == 1, 'source endpoint is an M-conductor unit')
                for nxt, op in forward(p, S, f, state):
                    need(gcd(nxt[1], d) == 1, 'forward M-conductor invariant')
                    need((state, op) in list(predecessors(p, S, f, nxt)), 'every checked forward edge has its inverse')
                for previous, op in predecessors(p, S, f, state):
                    need(gcd(previous[1], d) == 1, 'reverse M-conductor invariant')
                    need((state, op) in list(forward(p, S, f, previous)), 'every inverse edge is an original forward edge')

    cycle_classes, hits = set(), 0
    need(len(data['target_sources']) == 10, 'ten large-modulus target source inputs')
    for row in data['target_sources']:
        p, f = profile(row['word']), row['forcing']
        t, a = p['t'], p['a']
        fd, fm = gcd(f, p['D']), gcd(f, p['M'])
        G = p['D'] // fd
        need(G >= 10**6 and f == fd*fm, 'exact target modulus and both conductors')
        found = {q for q in legal_heights(p['alpha'], p['H'][:t]) if numerator(p['c'], q) % G == 0}
        need(found == {tuple(q) for q in row['height_words']}, 'complete legal target enumeration')
        by_word = Counter()
        for q in found:
            v = tuple(p['alpha'][i] + q[(i+1) % t] - q[i] for i in range(t))
            need(min(v) >= 1 and sum(v) == a, 'positive target exponent composition')
            need(numerator(p['c'], q) == 2**q[0]*rho(v) and rho(v) % G == 0, 'exact target-cycle numerator identity')
            start = rho(v)//G
            y, path = start, [start]
            for exponent in v:
                value = 3*y+fd
                need(valuation2(value) == exponent, 'physical target has its exact exponent')
                y = value//2**exponent
                need(y > 0 and y % 2 == 1, 'positive odd target phase')
                path.append(y)
            need(y == start, 'forcing-f_D cycle closes')
            physical = [fm*2**q[i]*path[i] for i in range(t)]
            need(replay(p, physical[0], f) == tuple(physical+[physical[0]]), 'restoring the M cofactor gives literal forcing-f replay')
            primitive = next(v[:j] for j in range(1,t+1) if t % j == 0 and v == v[:j]*(t//j))
            canonical = min(primitive[i:]+primitive[:i] for i in range(len(primitive)))
            cycle_classes.add((fd, canonical))
            by_word[v] += 1
            hits += 1
        for v, count in by_word.items():
            d = [0]
            for i in range(t-1):
                d.append(d[-1]+v[i]-p['alpha'][i])
            lifts = max(0, min(p['H'][i]-d[i] for i in range(t))-max(-x for x in d)+1)
            need(count == lifts, 'all and only the integer height lifts of each target word')
    need(hits == 17 and len(cycle_classes) == 9, '17 targets from nine primitive rotation classes')
    types = Counter((f, len(v), sum(v)) for f,v in cycle_classes)
    need(types == Counter({(5,3,5):2,(11,8,14):1,(53,17,29):1,(59,6,10):1,(359,8,15):3,(635,18,30):1}), 'exact primitive target types')

    crossings, loop_counts, disagree = Counter(), Counter(), 0
    need(len(data['crossing_sources']) == 135, '135 selected full-U source inputs')
    for row in data['crossing_sources']:
        p, w = profile(row['word']), tuple(row['word'])
        need(all(u.denominator == 1 for u in p['U']), 'crossing control has full U')
        t = p['t']
        nz = [h for h in p['h'][:t+1] if h]
        hcross = sum(nz[i]*nz[i+1] < 0 for i in range(len(nz)-1))
        ucross = sum(p['U'][i]*p['U'][i+1] < 0 for i in range(t))
        disagree += hcross != ucross
        crossings[ucross] += 1
        last, types = {}, set()
        for i in range(t+1):
            state = (p['h'][i], p['U'][i])
            if state in last:
                j = last[state]
                types.add((state, w[j:i], w[t+j:t+i]))
            last[state] = i
        loop_counts[len(types)] += 1
    need(disagree == 11 and crossings == Counter({1:134,3:1}), 'height sign and U sign are different observables')
    need(loop_counts == Counter({0:56,1:53,2:17,3:7,4:1,5:1}), 'consecutive-return type counts')

    need(len(data['empty_sources']) == 25, '25 explicit empty full-U controls')
    above_one = []
    for row in data['empty_sources']:
        p, f = profile(row['word']), row['forcing']
        need(f > 1 and {u.denominator for u in p['U']} == {1}, 'empty control has full U')
        need({s.denominator for s in p['S']} == {f}, 'empty control lacks ordinary unit S')
        need(solve(row['word'], f)['status'] == 'empty', 'complete empty cell, not a state cap')
        if min(p['x']) > 1:
            need(sum(p['U'][i]*p['U'][i+1] < 0 for i in range(p['t'])) == 1,
                 'size-qualified empty strip still has only one U switch')
            above_one.append((f, 2*p['t']))
    need(sorted(above_one) == [(2483,50),(6511,44)], 'only two empty controls have normalized minimum above one')
    need(3*383+6511 == 2**2*1915 and 3*1915+6511 == 2**5*383, 'forcing-6511 shorter two-cycle')
    stored = json.loads((assets / 'modular_transport.json').read_text())
    w191 = next(r['word'] for r in stored['empty_components'] if r['f'] == 191)
    scaled = [2483*x for x in profile(w191)['x']]
    need(len(scaled) == len(set(scaled)) == 24 and all(x.denominator == 1 for x in scaled), 'forcing-2483 shorter ordinary 24-cycle')
    for i,e in enumerate(w191):
        need(3*scaled[i]+2483 == 2**e*scaled[(i+1)%24], 'every shorter forcing-2483 edge')
