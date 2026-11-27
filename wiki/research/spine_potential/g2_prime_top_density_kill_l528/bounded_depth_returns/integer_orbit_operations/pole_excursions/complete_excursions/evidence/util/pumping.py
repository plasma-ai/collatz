"""Whole-original, guarded complete-boundary pumping test.

Retains exact words, least common-U payment, full input envelopes under a
proved convergent completion, and literal ordinary replay of finite fixtures.
No one of those fixtures is claimed divergent or recurrent forever.
"""

import json
from fractions import Fraction as F

from .common import ASSETS, OUT, need, trace

W = ASSETS["words"]
LINKS = ASSETS["links"]
R = next(r for r in LINKS if r["c0"] == -200)
Q = next(r for r in LINKS if r["c0"] == -208)
GAMMA = F(3**25, 206 * 2**36)


def data(word, q=3, sign=1):
    c = 0
    for i, b in enumerate(word):
        if b == "1":
            c = q * c + sign * 2**i
    return (len(word), word.count("1"), c)


def minp(word):
    p = F(1)
    best = p
    for b in word:
        p *= F(3 if b == "1" else 1, 2)
        best = min(best, p)
    return best


def envelopes(word):
    d = 0
    D = 0
    out = [0] * (len(word) + 1)
    for i in range(len(word) - 1, -1, -1):
        d = d + 1 if word[i] == "1" else 0
        D = max(3 * d, D - 2)
        out[i] = D
    return out


def whole(p, q, closed=()):
    pre = (
        W["B"] + W["U"] * (65 + p) + W["EI"] + W["U"] * 12 + W["I"] + W["W19"] + W["Wz"]
    )
    opz = W["U"] * (65 + p) + W["EO"] + W["U"] * 12 + W["ZI"] + W["Z19"] + "0" * 47
    parts = [(R, q)] + [(Q, z) for z in closed]
    iw = pre
    ow = opz
    boundaries = [len(iw)]
    for link, k in parts:
        iw += link["input"] + W["U"] * k + link["close"]
        ow += link["output"] + W["U"] * k + "0" * len(link["close"])
        boundaries.append(len(iw))
    need(len(iw) == len(ow) + 36, "pumping.whole: len(iw) == len(ow) + 36")
    return (iw, ow, boundaries)


def coefficients(iw, ow, a, b, q=3, sign=1):
    li, oi, ci = data(iw, q, sign)
    lo, oo, co = data(ow, q, sign)
    need(li == lo, "pumping.coefficients: li == lo")
    pi = F(q**oi, 2**li)
    po = F(q**oo, 2**lo)
    slope = (po - pi) / 206
    offset = po * (-F(a, 206) - 1) + F(co, 2**lo) - F(ci, 206 * 2**li) + F(b, 206) + 1
    return (slope, offset)


def fixture(p, q, closed):
    iw, ow, bs = whole(p, q, closed)
    guard = iw + "0"
    Lg, Og, Cg = data(guard)
    mod = 2**Lg
    residue = -Cg * pow(3**Og, -1, mod) % mod
    k = (6 - residue) * pow(mod, -1, 103) % 103
    n = residue + (k or 103) * mod
    xs, ox, dx = trace(n)
    need(
        "".join(str(x % 2) for x in xs[: len(guard)]) == guard,
        "pumping.fixture: ''.join((str(x % 2) for x in xs[:len(guard)])) == guard",
    )
    need((xs[36] + 17) % 206 == 0, "pumping.fixture: (xs[36] + 17) % 206 == 0")
    m = -17 + 9 * ((xs[36] + 17) // 206)
    ys, oy, dy = trace(m)
    need(
        "".join(str(y % 2) for y in ys[: len(ow)]) == ow,
        "pumping.fixture: ''.join((str(y % 2) for y in ys[:len(ow)])) == ow",
    )
    need(0 < m < n, "pumping.fixture: 0 < m < n")
    need(minp(iw) >= 1, "pumping.fixture: minp(iw) >= 1")
    ans = []
    for t in bs:
        s = t - 36
        need(25 + oy[s] - ox[t] == 0, "pumping.fixture: 25 + oy[s] - ox[t] == 0")
        c = xs[t] - 206 * (ys[s] + 1)
        need(c in (-200, -208), "pumping.fixture: c in (-200, -208)")
        _, original_odd, original_carry = data(iw[:t])
        dividend = 3**original_odd * n + original_carry
        need(dividend == 2**t * xs[t], "pumping.fixture: dividend == 2 ** t * xs[t]")
        need(
            dividend - c * 2**t == 206 * 2**t * (ys[s] + 1),
            "pumping.fixture: dividend - c * 2 ** t == 206 * 2 ** t * (ys[s] + 1)",
        )
        K = F((ys[s] + 1) * 2**s, 3 ** oy[s])
        need(K < F(n + 1, 10), "pumping.fixture: K < F(n + 1, 10)")
        ans.append(
            {
                "t": t,
                "s": s,
                "c": c,
                "Dx": dx[t],
                "Dy": dy[s],
                "price_below_one_tenth": True,
            }
        )
    return {
        "p": p,
        "q": q,
        "closed": list(closed),
        "n": str(n),
        "m": str(m),
        "input_steps": len(xs) - 1,
        "output_steps": len(ys) - 1,
        "boundaries": ans,
        "max_Dx_on_first_complete_interval": max(dx[bs[0] : bs[1] + 1]),
    }


def main():
    mu = F(2187, 2048)
    need(
        F(3**27, 2**57) * mu**149 < 1 < F(3**27, 2**57) * mu**150,
        "R exact expansion threshold",
    )
    need(
        F(3**29, 2**57) * mu**116 < 1 < F(3**29, 2**57) * mu**117,
        "Q exact expansion threshold",
    )
    for link, depth in ((R, 12), (Q, 18)):
        word = link["input"] + link["close"]
        env = envelopes(word)
        need(
            env[0] == 0 and max(env) <= depth, "head/closure envelope and zero boundary"
        )
    need(minp(whole(373, 0, (117,))[0]) >= 1, "uniform repeated-Q prefix payment")
    need(minp(W["U"]) == 1, "pumping.main: minp(W['U']) == 1")
    iw, ow, bs = whole(0, 0)
    debt = minp(iw)
    p = 0
    while debt * mu**p < 1:
        p += 1
    need(minp(whole(p, 0)[0]) >= 1, "pumping.main: minp(whole(p, 0)[0]) >= 1")
    need(minp(whole(p - 1, 0)[0]) < 1, "pumping.main: minp(whole(p - 1, 0)[0]) < 1")
    qclose = 0
    while F(3**29, 2**57) * mu**qclose <= 1:
        qclose += 1
    results = {
        "least_extra_initial_U": p,
        "least_expanding_closed_padding": qclose,
        "reentry": R,
        "closed_reentry": Q,
        "formal_envelopes": [],
        "fixtures": [],
        "controls": [],
    }
    for q in (0, 1, 150, 160, 256):
        iw, ow, bs = whole(p, q)
        L, O, C = data(iw)
        env = envelopes(iw)
        need(C * pow(2, -L, 9) % 9 == 2, "pumping.main: C * pow(2, -L, 9) % 9 == 2")
        need(
            (3**O * 6 + C) * pow(2, -L, 103) % 103 == 101,
            "pumping.main: (3 ** O * 6 + C) * pow(2, -L, 103) % 103 == 101",
        )
        need(
            5 * pow(2, 74, 103) % 103 == 101,
            "pumping.main: 5 * pow(2, 74, 103) % 103 == 101",
        )
        need(5 * pow(2, 74, 9) % 9 == 2, "pumping.main: 5 * pow(2, 74, 9) % 9 == 2")
        need(minp(iw) >= 1, "pumping.main: minp(iw) >= 1")
        need(
            max(env[bs[0] : bs[1] + 1]) <= 12,
            "pumping.main: max(env[bs[0]:bs[1] + 1]) <= 12",
        )
        results["formal_envelopes"].append(
            {
                "q": q,
                "length": L,
                "weight": O,
                "boundaries": [env[t] for t in bs],
                "max_interval_input_D": max(env[bs[0] : bs[1] + 1]),
                "G_D": env[len(W["B"] + W["U"] * (65 + p) + W["EI"] + W["U"] * 12)],
            }
        )
    for link in (R, Q):
        for k in (0, 150):
            iw = link["input"] + W["U"] * k + link["close"]
            ow = link["output"] + W["U"] * k + "0" * len(link["close"])
            need(
                coefficients(iw, ow, link["c0"], -208) == (0, 0),
                "pumping.main: coefficients(iw, ow, link['c0'], -208) == (0, 0)",
            )
            j = 0
            for i, (e, f) in enumerate(zip(iw, ow)):
                j += int(f) - int(e)
                need(
                    j > 0 if i < len(iw) - 1 else j == 0,
                    "pumping.main: j > 0 if i < len(iw) - 1 else j == 0",
                )
            for qq, sg in ((3, -1), (5, 1)):
                residual = coefficients(iw, ow, link["c0"], -208, qq, sg)
                need(residual != (0, 0), "pumping.main: residual != (0, 0)")
                if qq == 5:
                    L, O, ci = data(iw, 5, 1)
                    _, _, co = data(ow, 5, 1)
                    numerator = 206 * co - ci - 2 * 2**L - (link["c0"] + 206) * 5**O
                    need(
                        numerator % 5 == pow(2, L - 11, 5) != 0,
                        "pumping.main: numerator % 5 == pow(2, L - 11, 5) != 0",
                    )
                results["controls"].append(
                    {
                        "c0": link["c0"],
                        "padding": k,
                        "map": f"{qq}x{sg:+}",
                        "slope": str(residual[0]),
                        "offset": str(residual[1]),
                    }
                )
    for q, closed in ((0, ()), (150, ()), (160, ()), (160, (qclose, qclose + 1))):
        results["fixtures"].append(fixture(p + 150, q, closed))
    (OUT / "pumping.json").write_text(json.dumps(results, indent=2) + "\n")
    print(
        json.dumps(
            {k: v for k, v in results.items() if k not in ("fixtures", "controls")},
            indent=2,
        )
    )
    print(
        "ORDINARY FIXTURES",
        json.dumps(
            [
                {k: v for k, v in f.items() if k not in ("n", "m")}
                for f in results["fixtures"]
            ],
            indent=2,
        ),
    )
    print("Controls retained as exact fractions in JSON.")


if __name__ == "__main__":
    main()
