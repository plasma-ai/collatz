"""First test: accept unequal-potential smooth siblings with the original fixed.

The entire finite smaller-smooth union is used, after literal convergence of
every owner is checked. This is neither the complete smaller-integer union nor
a termination theorem for the restricted union.
"""
import json

def step(y):
    return (3 * y + 1) // 2 if y % 2 else 3 * y // 4 if y % 4 == 0 else (y - 2) // 4

def path(y):
    values = []
    seen = set()
    a = b = 0
    while y:
        if y in seen or len(values) >= 50000 or y.bit_length() > 10000:
            raise ValueError('uncompleted owner: no basin assigned')
        seen.add(y)
        values.append(y)
        if y & 1:
            a += 1
            b += 1
        elif y % 4 == 0:
            a += 1
            b += 2
        else:
            b += 2
        y = step(y)
    values.append(0)
    return (values, b - 2 * a)

def candidates(n):
    out = {}
    p3 = 1
    K = 0
    while p3 < n + 3:
        v = p3
        L = 0
        while v < n + 3:
            for c in (1, 3):
                y = v - c
                if 0 <= y < n:
                    out.setdefault(y, (L, K, c))
            v *= 2
            L += 1
        p3 *= 3
        K += 1
    return out
if __name__ == '__main__':
    union = {}
    owners = {}
    for r in range(1, 33):
        n = 12 * 8 ** r - 3
        Y = 12 * 9 ** r - 3
        for y, address in sorted(candidates(n).items()):
            if y in owners:
                continue
            values, pi = path(y)
            owners[y] = (address, pi)
            for j, x in enumerate(values):
                if x not in union or y < union[x][0]:
                    union[x] = (y, j)
        x = Y
        t = 0
        while x not in union:
            x = step(x)
            t += 1
            if t > 50000:
                raise ValueError('unresolved packet: no capture declared')
        y, j = union[x]
        if not y < n:
            raise AssertionError('Exact mathematical check failed')
        replay = y
        for _ in range(j):
            replay = step(replay)
        if not replay == x:
            raise AssertionError('Exact mathematical check failed')
        _, piY = path(Y)
        (L, K, c), piy = owners[y]
        lam, mu = (L - 2, K - (2 * r + 1))
        defect = piy - piY - lam - 2 * mu
        print(json.dumps(dict(r=r, post_packet_time=t, meeting=x, owner=y, owner_depth=j, address=[L, K, c], lambda_=lam, mu=mu, potential_defect=defect, n=n, candidates=len(owners), union=len(union))), flush=True)
