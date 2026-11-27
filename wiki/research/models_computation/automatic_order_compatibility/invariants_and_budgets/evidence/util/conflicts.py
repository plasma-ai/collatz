"""Deterministic separator conflicts, checked clique witnesses, optional exact coloring search.

All paths halt at one. Controls include the closing cycle edge before stopping.
Output stores prefixes and a full integer witness for every clique edge.
"""
import argparse
import json
import random
import time
from pathlib import Path

def bits(n):
    return tuple(map(int, bin(n)[2:][::-1]))

def word(n, m):
    a, b = (bits(n), bits(m))
    return tuple((3 * (a[i] if i < len(a) else 2) + (b[i] if i < len(b) else 2) for i in range(max(len(a), len(b)))))

def pair(w):
    ns = [0, 0]
    ended = [False, False]
    last = [None, None]
    for i, c in enumerate(w):
        for k, d in enumerate(divmod(c, 3)):
            if d == 2:
                ended[k] = True
            else:
                if not not ended[k]:
                    raise ValueError('Exact evidence obligation failed')
                ns[k] += d << i
                last[k] = d
    if not last == [1, 1]:
        raise ValueError('Exact evidence obligation failed')
    if not w[-1] != 8:
        raise ValueError('Exact evidence obligation failed')
    return tuple(ns)

def reaches(n, m, a=3, b=1):
    seen = set()
    while n != 1 and n not in seen:
        seen.add(n)
        n = n // 2 if n % 2 == 0 else (a * n + b) // 2
        if n == m:
            return True
    return False

def graph(N, L, a, b):
    yes, no = (set(), set())
    for n in range(1, N + 1):
        no.add(word(n, n))
        m, seen = (n, set())
        for _ in range(2000):
            if m == 1 or m in seen:
                break
            seen.add(m)
            m = m // 2 if m % 2 == 0 else (a * m + b) // 2
            yes.add(word(n, m))
            no.add(word(m, n))
    intersection = yes & no
    if intersection:
        return {'collision': pair(min(intersection)), 'collision_count': len(intersection)}
    ps = sorted({w[:i] for w in yes | no for i in range(1, min(L, len(w)) + 1)})
    ids = {p: i for i, p in enumerate(ps)}
    bysuffix = {}
    for label, words in enumerate((yes, no)):
        for w in sorted(words):
            for j in range(1, min(L, len(w)) + 1):
                rec = bysuffix.setdefault(w[j:], [0, 0])
                rec[label] |= 1 << ids[w[:j]]
    adj = [0] * len(ps)
    for a_mask, b_mask in bysuffix.values():
        for mask, other in ((a_mask, b_mask), (b_mask, a_mask)):
            while mask:
                bit = mask & -mask
                adj[bit.bit_length() - 1] |= other
                mask ^= bit
    return (ps, adj, bysuffix, len(yes), len(no))

def greedy(adj, trials=120):
    rng = random.Random(19)
    degrees = [x.bit_count() for x in adj]
    best = []
    for trial in range(trials):
        order = sorted(range(len(adj)), key=lambda i: (-degrees[i] * (rng.random() if trial else 1), i))
        cand, clique = ((1 << len(adj)) - 1, [])
        for i in order:
            if cand & 1 << i:
                clique.append(i)
                cand &= adj[i]
        if len(clique) > len(best):
            best = clique
    return best

def exact(adj, initial, seconds):
    best, complete = (initial[:], True)
    deadline = time.monotonic() + seconds

    def color(candidates):
        order, bounds, color_number = ([], [], 0)
        remaining = candidates
        while remaining:
            color_number += 1
            available = remaining
            while available:
                bit = available & -available
                v = bit.bit_length() - 1
                order.append(v)
                bounds.append(color_number)
                remaining ^= bit
                available &= ~bit & ~adj[v]
        return (order, bounds)

    def visit(clique, candidates):
        nonlocal best, complete
        if time.monotonic() > deadline:
            complete = False
            return
        order, bounds = color(candidates)
        for i in range(len(order) - 1, -1, -1):
            if len(clique) + bounds[i] <= len(best):
                return
            v = order[i]
            rest = candidates & adj[v]
            if rest:
                visit(clique + [v], rest)
                if not complete:
                    return
            elif len(clique) + 1 > len(best):
                best = clique + [v]
            candidates &= ~(1 << v)
    visit([], (1 << len(adj)) - 1)
    return (best, complete)

def main():
    p = argparse.ArgumentParser()
    p.add_argument('N', type=int)
    p.add_argument('L', type=int)
    p.add_argument('output', type=Path)
    p.add_argument('--exact-seconds', type=float, default=0)
    p.add_argument('--a', type=int, default=3)
    p.add_argument('--b', type=int, default=1)
    args = p.parse_args()
    start = time.monotonic()
    g = graph(args.N, args.L, args.a, args.b)
    if isinstance(g, dict):
        args.output.write_text(json.dumps(g, indent=2))
        print(json.dumps(g), flush=True)
        return
    ps, adj, bysuffix, nyes, nno = g
    clique = greedy(adj)
    proved_maximum = False
    if args.exact_seconds:
        clique, proved_maximum = exact(adj, clique, args.exact_seconds)
    clique.sort()
    clique_mask = sum((1 << i for i in clique))
    local_id = {i: j for j, i in enumerate(clique)}
    witnesses = []
    missing = {(i, j) for i in clique for j in clique if i < j}
    for suffix, (ma, mb) in sorted(bysuffix.items()):
        a_mask, b_mask = (ma & clique_mask, mb & clique_mask)
        while a_mask and b_mask:
            ai = a_mask & -a_mask
            i = ai.bit_length() - 1
            a_mask ^= ai
            bs = b_mask
            while bs:
                bj = bs & -bs
                j = bj.bit_length() - 1
                bs ^= bj
                edge = tuple(sorted((i, j)))
                if edge not in missing:
                    continue
                accepted = pair(ps[i] + suffix)
                rejected = pair(ps[j] + suffix)
                if not reaches(*accepted, args.a, args.b):
                    raise ValueError('Exact evidence obligation failed')
                if not (rejected[0] == rejected[1] or reaches(rejected[1], rejected[0], args.a, args.b)):
                    raise ValueError('Exact evidence obligation failed')
                witnesses.append({'positive_prefix': local_id[i], 'negative_prefix': local_id[j], 'suffix': suffix, 'accepted': accepted, 'rejected': rejected})
                missing.remove(edge)
        if not missing:
            break
    if not not missing:
        raise ValueError('Exact evidence obligation failed')
    result = {'N': args.N, 'L': args.L, 'prefix_count': len(ps), 'yes_count': nyes, 'no_count': nno, 'clique': len(clique), 'maximum_proved': proved_maximum, 'prefixes': [ps[i] for i in clique], 'witnesses': witnesses}
    args.output.write_text(json.dumps(result, separators=(',', ':')))
    print(json.dumps({k: v for k, v in result.items() if k not in ('prefixes', 'witnesses')} | {'seconds': round(time.monotonic() - start, 3)}), flush=True)
if __name__ == '__main__':
    main()
