"""Test eventual same-clock descent, allowing the chart's transient prefix."""

from storage import output_path
from itertools import product
from fractions import Fraction as F
import json
from pathlib import Path
from affine_checks import cycle
from minimum_chart import follow


def main():
    counts = {"source": 0, "unresolved": 0, "clock_failure": 0, "minimum_failure": 0}
    recorded = set()
    records = []
    for n in range(3, 20):
        for w in product((1, 2), repeat=n):
            if w == (2,) * n or 2 ** sum(w) <= 3**n:
                continue
            if any((w > w[i:] + w[:i] for i in range(1, n))):
                continue
            xs = cycle(w)
            m = min(xs)
            if m <= 3:
                continue
            d = m.denominator
            yn = F(8 * m.numerator - 17 * d, 9)
            if not (yn.denominator == 1 and int(yn) % 2 and (yn > 0)):
                raise RuntimeError(
                    "Failed obligation: yn.denominator == 1 and int(yn) % 2 and (yn > 0)"
                )
            hit = follow(int(yn), d, limit=2000)
            counts["source"] += 1
            if hit is None:
                counts["unresolved"] += 1
                continue
            k, v, orbit = hit
            cf = sum(v) * n != sum(w) * len(v)
            mf = F(min(orbit[k:]), d) >= m
            counts["clock_failure"] += cf
            counts["minimum_failure"] += mf
            for name, bad in [("clock", cf), ("minimum", mf)]:
                if bad and (name, m > 33) not in recorded:
                    recorded.add((name, m > 33))
                    records.append(
                        dict(
                            kind=name,
                            above33=m > 33,
                            source=w,
                            minimum=str(m),
                            offset=d,
                            target_start=int(yn),
                            preperiod=k,
                            target_cycle=v,
                            orbit=orbit,
                        )
                    )
                    output_path("chart_repair.json").write_text(
                        json.dumps(records, indent=2) + "\n"
                    )
                    print(
                        "failure",
                        name,
                        "above33",
                        m > 33,
                        "source",
                        w,
                        "m",
                        m,
                        "offset",
                        d,
                        "target_start",
                        int(yn),
                        "preperiod",
                        k,
                        "clocks",
                        (len(v), sum(v)),
                        "target_min",
                        F(min(orbit[k:]), d),
                        flush=True,
                    )
            if ("clock", True) in recorded and ("minimum", True) in recorded:
                print("counts", counts)
                return
        print("complete length", n, counts, flush=True)
    print("final", counts, flush=True)


if __name__ == "__main__":
    main()
