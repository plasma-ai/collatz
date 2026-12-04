"""Exact discounted-pattern graph and mixed-cycle first tests.

No solver, floating-point assertion, or optimization-dependent check.
Every fixture keeps one ordinary source for its full window; native CRT
sources vary between fixtures and are not infinite-orbit evidence.
"""

from fractions import Fraction as F
from itertools import combinations, product
from math import gcd

from .checks import check


def orbit(m, H, mult=3, add=1):
    xs = [m]
    for _ in range(H):
        x = xs[-1]
        xs.append((mult * x + add) // 2 if x % 2 else x // 2)
    return xs


def vp(n, p):
    if n == 0:
        return 10**9
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k


def dbinary(n):
    a = [0] * (2 * n)
    out = []

    def go(t, p):
        if t > n:
            if n % p == 0:
                out.extend(a[1 : p + 1])
        else:
            a[t] = a[t - p]
            go(t + 1, p)
            for j in range(a[t - p] + 1, 2):
                a[t] = j
                go(t + 1, t)

    go(1, 1)
    return out


def graph(tape, M, h):
    reps = {}
    adj = {}
    for j in range(h):
        edge = tuple(tape[j : j + M + 1])
        check(len(edge) == M + 1, "short edge")
        reps.setdefault(edge, j)
        adj.setdefault(edge[:-1], set()).add(edge[1:])
    return (reps, {v: sorted(ws) for v, ws in adj.items()})


def cycles(adj, start):
    out = []

    def dfs(path):
        v = path[-1]
        for w in adj.get(v, []):
            if w == start:
                out.append(tuple(path))
            elif w not in path:
                dfs(path + [w])

    dfs([start])
    return sorted(out, key=lambda cyc: (len(cyc), cyc))


def native_source(P, Q, tape):
    B = 0
    for j, c in enumerate(tape):
        B = P * B + Q**j * c
    mod = Q ** len(tape)
    m = -B * pow(P, -len(tape), mod) % mod
    return m or mod


def native_case(P, Q, cs, M, offset):
    bits = dbinary(M + 1)
    bits = bits[offset:] + bits[:offset]
    h = len(bits)
    tape = [cs[bits[j % h]] for j in range(h + M + 1)]
    m = native_source(P, Q, tape)
    words = {
        9: {5: "110", 7: "101"},
        243: {251: "1110110", 287: "1101110"},
        2187: {2363: "11110111000", 2491: "11110110100"},
    }[P]
    parity = "".join((words[c] for c in tape))
    xs_guard = orbit(m, len(parity))
    check("".join((str(x & 1) for x in xs_guard[:-1])) == parity, "native guards")
    xs, Bs = ([m], [0])
    for j, c in enumerate(tape):
        check((P * xs[-1] + c) % Q == 0, "native endpoint")
        xs.append((P * xs[-1] + c) // Q)
        Bs.append(P * Bs[-1] + Q**j * c)
    reps, adj = graph(tape, M, h)
    cyc = cycles(adj, tuple(tape[h : h + M]))
    rows = []
    p = vp(P, 3)
    delta = vp(cs[1] - cs[0], 3)
    check(3**p == P and delta < p, "native digit separation")
    for vertices in cyc:
        word = [v[0] for v in vertices]
        b = len(word)
        d = P**b - Q**b
        As = [0] * h
        for j, v in enumerate(vertices):
            w = vertices[(j + 1) % b]
            edge = v + (w[-1],)
            As[reps[edge]] += Q**j * P ** (b - j - 1)
        S = sum((a * c for a, c in zip(As, tape)))
        check(
            S == sum((Q**j * P ** (b - j - 1) * c for j, c in enumerate(word))),
            "pole numerator",
        )
        check(
            all(
                (
                    sum(
                        (
                            As[j] * (P * tape[i + j] - Q * tape[i + j + 1])
                            for j in range(h)
                        )
                    )
                    == d * tape[i + h]
                    for i in range(M)
                )
            ),
            "discounted flow",
        )
        ff = (
            [-P * As[0]]
            + [Q * As[j - 1] - P * As[j] for j in range(1, h)]
            + [d + Q * As[-1]]
        )
        check(
            all(
                (
                    sum((ff[j] * tape[i + j] for j in range(h + 1))) == 0
                    for i in range(M)
                )
            ),
            "carry row",
        )
        W = sum((f * x for f, x in zip(ff, xs)))
        check(W == d * xs[h] + S and W > 0 and (W % Q**M == 0), "source value")
        gamma = F(S, d)
        s, t = (gamma.numerator, gamma.denominator)
        check(gcd(t, P * Q) == 1, "reduced periodic denominator")
        A, B = (t * P**h, t * Bs[h] + Q**h * s)
        gg = gcd(A, B)
        k = 0
        while k < h and tape[h - 1 - k] == word[(-1 - k) % b]:
            k += 1
        expected = 3 ** min(p * h, p * k + delta)
        check(gg == expected, "exact reverse match content")
        check((A * m + B) % Q ** (M + h) == 0, "full binary precision")
        check((A // gg * m + B // gg) % Q ** (M + h) == 0, "primitive binary precision")
        rows.append(
            {
                "word": word,
                "period": b,
                "gamma": str(gamma),
                "s": s,
                "t": t,
                "content": gg,
                "reverse_match": k,
                "source_pair": [A, B],
                "primitive_source_pair": [A // gg, B // gg],
                "certificate_value": t * xs[h] + s,
                "source_price": str(
                    F(A, gg) * F(m * (P - Q) + max(cs), P - Q) / Q ** (M + h)
                ),
            }
        )
    selected = rows[:20]
    mixtures = []
    best = None
    absolute_best = None
    best_single_eff = min(
        (F(rr["primitive_source_pair"][0], Q ** (M + h)) for rr in rows)
    )
    for ii, jj in combinations(range(len(selected)), 2):
        r1, r2 = (selected[ii], selected[jj])
        for n1, n2 in product(range(1, 17), repeat=2):
            if gcd(n1, n2) != 1:
                continue
            D = n1 * r1["t"] + n2 * r2["t"]
            S = n1 * r1["s"] + n2 * r2["s"]
            gg_pole = gcd(D, S)
            s, t = (S // gg_pole, D // gg_pole)
            lost = vp(gg_pole, 2)
            precision = (Q ** (M + h)).bit_length() - 1 - lost
            A, B = (t * P**h, t * Bs[h] + Q**h * s)
            gg = gcd(A, B)
            lost += vp(gg, 2)
            precision = (Q ** (M + h)).bit_length() - 1 - lost
            check(
                (A // gg * m + B // gg) % 2 ** max(precision, 0) == 0, "mixture debit"
            )
            single_max = max(r1["content"], r2["content"])
            gain = F(gg, single_max)
            efficiency = F(A // gg, 2 ** max(precision, 0))
            old_eff = min(
                (F(rr["primitive_source_pair"][0], Q ** (M + h)) for rr in (r1, r2))
            )
            improvement = old_eff / efficiency
            if absolute_best is None or efficiency < F(absolute_best["efficiency"]):
                absolute_best = {
                    "indices": [ii, jj],
                    "weights": [n1, n2],
                    "primitive_source_pair": [A // gg, B // gg],
                    "binary_debit": lost,
                    "efficiency": str(efficiency),
                    "gain_over_best_single": str(best_single_eff / efficiency),
                }
            if best is None or improvement > F(best["improvement"]):
                best = {
                    "indices": [ii, jj],
                    "weights": [n1, n2],
                    "pole": [s, t],
                    "pole_content": gg_pole,
                    "binary_debit": lost,
                    "full_content": gg,
                    "content_gain": str(gain),
                    "primitive_source_pair": [A // gg, B // gg],
                    "improvement": str(improvement),
                }
            if gg > single_max and improvement > 1 and (not mixtures):
                mixtures.append(
                    {
                        "indices": [ii, jj],
                        "words": [r1["word"], r2["word"]],
                        "weights": [n1, n2],
                        "pole": [s, t],
                        "pole_content": gg_pole,
                        "binary_debit": lost,
                        "full_content": gg,
                        "individual_contents": [r1["content"], r2["content"]],
                        "primitive_source_pair": [A // gg, B // gg],
                        "improvement": str(improvement),
                    }
                )
    return {
        "P": P,
        "Q": Q,
        "cs": cs,
        "M": M,
        "h": h,
        "offset": offset,
        "m": m,
        "source_varies_between_fixtures": True,
        "carry_prefix": tape,
        "cycle_count": len(rows),
        "rows": rows,
        "first_mixture_gain": mixtures,
        "best_mixture": best,
        "absolute_best_mixture": absolute_best,
    }


def shortcut_case(m, M, h, p=3, c=1):
    xs = orbit(m, M + h, mult=p, add=c)
    tape = [x & 1 for x in xs[:-1]]
    reps, adj = graph(tape, M, h)
    cyc = cycles(adj, tuple(tape[h : h + M]))
    ah, ch = (1, 0)
    for j, e in enumerate(tape[:h]):
        ah *= p**e
        ch = p**e * ch + c * e * 2**j
    rows = []
    for vertices in cyc:
        word = [v[0] for v in vertices]
        b, o = (len(word), sum(word))
        if p**o <= 2**b:
            continue
        cc = 0
        for j, e in enumerate(word):
            cc = p**e * cc + c * e * 2**j
        gamma = F(cc, p**o - 2**b)
        s, t = (gamma.numerator, gamma.denominator)
        value = t * xs[h] + s
        check(value % 2**M == 0, "shortcut periodic match")
        A, B = (t * ah, t * ch + 2**h * s)
        gg = gcd(A, B)
        check(gg % 2 == 1, "shortcut odd content")
        check((A // gg * m + B // gg) % 2 ** (M + h) == 0, "shortcut source")
        if c > 0:
            check(A > 0 and B >= 0 and (value > 0), "shortcut positivity")
        rows.append(
            {
                "word": word,
                "gamma": str(gamma),
                "value": value,
                "source_pair": [A, B],
                "content": gg,
                "primitive_source_pair": [A // gg, B // gg],
            }
        )
    return {
        "m": m,
        "p": p,
        "c": c,
        "M": M,
        "h": h,
        "graph_cycles": len(cyc),
        "rows": rows,
    }
