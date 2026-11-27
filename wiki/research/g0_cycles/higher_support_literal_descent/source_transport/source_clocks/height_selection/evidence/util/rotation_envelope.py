"""Lower envelopes of source-rotation clocks: exact first membership tests."""

import json
from fractions import Fraction as F
from output_paths import OUTPUT_DIR

from rounding_graphs import canon, cycle, need, primitive
from rotation_exchange import profiles, word


def membership(e, v):
    k = len(e)
    v = tuple(v) * (k // len(v))
    need(len(v) == k and sum(v) == sum(e), "same counts")
    h = [0]
    for i in range(k - 1):
        h.append(h[-1] + v[i] - e[i])
    pp = profiles(e)
    cs = [max(h[i] - p[i] for i in range(k)) for p in pp]
    projected = tuple(min(p[i] + c for p, c in zip(pp, cs)) for i in range(k))
    active = [
        j for j, p in enumerate(pp) if any(p[i] + cs[j] == h[i] for i in range(k))
    ]
    covered = [any(pp[j][i] + cs[j] == h[i] for j in range(k)) for i in range(k)]
    return {
        "word": v,
        "height": h,
        "coefficients": cs,
        "projection": projected,
        "represented": tuple(h) == projected,
        "covered": covered,
        "active": active,
    }


def check_envelope(e, cs, m, b):
    pp = profiles(e)
    hh = [tuple(t + c for t in p) for p, c in zip(pp, cs)]
    h = tuple(min(p[i] for p in hh) for i in range(len(e)))
    v = word(e, h)
    need(min(v) >= 1, "lower envelope preserves positive exponents")
    ys = cycle(v, m, b)
    xs = cycle(e, m, b)
    if min(xs) > 0:
        changed = all(h != p for p in hh)
        if changed:
            need(max(ys) < max(xs), "strict lower-envelope maximum theorem")
        for j, p in enumerate(hh):
            for i in range(len(e)):
                need(
                    F(2) ** h[i] * ys[i] <= F(2) ** p[i] * xs[(i + j) % len(e)],
                    "positive inverse domination",
                )
    return {
        "height": h,
        "word": primitive(v),
        "max": str(max(ys)),
        "conductor": ys[0].denominator,
    }


def domination(e, h, m, b):
    """Bounds from the original phase values, without target values as input."""
    pp = profiles(e)
    xs = cycle(e, m, b)
    cs = [max(h[i] - p[i] for i in range(len(e))) for p in pp]
    bounds = [
        min(
            F(2) ** (pp[j][i] + cs[j] - h[i]) * xs[(i + j) % len(e)]
            for j in range(len(e))
        )
        for i in range(len(e))
    ]
    strict = []
    for i, bound in enumerate(bounds):
        strict.append(
            any(
                F(2) ** (pp[j][i] + cs[j] - h[i]) * xs[(i + j) % len(e)] == bound
                and any(pp[j][ell] + cs[j] > h[ell] for ell in range(len(e)))
                for j in range(len(e))
            )
        )
    ys = cycle(word(e, h), m, b)
    for i in range(len(e)):
        need(ys[i] <= bounds[i], "source domination bound")
        if strict[i]:
            need(ys[i] < bounds[i], "strict source domination bound")
    M = max(xs)
    good = all(z < M or z == M and ss for z, ss in zip(bounds, strict))
    return {
        "bounds": list(map(str, bounds)),
        "strict": strict,
        "rank_certified": good,
        "max_ratio": str(max(bounds) / M),
    }


def main():
    root = OUTPUT_DIR
    branch = json.loads((root / "height_join.json").read_text())
    hard = json.loads((root / "native_obstruction.json").read_text())
    rows = []
    for r in branch:
        e = tuple(r["source"])
        if r["b"] < 0:
            continue
        targets = {canon(tuple(hit["word"])) for t in r["tests"] for hit in t["hits"]}
        rr = []
        for v in sorted(targets):
            reps = [membership(e, v[j:] + v[:j]) for j in range(len(v))]
            for p in reps:
                p["domination"] = domination(e, p["height"], r["m"], r["b"])
                if p["represented"]:
                    z = check_envelope(e, p["coefficients"], r["m"], r["b"])
                    need(
                        tuple(z["word"]) == primitive(p["word"]),
                        "membership exact reconstruction",
                    )
            rr.append(
                {
                    "target": v,
                    "represented_rotations": sum(z["represented"] for z in reps),
                    "dominated_rotations": sum(
                        z["domination"]["rank_certified"] for z in reps
                    ),
                    "first": next((z for z in reps if z["represented"]), reps[0]),
                }
            )
        rows.append(
            {"name": r["name"], "source": e, "m": r["m"], "b": r["b"], "targets": rr}
        )
        print(
            r["name"],
            "targets",
            len(rr),
            "represented",
            sum(bool(p["represented_rotations"]) for p in rr),
            "dominated",
            sum(bool(p["dominated_rotations"]) for p in rr),
            flush=True,
        )
    for r in hard:
        e = tuple(r["source"])
        for v in r["all_lower_targets"]:
            v = tuple(v)
            reps = [membership(e, v[j:] + v[:j]) for j in range(len(v))]
            for p in reps:
                p["domination"] = domination(e, p["height"], 3, 5)
            rows.append({"name": "hard5", "source": e, "target": v, "tests": reps})
            print(
                "hard5",
                "represented",
                sum(z["represented"] for z in reps),
                "min_uncovered",
                min(z["covered"].count(False) for z in reps),
                "dominated",
                sum(z["domination"]["rank_certified"] for z in reps),
                "best_bound_ratio",
                min(F(z["domination"]["max_ratio"]) for z in reps),
                flush=True,
            )
    (OUTPUT_DIR / "rotation_envelope.json").write_text(json.dumps(rows, indent=2))


if __name__ == "__main__":
    main()
