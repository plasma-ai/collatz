"""Native normalization, bounded trajectories and exact base-leak families.

Trajectory caps do not imply closure. Changed-forcing sources remain
distinct from ordinary unit-forcing cycles."""

from __future__ import annotations

from fractions import Fraction
from math import gcd
from itertools import combinations

from .core import require as need


def nu2(n):
    need(n != 0, "nonzero valuation")
    n = abs(n)
    return (n & -n).bit_length() - 1


def num(word):
    out, power = 0, 1
    for e in word:
        out = 3 * out + power
        power <<= e
    return out


def rows(word, forcing=None):
    k, a = len(word), sum(word)
    delta = (1 << a) - 3**k
    ns = [num(word[i:] + word[:i]) for i in range(k)]
    g = gcd(abs(delta), ns[0])
    if forcing is None:
        forcing = delta // g
    xs = [Fraction(forcing * n, delta) for n in ns]
    need(
        all(x.denominator == 1 and x > 0 and x.numerator % 2 for x in xs),
        "ordinary changed-forcing rows",
    )
    xs = [int(x) for x in xs]
    for i, e in enumerate(word):
        need(3 * xs[i] + forcing == (1 << e) * xs[(i + 1) % k], "source recurrence")
        need(nu2(3 * xs[i] + forcing) == e, "source exact valuation")
    return delta, g, forcing, xs


def native(n, c):
    t = 3 * n + c
    need(t > 0 and n % 2 == 1, "positive odd native input")
    return t >> nu2(t)


def test_shadow(name, word, forcing=None):
    need(set(word) <= {1, 2}, "binary source")
    delta, g, c, xs = rows(word, forcing)
    cut = min(range(len(xs)), key=xs.__getitem__)
    word = word[cut:] + word[:cut]
    xs = xs[cut:] + xs[:cut]
    k = len(word)
    shadow = [Fraction(3 * x - c, 1 << (3 - e)) for x, e in zip(xs, word)]
    need(all(y.denominator == 1 and y > 0 for y in shadow), "positive integral shadow")
    shadow = [int(y) for y in shadow]
    reflected = [2 * word[i] - word[(i + 1) % k] for i in range(k)]
    need(sum(reflected) == sum(word), "reflected counts")
    for i, f in enumerate(reflected):
        need(3 * shadow[i] + c == (1 << f) * shadow[(i + 1) % k], "relaxed shadow row")
        need((f == 0) == (shadow[i] % 2 == 0), "zero row iff even state")
    cores = [y >> nu2(y) for y in shadow]
    zero_indices = [i for i, e in enumerate(reflected) if e == 0]
    direct = []
    for i in zero_indices:
        z = cores[i]
        nxt = native(z, c)
        direct.append(
            dict(
                index=i,
                shadow=shadow[i],
                v2=nu2(shadow[i]),
                core=z,
                native_next=nxt,
                next_shadow_core=cores[(i + 1) % k],
                next_is_expected=nxt == cores[(i + 1) % k],
                next_in_shadow_cores=nxt in cores,
            )
        )
    # Repair: retain actual native trajectories from every defect core,
    # stopping at the first exact repeated state, after 4096 rows, or if
    # a state exceeds 2048 bits. A returned cycle is recomputed exactly.
    trajectories = []
    for start in sorted({cores[i] for i in zero_indices}):
        seen, path, cur, first_rejoin = {}, [], start, None
        while cur not in seen and len(path) < 4096 and cur.bit_length() <= 2048:
            seen[cur] = len(path)
            path.append(cur)
            cur = native(cur, c)
            if first_rejoin is None and cur in cores:
                first_rejoin = dict(steps=len(path), value=cur)
        hit = cur in seen
        cyc = path[seen[cur] :] if hit else []
        if cyc:
            need(
                all(native(x, c) == cyc[(i + 1) % len(cyc)] for i, x in enumerate(cyc)),
                "exact repaired native cycle",
            )
        trajectories.append(
            dict(
                start=start,
                rows=len(path),
                outcome="cycle" if hit else "bounded_test_unresolved",
                prefix=path[:12],
                first_rejoin=first_rejoin,
                cycle=cyc,
                cycle_min=min(cyc) if cyc else None,
                smaller_than_source=bool(cyc) and min(cyc) < min(xs),
                normalized_base=bool(cyc) and min(cyc) == abs(c),
                target_counts=[len(cyc), sum(nu2(3 * x + c) for x in cyc)]
                if cyc
                else None,
            )
        )
    return dict(
        name=name,
        source_word=word,
        source_cut=cut,
        delta=delta,
        gcd=g,
        forcing=c,
        source_min=min(xs),
        source_counts=[len(word), sum(word)],
        source_states=xs,
        shadow_states=shadow,
        reflected=reflected,
        cores=cores,
        direct=direct,
        trajectories=trajectories,
    )


def unit_base_leak_test():
    out = []
    for s in range(1, 41, 2):
        m = ((1 << (s + 2)) + 1) // 3
        need(3 * m - 1 == 1 << (s + 2), "power-two shadow seed")
        n = m
        word = []
        while True:
            e = nu2(3 * n + 1)
            word.append(e)
            n = (3 * n + 1) >> e
            if e > 2:
                break
            need(len(word) <= s + 2, "finite explicit binary exit")
        t = (s + 1) // 2
        need(
            word == [1] + [2] * (t - 1) + [2 + nu2(3**t + 1)],
            "uniform binary exit formula",
        )
        out.append(dict(s=s, seed=m, word_to_first_large_exponent=word, endpoint=n))
    return out


def guarded_base_leak_test():
    """Arbitrarily long minimum-guarded binary prefixes with a base leak."""
    out = []
    for t in range(1, 9):
        a = 6 * t + 1
        z = (17 * (1 << a) - 1) // 3
        m = (16 * z + 1) // 3
        need(
            3 * z + 1 == 17 * (1 << a) and 3 * m - 1 == 16 * z,
            "base-leak integer formulas",
        )
        need(z % 12 == 5 and m % 2 == 1, "base-leak ordinary congruences")
        n = m
        path = [n]
        word = []
        for expected in [1, 2] + [1] * a:
            e = nu2(3 * n + 1)
            need(e == expected, "complete stated binary prefix")
            word.append(e)
            n = (3 * n + 1) >> e
            path.append(n)
        need(
            min(path) == m and all(x > m for x in path[1:]), "all proper minimum guards"
        )
        exit_e = nu2(3 * n + 1)
        need(exit_e >= 4, "binary source prefix exits")
        zpath = [z]
        while zpath[-1] != 1 and len(zpath) < 8:
            zpath.append(native(zpath[-1], 1))
        need(zpath == [z, 17, 13, 5, 1], "shadow core reaches base in four steps")
        out.append(
            dict(
                t=t,
                a=a,
                source_min=m,
                shadow_core=z,
                source_word=word,
                source_path=path,
                next_exponent=exit_e,
                native_core_path=zpath,
            )
        )
    return out


def donor_repair(test):
    """One/two exchanged donors in a minimal zero-row legalization.

    The canonical donor set (all 21 transitions) recovers the original word.
    Exchanges remove selected 21 donors and add the same number of 22
    donors. All targets are legal, equal-count, and lose that many blocks.
    Full source G and the exact smaller-minimum test are separate.
    """
    word = test["source_word"]
    k = len(word)
    delta = test["delta"]
    g = test["gcd"]
    if delta <= 0:
        return None
    starts = [i for i in range(k) if word[i] == 2 and word[(i + 1) % k] == 1]
    interiors = [i for i in range(k) if word[i] == 2 and word[(i + 1) % k] == 2]
    ns = num(word)
    result = []
    for count in (1, 2):
        scanned = admitted = negative = 0
        witnesses = []
        for plus in combinations(starts, count):
            for minus in combinations(interiors, count):
                target = word.copy()
                for i in plus:
                    target[i] += 1
                for i in minus:
                    target[i] -= 1
                nt = num(target)
                scanned += 1
                need(
                    min(target) >= 1 and sum(target) == sum(word),
                    "legalized reflection counts",
                )
                need(
                    sum(e > 1 for e in target) == sum(e > 1 for e in word) - count,
                    "donor exchange block saving",
                )
                if nt % g:
                    continue
                admitted += 1
                if nt < ns:
                    negative += 1
                if len(witnesses) < 3:
                    rotations = [num(target[i:] + target[:i]) for i in range(k)]
                    need(
                        all(n % g == 0 for n in rotations),
                        "full divisor at every target phase",
                    )
                    witnesses.append(
                        dict(
                            plus=list(plus),
                            minus=list(minus),
                            target=target,
                            numerator=nt,
                            target_min_numerator=min(rotations),
                            initial_smaller=nt < ns,
                            minimum_smaller=min(rotations) < ns,
                            target_gcd=gcd(abs(delta), nt),
                        )
                    )
        result.append(
            dict(
                exchanges=count,
                scanned=scanned,
                admitted=admitted,
                admitted_negative_at_source_cut=negative,
                witnesses=witnesses,
            )
        )
    return result


def run(fixtures):
    tests = [test_shadow(name, list(fixtures[name])) for name in ("S1", "S2", "V7")]
    tests.append(test_shadow("native_minus5", [1, 2], -1))
    tests.append(test_shadow("native_plus_base", [2], 1))
    for test in tests:
        test["donor_repair"] = donor_repair(test)
    return dict(
        tests=tests,
        base_leak_family=unit_base_leak_test(),
        guarded_base_leak_family=guarded_base_leak_test(),
    )
