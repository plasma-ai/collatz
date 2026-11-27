"""First test of source-paid minimum charts and eventual clock-matched return."""

from storage import output_path
from fractions import Fraction as F
from math import gcd
import json
from pathlib import Path
from affine_checks import affine, compose, cycle


def follow(y, d, limit=4000):
    seen = {}
    orbit = []
    letters = []
    while y not in seen and len(orbit) < limit and (y.bit_length() < 4096):
        seen[y] = len(orbit)
        orbit.append(y)
        z = 3 * y + d
        e = (z & -z).bit_length() - 1
        if not e >= 1:
            raise RuntimeError("Failed obligation: e >= 1")
        letters.append(e)
        y = z >> e
    return (seen[y], orbit, letters) if y in seen else None


def test(name, w):
    xs = cycle(w)
    m = min(xs)
    phase = xs.index(m)
    w = w[phase:] + w[:phase]
    if not cycle(w)[0] == m:
        raise RuntimeError("Failed obligation: cycle(w)[0] == m")
    a = 0
    for e in reversed(w):
        if e != 2:
            break
        a += 1
    if not (a >= 2 and m > 3):
        raise RuntimeError("Failed obligation: a >= 2 and m > 3")
    d = m.denominator
    charts = []
    successes = []
    for r in range(1, a + 1):
        b = 1
        while 2**b < 3**r:
            H = (F(2**b, 3**r), -1 - F(2**b, 3**r))
            yn = (H[0] * m + H[1]) * d
            if not (yn.denominator == 1 and int(yn) % 2):
                raise RuntimeError(
                    "Failed obligation: yn.denominator == 1 and int(yn) % 2"
                )
            if yn <= 0:
                charts.append(dict(r=r, b=b, status="nonpositive_native"))
                b += 1
                continue
            hit = follow(int(yn), d)
            if hit is None:
                charts.append(dict(r=r, b=b, status="unresolved_4000"))
                b += 1
                continue
            k, orbit, letters = hit
            v = tuple(letters[k:])
            mt = min(orbit[k:])
            matched = sum(v) * len(w) == sum(w) * len(v)
            descends = F(mt, d) < m
            charts.append(
                dict(
                    r=r,
                    b=b,
                    status="accepted" if matched and descends else "failed",
                    preperiod=k,
                    clock=[len(v), sum(v)],
                    minimum=str(F(mt, d)),
                )
            )
            if matched and descends:
                t = orbit.index(mt, k)
                target = tuple(letters[t:] + letters[k:t])
                HH = compose(affine(letters[:t]), H)
                g = gcd(len(w), len(target))
                p = len(target) // g
                q = len(w) // g
                if not sum(w) * p == sum(target) * q:
                    raise RuntimeError(
                        "Failed obligation: sum(w) * p == sum(target) * q"
                    )
                if not compose(affine(target * q), HH) == compose(HH, affine(w * p)):
                    raise RuntimeError(
                        "Failed obligation: compose(affine(target * q), HH) == compose(HH, affine(w * p))"
                    )
                if not HH[0] * m + HH[1] == F(mt, d) < m:
                    raise RuntimeError(
                        "Failed obligation: HH[0] * m + HH[1] == F(mt, d) < m"
                    )
                successes.append(
                    dict(
                        r=r,
                        b=b,
                        target=target,
                        prefix=letters[:t],
                        H=list(map(str, HH)),
                        source_repetitions=p,
                        target_repetitions=q,
                        target_min=str(F(mt, d)),
                    )
                )
            b += 1
    result = dict(
        name=name,
        source=w,
        minimum=str(m),
        offset=d,
        preceding_two_run=a,
        charts=charts,
        successes=successes,
    )
    print(
        name,
        "source",
        m,
        "charts",
        len(charts),
        "unresolved",
        sum((x["status"] == "unresolved_4000" for x in charts)),
        "successes",
        [(s["r"], s["b"], s["source_repetitions"], s["target_min"]) for s in successes],
        flush=True,
    )
    return result


def main():
    cases = [
        ("phase_benchmark", (1,) * 4 + (2,) * 4 + (1,) * 3 + (2,) * 6),
        ("long_run", (1,) * 7 + (2,) * 10),
        ("failed_minimum", (1, 1, 1, 1, 1, 2, 2, 1, 2, 2, 2, 2, 2, 1, 2, 2, 2)),
        ("failed_clock", (1, 1, 1, 1, 2, 1, 2, 1, 2, 2, 2, 2, 2, 2, 1, 2, 2)),
        ("native499", (1, 1, 2, 2, 2, 1, 2, 2, 1, 2)),
    ]
    results = [test(name, w) for name, w in cases]
    output_path("chart_family.json").write_text(json.dumps(results, indent=2) + "\n")
    return results


if __name__ == "__main__":
    main()
