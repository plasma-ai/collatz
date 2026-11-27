"""Exact finite checks for clock bank; no infinite exclusion is asserted."""
from common import ROOT, BASE, TMP, need
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import json
import levels as lr
from arithmetic import block, lift, val

def oddpart(n):
    return abs(n) // (abs(n) & -abs(n))

def clock_check(a, b, row):
    """An odd right state, with at least one intervening odd original step."""
    need(b['X'] % 2 and b['s'] > a['s'] and (a['q'] > 0), "b['X'] % 2 and b['s'] > a['s'] and (a['q'] > 0)")
    vi, vj = (val(a['X']), val(b['X']))
    ci, cj = (a['k'] - vi, b['k'] - vj)
    if row['zero']:
        need(ci == cj, 'ci == cj')
        return False
    if ci != cj:
        need(row['nu'] <= b['N'], "row['nu'] <= b['N']")
    else:
        g = gcd(a['p'], b['p'])
        alpha, beta = (a['p'] // g, b['p'] // g)
        d = b['N'] + b['k'] - a['N'] - a['k']
        need(a['N'] + vi < b['N'] and d > 0, "a['N'] + vi < b['N'] and d > 0")
        delta = beta * 2 ** d - alpha * 3 ** (b['s'] - a['s'])
        need(delta % 2, 'delta % 2')
        mismatch = beta * (a['X'] // 2 ** vi) - alpha * b['X']
        need(mismatch and row['nu'] == b['N'] + val(mismatch), "mismatch and row['nu'] == b['N'] + val(mismatch)")
    return ci == cj

def palette(n, i, j):
    zi, zj = (lr.original(n, i), lr.original(n, j))
    need(zj['X'] % 2 and zj['s'] > zi['s'], "zj['X'] % 2 and zj['s'] > zi['s']")
    left = {b: lr.partial_rows(zi, b) for b in range(1, i + 1)}
    right = {b: lr.partial_rows(zj, b) for b in range(1, j + 1)}
    e, _, _, K, k, _ = block(zj['X'] + 1)
    floor = j + (e if K == 1 else k)
    counts = dict(all=0, aligned=0, eligible=0, zero=0)
    best = {key: None for key in ('all', 'aligned', 'eligible')}
    maxnu = -1
    witness = None
    for ls in left.values():
        for rs in right.values():
            for q in ls.keys() & rs.keys():
                if not q:
                    continue
                a, b = (ls[q], rs[q])
                r = lr.pair(a, b)
                aligned = clock_check(a, b, r)
                counts['all'] += 1
                if r['zero']:
                    counts['zero'] += 1
                    continue
                maxnu = max(maxnu, r['nu'])
                for key, take in (('all', True), ('aligned', aligned), ('eligible', r['nu'] >= floor)):
                    if take:
                        if key != 'all':
                            counts[key] += 1
                        if best[key] is None or r['Q'] > best[key]['row']['Q']:
                            best[key] = dict(row=r, left=a, right=b)
                if aligned:
                    need(b['a'] <= ls[0]['k'] - val(a['X']), "b['a'] <= ls[0]['k'] - val(a['X'])")
    for key, r in best.items():
        if r is not None:
            row = r['row']
            r['J'] = lr.charge(r['left'], r['right'], row)
            A, B = (row['A'], row['B'] - row['A'])
            if A < 0:
                A, B = (-A, -B)
            need(gcd(A, B) == 1 and A % 2, 'gcd(A, B) == 1 and A % 2')
            r['shifted'] = dict(A=A, B=B, Q=F(2 ** row['nu'], abs(A) + abs(B)))
            r['right_lift'] = lift(n + 1, j, A, B)
            need((r['right_lift'] is not None) == (key == 'eligible' or row['nu'] >= floor), "(r['right_lift'] is not None) == (key == 'eligible' or row['nu'] >= floor)")
            if key == 'eligible':
                r['earlier_lifts'] = [ll for t in (0, i) if (ll := lift(n + 1, t, A, B))]
    max_left = max((ls[0]['k'] - val(zi['X']) for ls in left.values() if ls), default=-1)
    return dict(n=n, i=i, j=j, Xi=zi['X'], Xj=zj['X'], floor=floor, counts=counts, maximum_precision=maxnu, left_conductor_horizon=max_left, best=best)

def prime_transport():
    n, q, i = (2 ** 22 - 1, 18, 22)
    a = lr.partial_rows(lr.original(n, i), 22)[q]
    wi = 2 ** (a['N'] + a['k']) * a['p']
    need(gcd(383, 6 * wi) == 1, 'gcd(383, 6 * wi) == 1')
    out = []
    for j in range(26, 49):
        z = lr.original(n, j)
        for b in range(1, j + 1):
            rows = lr.partial_rows(z, b)
            if q not in rows:
                continue
            r = rows[q]
            P = lr.level_row(a, r)
            W = 2 ** (j + r['k']) * r['p']
            h = 3 ** (r['s'] - a['s'])
            C = (r['C'] - h * a['C']) // 2 ** i
            for m in (5, 7, 11, 13, 25, 41, 251, 383):
                if gcd(m, 6 * wi) != 1:
                    continue
                need(all((x % m == 0 for x in P)) == (C % m == 0 and (W - h * wi) % m == 0), 'all((x % m == 0 for x in P)) == (C % m == 0 and (W - h * wi) % m == 0)')
            if gcd(*P) % 383 == 0:
                out.append(dict(j=j, offset=b, q=q, content=gcd(*P), C=C, row=lr.pair(a, r)))
    need(any((r['j'] == 38 and r['offset'] == 19 for r in out)), "any((r['j'] == 38 and r['offset'] == 19 for r in out))")
    need(not any((r['j'] == 39 for r in out)), "not any((r['j'] == 39 for r in out))")
    return dict(n=n, q=q, left=a, Wi=wi, content383_rows=out)

def main():
    cases = [(27, 20, 21), (2 ** 22 - 1, 22, 38), (2 ** 22 - 1, 25, 38), (2 ** 22 - 1, 26, 38), (9197231643956315, 56, 60), (9197231643956315, 56, 63), (9197231643956315, 60, 63)]
    report = [palette(*case) for case in cases]
    primes = prime_transport()
    (TMP / 'clock_bank.json').write_text(json.dumps(dict(palettes=report, primes=primes), indent=2, default=str) + '\n')
    for r in report:
        print(json.dumps({k: r[k] for k in ('n', 'i', 'j', 'floor', 'counts', 'maximum_precision', 'left_conductor_horizon')}, default=str))
        for label, b in r['best'].items():
            if b is not None:
                print(label, dict(Q=str(b['row']['Q']), nu=b['row']['nu'], bi=b['row']['bi'], bj=b['row']['bj'], q=b['row']['q'], ki=b['row']['ki'], kj=b['row']['kj'], shiftQ=str(b['shifted']['Q']), price=b['right_lift']['price'] if b['right_lift'] else None))
    print('383-bearing positions', sorted({r['j'] for r in primes['content383_rows']}))
    print('PASS exact clock gate, finite lookahead, full contents, genuine paid lifts, and joint odd-content congruences')
