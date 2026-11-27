"""Separate arithmetic replay of the generated constructor witnesses.

This reads inputs and certificates, never cached pass flags. It checks
numerator iteration, both clock rows, full determinant, original primitive
rank, source relations, and primal/dual inequalities directly.
"""

import json
from fractions import Fraction as F
from output_paths import OUTPUT_DIR

from rounding_graphs import canon, cycle, need, primitive, v2

ROOT = OUTPUT_DIR


def read(name):
    return json.loads((ROOT / f"{name}.json").read_text())


def columns(e):
    k, a = len(e), sum(e)
    s = [0]
    for t in e:
        s.append(s[-1] + t)
    return [
        [
            F(2) ** (s[(i + j) % k] + ((i + j) // k) * a - s[i] - (j * a // k))
            for j in range(k)
        ]
        for i in range(k)
    ]


def replay_target(source, word, ys, m, b, q):
    xs = cycle(tuple(source), m, b)
    ys = list(map(F, ys))
    need(len(primitive(word)) == len(word) > 1, "original primitive target length")
    need(len(primitive(source)) == len(source), "original source is primitive")
    need(min(ys) > 0 and (len(word), max(ys)) < (len(source), max(xs)), "original rank")
    ns = []
    for y in ys:
        z = y * q
        need(z.denominator == 1 and z.numerator % 2, "odd integral target numerator")
        ns.append(z.numerator)
    for i, n in enumerate(ns):
        z = m * n + b * q
        need(
            v2(z) == word[i] and z >> word[i] == ns[(i + 1) % len(ns)],
            "actual numerator branch and cyclic seam",
        )
    return xs, ys


def replay_cover(row, dual=False):
    e = row["source"]
    k = len(e)
    aa = columns(e)
    xs = cycle(tuple(e), row["m"], row["b"])
    qq = [F(2) ** h for h in row["height"]]
    if dual:
        for rec in row["records"]:
            i = rec["phase"]
            c = list(map(F, rec["coefficients"]))
            z = list(map(F, rec["dual"]))
            cost = [aa[i][j] * xs[(i + j) % k] / qq[i] for j in range(k)]
            need(all(t >= 0 for t in c + z), "nonnegative primal and dual")
            fields = [sum(a * w for a, w in zip(r, c)) for r in aa]
            need(all(a >= b for a, b in zip(fields, qq)), "majorant constraints")
            need(
                all(
                    sum(aa[ell][j] * z[ell] for ell in range(k)) <= cost[j]
                    for j in range(k)
                ),
                "dual constraints",
            )
            need(
                sum(q * w for q, w in zip(qq, z))
                == sum(a * w for a, w in zip(cost, c))
                == F(rec["value"]),
                "matching exact primal and dual objective",
            )
        return
    c = list(map(F, row["coefficients"]))
    need(
        all(t.denominator & (t.denominator - 1) == 0 for t in c),
        "dyadic signed coefficients",
    )
    fields = [sum(a * w for a, w in zip(r, c)) for r in aa]
    states = [
        sum(c[j] * aa[i][j] * xs[(i + j) % k] for j in range(k)) for i in range(k)
    ]
    need(
        fields == list(map(F, row["forcing"]))
        and states == list(map(F, row["states"])),
        "cover reconstruction from actual original source phases",
    )
    need(all(a >= q > 0 for a, q in zip(fields, qq)), "positive majorant forcing")
    for i in range(k):
        need(
            2 ** e[i] * states[(i + 1) % k] - row["m"] * states[i]
            == row["b"] * fields[i],
            "majorant literal linear clock and seam",
        )
        need(0 < states[i] / qq[i] < max(xs), "source-only upper bound")


def main():
    nt = nc = 0
    for row in read("minimum_constructor"):
        e = row["source"]
        for hit in row["hits"]:
            xs, ys = replay_target(
                e, hit["word"], hit["values"], row["m"], row["b"], row["q"]
            )
            co = list(map(F, hit["source_relation"]["coefficients"]))
            need(
                sum(a * x for a, x in zip(co, xs)) == ys[0],
                "higher-support actual source identity",
            )
            h = hit["height"]
            s, ch = 0, 0
            for i, t in enumerate(e):
                ch += row["m"] ** (len(e) - 1 - i) * 2 ** (s + h[i])
                s += t
            need(
                ch == hit["C_h"] and row["b"] * row["q"] * ch % abs(row["D"]) == 0,
                "whole original determinant including valuations",
            )
            need(
                F(row["b"] * ch, row["D"] * 2 ** h[0]) == ys[0],
                "root and source-clock scale",
            )
            nt += 1
    for row in read("certified_join"):
        if "stop" in row:
            continue
        _, ys = replay_target(
            row["source"], row["word"], row["values"], row["m"], row["b"], row["q"]
        )
        need(
            F(row["clock_root"]) == F(row["b"] * row["q"] * row["C_h"], row["D"]),
            "joined full-D root",
        )
        need(
            F(row["clock_root"]) == row["q"] * 2 ** row["height"][0] * ys[0],
            "joined decoded root",
        )
        replay_cover(row["cover"])
        nt += 1
        nc += 1
    for row in read("positive_majorants"):
        replay_cover(row, dual=True)
        nc += len(row["records"])
    for row in read("signed_majorants"):
        need("stop" not in row, "all finite signed-cover first tests succeeded")
        replay_cover(row)
        nc += 1
    # The all-rotation positive-cover obstruction has a one-coordinate dual.
    hard = read("positive_majorants")[0]
    e = tuple(hard["source"])
    v = tuple(hard["target"])
    aa = columns(e)
    xs = cycle(e, 3, 5)
    found = set()
    for start in range(1, int(max(xs)), 2):
        n = start
        es = []
        for _ in range(len(e)):
            if n >= max(xs):
                break
            z = 3 * n + 5
            exponent = v2(z)
            n = z >> exponent
            es.append(exponent)
        else:
            if n == start and sum(es) == sum(e):
                found.add(canon(tuple(es)))
    need(
        found == {canon(v)},
        "complete ordinary lower-target census, replayed from integer starts",
    )
    for r in range(len(e)):
        w = v[r:] + v[:r]
        hh = [0]
        for i in range(len(e) - 1):
            hh.append(hh[-1] + w[i] - e[i])
        qq = [F(2) ** h for h in hh]
        phase, anchor = (10 - r) % len(e), (-r) % len(e)
        bound = qq[anchor] * min(
            aa[phase][j] * xs[(phase + j) % len(e)] / qq[phase] / aa[anchor][j]
            for j in range(len(e))
        )
        need(
            bound == 5098 > max(xs),
            "all target rotations have the same exact dual obstruction",
        )
        # Directly ask whether a shifted column can touch each phase while
        # remaining above all coordinates; no cached membership flags.
        uncovered = []
        for i in range(len(e)):
            touching = False
            for j in range(len(e)):
                scale = qq[i] / aa[i][j]
                if all(scale * aa[ell][j] >= qq[ell] for ell in range(len(e))):
                    touching = True
                    break
            if not touching:
                uncovered.append(i)
        need(len(uncovered) == 8, "complete arbitrary-shift lower-envelope obstruction")
    # The minimum-fold admission failure on an ordinary offset-59 source.
    e59 = (1, 2, 1, 2, 1, 3)
    need(
        cycle(e59, 3, 59) == list(map(F, (217, 355, 281, 451, 353, 559))),
        "native source rows",
    )
    h59 = (0, 1, 0, 1, 1, 1)
    v59 = tuple(e59[i] + h59[(i + 1) % 6] - h59[i] for i in range(6))
    need(v59 == (2, 1, 2) * 2, "literal minimum fold word")
    need(
        cycle(v59, 3, 59) == [F(n, 5) for n in (1711, 1357, 2183) * 2],
        "remaining conductor five despite ordinary source",
    )
    # Explicit negative 3x+1 controls, including their actual ordinary rows.
    for e in ((1,), (1, 2), (1, 1, 1, 2, 1, 1, 4)):
        positive = cycle(e, 3, -1)
        negative = cycle(e, 3, 1)
        need(negative == [-x for x in positive], "exact sign conjugacy")
        for i, x in enumerate(negative):
            need(x.denominator == 1 and x < 0, "negative ordinary source")
            z = 3 * x.numerator + 1
            need(
                v2(z) == e[i] and z // 2 ** e[i] == negative[(i + 1) % len(e)],
                "negative control valuation and seam",
            )
    need(nt == 55 and nc == 42, "complete target and cover replay domain")
    print(
        "verified targets",
        nt,
        "source rank and primal/dual certificates",
        nc,
        "all 17 minimum/positive-cover obstructions, complete lower-target census,",
        "offset-59 fold, and three negative controls",
        flush=True,
    )


if __name__ == "__main__":
    main()
