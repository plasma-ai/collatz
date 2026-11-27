"""Finite inverse-run searches; unresolved searches prove no impossibility."""

from collections import deque


def T(v, q, c):
    return v // 2 if v % 2 == 0 else (q * v + c) // 2


def search(x, q=3, c=1, depth=6, factor=64):
    b = (q * x + 1) // 2
    root = T(x, q, c)
    K = factor * x
    if not x < root <= b < K:
        raise ValueError('Finite witness failed: x < root <= b < K')
    found = {root: [root]}
    todo = deque([(root, 0, [root])])
    seen = {root}
    maxdepth = 0
    while todo:
        v, d, path = todo.popleft()
        maxdepth = max(maxdepth, d)
        p = v
        pre = []
        while p <= b:
            if x < p <= b and p not in found:
                full = pre + path
                if not (full[0] == p and full[-1] == root):
                    raise ValueError(
                        'Finite witness failed: full[0] == p and full[-1] == root'
                    )
                if not all((T(u, q, c) == w for u, w in zip(full, full[1:]))):
                    raise ValueError(
                        'Finite witness failed: all((T(u, q, c) == w for u, w in zip(full, full[1:])))'
                    )
                if not max(full) < K:
                    raise ValueError('Finite witness failed: max(full) < K')
                found[p] = full
            p *= 2
            pre = [p] + pre
        if len(found) >= q - 1:
            return dict(
                x=x,
                q=q,
                c=c,
                depth=d,
                nodes=len(seen),
                partners=sorted(found)[: q - 1],
                paths={str(p): found[p] for p in sorted(found)[: q - 1]},
                resolved=True,
            )
        if d == depth:
            continue
        w = v
        evenpath = path
        while w < K:
            u = w
            newpath = evenpath
            chain = {w}
            while (2 * u - c) % q == 0:
                u = (2 * u - c) // q
                if u <= 0 or u in chain:
                    break
                if not u % 2:
                    raise ValueError('Finite witness failed: u % 2')
                chain.add(u)
                newpath = [u] + newpath
                if u not in seen:
                    seen.add(u)
                    todo.append((u, d + 1, newpath))
            w *= 2
            evenpath = [w] + evenpath
    return dict(
        x=x,
        q=q,
        c=c,
        depth=maxdepth,
        nodes=len(seen),
        partners=sorted(found),
        paths={str(p): found[p] for p in found},
        resolved=False,
    )


def candidates(N):
    rmax = (3 * (N + 1) // 2).bit_length() - 1
    rows = []
    hit = {}
    for r in range(1, rmax + 1):
        for s in range(1, r + 2):
            if s % 6 != 4:
                continue
            if 2 ** (r + s - 1) <= 3 ** (r - 1):
                continue
            if 5 * 2 ** (r + s) >= 6 * 3**r:
                continue
            if not r >= 7:
                raise ValueError('Finite witness failed: r >= 7')
            M = 3 ** (r - 1)
            residue = -((2 ** (s - 1) + 1) // 3) * pow(2 ** (s - 1), -1, M) % M
            if residue % 2 == 0:
                residue += M
            if not residue % 6 == 3:
                raise ValueError('Finite witness failed: residue % 6 == 3')
            count = 0
            for n in range(residue, N + 1, 2 * M):
                if n < 3:
                    continue
                b = (3 * n + 1) // 2
                numerator = 2**r * (2**s * b + 1)
                if not numerator % 3**r == 0:
                    raise ValueError('Finite witness failed: numerator % 3 ** r == 0')
                p = numerator // 3**r - 1
                if not n < p < b:
                    continue
                v = p
                for _ in range(r):
                    if not v % 2:
                        raise ValueError('Finite witness failed: v % 2')
                    v = (3 * v + 1) // 2
                for _ in range(s):
                    if not v % 2 == 0:
                        raise ValueError('Finite witness failed: v % 2 == 0')
                    v //= 2
                if not v == b:
                    raise ValueError('Finite witness failed: v == b')
                hit.setdefault(n, []).append([r, s, p])
                count += 1
            rows.append(dict(r=r, s=s, modulus=2 * M, residue=residue, count=count))
    return dict(
        N=N,
        eligible_sources=(N + 3) // 6,
        partner_sources=len(hit),
        pairs=sum(map(len, hit.values())),
        rows=rows,
        first_examples=[[n, hit[n]] for n in sorted(hit)[:8]],
    )
