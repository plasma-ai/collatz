"""Complete source-derived rounding cells and coupled half-word joins."""

from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import gcd

from .core import affine, canon, check, integral, phase


def cycle_word(x, d=1, m=3):
    w = []
    z = x
    seen = set()
    while z not in seen:
        check(z > 0, "positive source")
        seen.add(z)
        w.append(str(z % 2))
        z = (m * z + d) // 2 if z % 2 else z // 2
    check(z == x, "source starts on cycle")
    return "".join(w)


def positions(w):
    return tuple((i for i, b in enumerate(w) if b == "1"))


def word(ts, p):
    ss = set(ts)
    return "".join("1" if i in ss else "0" for i in range(p))


def odd_rotations(w):
    return [w[i:] + w[:i] for i, b in enumerate(w) if b == "1"]


def cell_values(s, v):
    cuts = {F(0), F(1)}
    for x, y in zip(s, v):
        if x == y:
            continue
        for n in range(min(x, y) + 1, max(x, y)):
            cuts.add(F(n - x, y - x))
    cc = sorted(cuts)
    return [(a + b) / 2 for a, b in zip(cc, cc[1:])]


def rounded_words(s, v, theta, p, m):
    choices = []
    for a, b in zip(s, v):
        x = (1 - theta) * a + theta * b
        lo = x.numerator // x.denominator
        hi = -(-x.numerator // x.denominator)
        choices.append(range(lo, hi + 1))
    result = []
    for ts in product(*choices):
        if any((a >= b for a, b in zip(ts, ts[1:]))):
            continue
        w = word(ts, p)
        result.append((affine(w, m)[1], w))
    return result


def run(w, d, m, mode):
    check(integral(w, m, d), "ordinary complete source")
    source = phase(w, m, d)
    M = max(source)
    a, sw, q = affine(w, m)
    D = q - a
    H = q + a
    p = len(w)
    k = w.count("1")
    De = abs(D) // gcd(abs(D), abs(d))
    He = H // gcd(H, abs(d))
    rotations = odd_rotations(w)
    seen = set()
    hits = {}
    counts = defaultdict(int)
    bad_height = {}
    all_centres = {}

    def test(u, v, origin):
        key = canon(u + v)
        if key in seen:
            return
        seen.add(key)
        counts["distinct_target_necklaces"] += 1
        su, sv = (affine(u, m)[1], affine(v, m)[1])
        if (su + sv) % De or (su - sv) % He:
            return
        counts["integral_target_necklaces"] += 1
        yy = phase(u + v, m, d)
        check(integral(u + v, m, d), "whole divisor implies all native phases")
        check(
            q * q - a * a and d * (a * su + q * sv) % (q * q - a * a) == 0,
            "unreduced full denominator",
        )
        row = dict(
            u=u,
            v=v,
            Su=su,
            Sv=sv,
            minimum=str(min(yy)),
            maximum=str(max(yy)),
            phase_labels=[str(t) for t in yy],
            origin=origin,
            least_period=next(
                j
                for j in range(1, 2 * p + 1)
                if 2 * p % j == 0 and u + v == (u + v)[:j] * (2 * p // j)
            ),
        )
        if max(yy) < M:
            hits[key] = row
        else:
            bad_height.setdefault(key, row)

    for wi, B in enumerate(rotations):
        for vi, C in enumerate(rotations):
            if wi == vi:
                continue
            s, v = (positions(B), positions(C))
            counts["rotation_pairs"] += 1
            if mode == "complement":
                sb, sc = (affine(B, m)[1], affine(C, m)[1])
                indexes = [j for j in range(k) if s[j] != v[j]]
                for mask in product((0, 1), repeat=len(indexes)):
                    u = list(s)
                    t = list(v)
                    for i, b in zip(indexes, mask):
                        if b:
                            u[i], t[i] = (t[i], u[i])
                    if any((x >= y for z in (u, t) for x, y in zip(z, z[1:]))):
                        continue
                    U, V = (word(u, p), word(t, p))
                    check(
                        affine(U, m)[1] + affine(V, m)[1] == sb + sc,
                        "exact complete source payment",
                    )
                    check(d * (sb + sc) % D == 0, "complete native source divisor")
                    counts["legal_ordered_pairs"] += 1
                    test(
                        U,
                        V,
                        dict(
                            B=B,
                            C=C,
                            selected_indices=[i for i, b in zip(indexes, mask) if b],
                        ),
                    )
            elif mode in ("rounding", "crosscell", "crosscentre"):
                union = {}
                for theta in cell_values(s, v):
                    counts["cells"] += 1
                    family = rounded_words(s, v, theta, p, m)
                    counts["legal_half_words"] += len(family)
                    if mode == "crosscentre":
                        for su, U in family:
                            all_centres.setdefault(
                                U, (su, dict(B=B, C=C, theta=str(theta), s=s, v=v))
                            )
                        continue
                    if mode == "crosscell":
                        for su, U in family:
                            union.setdefault(U, (su, theta))
                        continue
                    groups = defaultdict(list)
                    for su, U in family:
                        groups[su % He].append((su, U))
                    for group in groups.values():
                        for i, (su, U) in enumerate(group):
                            for sv, V in group[i:]:
                                if (su + sv) % De:
                                    continue
                                counts["paid_pairs_before_dedup"] += 1
                                test(U, V, dict(B=B, C=C, theta=str(theta), s=s, v=v))
                if mode == "crosscell":
                    counts["distinct_half_words_per_rotation_pair"] += len(union)
                    groups = defaultdict(list)
                    for U, (su, theta) in union.items():
                        groups[su % He].append((su, U, theta))
                    for group in groups.values():
                        for i, (su, U, theta_u) in enumerate(group):
                            for sv, V, theta_v in group[i:]:
                                if (su + sv) % De:
                                    continue
                                counts["paid_pairs_before_dedup"] += 1
                                test(
                                    U,
                                    V,
                                    dict(
                                        B=B,
                                        C=C,
                                        theta_u=str(theta_u),
                                        theta_v=str(theta_v),
                                        s=s,
                                        v=v,
                                    ),
                                )
            else:
                raise ValueError(mode)
    if mode == "crosscentre":
        counts["distinct_half_words_all_centres"] = len(all_centres)
        groups = defaultdict(list)
        for U, (su, origin) in all_centres.items():
            groups[su % He].append((su, U, origin))
        for group in groups.values():
            for i, (su, U, origin_u) in enumerate(group):
                for sv, V, origin_v in group[i:]:
                    if (su + sv) % De:
                        continue
                    counts["paid_pairs_before_dedup"] += 1
                    test(U, V, dict(u=origin_u, v=origin_v))
    return dict(
        mode=mode,
        source_word=w,
        offset=d,
        multiplier=m,
        p=p,
        k=k,
        D=D,
        H=H,
        source_max=str(M),
        source_phases=[str(t) for t in source],
        counts=dict(counts),
        hits=list(hits.values()),
        integral_not_capped=list(bad_height.values()),
    )
