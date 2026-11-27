"""Test modular replacement on a formal H1 tape with no repeated local pattern."""

from checks import require
import json
from collections import defaultdict
from pathlib import Path
from two_free import build

HERE = Path(__file__).resolve().parents[1] / "output"


def main():
    ds = [4 + n * (n + 1) // 2 for n in range(1000)]
    S = [0]
    for d in ds[1:]:
        S.append(S[-1] + d)
    for n in range(999):
        difference = 3 * (ds[n + 1] - ds[n]) - 2 * (ds[n] + 1)
        require(
            difference == -(n * n - 2 * n + 7) < 0,
            "difference == -(n * n - 2 * n + 7) < 0",
        )
        require(
            ds[n] - (n * n - 2 * n + 7) // 5 >= 3 * ds[n] // 5,
            "ds[n] - (n * n - 2 * n + 7) // 5 >= 3 * ds[n] // 5",
        )
    require(
        all((ds[n] - ds[n - 1] == n for n in range(1, 1000))),
        "all((ds[n] - ds[n - 1] == n for n in range(1, 1000)))",
    )
    output = []
    for m, N in ((2, 2), (2, 3), (2, 4), (2, 6), (4, 2), (4, 3)):
        buckets = defaultdict(list)
        for s in range(m + 1, 400):
            sig = tuple((S[s - i] % N for i in range(m + 1)))
            buckets[sig].append(s)
            if len(buckets[sig]) == m + 1:
                starts = buckets[sig]
                break
        else:
            raise AssertionError("no selected block")
        record = build(dict(m=m, N=N, starts=starts, depths=ds[: starts[-1] + 2]))
        require(not record["repeated_pattern"], "not record['repeated_pattern']")
        record["family"] = "quadratic_depth"
        output.append(record)
        (HERE / "nonrecurrent.json").write_text(json.dumps(output))


if __name__ == "__main__":
    main()
