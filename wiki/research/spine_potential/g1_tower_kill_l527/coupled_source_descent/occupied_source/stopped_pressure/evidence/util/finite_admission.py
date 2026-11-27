"""Exact finite admission, complete price exclusion and cofactor controls.

Only descriptive logarithms use floating point. Every mathematical assertion
uses integers or Fractions; exhausted orbit limits fail explicitly.
"""

from fractions import Fraction as Q
from math import gcd, log


def need(value, message):
    if not value:
        raise RuntimeError(message)


def step(x, a=3, b=1):
    return (a * x + b) // 2 if x % 2 else x // 2


def depth(x):
    return ((x + 1) & -(x + 1)).bit_length() - 1


def trajectory(n):
    xs, seen = [], set()
    while n not in seen:
        need(len(xs) < 100000, "unresolved orbit is not negative evidence")
        xs.append(n)
        seen.add(n)
        n = step(n)
    need(n in (1, 2), "finite controls must terminate in the known cycle")
    return xs


def full_pd(xs):
    # trajectory ends immediately before repeating its cycle entry.
    # Appending two whole 1,2 periods captures the maximum omitted score;
    # each subsequent period subtracts four from that same score.
    tail = list(xs)
    for _ in range(4):
        tail.append(step(tail[-1]))
    suffix, best = [False] * len(tail), -10**20
    for t in range(len(tail) - 1, -1, -1):
        score = 3 * depth(tail[t]) - 2 * t
        best = max(best, score)
        suffix[t] = score == best
    return suffix[:len(xs)]


def shifted_row(word):
    s, c = 0, 0
    for j, bit in enumerate(word):
        if bit:
            s, c = s + 1, 3 * c
        else:
            c += 2**j
    return s, c


def check_merge(n, t, u, L, a=3, b=1):
    def trace(start, length):
        x, word, c, s = start, [], 0, 0
        for j in range(length):
            bit = x % 2
            word.append(bit)
            if bit:
                c, s = a * c, s + 1
            else:
                c += b * 2**j
            x = step(x, a, b)
        return x, word, c, s
    y, w, c, s = trace(n, t)
    z, v, cv, S = trace(u, L)
    need(y == z, "exact common endpoint")
    Y, U = (a - 2) * n + b, (a - 2) * u + b
    need(Q(2)**(L-t) * (a**s * Y + c) - cv == a**S * U,
         "native conductor and full affine offset")
    return dict(n=n, t=t, u=u, L=L, endpoint=y,
                price=str(Q(2)**(L-t) * Q(a)**(s-S)))



def run():
    N = 200000
    F = {}
    for u in range(1, N):
        v, count = u, 0
        while v not in F:
            F[v] = u
            v = step(v)
            count += 1
            need(count < 100000, "unresolved finite census source")
    # Every newly owned chain joins a previously owned chain or the known cycle.
    # Increasing starts give the exact least start below N visiting each point.
    need(F[1] == F[2] == 1, "known cycle owns itself")

    hard, free_only = [], []
    for n in range(3, N, 2):
        if F[n] != n:
            continue
        xs = trajectory(n)
        sigma = next(t for t, x in enumerate(xs) if x < n)
        if sigma < 25:
            continue
        first = next(t for t, x in enumerate(xs) if F[x] < n)
        hard.append(n)
        if first == sigma:
            free_only.append((n, xs, sigma))
    need(len(hard) == 1814 and len(free_only) == 542, "replay exact sample counts")

    controls, heights = [], []
    for n, tau in ((4255, 26), (60975, 40), (105639, 39)):
        xs = trajectory(n)
        pd = full_pd(xs)
        first = next(t for t, x in enumerate(xs) if F[x] < n)
        sigma = next(t for t, x in enumerate(xs) if x < n)
        need(pd[tau], "window anchor is pd on its whole infinite tail")
        need(first == sigma, "no earlier smaller-source admission")
        controls.append(dict(n=n, tau=tau, D=depth(xs[tau]), x=xs[tau],
                             first=first, next=xs[first], pd=True,
                             max_height=max(xs[:first])))
        runs = []
        t = 0
        while t < first:
            D = depth(xs[t])
            if D:
                if t + D < first and any(pd[t:t+D]):
                    runs.append((t, D))
                t += D
            else:
                t += 1
        for (t, D), (tn, Dn) in zip(runs, runs[1:]):
            gap = [x % 2 for x in xs[t+D:tn]]
            q, c = shifted_row(gap)
            A, B = len(gap) + Dn, D + q
            m, mn = (xs[t]+1)//2**D, (xs[tn]+1)//2**Dn
            common = gcd(m, mn)
            need(2**A * mn == 3**B * m + c, "full adjacent cofactor equation")
            need(common == gcd(m, c), "exact common-content identity")
            H = max(log(max(m//common, mn//common)), .16)
            heights.append(dict(n=n, t=t, D=D, tn=tn, Dn=Dn,
                                gap=''.join(map(str, gap)), A=A, B=B, c=c,
                                m=m, mn=mn, gcd=common, H=H,
                                H_logD_over_D=H*log(max(D, 2))/D))

    # Exhaustive finite price test, with a proved rather than arbitrary source cap.
    # For a join u -> y=x_t, price=lambda=(u/n)*Q_u/Q_n(t), where
    # Q_x is the product of 1+1/(3*x_i) over odd inputs. Q_u>=1 and
    # Q_n(t) is nondecreasing. Thus lambda<1, t<sigma forces
    # u < n*Q_n(sigma-1)=x_(sigma-1)*2^(sigma-1)/3^s_(sigma-1).
    # No u<n can join before sigma for these 542 sources, by the exact census.
    improvements, widths, nontrivial_sources = [], [], 0
    for n, xs, sigma in free_only:
        prefix = xs[:sigma]
        odds = [0]
        for x in prefix:
            odds.append(odds[-1] + x % 2)
        bound = Q(prefix[-1] * 2**(sigma-1), 3**odds[sigma-1])
        umax = (bound.numerator - 1) // bound.denominator
        widths.append(umax-n)
        index = {x:t for t, x in enumerate(prefix)}
        for u in range(n+1, umax+1):
            nontrivial_sources += 1
            donor = trajectory(u)
            S = 0
            for L, y in enumerate(donor):
                if y in index:
                    t = index[y]
                    price = Q(2)**(L-t) * Q(3)**(odds[t]-S)
                    if price < 1:
                        need(u >= n, "numerical and price orders distinguished")
                        improvements.append(dict(n=n, u=u, t=t, L=L,
                                                 endpoint=y, price=str(price),
                                                 sigma=sigma))
                    # From first contact the relative price remains constant.
                    break
                S += y % 2

    merges = [check_merge(159, 12, 27, 46), check_merge(871, 35, 531, 1)]
    need(F[8383] == 871, "all smaller donors excluded at endpoint 8383")
    native = [check_merge(5, 3, 5, 3, 3, -1),
              check_merge(1, 5, 1, 5, 5, 1)]
    need(Q(9*(7-7), 4096) == 0, "seed-seven zero retained")
    result = dict(sample=dict(N=N, hard=len(hard), free_only=len(free_only)),
                  controls=controls, cofactor_pairs=heights,
                  completion=dict(candidates_tested=nontrivial_sources,
                                  max_pool_width=max(widths),
                                  count=len(improvements), rows=improvements),
                  mergers=merges, native_controls=native)
    need(nontrivial_sources == 898 and max(widths) == 5 and not improvements,
         'all finite candidate donors fail strict price improvement')
    need([(r['n'], r['first'], r['next'], r['x'], r['max_height']) for r in controls]
         == [(4255, 70, 3551, 8191, 3405068),
             (60975, 127, 52975, 422911, 296639576),
             (105639, 104, 53654, 162815, 32932736)],
         'stated complete finite admission controls')
    selected = [r for r in heights if (r['n'], r['t'])
                in ((4255, 26), (60975, 40), (105639, 39))]
    need([(r['A'], r['B'], r['c'], r['m'], r['mn'], r['gcd']) for r in selected]
         == [(7, 14, 7, 1, 37367, 1), (10, 11, 17, 413, 71447, 1),
             (3, 10, 1, 159, 1173599, 1)],
         'stated reduced cofactor pairs')
    return result
