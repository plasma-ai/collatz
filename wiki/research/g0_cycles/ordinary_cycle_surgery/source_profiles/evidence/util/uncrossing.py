"""Complete finite meet/join, clipping and target-recut checks.

All nontrivial integer shifts of every unordered rotation pair are
tested. The finite source domain is the retained six fixtures and
four native controls."""

from __future__ import annotations

from math import gcd
from fractions import Fraction

from .core import require as need


def rho(e, g):
    out = B = 0
    for a in e:
        out = g * out + 2**B
        B += a
    return out


def states(e, g, c):
    D = 2 ** sum(e) - g ** len(e)
    x = Fraction(c * rho(e, g), D)
    out = []
    for a in e:
        out.append(x)
        x = (g * x + c) / 2**a
    need(x == out[0], "cycle closure")
    need(min(out) > 0, "positive source")
    return D, out


def heights(e, f):
    H = [0]
    for a, b in zip(e, f):
        H.append(H[-1] + b - a)
    need(H[-1] == 0, "same total")
    return H[:-1]


def word(e, H):
    return tuple(a + H[(i + 1) % len(H)] - H[i] for i, a in enumerate(e))


def record(e, f, D, g, c, G, meta):
    H = heights(e, f)
    lo = min(H)
    H = [h - lo for h in H]
    R = rho(e, g)
    T = rho(f, g)
    return dict(
        source=list(e),
        target=list(f),
        height=H,
        delta=D,
        G=G,
        source_start=str(Fraction(c * R, D)),
        target_start=str(Fraction(c * T, D)),
        rho_source=R,
        rho_target=T,
        charge=(2 ** H[0]) * (T - R),
        residue=T % G,
        **meta,
    )


def test(name, e, g=3, c=1):
    D, x = states(e, g, c)
    cut = x.index(min(x))
    e = e[cut:] + e[:cut]
    D, x = states(e, g, c)
    K = len(e)
    R = rho(e, g)
    G = gcd(abs(D), R)
    rotations = [e[r:] + e[:r] for r in range(K)]
    hs = [heights(e, f) for f in rotations]
    B = 0
    W = []
    for i, a in enumerate(e):
        W.append(g ** (K - 1 - i) * 2**B)
        B += a
    seen = set()
    decreasing = set()
    admitted = set()
    failures = []
    best = None
    paircounts = 0
    negative_paircounts = 0
    uncrossfail = 0
    for r in range(K):
        for s in range(r + 1, K):
            ds = [a - b for a, b in zip(hs[r], hs[s])]
            # Outside these extrema, min/max returns one of the endpoints.
            for t in range(min(ds), max(ds) + 1):
                H = hs[r]
                J = [h + t for h in hs[s]]
                shift = -min(min(H), min(J))
                H = [h + shift for h in H]
                J = [h + shift for h in J]
                L = [min(a, b) for a, b in zip(H, J)]
                U = [max(a, b) for a, b in zip(H, J)]
                S = lambda Z: sum(w * 2**z for w, z in zip(W, Z))
                need(S(L) + S(U) == S(H) + S(J), "valuation meet+join")
                need(S(H) % G == S(J) % G == 0, "rotations retain full G")
                need((S(L) + S(U)) % G == 0, "sum-only congruence")
                f = word(e, L)
                j = word(e, U)
                need(min(f) >= 1 and min(j) >= 1, "meet/join legal")
                need(sum(f) == sum(j) == sum(e), "meet/join equal totals")
                need(S(L) == 2 ** L[0] * rho(f, g), "meet exact numerator")
                need(S(U) == 2 ** U[0] * rho(j, g), "join exact numerator")
                paircounts += 1
                if rho(f, g) % G or rho(j, g) % G:
                    uncrossfail += 1
                    if len(failures) < 1:
                        failures.append(
                            dict(
                                r=r,
                                s=s,
                                shift=t,
                                meet=record(e, f, D, g, c, G, {}),
                                join=record(e, j, D, g, c, G, {}),
                            )
                        )
                for kind, F in (("meet", f), ("join", j)):
                    key = tuple(F)
                    seen.add(key)
                    if rho(F, g) < R:
                        decreasing.add(key)
                        negative_paircounts += 1
                        if rho(F, g) % G == 0:
                            admitted.add(key)
                            z = record(
                                e,
                                F,
                                D,
                                g,
                                c,
                                G,
                                dict(r=r, s=s, shift=t, operation=kind),
                            )
                            if best is None or z["rho_target"] < best["rho_target"]:
                                best = z
    # Exact clipping repair: one rotation H, replace by min(H,h) or max(H,h).
    clipseen = set()
    clipneg = set()
    clipadmit = set()
    clipbest = None
    for r, H in enumerate(hs):
        for h in range(min(H), max(H) + 1):
            for kind, Z in (
                ("cap", [min(v, h) for v in H]),
                ("floor", [max(v, h) for v in H]),
            ):
                F = word(e, Z)
                need(min(F) >= 1, "clipping legal")
                clipseen.add(F)
                if rho(F, g) < R:
                    clipneg.add(F)
                    if rho(F, g) % G == 0:
                        clipadmit.add(F)
                        z = record(e, F, D, g, c, G, dict(r=r, h=h, operation=kind))
                        if clipbest is None or z["rho_target"] < clipbest["rho_target"]:
                            clipbest = z
    recut = []
    for F in sorted(seen):
        N = rho(F, g)
        mn = N
        mi = 0
        for i, a in enumerate(F):
            need((g * N + D) % 2**a == 0, "exact rotation numerator")
            N = (g * N + D) // 2**a
            if N < mn:
                mn = N
                mi = (i + 1) % K
        if mn < R:
            ff = F[mi:] + F[:mi]
            recut.append(record(e, ff, D, g, c, G, dict(recut=mi)))
    return dict(
        name=name,
        multiplier=g,
        forcing=c,
        source=list(e),
        cut=cut,
        K=K,
        A=sum(e),
        delta=D,
        G=G,
        integer_source=(G == abs(D)),
        source_minimum=str(x[0]),
        pair_shifts=paircounts,
        unique_targets=len(seen),
        negative=len(decreasing),
        admitted_negative=len(admitted),
        uncrossing_divisibility_failures=uncrossfail,
        first_failure=failures[0] if failures else None,
        best=best,
        clipping=dict(
            unique=len(clipseen),
            negative=len(clipneg),
            admitted_negative=len(clipadmit),
            best=clipbest,
        ),
        recut_negative=len(recut),
        recut_admitted_negative=sum(z["residue"] == 0 for z in recut),
        recut_best=min(
            (z for z in recut if z["residue"] == 0),
            key=lambda z: z["rho_target"],
            default=None,
        ),
    )


def run(fixtures, controls):
    results = [test(name, tuple(word)) for name, word in fixtures.items()]
    results.extend(
        test(row["name"], tuple(row["word"]), row["g"], row["c"]) for row in controls
    )
    return dict(results=results)
