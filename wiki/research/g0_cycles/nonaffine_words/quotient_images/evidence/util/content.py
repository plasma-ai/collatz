"""Source-only first tests for adaptive radius and common-content removal.

The search receives only a source word and map parameters.  No target word
enters it.  Common-content normalization is applied only to integral sources.
"""

import json
from fractions import Fraction as F
from math import gcd
from pathlib import Path

from util.changed import cycle, gauge, need
from util.quotient import attempt


def output_path(name):
    root = Path(__file__).resolve().parents[1] / "output"
    root.mkdir(parents=True, exist_ok=True)
    return root / name


def content(w, m, d):
    xs = cycle(w, m, d)
    if any(x.denominator != 1 for x in xs):
        return 1
    g = abs(d)
    for x in xs:
        g = gcd(g, abs(x.numerator))
    return g


def reduced_attempt(w, m, d, p, q, radius):
    g = content(w, m, d)
    need(g > 0 and g % 2 == 1, "odd common content")
    outputs, why = attempt(w, m, d // g, p, q, radius)
    out = []
    xs = cycle(w, m, d)
    pp, _ = gauge(w, xs)
    for row in outputs:
        ys = tuple(g * y for y in row["target_values"])
        need(cycle(row["target"], m, d) == ys, "scaled literal forcing rows")
        need(
            (len(ys), max(abs(y) for y in ys)) < (len(xs), max(abs(x) for x in xs)),
            "scaling preserves original rank",
        )
        for i, r, y in zip(row["source_indices"], row["selected_residues"], ys):
            vbar = (p * pp[i] * (xs[i] / g) - r) / q
            power = F(
                abs(vbar.numerator) & -abs(vbar.numerator),
                vbar.denominator & -vbar.denominator,
            )
            need(
                (q * power * y + g * r) / (p * pp[i]) == xs[i],
                "content-normalized inverse",
            )
        out.append(
            dict(
                content=g,
                source_forcing=d,
                reduced_forcing=d // g,
                target_values=ys,
                certificate=row,
            )
        )
    return out, why


def search(w, m, d):
    checked = 0
    # An a priori doubling schedule, with no target supplied to the search.
    for radius in (0, 1, 2, 4, 8, 16, 32, 64):
        for p in range(1, 64, 2):
            for s in range(1, 13):
                q = 2**s
                outputs, why = reduced_attempt(w, m, d, p, q, radius)
                checked += 1
                for row in outputs:
                    if len(row["target_values"]) > 1:
                        row["checked_parameters"] = checked
                        return row
    return None


def run():
    w = (1, 1, 2, 2, 1, 3)
    hit = search(w, 3, 295)
    need(hit is not None, "source-only adaptive lift finds a nonconstant descent")
    row = hit["certificate"]
    need(row["radius"] > 10, "all-scale lower bound respected")
    print("ADAPTIVE", json.dumps(hit, default=str), flush=True)
    records = [hit]
    for factor in (3, 9, 81):
        outputs, why = reduced_attempt(
            w, 3, 295 * factor, row["p"], row["q"], row["radius"]
        )
        target = tuple(factor * y for y in hit["target_values"])
        selected = [z for z in outputs if z["target_values"] == target]
        need(
            why == "checked" and selected, "content repair commutes with forcing scale"
        )
        records.append(selected[0])
        print(
            "CONTENT_REPAIR",
            factor,
            "content",
            selected[0]["content"],
            "target",
            tuple(map(str, target)),
            flush=True,
        )
    controls = [
        ((1, 1, 5), 5, 1, 1, 16, 0),
        ((1, 3, 3), 5, 1, 1, 8, 0),
        ((1, 1, 1, 2, 1, 1, 4), 3, -1, 1, 8, 0),
        ((1, 1, 1, 2, 1, 1, 4), 3, 1, 1, 8, 0),
        ((1,) * 12 + (2, 3, 7), 3, 1, 186793, 2**23, 1),
    ]
    for word, m, d, p, q, r in controls:
        outputs, why = reduced_attempt(word, m, d, p, q, r)
        need(
            content(word, m, d) == 1 and outputs and why == "checked",
            "retained unit or rational conductor control unchanged",
        )
        records.extend(outputs)
    output_path("content.json").write_text(
        json.dumps(records, default=str, indent=2) + "\n"
    )
