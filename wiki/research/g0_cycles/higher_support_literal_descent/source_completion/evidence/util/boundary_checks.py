"""Minimum-cut and correlated block-dictionary calibration."""

from completion_common import F, gcd, ph, phases, numerator, primitive, neighbors, CASES


def minimum_test(w, m, b, refine=True):
    xs = phases(w, m, b)
    K = len(w)
    i = xs.index(min(xs))
    v = w[i + 1 :] + w[:i]
    Dt = 2 ** sum(v) - m ** len(v)
    z = F(b * numerator(v, m), Dt)
    Q = gcd(xs[0].denominator, abs(Dt))
    result = dict(w=w, m=m, b=b, deleted=w[i], minimum=str(xs[i]), root=str(z), Q=Q)
    if m == 3 and b > 0 and (min(xs) > 0):
        if not (0 < z < xs[i] and z < b * (K - 1)):
            raise ArithmeticError("exact evidence obligation")
        if w[i] == 1:
            if not (Q == 1 and gcd(abs(2 ** sum(w) - 3**K), abs(Dt)) == 1):
                raise ArithmeticError("exact evidence obligation")
    if z <= 0:
        result["wrong_sign"] = True
        return result
    starts = {x: dict(seed=str(x)) for x in neighbors(z, Q) if x > 0}
    result["seeds"] = list(map(str, starts))
    if refine:
        r = ph.refine_graph(starts, K - 1, m, b, (K, max(xs)))
        result["graph"] = r
    return result


def unit_small_orbit(n):
    x = n
    path = []
    seen = {}
    while x not in seen:
        seen[x] = len(path)
        path.append(x)
        u = 3 * x + 1
        a = (u & -u).bit_length() - 1
        x = u >> a
    cyc = path[seen[x] :]
    if not cyc == [1]:
        raise ArithmeticError("exact evidence obligation")
    return path


def dictionary():

    def V(r):
        return (1, 1) + (2, 1) * (r - 1) + (3,)

    def Q(r):
        return (
            (2, 1, 2, 2, 1) if r == 2 else (3, 1) + (2, 1) * (r - 3) + (1, 1, 2, 2, 1)
        )

    runs = (2, 2, 3)
    w = sum((V(r) for r in runs), ())
    v = sum((Q(r) for r in runs), ())
    xs, ys = (phases(w), phases(v))
    D = 2 ** sum(w) - 3 ** len(w)
    if not (min(xs) >= 3 and primitive(w) == len(w)):
        raise ArithmeticError("exact evidence obligation")
    if not 32 * numerator(v, 3) == 71 * numerator(w, 3) - 177 * D:
        raise ArithmeticError("exact evidence obligation")
    if not ys[0] == (71 * xs[0] - 177) / 32:
        raise ArithmeticError("exact evidence obligation")
    if not max(ys) == (71 * max(xs) - 547) / 72 < max(xs):
        raise ArithmeticError("exact evidence obligation")
    if not ys[0].denominator == xs[0].denominator // gcd(71, xs[0].denominator):
        raise ArithmeticError("exact evidence obligation")
    controls = []
    for name, ww, m, b in CASES[2:]:
        xx = phases(ww, m, b)
        hits = []
        for x in xx:
            y = (71 * x - 177 * b) / 32
            if y <= 0 or y.denominator % 2 == 0 or y.numerator % 2 == 0:
                continue
            endpoint, word, trace = ph.decode(y, len(ww), m, b)
            if endpoint is None:
                continue
            cycle = ph.early_cycle(trace, endpoint)
            if cycle:
                i, j, cc = cycle
                hits.append(
                    dict(
                        seed=str(y),
                        period=j - i,
                        maximum=str(max(cc)),
                        lower=(j - i, max(cc)) < (len(ww), max(xx)) and j - i > 1,
                    )
                )
        if not not any((h["lower"] for h in hits)):
            raise ArithmeticError("exact evidence obligation")
        controls.append(dict(name=name, returns=hits))
    return dict(
        source=w,
        target=v,
        D=D,
        source_q=xs[0].denominator,
        target_q=ys[0].denominator,
        source_min=str(min(xs)),
        source_max=str(max(xs)),
        target_max=str(max(ys)),
        controls=controls,
    )
