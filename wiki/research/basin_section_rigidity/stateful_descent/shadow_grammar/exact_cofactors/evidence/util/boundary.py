"""Faithful arithmetic boundary map and same-unit transition checks."""
import json
from sixth_capture import forward_affine
from affine_lifts import address, replay
from smooth_siblings import path, step

def boundary(w, L, K):
    if not (w > 0 and w % 2 and w % 3 and (L in (0, 1, 2)) and (K >= 0)):
        raise AssertionError('Exact mathematical check failed')
    N = w * 3 ** K
    n = N * 2 ** L - 3
    if not n > 0:
        raise AssertionError('Exact mathematical check failed')
    if L == 0:
        if N % 4 == 3:
            y3, f = (3 * (N + 1) // 4, 'u')
        else:
            y3, f = ((N + 7) // 4, 'p')
    elif L == 1:
        y3, f = (3 * N - 1, 'o')
    else:
        y3, f = (3 * (N + 1) // 2, 'op')
    y = y3 - 3
    if not replay(n, f) == y:
        raise AssertionError('Exact mathematical check failed')
    ww, ll, kk, WW = address(y)
    t, ll = divmod(ll, 3)
    kk += 2 * t
    endpoint = ww * 2 ** ll * 3 ** kk - 3
    word = f + 'ou' * t
    if not replay(n, word) == endpoint:
        raise AssertionError('Exact mathematical check failed')
    if not WW == 2 * ll + 3 * kk:
        raise AssertionError('Exact mathematical check failed')
    return dict(n=n, endpoint=endpoint, word=word, address=[ww, ll, kk], weight=WW)

def main():
    same = []
    checked = 0
    for w in range(1, 1002, 2):
        if w % 3 == 0:
            continue
        for L in range(3):
            for K in range(25):
                if w * 2 ** L * 3 ** K <= 3:
                    continue
                row = boundary(w, L, K)
                if row['address'][0] == w:
                    same.append(dict(w=w, L=L, K=K, **row))
                checked += 1
    if not {row['n'] for row in same} == {1, 3, 6, 9, 18}:
        raise AssertionError('Exact mathematical check failed')
    print(json.dumps(dict(kind='boundary_formula', checked=checked, same_unit=same)), flush=True)
    bases = []
    for L in range(8):
        for K in range(5):
            if 2 * L + 3 * K >= 15:
                continue
            n = 2 ** L * 3 ** K - 3
            if n < 0:
                continue
            values, _ = path(n)
            bases.append(dict(L=L, K=K, n=n, steps=len(values) - 1))
    print(json.dumps(dict(kind='unit_one_bases', count=len(bases), max_n=max((row['n'] for row in bases)), rows=bases)), flush=True)
    exceptions = []
    for n in (3, 7, 15, 51):
        values, _ = path(n)
        if not values[-1] == 0:
            raise AssertionError('Exact mathematical check failed')
        exceptions.append(dict(n=n, steps=len(values) - 1, values=values))
    print(json.dumps(dict(kind='completed_exceptions', rows=exceptions)), flush=True)
    for w, L, K in [(1, 1, 1), (1, 1, 2), (1, 1, 3), (5, 1, 0)]:
        row = boundary(w, L, K)
        count = 1
        while row['address'][0] > w:
            row = boundary(*row['address'])
            count += 1
            if not count < 100:
                raise AssertionError('Exact mathematical check failed')
        print(json.dumps(dict(kind='first_return_exception', w=w, L=L, K=K, boundary_steps=count, endpoint=row['endpoint'], new_address=row['address'], new_weight=row['weight'])), flush=True)
    raw = {'u': (1, 2, 3), 'p': (0, 2, 7), 'o': (1, 1, -2), 'op': (1, 3, 12)}
    checks = 0
    for g, (ag, bg, Dg) in raw.items():
        for h, (ah, bh, Dh) in raw.items():
            for t in range(65):
                word = g + 'ou' * t + h
                A, B = forward_affine(word)
                D = (B + 3 - 3 * A) * 2 ** (bg + 3 * t + bh)
                if not D == 3 ** (ah + 2 * t) * Dg + Dh * 2 ** (bg + 3 * t):
                    raise AssertionError('Exact mathematical check failed')
                checks += 1
    if not 3 * -2 + -2 * 2 == -10:
        raise AssertionError('Exact mathematical check failed')
    if not replay(7, 'oo') == 17:
        raise AssertionError('Exact mathematical check failed')
    print(json.dumps(dict(kind='two_row_offset', checks=checks, raw=raw, two_odd_return_unit=5, offset=-10)), flush=True)
if __name__ == '__main__':
    main()
