"""Replay the retained strict witnesses that prevent premature global inference."""

from math import gcd
import json

from shared_exact import ASSETS, need, strip
from source import source


def run():
    out = []
    for record in json.loads((ASSETS / "small_witnesses.json").read_text()):
        w = json.loads((ASSETS / f"source{record['length']}.json").read_text())
        d, low, hs, _, _, info = source(w)
        first = record["first"]
        _, pair, triple, p, q = first["tag"]
        ids = set(pair + triple)
        top = max(hs[i] for i in ids)
        ls = {i: 1 << (top - hs[i]) for i in ids}
        ordered = sorted(triple, key=lambda i: ls[i] * low[i])
        a, b, c = (ls[i] for i in ordered)
        cs = [b - c, c - a, a - b]
        g = gcd(*cs)
        cs = [c // g for c in cs] if g else [1, -2, 1]
        vec = {i: q * c for i, c in zip(ordered, cs)}
        vec[pair[0]] = vec.get(pair[0], 0) + p
        vec[pair[1]] = vec.get(pair[1], 0) - p
        g = gcd(*vec.values())
        vec = {i: c // g for i, c in vec.items() if c}
        need(
            vec == {int(i): c for i, c in first["vector"].items()},
            "literal bounded witness vector",
        )
        need(hs[pair[0]] == hs[pair[1]], "pair placement weights agree")
        need(
            sum(vec.values()) == sum(c * ls[i] for i, c in vec.items()) == 0,
            "both annular identities",
        )
        value = sum(c * ls[i] * low[i] for i, c in vec.items())
        n = strip(value)
        need(0 < n < d, "strict primitive bounded witness")
        need(
            (n * 10**6 + d - 1) // d == first["norm_upper_millionths"],
            "stated witness norm bound",
        )
        if record["gap"]:
            triangles = record["gap"]["triangles"]
            ids = {i for triple, cs in triangles for i in triple}
            top = max(hs[i] for i in ids)
            ls = {i: 1 << (top - hs[i]) for i in ids}
            nums = []
            for triple, cs in triangles:
                need(
                    triple == sorted(triple, key=lambda i: ls[i] * low[i]),
                    "literal triangle order",
                )
                a, b, c = (ls[i] for i in triple)
                actual = [b - c, c - a, a - b]
                g = gcd(*actual)
                need(
                    cs == [v // g for v in actual],
                    "actual primitive triangle coefficients",
                )
                nums.append(strip(sum(c * ls[i] * low[i] for i, c in zip(triple, cs))))
            gap = abs(nums[0] - nums[1])
            need(0 < gap < 2 * d, "distinct canonical norm gap")
            need(
                (gap * 10**6 + d - 1) // d
                == record["gap"]["norm_gap_upper_millionths"],
                "stated gap bound",
            )
        out.append(dict(source=info, witness=first, gap=record["gap"]))
    return out
