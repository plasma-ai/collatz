"""Exact deterministic checks for the stated ordinary-word domains."""

from fractions import Fraction as F
from .words import actual
from .histories import replay
from .reflections import match_candidates, complete_unit_sources
from .checks import require


def candidate_bank(n, B, u):
    Lmax = 0
    while 2 ** (Lmax + 1) < n + u + 3:
        Lmax += 1
    z = -u
    bits = ""
    p = C = 0
    prefixes = [(0, 0)]
    cand = {}
    stats = dict(
        length_bound=Lmax,
        base_words=0,
        expanding_bases=0,
        contracting_bases=0,
        word_repetitions=0,
        phased_words=0,
        parameter_pairs=0,
        arithmetic_hits=0,
        positive_hits=0,
        max_repeat=0,
        max_scale=0,
    )
    for L in range(1, Lmax + 1):
        bit = z % 2
        bits += str(bit)
        if bit:
            p += 1
            C = 3 * C + 2 ** (L - 1)
        z = (3 * z + 1) // 2 if bit else z // 2
        require(
            z < 0 and C == 3**p * u + 2**L * z, "z < 0 and C == 3 ** p * u + 2 ** L * z"
        )
        delta = 3**p - 2**L
        require(delta != 0, "delta != 0")
        maximum = max((F(3**pv, 2**ell) for ell, (pv, cv) in enumerate(prefixes)))

        def allowed(r):
            if delta > 0:
                return 2 ** (L * r) < delta * (n + 3) + C
            return 3 ** (p * r) * maximum.numerator > 2 ** (L * r) * maximum.denominator

        if allowed(1):
            stats["base_words"] += 1
            stats["expanding_bases" if delta > 0 else "contracting_bases"] += 1
        r = 1
        Cr = 0
        while allowed(r):
            Cr = 3**p * Cr + 2 ** (L * (r - 1)) * C
            stats["word_repetitions"] += 1
            stats["max_repeat"] = max(stats["max_repeat"], r)
            for ell, (pv, cv) in enumerate(prefixes):
                k = p * r + pv
                D = L * r + ell
                mod = 3**k
                if mod <= 2**D:
                    continue
                stats["phased_words"] += 1
                Cu = 3**pv * Cr + 2 ** (L * r) * cv
                residue = Cu * pow(2**D, -1, mod) % mod
                for s in range(mod.bit_length() - D):
                    stats["parameter_pairs"] += 1
                    stats["max_scale"] = max(stats["max_scale"], s)
                    require(mod > 2 ** (D + s), "mod > 2 ** (D + s)")
                    if s == 0:
                        d = 0
                        if (n - residue) % mod:
                            continue
                    else:
                        d = (residue - 2**s * n) % mod
                        if d % 2 == 0:
                            d += mod
                        require(2 * mod > B * 2**s, "2 * mod > B * 2 ** s")
                        if d >= B * 2**s:
                            continue
                    stats["arithmetic_hits"] += 1
                    y = 2**s * n + d
                    m, rem = divmod(2**D * y - Cu, mod)
                    require(rem == 0, "rem == 0")
                    if m <= 0:
                        continue
                    stats["positive_hits"] += 1
                    word = bits * r + bits[:ell]
                    require(actual(m, D) == (word, y), "actual(m, D) == (word, y)")
                    require(
                        m < n + B and (m + u) % 2**L == 0,
                        "m < n + B and (m + u) % 2 ** L == 0",
                    )
                    require(
                        (delta * m + C) % 2 ** (L * r) == 0,
                        "(delta * m + C) % 2 ** (L * r) == 0",
                    )
                    cand.setdefault((s, d), []).append(
                        dict(
                            source=m,
                            word=word,
                            repeats=1,
                            base_word=bits,
                            base_repeats=r,
                            partial_length=ell,
                            base_expands=delta > 0,
                            ratio=str(F(mod, 2 ** (D + s))),
                            reflected=u,
                        )
                    )
            r += 1
        prefixes.append((p, C))
    return (cand, stats)


def unit_period_threshold():
    out = complete_unit_sources()
    for v in out["suppliers"]:
        w, m = (v["earlier_word"], v["source"])
        periods = [
            L
            for L in range(1, len(w) + 1)
            if all((w[j] == w[j % L] for j in range(len(w))))
        ]
        v["partial_periods"] = [
            dict(
                length=L,
                whole_copies=len(w) // L,
                partial_length=len(w) % L,
                least_center=-m % 2**L,
            )
            for L in periods
        ]
    best = min(
        (
            (row["least_center"], v["source"], row)
            for v in out["suppliers"]
            for row in v["partial_periods"]
        )
    )
    require(
        best[0] == 2**58 - 1055 and best[1] == 1055,
        "best[0] == 2 ** 58 - 1055 and best[1] == 1055",
    )
    out["minimum_partial_reflection_center"] = best[0]
    out["attaining_source"] = best[1]
    u = best[0]
    w = next((v["earlier_word"] for v in out["suppliers"] if v["source"] == 1055))
    base, _ = actual(-u, 58)
    require(w == base + base[:3], "w == base + base[:3]")
    cand, stats = candidate_bank(1567, F(51209, 27945), u)
    hits = match_candidates(1567, cand, [8])
    require(
        any(
            (
                v["source"] == 1055
                and v["base_word"] == base
                and (v["base_repeats"] == 1)
                and (v["partial_length"] == 3)
                for hit in hits
                for v in hit["suppliers"]
            )
        ),
        "any((v['source'] == 1055 and v['base_word'] == base and (v['base_repeats'] == 1) and (v['partial_length'] == 3) for hit in hits for v in hit['suppliers']))",
    )
    out["attainment_stats"] = stats
    out["attainment_hits"] = hits
    return out
