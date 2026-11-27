"""Exact deterministic checks for the stated ordinary-word domains."""

from fractions import Fraction as F
from .words import affine, actual
from .histories import replay, history
from .checks import require


def templates():
    words = {}
    bases = {"GE": "1101110", "E2a": "11110111000", "E2b": "11110110100"}
    for label, base in bases.items():
        for j in range(len(base)):
            w = base[j:] + base[:j]
            if w[0] == "1":
                p, C = affine(w)
                q = len(w)
                delta = 3**p - 2**q
                require(delta > 0, "delta > 0")
                words[w] = dict(label=label, word=w, p=p, q=q, C=C, delta=delta)
    return list(words.values())


def scan(f, B):
    n = f["original"]
    cand = {}
    pairs = arithmetic = 0
    maxr = maxs = 0
    for spec in templates():
        p, q, C, delta = (spec["p"], spec["q"], spec["C"], spec["delta"])
        r = 1
        while 2 ** (q * r) < delta * (n + 3) + C:
            mod = 3 ** (p * r)
            power2 = 2 ** (q * r)
            smax = mod.bit_length() - 1 - q * r
            maxr = max(maxr, r)
            maxs = max(maxs, smax)
            for s in range(smax + 1):
                pairs += 1
                require(mod > power2 * 2**s, "mod > power2 * 2 ** s")
                if s == 0:
                    d = 0
                    if (delta * n + C) % mod:
                        continue
                else:
                    d = (-(2**s) * n - C * pow(delta, -1, mod)) % mod
                    if d % 2 == 0:
                        d += mod
                    require(2 * mod > B * 2**s, "2 * mod > B * 2 ** s")
                    if d >= B * 2**s:
                        continue
                arithmetic += 1
                y = 2**s * n + d
                t, rem = divmod(delta * y + C, mod)
                require(rem == 0, "rem == 0")
                m, rem = divmod(power2 * t - C, delta)
                require(rem == 0, "rem == 0")
                if m <= 0:
                    continue
                word, z = actual(m, q * r)
                require(
                    word == spec["word"] * r and z == y,
                    "word == spec['word'] * r and z == y",
                )
                cand.setdefault((s, d), []).append(
                    dict(
                        source=m,
                        word=spec["word"],
                        label=spec["label"],
                        repeats=r,
                        ratio=str(F(mod, power2 * 2**s)),
                    )
                )
            r += 1
    hs, _ = history(n)
    odds = []
    k = 0
    for x, _ in hs:
        odds.append(k)
        k += x % 2
    anchors = [f["entry_steps"] + 7 * j for j in range(f["K"] + 1)]
    hits = []
    for (s, d), suppliers in cand.items():
        y = 2**s * n + d
        z = y
        k = 0
        times = {T + s: T for T in anchors}
        for t in range(max(times) + 1):
            if t in times:
                T = times[t]
                if k == odds[T] and z == hs[T][0]:
                    hits.append(
                        dict(
                            T=T,
                            block=(T - f["entry_steps"]) // 7,
                            scale=s,
                            offset=d,
                            suppliers=suppliers,
                        )
                    )
            bit = z % 2
            k += bit
            z = (3 * z + 1) // 2 if bit else z // 2
    return dict(
        K=f["K"],
        original=n,
        forcing_bound=str(B),
        parameter_pairs=pairs,
        arithmetic_hits=arithmetic,
        entry_candidates=len(cand),
        max_repeats=maxr,
        max_scale=maxs,
        hits=hits,
        candidates=[dict(scale=s, offset=d, suppliers=v) for (s, d), v in cand.items()],
    )


def calibrate():
    rows = []
    for spec in templates():
        w = spec["word"]
        p, q, C, delta = (spec["p"], spec["q"], spec["C"], spec["delta"])
        n = -C * pow(3**p, -1, 2**q) % 2**q + 2**q
        bits, y = actual(n, q)
        require(bits == w, "bits == w")
        t, rem = divmod(delta * y + C, 3**p)
        require(rem == 0, "rem == 0")
        m, rem = divmod(2**q * t - C, delta)
        require(rem == 0 and m == n, "rem == 0 and m == n")
        rows.append(dict(word=w, source=n, endpoint=y, price=str(F(3**p, 2**q))))
    return rows
