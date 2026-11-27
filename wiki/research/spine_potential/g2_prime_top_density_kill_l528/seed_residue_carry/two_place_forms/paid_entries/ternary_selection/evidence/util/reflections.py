"""Exact deterministic checks for the stated ordinary-word domains."""

from fractions import Fraction as F
from .words import actual
from .histories import replay, history
from .checks import require


def candidate_bank(n, B, reflected=None):
    u = n if reflected is None else reflected
    require(n > 0 and u > 0, "n > 0 and u > 0")
    h = n + u + 3
    Lmax = 0
    while 2 ** (Lmax + 1) < h:
        Lmax += 1
    z = -u
    bits = []
    p = C = 0
    cand = {}
    stats = dict(
        length_bound=Lmax,
        expanding_prefixes=0,
        eligible_word_repetitions=0,
        parameter_pairs=0,
        arithmetic_hits=0,
        positive_hits=0,
        max_repeat=0,
        max_scale=0,
        r1_eligible=0,
        repeated_eligible=0,
    )
    for L in range(1, Lmax + 1):
        bit = z % 2
        bits.append(str(bit))
        if bit:
            p += 1
            C = 3 * C + 2 ** (L - 1)
        z = (3 * z + 1) // 2 if bit else z // 2
        require(z < 0, "z < 0")
        require(C == 3**p * u + 2**L * z, "C == 3 ** p * u + 2 ** L * z")
        delta = 3**p - 2**L
        if delta <= 0:
            continue
        stats["expanding_prefixes"] += 1
        r = 1
        while 2 ** (L * r) < delta * (n + 3) + C:
            stats["eligible_word_repetitions"] += 1
            stats["r1_eligible" if r == 1 else "repeated_eligible"] += 1
            stats["max_repeat"] = max(stats["max_repeat"], r)
            mod = 3 ** (p * r)
            pw2 = 2 ** (L * r)
            invdelta = pow(delta, -1, mod)
            smax = mod.bit_length() - 1 - L * r
            for s in range(smax + 1):
                stats["parameter_pairs"] += 1
                stats["max_scale"] = max(stats["max_scale"], s)
                require(mod > pw2 * 2**s, "mod > pw2 * 2 ** s")
                if s == 0:
                    d = 0
                    if (delta * n + C) % mod:
                        continue
                else:
                    d = (-(2**s) * n - C * invdelta) % mod
                    if d % 2 == 0:
                        d += mod
                    require(2 * mod > B * 2**s, "2 * mod > B * 2 ** s")
                    if d >= B * 2**s:
                        continue
                stats["arithmetic_hits"] += 1
                y = 2**s * n + d
                t, rem = divmod(delta * y + C, mod)
                require(rem == 0 and t > 0, "rem == 0 and t > 0")
                m, rem = divmod(pw2 * t - C, delta)
                require(rem == 0, "rem == 0")
                if m <= 0:
                    continue
                stats["positive_hits"] += 1
                w = "".join(bits)
                require(
                    actual(m, L * r) == (w * r, y), "actual(m, L * r) == (w * r, y)"
                )
                require(m < n + B, "m < n + B")
                require((m + u) % 2**L == 0, "(m + u) % 2 ** L == 0")
                cand.setdefault((s, d), []).append(
                    dict(
                        source=m,
                        word=w,
                        prefix_length=L,
                        odd=p,
                        repeats=r,
                        ratio=str(F(mod, pw2 * 2**s)),
                        reflected=u,
                    )
                )
            r += 1
    return (cand, stats)


def match_candidates(n, cand, anchors):
    hs, cycle = history(n)
    require(cycle[0] in (1, 2), "cycle[0] in (1, 2)")
    odds = []
    k = 0
    for z, _ in hs:
        odds.append(k)
        k += z % 2
    hits = []
    for (s, d), suppliers in cand.items():
        y = 2**s * n + d
        times = {T + s: T for T in anchors}
        z = y
        k = 0
        for t in range(max(times) + 1):
            if t in times:
                T = times[t]
                if k == odds[T] and z == hs[T][0]:
                    for sup in suppliers:
                        source_word, end = actual(
                            sup["source"], len(sup["word"]) * sup["repeats"] + t
                        )
                        require(end == z, "end == z")
                        native = F(3 ** source_word.count("1"), 2 ** len(source_word))
                        require(
                            native / hs[T][1] == F(sup["ratio"]) > 1,
                            "native / hs[T][1] == F(sup['ratio']) > 1",
                        )
                    hits.append(
                        dict(
                            original_steps=T,
                            scale=s,
                            offset=d,
                            endpoint=z,
                            suppliers=suppliers,
                        )
                    )
            bit = z % 2
            k += bit
            z = (3 * z + 1) // 2 if bit else z // 2
    return hits


def calibrations():
    cand, stats = candidate_bank(13, F(287, 115))
    require(
        any((v["source"] == 11 and F(v["ratio"]) == F(9, 8) for v in cand[0, 0])),
        "any((v['source'] == 11 and F(v['ratio']) == F(9, 8) for v in cand[0, 0]))",
    )
    hits = match_candidates(13, cand, [0])
    require(
        any((v["source"] == 11 for hit in hits for v in hit["suppliers"])),
        "any((v['source'] == 11 for hit in hits for v in hit['suppliers']))",
    )
    cand2, stats2 = candidate_bank(157, F(287, 115))
    require(
        any(
            (
                v["source"] == 123
                and v["word"] == "110"
                and (v["repeats"] == 2)
                and (F(v["ratio"]) == F(81, 64))
                for v in cand2[0, 0]
            )
        ),
        "any((v['source'] == 123 and v['word'] == '110' and (v['repeats'] == 2) and (F(v['ratio']) == F(81, 64)) for v in cand2[0, 0]))",
    )
    hits2 = match_candidates(157, cand2, [0])
    require(
        any((v["source"] == 123 for hit in hits2 for v in hit["suppliers"])),
        "any((v['source'] == 123 for hit in hits2 for v in hit['suppliers']))",
    )
    return [
        dict(
            original=13, expected_source=11, expected_gain="9/8", stats=stats, hits=hits
        ),
        dict(
            original=157,
            expected_source=123,
            expected_gain="81/64",
            stats=stats2,
            hits=hits2,
        ),
    ]


def reflection_controls():
    rows = []
    for a, b in ((3, 1), (3, -1), (5, 1)):
        deviations = []
        for x in (1, 3, 13, 31, 679, 1567):
            reflected_step = (a * (-x - 2) + b) // 2
            step_reflected = -(a * x + b) // 2 - 2
            deviations.append(reflected_step - step_reflected)
        expected = 0 if (a, b) == (3, 1) else -2
        require(deviations == [expected] * 6, "deviations == [expected] * 6")
        rows.append(dict(multiplier=a, addend=b, deviation=expected))
    return rows


def unit_hard_instance():
    n = 1567
    m = 703
    word, x = actual(n, 8)
    require((word, x) == ("11111010", 4465), "(word, x) == ('11111010', 4465)")
    prefix, y = actual(m, 62)
    suffix, z = actual(y, 13)
    require(y == 50165 and z == x, "y == 50165 and z == x")
    require(
        prefix.count("1") == 43 and suffix.count("1") == 6,
        "prefix.count('1') == 43 and suffix.count('1') == 6",
    )
    require(y == 2**5 * n + 21, "y == 2 ** 5 * n + 21")
    require(F(3**43, 2**67) > 1, "F(3 ** 43, 2 ** 67) > 1")
    require(
        [
            l
            for l in range(1, len(prefix) + 1)
            if len(prefix) % l == 0 and prefix[:l] * (len(prefix) // l) == prefix
        ]
        == [62],
        "[l for l in range(1, len(prefix) + 1) if len(prefix) % l == 0 and prefix[:l] * (len(prefix) // l) == prefix] == [62]",
    )
    B = F(51209, 27945)
    stats = dict(parameter_pairs=0, arithmetic_hits=0, positive_hits=0)
    hits = []
    two_centers = []
    for u in range(1, n + 3):
        cand, st = candidate_bank(n, B, u)
        for key in stats:
            stats[key] += st[key]
        if u in (n, n + 2):
            two_centers.append(
                dict(reflected=u, stats=st, hits=match_candidates(n, cand, [8]))
            )
        if cand:
            hits.append(
                dict(
                    reflected=u,
                    candidates=[
                        dict(scale=s, offset=d, suppliers=v)
                        for (s, d), v in cand.items()
                    ],
                )
            )
    require(not hits, "not hits")
    return dict(
        original=n,
        known_source=m,
        original_word=word,
        endpoint=x,
        earlier_word=prefix,
        earlier_steps=62,
        earlier_odd=43,
        entry=y,
        scale=5,
        offset=21,
        ratio=str(F(3**43, 2**67)),
        least_negative_center=2**62 - m,
        centers_tested=n + 2,
        max_center=n + 2,
        stats=stats,
        hits=hits,
        two_centers=two_centers,
    )


def complete_unit_sources():
    """Independent forward catalog: no inverse search, center or word bound.

    A paid source m into x=4465 has m<x/P=1143040/729. All 1567
    possible positive integers have their entire finite histories replayed.
    The positive additive term justifies the strict source-height bound.
    """
    n, x, T, o = (1567, 4465, 8, 6)
    upper = F(x * 2**T, 3**o)
    max_source = (upper.numerator - 1) // upper.denominator
    suppliers = []
    maxsteps = 0
    for m in range(1, max_source + 1):
        z = m
        states = []
        bits = []
        seen = set()
        k = 0
        hit = None
        while z not in seen:
            seen.add(z)
            t = len(bits)
            states.append((z, k))
            if z == x and 3**k * 2**T > 3**o * 2**t:
                hit = (t, k)
            bit = z % 2
            bits.append(str(bit))
            k += bit
            z = (3 * z + 1) // 2 if bit else z // 2
        require(z in (1, 2), "z in (1, 2)")
        maxsteps = max(maxsteps, len(bits))
        if hit is None:
            continue
        t, k = hit
        h = k - o
        L, y = next(
            ((i, zj) for i, (zj, kj) in enumerate(states[:t]) if zj % 2 and kj == h)
        )
        prefix = "".join(bits[:L])
        s = t - L - T
        d = y - 2**s * n
        require((s, d, y) == (5, 21, 50165), "(s, d, y) == (5, 21, 50165)")
        periods = [
            l for l in range(1, L + 1) if L % l == 0 and prefix[:l] * (L // l) == prefix
        ]
        require(periods == [L], "periods == [L]")
        require(2**L > m, "2 ** L > m")
        u = 2**L - m
        require(actual(-u, L)[0] == prefix, "actual(-u, L)[0] == prefix")
        require(actual(m, L)[1] == y, "actual(m, L)[1] == y")
        suppliers.append(
            dict(
                source=m,
                steps=t,
                odd=k,
                odd_excess=h,
                ratio=str(F(3**h, 2 ** (t - T))),
                earlier_steps=L,
                earlier_word=prefix,
                entry=y,
                scale=s,
                offset=d,
                primitive_lengths=periods,
                least_center=u,
            )
        )
    require(
        [v["source"] for v in suppliers] == [703, 937, 1055, 1249, 1406, 1407],
        "[v['source'] for v in suppliers] == [703, 937, 1055, 1249, 1406, 1407]",
    )
    threshold = min((v["least_center"] for v in suppliers))
    require(threshold == 2**61 - 1055, "threshold == 2 ** 61 - 1055")
    v = next((v for v in suppliers if v["source"] == 1055))
    require(
        actual(-threshold, 61)[0] == v["earlier_word"],
        "actual(-threshold, 61)[0] == v['earlier_word']",
    )
    require(actual(1055, 74)[1] == x, "actual(1055, 74)[1] == x")
    return dict(
        original=n,
        endpoint=x,
        original_steps=T,
        original_odd=o,
        strict_source_bound=str(upper),
        sources_tested=max_source,
        max_orbit_length=maxsteps,
        suppliers=suppliers,
        minimum_reflection_center=threshold,
    )
