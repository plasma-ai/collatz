"""Exact local implementation; all obligations use the shared checker."""

from fractions import Fraction as F
from itertools import product
from collections import Counter
from .common import T, val, rank, fwd, inv, finv, check
from .cuts import cut, target_cut


def candidates(n, l, C, L, q, Z, result):
    out = []
    for hit in result["hits"]:
        z, k, word = (hit["root"], hit["k"], hit["inverse"])
        s = 2 * l + 1 + q - k
        if s < 0:
            continue
        x = inv(Z, word)
        check(x == 3**s * C + z, "cut_checks: x == 3 ** s * C + z")
        starts = [(x, word, s)]
        if z == -1:
            if s < 1:
                continue
            iw = word + "O" * s
            p = inv(Z, iw)
            check(p == 2**s * C - 1, "cut_checks: p == 2 ** s * C - 1")
            starts = [(p, iw, 0)]
        else:
            cyc = {-5: "EOO", -7: "OEO", -10: "OOE"}[z]
            iw = word
            for ch in cyc * ((s + 1) // 2):
                if ch == "O" and s == 0:
                    break
                x = inv(x, ch)
                iw += ch
                s -= ch == "O"
                starts.append((x, iw, s))
        for p, iw, remaining in starts:
            if 9 * rank(p) <= 8 * (n + 1):
                out.append(
                    dict(
                        root=z,
                        k=k,
                        p=p,
                        rank=rank(p),
                        inverse=iw,
                        n_clock=3 * l + L + 2,
                        p_clock=len(iw),
                        reserve=remaining,
                    )
                )
    return out


def calibrate():
    for h in range(1, 9):
        all_by = {}
        for root in [-1, -5, -7, -10]:
            forward = {}
            for word in map("".join, product("EO", repeat=h)):
                x = F(root)
                for ch in word:
                    x = (3 * x + 1) / 2 if ch == "O" else x / 2
                if x.denominator == 2**h:
                    forward.setdefault(x, set()).add(word.count("O"))
            for x, ks in forward.items():
                ans = target_cut(x, root)
                check(
                    ans["status"] == "complete",
                    "cut_checks: ans['status'] == 'complete'",
                )
                check(
                    {a["k"] for a in ans["hits"]} == ks,
                    "cut_checks: {a['k'] for a in ans['hits']} == ks",
                )
                for hit in ans["hits"]:
                    check(
                        finv(x, hit["inverse"]) == root,
                        "cut_checks: finv(x, hit['inverse']) == root",
                    )
                all_by[x] = True
        for g in range(-19, 20, 2):
            x = F(g, 2**h)
            un = cut(x)
            check(un["status"] == "complete", "cut_checks: un['status'] == 'complete'")
            for root in [-1, -5, -7, -10]:
                pr = target_cut(x, root)
                check(
                    pr["status"] == "complete", "cut_checks: pr['status'] == 'complete'"
                )
                check(
                    {a["k"] for a in pr["hits"]}
                    == {a["k"] for a in un["hits"] if a["root"] == root},
                    "cut_checks: {a['k'] for a in pr['hits']} == {a['k'] for a in un['hits'] if a['root'] == root}",
                )
    for x, root, iw in [(F(11, 64), -1, "EEOOOE"), (F(-935, 2048), -10, "OEEEOEOEEOO")]:
        check(finv(x, iw) == root, "cut_checks: finv(x, iw) == root")
        ans = target_cut(x, root)
        check(
            iw.count("O") in {a["k"] for a in ans["hits"]},
            "cut_checks: iw.count('O') in {a['k'] for a in ans['hits']}",
        )
    l, C = (50, 61)
    n = 2 ** (3 * l + 1) * C - 5
    p = 2 ** (2 * l - 1) * C - 1
    fw = "OOE" * l + "O" + "E" * 5 + "O"
    iw = "EEOOOE" + "O" * (2 * l - 1)
    Z = fwd(n, fw)
    check(inv(Z, iw) == p, "cut_checks: inv(Z, iw) == p")
    x = n
    for ch in fw:
        check(x >= n, "cut_checks: x >= n")
        if x % 2:
            check(rank(x) >= n + 1, "cut_checks: rank(x) >= n + 1")
        x = T(x)
    check(9 * rank(p) < 8 * (n + 1), "cut_checks: 9 * rank(p) < 8 * (n + 1)")
    return dict(n=n, p=p, n_clock=len(fw), p_clock=len(iw), meeting=Z)


def panel(n, limit=20):
    v = val(n + 5, 2)
    check(v % 3 == 1, "cut_checks: v % 3 == 1")
    l = (v - 1) // 3
    C = (n + 5) // 2**v
    check(
        n % 3 == 0 and C % 2 == 1 and (C % 3 != 0),
        "cut_checks: n % 3 == 0 and C % 2 == 1 and (C % 3 != 0)",
    )
    prefix = "OOE" * l + "OE"
    Y = fwd(n, prefix)
    x = n
    first_descent = None
    for t in range(10000):
        if x % 2 and rank(x) < n + 1:
            first_descent = dict(clock=t, x=x, rank=rank(x))
            break
        x = T(x)
    check(first_descent is not None, "cut_checks: first_descent is not None")
    Z = Y
    g = -7
    h = 1
    q = 0
    word = ""
    rows = []
    for L in range(limit + 1):
        check(
            Z * 2**h == 3 ** (2 * l + 1 + q) * C + g,
            "cut_checks: Z * 2 ** h == 3 ** (2 * l + 1 + q) * C + g",
        )
        c = -g * pow(3 ** (2 * l + 1 + q), -1, 2**h) % 2**h
        check(c == C % 2**h, "cut_checks: c == C % 2 ** h")
        x = F(g, 2**h)
        ans = {"status": "complete", "hits": []}
        peaks = []
        for root in [-1, -5, -7, -10]:
            a = target_cut(x, root)
            if a["status"] != "complete":
                ans["status"] = "cap"
            ans["hits"] += a.get("hits", [])
            peaks.append(a.get("peak", 0))
        cs = candidates(n, l, C, L, q, Z, ans)
        for cand in cs:
            check(
                fwd(cand["p"], cand["inverse"][::-1]) == Z,
                "cut_checks: fwd(cand['p'], cand['inverse'][::-1]) == Z",
            )
        rows.append(
            dict(
                L=L,
                word=word,
                g=g,
                q=q,
                c_h=c,
                c_stable=2**h > C,
                cut_status=ans["status"],
                peak=max(peaks),
                hits=[{k: a[k] for k in ["root", "k", "inverse"]} for a in ans["hits"]],
                paying=cs,
            )
        )
        ch = "O" if Z % 2 else "E"
        if ch == "O":
            g = 3 * g + 2**h
            q += 1
        Z = T(Z)
        h += 1
        word += ch
    first = next((r for r in rows if r["paying"]), None)
    return dict(
        n=n,
        l=l,
        C=C,
        R=n + 1,
        first_descent=first_descent,
        first_pay_L=None if first is None else first["L"],
        rows=rows,
    )


def controls():
    out = []
    for a, c, start in [(3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 17)]:
        x = start
        cyc = []
        while x not in cyc:
            cyc.append(x)
            x = T(x, a, c)
            check(len(cyc) < 1000, "cut_checks: len(cyc) < 1000")
        check(x == start, "cut_checks: x == start")
        original = Counter(cyc)
        pushed = Counter((T(x, a, c) for x in cyc))
        check(
            original == pushed and sum(pushed.values()) == len(cyc),
            "cut_checks: original == pushed and sum(pushed.values()) == len(cyc)",
        )
        out.append(dict(a=a, c=c, cycle=cyc))
    return out
