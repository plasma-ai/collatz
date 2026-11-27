"""Search for first-return weight failures with literal finite trajectories."""
import json

def addr(x):
    q = x + 3
    L = (q & -q).bit_length() - 1
    q >>= L
    K = 0
    while q % 3 == 0:
        K += 1
        q //= 3
    return (q, L, K)

def S(n):
    return (3 * n + 1) // 2 if n % 2 else 3 * n // 4 if n % 4 == 0 else (n - 2) // 4
tried = 0
unresolved = []
up = []
same = []
for w in range(1, 501, 2):
    if w % 3 == 0:
        continue
    for K in range(0, 101):
        for L in range(3):
            n = w * 2 ** L * 3 ** K - 3
            if n <= 0:
                continue
            x = n
            for time in range(1, 10001):
                x = S(x)
                v, l, k = addr(x)
                if v <= w:
                    tried += 1
                    if v == w:
                        r = dict(n=n, w=w, L=L, K=K, end=x, l=l, k=k, time=time, deltaW=2 * l + 3 * k - 2 * L - 3 * K)
                        same.append(r)
                        if r['deltaW'] >= 0:
                            up.append(r)
                            print(json.dumps({'nondecreasing': r}), flush=True)
                    break
            else:
                unresolved.append(dict(n=n, w=w, L=L, K=K))
print(json.dumps({'tested': tried, 'same_unit_returns': len(same), 'nondecreasing': up, 'unresolved': unresolved}), flush=True)
