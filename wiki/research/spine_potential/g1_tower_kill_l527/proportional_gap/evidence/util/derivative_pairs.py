"""Bounded critical-pair repairs over Z_(2)[a] with tracked odd characters.

The stopping counts are finite experimental domains, not completed bases.
"""

from __future__ import annotations

import time

from flint import fmpq_poly

from .affine_norm import require
from .derivative_formal import bank, generate, inspect, lead, v2q


def sig(row):
    d, p = lead(row)
    return (d, p, v2q(row[p][d]) if d >= 0 else 0)


def run(l, maxr=1, maxnew=120, coset=False):
    start = time.monotonic()
    rows = generate(l, maxr)
    precision = 100000
    rho = bank(3, 1, 10, precision)
    first = [inspect(r, rho, precision) for r in rows]
    K = max((x['rawV'] for x in first))
    rows = [[c * 2 ** (K - item['rawV']) for c in r] for r, item in zip(rows, first)]
    labels = [1] * len(rows)
    a = fmpq_poly([0, 1])
    signatures = [sig(r) for r in rows]
    pairs = []
    done = set()
    attempts = 0
    reductions = 0
    added = 0
    history = []
    best = min(
        (dict(x, rawV=K, label=1, index=i) for i, x in enumerate(first)),
        key=lambda x: -x['margin'],
    )
    targets = [r[:] for r in rows]
    target_history = []

    def pair_priority(ij):
        i, j = ij
        d, p, v = signatures[i]
        e, q, w = signatures[j]
        predicted = (
            (labels[i] if v > w else labels[j]) if v != w else labels[i] ^ labels[j]
        )
        return ((0 if predicted else 1) if coset else 0, max(d, e), max(v, w))

    def reduce_targets():
        nonlocal best, reductions
        for ti, row in enumerate(targets):
            changed = False
            while True:
                dd, pp, vv = sig(row)
                candidates = [
                    k
                    for k, (ee, qq, ww) in enumerate(signatures)
                    if qq == pp
                    and 0 <= ee <= dd
                    and (ww <= vv)
                    and (ww < vv or labels[k] == 0)
                ]
                if not candidates:
                    break
                k = max(candidates, key=lambda k: (signatures[k][0], signatures[k][2]))
                ee, _, _ = signatures[k]
                ratio = row[pp][dd] / rows[k][pp][ee]
                require(
                    v2q(ratio) > 0 or labels[k] == 0,
                    'Exact finite obligation: v2q(ratio) > 0 or labels[k] == 0',
                )
                factor = ratio * a ** (dd - ee)
                old = lead(row)
                row = [x - factor * y for x, y in zip(row, rows[k])]
                require(lead(row) < old, 'Exact finite obligation: lead(row) < old')
                reductions += 1
                changed = True
            targets[ti] = row
            if changed:
                item = inspect(row, rho, precision)
                require(
                    not item['zero'] and item['rawV'] == K,
                    "Exact finite obligation: not item['zero'] and item['rawV'] == K",
                )
                target_history.append(dict(added=added, target=ti, result=item))
                if item['margin'] > best['margin']:
                    best = dict(item, label=1, index=f'target_{ti}')

    def enqueue(k):
        d, p, v = signatures[k]
        if d < 0:
            return
        for j, (e, q, w) in enumerate(signatures[:k]):
            if e >= 0 and p == q:
                pairs.append((k, j))

    for k in range(len(rows)):
        enqueue(k)
    while pairs and added < maxnew and (attempts < 10000):
        pair = min(pairs, key=pair_priority)
        pairs.remove(pair)
        i, j = pair
        if pair in done:
            continue
        done.add(pair)
        attempts += 1
        d, p, v = signatures[i]
        e, q, w = signatures[j]
        if p != q:
            continue
        if v < w:
            i, j = (j, i)
            d, e = (e, d)
            v, w = (w, v)
        D = max(d, e)
        ratio = rows[i][p][d] / rows[j][p][e]
        require(v2q(ratio) >= 0, 'Exact finite obligation: v2q(ratio) >= 0')
        row = [
            a ** (D - d) * x - ratio * a ** (D - e) * y
            for x, y in zip(rows[i], rows[j])
        ]
        label = labels[i] ^ (v2q(ratio) == 0) * labels[j]
        while True:
            dd, pp, vv = sig(row)
            if dd < 0:
                break
            candidates = [
                k
                for k, (ee, qq, ww) in enumerate(signatures)
                if qq == pp and 0 <= ee <= dd and (ww <= vv)
            ]
            if not candidates:
                break
            k = max(candidates, key=lambda k: (signatures[k][0], signatures[k][2]))
            ee, _, _ = signatures[k]
            ratio = row[pp][dd] / rows[k][pp][ee]
            require(v2q(ratio) >= 0, 'Exact finite obligation: v2q(ratio) >= 0')
            factor = ratio * a ** (dd - ee)
            old = lead(row)
            row = [x - factor * y for x, y in zip(row, rows[k])]
            label ^= (v2q(ratio) == 0) * labels[k]
            require(lead(row) < old, 'Exact finite obligation: lead(row) < old')
            reductions += 1
        if sig(row)[0] < 0:
            require(label == 0, 'Exact finite obligation: label == 0')
            continue
        item = inspect(row, rho, precision)
        if not item['zero']:
            require(item['rawV'] >= K, "Exact finite obligation: item['rawV'] >= K")
            require(
                (item['rawV'] == K) == bool(label),
                "Exact finite obligation: (item['rawV'] == K) == bool(label)",
            )
            if label and item['margin'] > best['margin']:
                best = dict(item, label=label, index=len(rows))
        rows.append(row)
        labels.append(label)
        signatures.append(sig(row))
        added += 1
        history.append(
            dict(
                index=len(rows) - 1,
                parents=pair,
                label=label,
                result=item,
                signature=signatures[-1],
            )
        )
        enqueue(len(rows) - 1)
        if coset and added % 10 == 0:
            reduce_targets()
    if coset:
        reduce_targets()
    ans = dict(
        l=l,
        maxr=maxr,
        K=K,
        attempts=attempts,
        reductions=reductions,
        added=added,
        complete=not pairs,
        pending=len(pairs),
        best=best,
        initial=first,
        history=history,
        target_history=target_history,
        seconds=round(time.monotonic() - start, 3),
    )
    return ans
