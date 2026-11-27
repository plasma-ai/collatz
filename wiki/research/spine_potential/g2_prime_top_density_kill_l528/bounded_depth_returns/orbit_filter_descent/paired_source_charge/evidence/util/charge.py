"""Exact tests for original-prefix freezing and odd-surplus shadow descent.

No finite computation is used as a proof of infinite coverage.
"""

from collections import deque
from fractions import Fraction


def T(x, q=3, c=1):
    return (q * x + c) // 2 if x % 2 else x // 2


def depth(x):
    if not x != -1:
        raise ValueError('exact evidence obligation failed')
    a = abs(x + 1)
    return (a & -a).bit_length() - 1


def order(x):
    d = depth(x)
    return ((x + 1) // 2**d, d)


def affine(word, q=3, c=1):
    carry = s = 0
    for t, e in enumerate(word):
        if e:
            carry = q * carry + c * 2**t
            s += 1
    return (s, carry)


def trace(n, steps, q=3, c=1):
    states = [n]
    word = []
    for _ in range(steps):
        word.append(states[-1] % 2)
        states.append(T(states[-1], q, c))
    return (states, word)


def prefix_tests():
    results = []
    for q, c in [(3, 1), (3, -1), (5, 1)]:
        counts = dict(q=q, c=c, windows=0, integral=0, late_integral=0, paid=0)
        for n in range(3, 2000, 4):
            h = (n - 1) // 2
            xs, _ = trace(T(n, q, c), 80, q, c)
            ys, word = trace(h, 80, q, c)
            power = 1
            for t in range(1, 81):
                power *= q ** word[t - 1]
                delta = xs[t] - ys[t]
                z = Fraction(h) + Fraction(2**t * delta, power)
                counts['windows'] += 1
                if z.denominator != 1:
                    continue
                counts['integral'] += 1
                actual = int(z)
                for e in word[:t]:
                    if not actual % 2 == e:
                        raise ValueError('exact evidence obligation failed')
                    actual = T(actual, q, c)
                if not actual == xs[t]:
                    raise ValueError('exact evidence obligation failed')
                if t < n.bit_length() or t <= depth(h):
                    continue
                counts['late_integral'] += 1
                if z > 0 and order(int(z)) < order(n):
                    if not (delta == 0 and z == h):
                        raise ValueError('exact evidence obligation failed')
                    counts['paid'] += 1
        results.append(counts)
    return results


def predecessor_tests():
    checks = 0
    surplus = []
    for N in [3, 4, 5, 7, 9, 13]:
        n = 8**N - 5
        for r in range(min(N, 4) + 1):
            endpoint = 9**r * 8 ** (N - r) - 5
            queue = deque([(endpoint, 0, 0)])
            while queue:
                z, L, s = queue.popleft()
                if order(z) < order(n):
                    if not s > 2 * r:
                        raise ValueError('exact evidence obligation failed')
                    if len(surplus) < 12:
                        surplus.append(
                            dict(
                                N=N,
                                r=r,
                                z=str(z),
                                L=L,
                                s=s,
                                surplus=s - 2 * r,
                                order=order(z),
                            )
                        )
                if s <= 2 * r:
                    checks += 1
                    if not order(z) >= order(n):
                        raise ValueError('exact evidence obligation failed')
                if L == 18:
                    continue
                queue.append((2 * z, L + 1, s))
                if z % 3 == 2:
                    queue.append(((2 * z - 1) // 3, L + 1, s + 1))
    return dict(checked_non_surplus=checks, paid_samples=surplus)


def surplus_guard():
    rows = []
    for n in [435 + 648 * k for k in range(100)] + [8**N - 5 for N in [13, 31, 49, 67]]:
        if not (depth(n) == 2 and (8 * n + 3) % 81 == 0):
            raise ValueError('exact evidence obligation failed')
        W = (8 * n + 3) // 81
        z = 16 * W - 1
        if not (order(z) == (W, 4) and order(z) < order(n)):
            raise ValueError('exact evidence obligation failed')
        states, word = trace(z, 8)
        if not word == [1] * 4 + [0, 1, 0, 0]:
            raise ValueError('exact evidence obligation failed')
        if not states[-1] == T(n):
            raise ValueError('exact evidence obligation failed')
        if n in [435, 1083] or n > 10**10:
            rows.append(
                dict(
                    n=str(n), ancestor=str(z), order_ratio=str(Fraction(W, order(n)[0]))
                )
            )
    n = 1083
    z = (128 * n - 33) // 81
    controls = []
    for q, c in [(3, -1), (5, 1)]:
        states, word = trace(z, 8, q, c)
        if not states[-1] != T(n, q, c):
            raise ValueError('exact evidence obligation failed')
        controls.append(
            dict(
                q=q,
                c=c,
                ancestor=z,
                word=word,
                output=states[-1],
                input_endpoint=T(n, q, c),
            )
        )
    if not [N for N in range(1, 18, 2) if (pow(8, N + 1, 81) - 37) % 81 == 0] == [13]:
        raise ValueError('exact evidence obligation failed')
    return dict(positive_examples=rows, native_controls=controls)


def return_obstruction():
    n = 8**7 - 5
    xs, u = trace(T(n), 30)
    ys, v = trace((n - 1) // 2, 30)
    p, q = (21, 24)
    s, cu = affine(u[p:q])
    ss, cv = affine(v[p:q])
    k = 1 + sum(u[:p])
    if not (s == ss == 1 and cu - cv == -2 and (k == 14)):
        raise ValueError('exact evidence obligation failed')
    if not (u[p:q] == [0, 1, 0] and v[p:q] == [0, 0, 1]):
        raise ValueError('exact evidence obligation failed')
    dp, dq = (xs[p] - ys[p], xs[q] - ys[q])
    if not 2 ** (q - p) * dq == 3**s * dp + cu - cv:
        raise ValueError('exact evidence obligation failed')
    if not 2**s * abs(dq) < 3**s * abs(dp):
        raise ValueError('exact evidence obligation failed')
    candidate = Fraction(n) + Fraction(2 ** (p + 1) * (cu - cv), 3 ** (k + s))
    if not candidate.denominator == 3**15:
        raise ValueError('exact evidence obligation failed')
    first_floor = next((t + 1 for t, x in enumerate(xs) if order(x) < order(n)))
    if not (first_floor == 26 and q + 1 < first_floor):
        raise ValueError('exact evidence obligation failed')
    return dict(
        n=n,
        p=p,
        q=q,
        prefix_odds=k,
        return_input='010',
        return_output='001',
        carry_difference=cu - cv,
        Delta_p=dp,
        Delta_q=dq,
        original_candidate=str(candidate),
        first_forward_floor=first_floor,
    )
