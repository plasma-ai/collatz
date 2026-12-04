"""Exact optimal closed walks of lengths 2..6 in declared finite bank boxes."""

import argparse
import json
import time
from math import gcd
from pathlib import Path
import networkx as nx
from core import check_cycle, compare, weight_interval


def make_edges(q, sign, M, E, T, modulus=None):
    modulus = modulus or 2 * q
    banks = [m for m in range(1, M + 1) if gcd(m, modulus) == 1]
    tolls = [c for c in range(1, T + 1) if gcd(c, modulus) == 1]
    edges = []
    counts = dict(
        triples=0,
        nonpositive=0,
        exponent_excluded=0,
        bank_excluded=0,
        coprime_excluded=0,
    )
    for m in banks:
        a = m
        for d in range(1, E + 1):
            a *= q
            for c in tolls:
                counts['triples'] += 1
                value = a + sign * c
                if value <= 0:
                    counts['nonpositive'] += 1
                    continue
                k = (value & -value).bit_length() - 1
                if not 1 <= k <= E:
                    counts['exponent_excluded'] += 1
                    continue
                n = value >> k
                if n > M:
                    counts['bank_excluded'] += 1
                    continue
                if gcd(n, modulus) != 1:
                    counts['coprime_excluded'] += 1
                    continue
                edges.append(dict(m=m, n=n, D=d, K=k, C=c))
    return edges, counts


def summarize(edges, q, sign, M, caps, minimum_h=1, modulus=None):
    modulus = modulus or 2 * q
    logs = {e['C']: weight_interval(0, e['C']) for e in edges}
    rows = []
    cache = {}
    for E in caps:
        for h in range(minimum_h, 5):
            candidates = [
                e
                for e in edges
                if h <= min(e['D'], e['K']) and max(e['D'], e['K']) <= E
            ]
            signature = tuple(
                (e['m'], e['n'], e['D'], e['K'], e['C']) for e in candidates
            )
            if signature in cache:
                rows.extend([dict(row, E=E, h=h) for row in cache[signature]])
                print(
                    json.dumps(dict(progress=dict(E=E, h=h), identical_graph=True)),
                    flush=True,
                )
                continue
            best_edges = {}
            multiplicity = {}
            for e in candidates:
                key = (e['m'], e['n'])
                multiplicity[key] = multiplicity.get(key, 0) + 1
                old = best_edges.get(key)
                if old is None or compare(e['K'], e['C'], old['K'], old['C']) > 0:
                    best_edges[key] = e
            graph = nx.DiGraph()
            graph.add_edges_from(best_edges)
            components = [
                sorted(c)
                for c in nx.strongly_connected_components(graph)
                if len(c) > 1 or (next(iter(c)), next(iter(c))) in best_edges
            ]
            optimum = {t: None for t in range(2, 7)}
            best_nonconstant = {t: None for t in range(2, 7)}
            counts = {t: 0 for t in range(2, 7)}
            for comp in components:
                nodes = set(comp)
                adjacency = {m: [] for m in comp}
                for (m, n), e in best_edges.items():
                    if m in nodes and n in nodes:
                        lo, hi = logs[e['C']]
                        shift = 99 * e['K'] * (1 << 40)
                        adjacency[m].append(
                            (n, e, lo + shift, hi + shift, multiplicity[(m, n)])
                        )
                # Dynamic-programming state: k, C-product, lower, upper, edge path.
                # A separate bit tracks whether any bank changes, to report
                # genuine multibank walks as well as the unrestricted optimum.
                for source in comp:
                    dp = {(source, False): (0, 1, 0, 0, [])}
                    walk_counts = {source: 1}
                    for t in range(1, 7):
                        new = {}
                        next_counts = {}
                        for m, cnt in walk_counts.items():
                            for n, e, elo, ehi, mult in adjacency[m]:
                                next_counts[n] = next_counts.get(n, 0) + cnt * mult
                        walk_counts = next_counts
                        for (m, changed), rec in dp.items():
                            k, p, lo, hi, path = rec
                            for n, e, elo, ehi, mult in adjacency[m]:
                                key = (n, changed or m != n)
                                candidate = (
                                    k + e['K'],
                                    p * e['C'],
                                    lo + elo,
                                    hi + ehi,
                                    path + [e],
                                )
                                old = new.get(key)
                                if (
                                    old is None
                                    or candidate[2] > old[3]
                                    or (
                                        candidate[3] >= old[2]
                                        and compare(
                                            candidate[0], candidate[1], old[0], old[1]
                                        )
                                        > 0
                                    )
                                ):
                                    new[key] = candidate
                        dp = new
                        if t < 2:
                            continue
                        counts[t] += walk_counts.get(source, 0)
                        for changed in (False, True):
                            rec = dp.get((source, changed))
                            if rec is None:
                                continue
                            old = optimum[t]
                            if (
                                old is None
                                or compare(rec[0], rec[1], old[0], old[1]) > 0
                            ):
                                optimum[t] = rec
                            if changed:
                                old = best_nonconstant[t]
                                if (
                                    old is None
                                    or compare(rec[0], rec[1], old[0], old[1]) > 0
                                ):
                                    best_nonconstant[t] = rec
            for t in range(2, 7):
                row = dict(
                    E=E,
                    h=h,
                    t=t,
                    bank_cap=M,
                    edges=len(candidates),
                    effective_edges=len(best_edges),
                    cyclic_components=len(components),
                    cyclic_banks=sum(map(len, components)),
                    rooted_closed_walks=counts[t],
                )
                for label, rec in [
                    ('maximum', optimum[t]),
                    ('nonconstant_maximum', best_nonconstant[t]),
                ]:
                    if rec is not None:
                        answer = check_cycle(rec[4], q, sign, modulus, h=h)
                        answer['edges'] = rec[4]
                        row[label] = answer
                rows.append(row)
            cache[signature] = rows[-5:]
            print(
                json.dumps(
                    dict(
                        progress=dict(E=E, h=h),
                        edges=len(candidates),
                        cyclic_banks=sum(map(len, components)),
                        best_mean_intervals=[
                            rows[-i].get('maximum', {}).get('mean_interval')
                            for i in range(5, 0, -1)
                        ],
                    )
                ),
                flush=True,
            )
    return rows


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--cap', type=int, default=128)
    ap.add_argument('--bank', type=int, default=511)
    ap.add_argument('--toll', type=int, default=31)
    ap.add_argument('--q', type=int, default=3)
    ap.add_argument('--sign', type=int, default=1)
    ap.add_argument('--out', type=Path, required=True)
    args = ap.parse_args()
    start = time.monotonic()
    edges, counts = make_edges(args.q, args.sign, args.bank, args.cap, args.toll)
    print(
        json.dumps(
            dict(generated=len(edges), counts=counts, seconds=time.monotonic() - start)
        ),
        flush=True,
    )
    caps = sorted(
        set(
            [e for e in (4, 8, 16, 32, 64, 128, 256, 512) if e <= args.cap] + [args.cap]
        )
    )
    rows = summarize(edges, args.q, args.sign, args.bank, caps)
    data = dict(
        q=args.q,
        sign=args.sign,
        modulus=2 * args.q,
        bank_cap=args.bank,
        E=args.cap,
        C=args.toll,
        counts=counts,
        rows=rows,
    )
    args.out.write_text(json.dumps(data, indent=2) + '\n')
    print(
        json.dumps(dict(output=str(args.out), seconds=time.monotonic() - start)),
        flush=True,
    )


if __name__ == '__main__':
    main()
