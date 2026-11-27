"""Source-driven centered-residue quotient images and literal cycle extraction.

No target word or target value enters the constructor. The small finite test
does not imply coverage. Every accepted orbit is checked in full, including
source-order embedding, inverse rows, denominator and original rank.
"""

import json
from fractions import Fraction as F
from math import gcd
from pathlib import Path

from util.changed import cycle, gauge, need


def output_path(name):
    root = Path(__file__).resolve().parents[1] / "output"
    root.mkdir(parents=True, exist_ok=True)
    return root / name


def lowbit_fraction(x):
    n, d = abs(x.numerator), x.denominator
    if not n:
        return None
    return F(n & -n, d & -d)


def oddstep(y, m, d):
    z = m * y + d
    if not z:
        return None
    pp = lowbit_fraction(z)
    if pp < 2:
        return None
    return z / pp, pp.numerator.bit_length() - pp.denominator.bit_length()


def embed(ys, target):
    k = len(ys)
    for start in range(k):
        if target[0] not in ys[start]:
            continue
        indices, cursor = [start], start + 1
        for y in target[1:]:
            while cursor < start + k and y not in ys[cursor % k]:
                cursor += 1
            if cursor == start + k:
                break
            indices.append(cursor % k)
            cursor += 1
        else:
            return tuple(indices)
    return None


def image_cycles(ys, m, d):
    vertices = set().union(*ys) - {None, F(0)}
    done, out = set(), []
    for seed in sorted(vertices):
        if seed in done:
            continue
        path, pos, v = [], {}, seed
        while v in vertices and v not in pos and v not in done:
            pos[v] = len(path)
            path.append(v)
            nxt = oddstep(v, m, d)
            v = None if nxt is None else nxt[0]
        if v in pos:
            out.append(tuple(path[pos[v] :]))
        done.update(path)
    return out


def attempt(w, m, d, p, q, radius=0):
    xs = cycle(w, m, d)
    need(len(set(xs)) == len(w), "original source primitive period")
    pp, qq = gauge(w, xs)
    rows, ys = [], []
    for x in qq:
        z = p * x
        if gcd(z.denominator, q) != 1:
            return [], "nonunit_source_denominator"
        r0 = z.numerator * pow(z.denominator, -1, q) % q
        r = r0 if 2 * r0 < q else r0 - q
        choices = {}
        for lift in range(-radius, radius + 1):
            rr = r + q * lift
            v = (z - rr) / q
            power = lowbit_fraction(v)
            if power:
                choices[v / power] = (v, rr)
        rows.append(choices)
        ys.append(set(choices))
    out = []
    for target in image_cycles(ys, m, d):
        if any(y * xs[0] <= 0 for y in target):
            continue
        # Exclude the distinguished unit fixed points for the 3x +/- 1 controls.
        if m == 3 and abs(d) == 1 and len(target) == 1 and abs(target[0]) == 1:
            continue
        if (len(target), max(abs(y) for y in target)) >= (
            len(w),
            max(abs(x) for x in xs),
        ):
            continue
        indices = embed(ys, target)
        if indices is None:
            continue
        ff = tuple(oddstep(y, m, d)[1] for y in target)
        need(cycle(ff, m, d) == target, "full literal fixed point")
        selected_residues = []
        for j, i in enumerate(indices):
            y = target[j]
            v, r = rows[i][y]
            selected_residues.append(r)
            power = lowbit_fraction(v)
            need((q * power * y + r) / (p * pp[i]) == xs[i], "inverse selected phase")
        # Reduction modulo q is defined only after every shared denominator
        # factor is canceled; the integer residue removes all factors of q.
        b = xs[0].denominator
        bnew = target[0].denominator
        need(bnew == b // gcd(b, p), "whole conductor cancellation")
        if b == 1:
            need(bnew == 1, "integer source gives integer target")
        out.append(
            dict(
                source=w,
                m=m,
                d=d,
                p=p,
                q=q,
                radius=radius,
                source_p=pp,
                source_q=qq,
                images=[sorted(y) for y in ys],
                selected_residues=selected_residues,
                target=ff,
                target_values=target,
                source_indices=indices,
                conductors=(b, bnew),
                original_rank=(len(w), max(abs(x) for x in xs)),
                target_rank=(len(target), max(abs(y) for y in target)),
            )
        )
    return out, "checked"


def run(radius=0):
    cases = [
        ("five_13", (1, 1, 5), 5, 1),
        ("five_17", (1, 3, 3), 5, 1),
        ("five_least", (1, 4), 5, 1),
        ("minus_17", (1, 1, 1, 2, 1, 1, 4), 3, -1),
        ("minus_5", (1, 2), 3, -1),
        ("negative_17", (1, 1, 1, 2, 1, 1, 4), 3, 1),
        ("negative_5", (1, 2), 3, 1),
        ("forcing_295_six", (1, 1, 2, 2, 1, 3), 3, 295),
        ("forcing_295_three", (1, 1, 3), 3, 295),
        (
            "forcing_5_integer",
            (1, 1, 1, 1, 2, 1, 1, 2, 1, 2, 3, 2, 1, 1, 1, 5, 1),
            3,
            5,
        ),
        (
            "forcing_5_high_integer",
            (1, 1, 1, 1, 3, 1, 1, 1, 1, 2, 2, 4, 1, 2, 1, 2, 2),
            3,
            5,
        ),
        (
            "forcing_5_high_rational",
            (1, 1, 1, 1, 3, 1, 1, 1, 1, 2, 2, 4, 1, 2, 1, 2, 2),
            3,
            1,
        ),
        ("orphan_14303", (2, 2, 1, 3, 1, 1, 2, 2, 1, 1, 3, 1, 1, 2, 1, 2, 1), 3, 1),
        ("prime_186793", (1,) * 12 + (2, 3, 7), 3, 1),
        ("binary_1631", (1, 1, 2, 2, 1, 2, 2, 2), 3, 1),
        ("index_233_control", (1, 1, 1, 1, 1, 1, 5, 2), 3, 1),
    ]
    results = {}
    for label, w, m, d in cases:
        source_x = cycle(w, m, d)
        den = abs(2 ** sum(w) - m ** len(w))
        ps = list(range(1, 32, 2))
        if label == "prime_186793":
            ps += [186793]
        qs = [2**s for s in range(1, 25)]
        hits, checks, outside = {}, 0, 0
        for p in ps:
            for q in qs:
                rows, why = attempt(w, m, d, p, q, radius)
                checks += 1
                outside += why != "checked"
                for row in rows:
                    key = tuple(sorted(row["target_values"]))
                    if key not in hits:
                        hits[key] = row
        oddhits, oddoutside = {}, 0
        if den > 1:
            for p in ps:
                for h in range(1, 5):
                    rows, why = attempt(w, m, d, p, den**h, radius)
                    oddoutside += why != "checked"
                    for row in rows:
                        key = tuple(sorted(row["target_values"]))
                        if key not in oddhits:
                            oddhits[key] = row
        report = dict(
            label=label,
            source=w,
            source_values=source_x,
            dyadic_checks=checks,
            dyadic_outside_domain=outside,
            dyadic_hits=list(hits.values()),
            odd_outside_domain=oddoutside,
            odd_hits=list(oddhits.values()),
        )
        results[label] = report
        print(
            "QUOTIENT",
            label,
            "dyadic targets",
            len(hits),
            "odd targets",
            len(oddhits),
            "odd outside",
            oddoutside,
            flush=True,
        )
        for row in list(hits.values())[:3] + list(oddhits.values())[:3]:
            print(" HIT", json.dumps(row, default=str), flush=True)
    for name in ("five_13", "five_17"):
        need(
            any(row["target"] == (1, 4) for row in results[name]["dyadic_hits"]),
            "positive unit-forcing multiplier-five descent",
        )
        need(bool(results[name]["odd_hits"]), "full-conductor odd modulus control")
    need(not results["orphan_14303"]["dyadic_hits"], "proved orphan has no descent")
    if radius >= 1:
        need(
            any(
                row["target"] == (4,) and row["conductors"] == (2428309, 13)
                for row in results["prime_186793"]["dyadic_hits"]
            ),
            "prime source has full cancellation and actual period loss",
        )
    output_path(f"quotient_{radius}.json").write_text(
        json.dumps(results, default=str, indent=2) + "\n"
    )
