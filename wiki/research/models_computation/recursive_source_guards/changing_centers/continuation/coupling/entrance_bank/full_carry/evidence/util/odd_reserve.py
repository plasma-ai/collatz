"""Odd-reserve roots, exact necessary windows, and native endpoints."""
from fractions import Fraction as F
import random
from .common import need
ALPHA=F(2**36,3**23)
BETA=F(17*2**30,3**23)-4

def plus(x):
    return (3 * x + 1) // 2 if x & 1 else x // 2

def minus(x):
    return (3 * x - 1) // 2 if x & 1 else x // 2

def control_path(x):
    path = []
    while x not in path:
        path.append(x)
        x = minus(x)
    return (path, x)

def control_bounds():
    rows = {}
    for c, nu, m in ((20, 20, 27), (14, 9, 9)):
        seeds = set(range(1, nu)) | set(range(1, m, 2))
        paths = {}
        for a in sorted(seeds):
            p, cycle = control_path(a)
            need('c not in p', c not in p)
            paths[str(a)] = dict(path=p, repeat=cycle)
        rows[str(c)] = dict(nu=nu, minimum_odd=m, paths=paths)
    return rows

def delta(c, f):
    if c == 20:
        need('f >= 1 and f % 2 == 1', f >= 1 and f % 2 == 1)
        return (5 - 3 * f) // 2
    need('c == 14 and f >= 2 and (f % 2 == 0)', c == 14 and f >= 2 and (f % 2 == 0))
    return 2 - 3 * f // 2

def coefficient(c, f):
    nu, m = (20, 27) if c == 20 else (9, 9)
    d = delta(c, f)
    return F(nu, c) * F(2) ** d * F(3 * m - 1, m) ** f

def lower(N, c, f, excess):
    nu = 20 if c == 20 else 9
    return F(2, 3) ** excess * (coefficient(c, f) * 2 ** N - nu + 1)

def windows(excesses=(0, 1, 2, 6, 24, 32, 64)):
    out = []
    for e in excesses:
        row = dict(excess=e)
        for c, nu, first in ((20, 20, 1), (14, 9, 2)):
            threshold = F(3, 2) ** e * ALPHA + max(F(0), F(3, 2) ** e * BETA + nu - 1) / 512
            f = first
            while coefficient(c, f) < threshold:
                f += 2
            m = 27 if c == 20 else 9
            need('F(3 * m - 1, m) ** 2 > 8', F(3 * m - 1, m) ** 2 > 8)
            row[str(c)] = dict(max_possible_f=f - 2, first_excluded_f=f, inequality_checked=True)
        out.append(row)
    return out

def search(B, excess):
    """All affordable canonical inverse endpoints under the total O cap.

    Q below R may occur after intermediate values much above R. At a node
    with q odd inverses remaining, W >= (3/2)^q R makes payment impossible.
    This admissible pruning rule counts every canonical-normalization O.
    """
    need('B >= 7 and B % 2 == 1', B >= 7 and B % 2 == 1)
    N = 3 * (B - 1) // 2
    R = ALPHA * 2 ** N + BETA
    cap = B + excess
    source = 3 ** B - 10
    stack = [(source, 0, 0, 10, None, '')]
    checked = visited = 0
    departures = set()
    first_paid = None
    while stack:
        x, b, t, germ, root, word = stack.pop()
        visited += 1
        if F(x + 1) >= F(3, 2) ** (cap - b) * R:
            continue
        if x & 1 and (x + 1) % 3 and (x + 1 < R):
            checked += 1
            if first_paid is None:
                first_paid = dict(head=x, odd=b, depth=t, word=word)
            if root is not None:
                c, f, _ = root
                bound = lower(N, c, f, excess)
                need('x + 1 >= bound', x + 1 >= bound)
                departures.add((c, f))
        for bit in (0, 1):
            if bit:
                if b == cap or x % 3 != 2:
                    continue
                z = (2 * x - 1) // 3
                if z <= 0:
                    continue
            else:
                z = 2 * x
            root2, germ2 = (root, germ)
            if root is None and b < B:
                if bit == 0 and germ in (10, 7):
                    c, f = (2 * germ, B - b)
                    d = delta(c, f)
                    need('t + 1 == N + d', t + 1 == N + d)
                    need('z == 2 ** (N + d) * 3 ** f - c', z == 2 ** (N + d) * 3 ** f - c)
                    root2 = (c, f, t + 1)
                elif bit:
                    need('germ in (10, 7)', germ in (10, 7))
                    germ2 = (2 * germ + 1) // 3
                else:
                    need('germ == 5', germ == 5)
                    germ2 = 10
            stack.append((z, b + bit, t + 1, germ2, root2, word + str(bit)))
    return dict(B=B, N=N, excess=excess, nodes=visited, canonical_endpoints=checked, first_departures=sorted(departures), first_paid=first_paid)

def critical_stem():
    rows = []
    for B in range(7, 30, 2):
        N = 3 * (B - 1) // 2
        x = 3 ** B - 10
        word = '110' * ((B - 1) // 2) + '1'
        for bit in word:
            if bit == '1':
                need('x % 3 == 2', x % 3 == 2)
                x = (2 * x - 1) // 3
            else:
                x *= 2
        need('x == 2 ** (N + 1) - 7', x == 2 ** (N + 1) - 7)
        need("len(word) == N + 1 and word.count('1') == B", len(word) == N + 1 and word.count('1') == B)
        rows.append(dict(B=B, N=N, endpoint=x))
    return rows

def nonvacuous_endpoints():
    """Check the bound even when an endpoint is not affordable."""
    rng = random.Random(29017)
    counts = {20: 0, 14: 0}
    affordable = []
    for B in (7, 9, 13, 21, 31):
        N = 3 * (B - 1) // 2
        R = ALPHA * 2 ** N + BETA
        for c in (20, 14):
            for f in range(1 if c == 20 else 2, B + 1, 2):
                d = delta(c, f)
                xroot = 2 ** (N + d) * 3 ** f - c
                for _ in range(60):
                    x, b, t = (xroot, B - f, N + d)
                    for _ in range(rng.randrange(1, 60)):
                        if x % 3 == 2 and (2 * x - 1) // 3 % 3 and rng.randrange(3):
                            x = (2 * x - 1) // 3
                            b += 1
                        else:
                            x *= 2
                        t += 1
                    if not x & 1:
                        continue
                    r, u = (0, x + 1)
                    while u % 3 == 0:
                        u //= 3
                        r += 1
                    Q = u * 2 ** r
                    e = max(0, b + r - B)
                    need('Q >= lower(N, c, f, e)', Q >= lower(N, c, f, e))
                    counts[c] += 1
                    if Q < R:
                        affordable.append(dict(B=B, c=c, f=f, excess=e, Q=Q, depth=t + r))
    need('min(counts.values()) > 500', min(counts.values()) > 500)
    return dict(counts=counts, affordable=affordable)
