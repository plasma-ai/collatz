"""Exact deterministic checks for the stated ordinary-word domains."""

from fractions import Fraction as F
from .histories import history, replay
from .words import actual
from .checks import require


def negative_cycles():
    out = []
    for root in (1, 5, 17):
        hs, cyc = history(root, 3, -1)
        require(cyc[0] == root, "cyc[0] == root")
        q = len(hs)
        p = sum((x % 2 for x, _ in hs))
        require(3**p > 2**q, "3 ** p > 2 ** q")
        for a, _ in hs:
            if a % 2:
                word, end = actual(-a, q)
                require(
                    end == -a and word.count("1") == p,
                    "end == -a and word.count('1') == p",
                )
                out.append(dict(a=a, p=p, q=q, word=word))
    return out


def entry_candidates(n, B):
    candidates = {}
    loops = congruences = 0
    maxr = maxs = 0
    for cyc in negative_cycles():
        a, p, q = (cyc["a"], cyc["p"], cyc["q"])
        r = 1
        while 2 ** (q * r) < n + 3 + a:
            maxr = max(maxr, r)
            mod = 3 ** (p * r)
            smax = mod.bit_length() - 1 - q * r
            for s in range(smax + 1):
                loops += 1
                maxs = max(maxs, s)
                require(mod > 2 ** (q * r + s), "mod > 2 ** (q * r + s)")
                if s == 0:
                    d = 0
                    if (n + a) % mod:
                        continue
                else:
                    d = (-(2**s) * n - a) % mod
                    if d % 2 == 0:
                        d += mod
                    require(2 * mod > B * 2**s, "2 * mod > B * 2 ** s")
                    if d >= B * 2**s:
                        continue
                congruences += 1
                y = 2**s * n + d
                v, rem = divmod(y + a, mod)
                require(rem == 0, "rem == 0")
                m = 2 ** (q * r) * v - a
                if m <= 0:
                    continue
                prefix, z = actual(m, q * r)
                require(
                    prefix == cyc["word"] * r and z == y,
                    "prefix == cyc['word'] * r and z == y",
                )
                ratio = F(mod, 2 ** (q * r + s))
                require(ratio > 1, "ratio > 1")
                candidates.setdefault((s, d), []).append(
                    dict(
                        source=m,
                        center=a,
                        cycle_odd=p,
                        cycle_steps=q,
                        repeats=r,
                        ratio=str(ratio),
                    )
                )
            r += 1
    return (
        candidates,
        dict(
            parameter_pairs=loops,
            congruence_hits=congruences,
            entry_candidates=len(candidates),
            max_repeats=maxr,
            max_scale=maxs,
        ),
    )


def scan_original(f, B):
    n = f["original"]
    hs, _ = history(n)
    anchors = [f["entry_steps"] + 7 * j for j in range(f["K"] + 1)]
    odds = []
    o = 0
    for x, _ in hs:
        odds.append(o)
        o += x % 2
    cand, stats = entry_candidates(n, B)
    hits = []
    for (s, d), suppliers in cand.items():
        y = 2**s * n + d
        z = y
        k = 0
        targets = {T + s: T for T in anchors}
        for t in range(max(targets) + 1):
            if t in targets:
                T = targets[t]
                if k == odds[T] and z == hs[T][0]:
                    for sup in suppliers:
                        hits.append(
                            dict(
                                block=(T - f["entry_steps"]) // 7,
                                T=T,
                                scale=s,
                                offset=d,
                                entry=y,
                                endpoint=z,
                                **sup,
                            )
                        )
            bit = z % 2
            k += bit
            z = (3 * z + 1) // 2 if bit else z // 2
    return dict(
        K=f["K"],
        original=n,
        forcing_bound=str(B),
        anchors=len(anchors),
        stats=stats,
        hits=hits,
        candidate_entries=[
            dict(scale=s, offset=d, suppliers=v) for (s, d), v in cand.items()
        ],
    )


def calibration():
    n = 1820799
    s = 2
    d = -1
    y = 4 * n - 1
    a = 1
    r = 4
    m = 2**r * ((y + a) // 3**r) - a
    require(m == 1438655, "m == 1438655")
    require(actual(m, r) == ("1" * r, y), "actual(m, r) == ('1' * r, y)")
    prefix, x = actual(n, 15)
    word, z = actual(y, 15 + s)
    require(
        x == z and prefix.count("1") == word.count("1") == 10,
        "x == z and prefix.count('1') == word.count('1') == 10",
    )
    require(F(3**r, 2 ** (r + s)) == F(81, 64), "F(3 ** r, 2 ** (r + s)) == F(81, 64)")
    heads, stats = entry_candidates(679, F(287, 115))
    require(
        any((v["source"] == 603 and F(v["ratio"]) == F(9, 8) for v in heads[0, 0])),
        "any((v['source'] == 603 and F(v['ratio']) == F(9, 8) for v in heads[0, 0]))",
    )
    return dict(
        n=n,
        m=m,
        scale=s,
        offset=d,
        repeats=r,
        endpoint=x,
        ratio="81/64",
        normalized_head=dict(
            original=679, predecessor=603, ratio="9/8", candidates=stats
        ),
    )
