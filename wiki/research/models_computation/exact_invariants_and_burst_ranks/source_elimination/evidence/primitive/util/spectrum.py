"""Exact local implementation; all obligations use the shared checker."""

from .common import T, rank, val, check, inv, fwd
from .balance import stats, timed


def cycle(start):
    xs = [start]
    y = T(start, 3, -1)
    while y != start:
        check(y not in xs, "spectrum: y not in xs")
        xs.append(y)
        y = T(y, 3, -1)
    return xs


def inverse_cycle(xs, root):
    j = xs.index(root)
    predecessors = [xs[(j - i - 1) % len(xs)] for i in range(len(xs))]
    return "".join(("O" if x % 2 else "E" for x in predecessors))


def one(n, maxs):
    l = (val(n + 5, 2) - 1) // 3
    C = (n + 5) // 2 ** (3 * l + 1)
    B = 3 * l + 1
    ns = stats(n)
    rows = []
    for cyc in [cycle(1), cycle(5), cycle(17)]:
        for R in cyc:
            cw = inverse_cycle(cyc, R)
            for s in range(maxs + 1):
                X = 3**s * C - R
                if X <= 0:
                    continue
                st = stats(X)
                if ns["H"] - st["H"] != B - 2 * s:
                    continue
                h = max(st["tau"], ns["tau"] - B, 1)
                nx, nk = timed(n, h + B)
                xx, xk = timed(X, h)
                hs = next(
                    (
                        j
                        for j in range(1, h + 1)
                        if nx[B + j] == xx[j] and nk[B + j] - xk[j] == s
                    )
                )
                check(nx[B + hs] == xx[hs], "spectrum: nx[B + hs] == xx[hs]")
                fw = "".join(("O" if x % 2 else "E" for x in xx[:hs]))
                iw = fw[::-1]
                check(inv(xx[hs], iw) == X, "spectrum: inv(xx[hs], iw) == X")
                m = X
                tail = ""
                allowance = s
                tails = []
                for j in range((s + 1) * len(cw) + 1):
                    tails.append(
                        dict(
                            tail=tail,
                            p=m,
                            rank=rank(m),
                            pays=9 * rank(m) <= 8 * (n + 1),
                        )
                    )
                    ch = cw[j % len(cw)]
                    if ch == "O" and allowance == 0:
                        break
                    m = inv(m, ch)
                    tail += ch
                    allowance -= ch == "O"
                for row in tails:
                    check(
                        fwd(row["p"], (iw + row["tail"])[::-1]) == xx[hs],
                        "spectrum: fwd(row['p'], (iw + row['tail'])[::-1]) == xx[hs]",
                    )
                best = min(tails, key=lambda row: row["rank"])
                rows.append(
                    dict(
                        root=-R,
                        s=s,
                        X=X,
                        first_cut_n_clock=B + hs,
                        first_cut_X_clock=hs,
                        meeting=xx[hs],
                        inverse_head=iw,
                        best=best,
                        any_pay=any((row["pays"] for row in tails)),
                    )
                )
    relays = []
    for s in range(2, maxs + 1):
        X = 3**s * C - 3
        st = stats(X)
        if ns["H"] - st["H"] != B - 2 * s:
            continue
        h = val(3**s * C - 1, 2) - 1
        A = (3**s * C - 1) // 2 ** (h + 1)
        legal = h >= 1 and A % 4 == pow(3, -h, 4)
        rec = dict(s=s, X=X, h=h, relay_guard=legal)
        if legal:
            fw = "E" + "O" * h + "EE"
            iw = "OE" + "O" * (h - 1) + "EE"
            m = 3 ** (s - 2) * 8 * C - 5
            check(
                fwd(X, fw) == fwd(X - 2, iw[::-1]),
                "spectrum: fwd(X, fw) == fwd(X - 2, iw[::-1])",
            )
            check(
                fwd(X, fw) == fwd(m, "EOO"[::-1] + iw[::-1]),
                "spectrum: fwd(X, fw) == fwd(m, 'EOO'[::-1] + iw[::-1])",
            )
            rec.update(p=m, rank=rank(m), pays=9 * rank(m) <= 8 * (n + 1))
        relays.append(rec)
    return dict(n=n, l=l, C=C, maxs=maxs, hits=rows, R3_relay_checks=relays)
