"""Prefix blocks: exact finite checks."""

# ruff: noqa: E402
from bootstrap import OUT
import json

HERE = OUT
import random
import block_variation as V

G, J, ex, cs, DB = V.G, V.J, V.ex, V.cs, V.DB


def orbit_prefix(M, length):
    out = []
    for _ in range(length):
        b = M & 1
        out.append(b)
        M = (3 * M + 1) // 2 if b else M // 2
    return out + [0]


def tail(kind, count=100):
    blocks = []
    anchors = []
    O = T = 0
    for i in range(count):
        d = 16 + i
        b = 0 if kind == "ramp" else (3 * (d + 1) - (int((d - 1) ** 0.5) + 1) - 2) // 4
        anchors.append(dict(J=O, t=T, d=d))
        w = [1] * d + [0] + [1, 0] * b
        blocks.append(w)
        O += sum(w)
        T += len(w)
    return ([b for w in blocks for b in w], anchors)


def setup_case(prefix, kind):
    suffix, anchors = tail(kind)
    anchors = [
        dict(J=a["J"] + sum(prefix), t=a["t"] + len(prefix), d=a["d"]) for a in anchors
    ]
    word = prefix + suffix
    Nmax = anchors[7]["J"] + 100
    f = cs.word_coefficients(word, Nmax + 1)
    sched = J.B8.normal_schedule(f, Nmax)

    def gap(i):
        left = max((N for N in sched if N <= anchors[i]["J"] - 2))
        right = min((N for N in sched if N >= anchors[i + 1]["J"] + 2))
        return (DB.setup(word, left), DB.setup(word, right))

    return (word, anchors, sched, gap)


def run():
    rng = random.Random(318021)
    prefixes = [
        ("zero32", [1] + [0] * 32),
        ("alternating64", [1, 0] * 32),
        ("actual64", orbit_prefix(63728127, 64)),
        ("actual128", orbit_prefix(63728127, 128)),
        ("actual256", orbit_prefix(63728127, 256)),
    ]
    for i in range(7):
        prefixes.append(
            (
                f"random{i}",
                [1] + [int(rng.random() < 0.58) for _ in range(30 + 7 * i)] + [0],
            )
        )
    rows = []
    repairs = []
    for label, prefix in prefixes:
        for kind in ("ramp", "burst"):
            word, anchors, sched, gap = setup_case(prefix, kind)
            a, b = gap(1)
            rec = V.record(
                label + "_" + kind,
                a,
                b,
                dict(
                    prefix="".join(map(str, prefix)),
                    tail=kind,
                    anchor=1,
                    deep_depth=17,
                    formal_H1=True,
                ),
            )
            rows.append(rec)
            (HERE / "prefix_blocks.json").write_text(
                json.dumps(dict(cases=rows, grouping=repairs), indent=2) + "\n"
            )
            if rec["log_C"] >= 0 or rec["log_coupled_bound"] >= 0:
                for end in (3, 5, 7):
                    N = min((N for N in sched if N >= anchors[end]["J"] + 2))
                    bb = DB.setup(word, N)
                    rr = V.record(
                        label + "_" + kind,
                        a,
                        bb,
                        dict(grouped_end_anchor=end, prefix_label=label, tail=kind),
                    )
                    repairs.append(rr)
                    if rr["log_coupled_bound"] < 0:
                        break
    (HERE / "prefix_blocks.json").write_text(
        json.dumps(dict(cases=rows, grouping=repairs), indent=2) + "\n"
    )
