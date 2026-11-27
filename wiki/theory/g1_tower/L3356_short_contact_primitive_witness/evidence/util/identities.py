"""Window, periodic-pair, atom-valuation and filtered-value checks."""

from fractions import Fraction as F
from math import gcd
from checks import check
from words import values, critical_entropic, nullspace
from kernel import c


def source(x0, a, eta, count):
    x = x0
    e = 0
    while x % 2 == 0:
        x //= 2
        e += 1
    J = e
    f = [eta * (2**e - 1)]
    js = [J]
    es = [e]
    V = [(a - 2) * x + eta]
    for m in range(1, count + 1):
        x = (a * x + eta) // 2
        e = 0
        while x % 2 == 0:
            x //= 2
            e += 1
        f.append(eta * 2**J * (2**e - 1))
        J += e
        js.append(J)
        es.append(e)
        V.append((a - 2) * x + eta)
    return ((a - 2) * x0 + eta, f, js, es, V)


def check_windows(x0, a, eta):
    Y, f, J, es, V = source(x0, a, eta, 80)
    S = []
    v = F(0)
    for m, fm in enumerate(f):
        v += F(fm * 2**m, a**m)
        S.append(v)
    W = [2**jm * vm for jm, vm in zip(J, V)]
    check(
        all((F(a**m, 2**m) * (Y + S[m]) == W[m] for m in range(len(f)))),
        'all((F(a ** m, 2 ** m) * (Y + S[m]) == W[m] for m in range(len(f))))',
    )
    checked = 0
    for n, N in ((3, 5), (8, 13), (10, 18), (12, 20)):
        rows = [[F(f[k - l]) for l in range(n + 1)] for k in range(n + 1, N)]
        for pp in nullspace(rows, n + 1):
            den = 1
            for v in pp:
                den = den * v.denominator // gcd(den, v.denominator)
            P = [int(v * den) for v in pp]
            pw = lambda k: sum((P[l] * W[k - l] for l in range(n + 1) if l <= k))
            C = [sum((P[l] * f[k - l] for l in range(k + 1))) for k in range(n + 1)]
            u = sum((P[l] * 2**l * a ** (n - l) for l in range(n + 1)))
            v = sum((C[l] * 2**l * a ** (n - l) for l in range(n + 1)))
            check(u * Y + v == 2**n * pw(n), 'u * Y + v == 2 ** n * pw(n)')
            check(
                all(
                    (2 ** (k - n) * pw(k) == a ** (k - n) * pw(n) for k in range(n, N))
                ),
                'all((2 ** (k - n) * pw(k) == a ** (k - n) * pw(n) for k in range(n, N)))',
            )
            check(
                (u * Y + v) % 2 ** (N + J[N - n - 1]) == 0,
                '(u * Y + v) % 2 ** (N + J[N - n - 1]) == 0',
            )
            check(pw(N) % 2 ** J[N - n] == 0, 'pw(N) % 2 ** J[N - n] == 0')
            checked += 1
    atoms = 0
    for p in (3, 5, 7, 11, 13, 17, 19):
        r = 1
        while pow(2, r, p) != 1:
            r += 1
        base = c.Q.val(2**r - 1, p)
        for m, e in enumerate(es):
            if not e:
                continue
            predicted = 0 if e % r else base + c.Q.val(e // r, p)
            check(c.Q.val(f[m], p) == predicted, 'c.Q.val(f[m], p) == predicted')
            atoms += 1
    return dict(seed=x0, a=a, eta=eta, window_vectors=checked, odd_place_atoms=atoms)


def periodic_identity():
    word, _ = critical_entropic(1600, 3)
    T = len(word)
    nums = values(word, 2**89 - 1)
    checked = 0
    for t in range(min(800, T - 100)):
        for l in range(1, 13):
            u = word[t : t + l]
            p = l
            while t + p < T and word[t + p] == u[p % l]:
                p += 1
            if t + p == T:
                continue
            carry = 0
            for i, b in enumerate(u):
                if b:
                    carry = 3 * carry + 2**i
            xt = F(nums[t], 2**t)
            xn = F(nums[t + l], 2 ** (t + l))
            check(
                (2**l - 3 ** sum(u)) * xt - carry == 2**l * (xt - xn),
                '(2 ** l - 3 ** sum(u)) * xt - carry == 2 ** l * (xt - xn)',
            )
            L = 0
            while t + l + L < T and word[t + L] == word[t + l + L]:
                L += 1
            check(L == p - l, 'L == p - l')
            checked += 1
    return checked


def egcd(a, b):
    oldr, r = (a, b)
    oldx, x = (1, 0)
    oldy, y = (0, 1)
    while r:
        q = oldr // r
        oldr, r = (r, oldr - q * r)
        oldx, x = (x, oldx - q * x)
        oldy, y = (y, oldy - q * y)
    return (oldr, oldx, oldy)


def odd_value_layers(seed, a, eta, n, N):
    Y = (a - 2) * seed + eta
    word = c.Q.word_integer(seed, 2000, a, eta)
    result = c.exact_quotient(word, n, N, a, eta, Y, raw=True)
    check(result['image_rank'] == 2, "result['image_rank'] == 2")
    h, b, d = result['triple']
    A = h * Y + b
    g, r, s = egcd(A, d)
    active = [r * h, r * b + s * d]
    root = [h * d // g, -Y * h * d // g]
    check(active[0] * Y + active[1] == g, 'active[0] * Y + active[1] == g')
    check(root[0] * Y + root[1] == 0, 'root[0] * Y + root[1] == 0')
    form = [[F(v) for v in row] for row in result['metric']]
    root2 = c.Q.quadratic(root, root, form)
    cross = c.Q.quadratic(root, active, form)
    transverse2 = c.Q.quadratic(active, active, form) - cross * cross / root2
    rows = []
    for k in (0, 1, 2, 4, 8, 16):
        red, _ = c.Q.gauss([root, [a**k * v for v in active]], form)
        w = red[0] if red[0][0] * Y + red[0][1] else red[1]
        value = w[0] * Y + w[1]
        norm2 = c.Q.quadratic(w, w, form)
        check(value and value % (a**k * g) == 0, 'value and value % (a ** k * g) == 0')
        lower = a ** (2 * k) * transverse2
        check(
            lower <= norm2 <= lower + root2 / 4, 'lower <= norm2 <= lower + root2 / 4'
        )
        rows.append(
            dict(
                k=k,
                log_norm=c.bitlog(norm2) / 2,
                paid_ratio_squared=str(norm2 / lower),
                value_multiple=str(value // (a**k * g)),
            )
        )
    return dict(seed=seed, a=a, eta=eta, n=n, N=N, rows=rows)
