"""Exact local implementation; all obligations use the shared checker."""

from .common import T, val, inv, check


def stats(n):
    x = n
    t = k = 0
    path = []
    while x != 1:
        if t >= 100000:
            raise RuntimeError("unresolved finite orbit")
        path.append(x)
        k += x % 2
        t += 1
        x = T(x)
    return dict(tau=t, odd=k, H=t - 2 * k, path=path + [1])


def timed(n, length):
    xs = [n]
    ks = [0]
    for _ in range(length):
        ks.append(ks[-1] + xs[-1] % 2)
        xs.append(T(xs[-1]))
    return (xs, ks)


def minus_one(n):
    v = val(n + 5, 2)
    check(v % 3 == 1, "balance predicate v % 3 == 1")
    l = (v - 1) // 3
    C = (n + 5) // 2**v
    ns = stats(n)
    rows = []
    for s in range(1, 3 * l + 1):
        p = 2**s * C - 1
        ps = stats(p)
        D = 3 * l + 1 - s
        ok = ns["H"] - ps["H"] == D
        rec = dict(
            s=s,
            p=p,
            tau=ps["tau"],
            odd=ps["odd"],
            H=ps["H"],
            delta=D,
            imbalance=ns["H"] - ps["H"] - D,
            all_clock_reset=ok,
        )
        if ok:
            tn = max(ns["tau"], ps["tau"] + D, 3 * l + 2)
            pn = tn - D
            xn = n
            xp = p
            kn = kp = 0
            for _ in range(tn):
                kn += xn % 2
                xn = T(xn)
            for _ in range(pn):
                kp += xp % 2
                xp = T(xp)
            check(xn == xp and kn == kp, "balance: xn == xp and kn == kp")
            h = tn - 3 * l - 1
            xx = p
            word = ""
            for j in range(pn):
                word += "O" if xx % 2 else "E"
                xx = T(xx)
            check(
                word[:s] == "O" * s and len(word[s:]) == h,
                "balance: word[:s] == 'O' * s and len(word[s:]) == h",
            )
            Z = xx
            iw = word[s:][::-1]
            check(inv(Z, iw) == 3**s * C - 1, "balance: inv(Z, iw) == 3 ** s * C - 1")
            rec["meeting"] = dict(n_clock=tn, p_clock=pn, value=Z, inverse_head=iw)
            nx, nk = timed(n, tn)
            px, pk = timed(p, pn)
            first = next(
                (
                    t
                    for t in range(3 * l + 2, tn + 1)
                    if nx[t] == px[t - D] and nk[t] == pk[t - D]
                )
            )
            rec["first_cut"] = dict(
                n_clock=first, L=first - 3 * l - 2, p_clock=first - D, meeting=nx[first]
            )
        rows.append(rec)
    return dict(n=n, l=l, C=C, tau=ns["tau"], odd=ns["odd"], H=ns["H"], rows=rows)
