"""Exact growing-profile energies and generated finite native sources."""

from __future__ import annotations

import json
from functools import lru_cache
from pathlib import Path

from util import dominance as cd
from util.nested import endpoints

HERE = Path(__file__).resolve().parents[1] / "assets"
require = cd.require


@lru_cache(maxsize=40000)
def qenergy(n: int) -> tuple[int, int]:
    counts = [0] * (n.bit_length() + 1)
    t = n
    while t:
        for h, digit in enumerate(bin(t)[2:], 1):
            counts[h] += 1 - 2 * int(digit)
        t //= 3
    return (
        sum(v * v for v in counts[2:]),
        sum(h * v * v for h, v in enumerate(counts) if h >= 2),
    )


def exit_odd(n: int) -> tuple[int, int]:
    if n == 1 or n % 2 == 0:
        return n, 0
    k = cd.model.valuation(n + 1)
    return 3**k * ((n + 1) >> k) - 1, k


def sample() -> tuple[list[int], list[int]]:
    record = json.loads((HERE / "finite_sources.json").read_text())
    sources = set(record["base"])
    # These are genuine newly exposed failures, not a replacement for them.
    sources.update(record["first_failures"])
    ret = json.loads((HERE / "hinge_return.json").read_text())["1"]["path"]
    for n in ret[:-1]:
        t, k = exit_odd(n // 2)
        x = n
        for _ in range(k + 1):
            sources.add(x)
            x = cd.model.step(x)
        require(x == t, "single-energy return native path")
    packet = record["packet"]
    require(
        len(packet) == 191 and set(packet) <= sources,
        "all 191 native packet edges included",
    )
    # Include the current small literal returned-data path and each native
    # even edge in all six long witness paths, plus two macro continuations.
    for n in json.loads((HERE / "shadow_return.json").read_text())["2"]["path"][:-1]:
        from util.boundary import macro

        t, k, s, u = macro(n)
        x = n
        for _ in range(k + s):
            sources.add(x)
            x = cd.model.step(x)
        require(x == t, "returned-data native path")
    for name in ("minimal", "strong", "lookahead", "deep", "shadow", "shadow_s5"):
        r = json.loads((HERE / f"w_{name}.json").read_text())
        if name.startswith("shadow"):
            n, m = endpoints(r["u"], r["k"], r["depth"], r.get("s", 2))
            steps = r["steps"]
        else:
            n, m = cd.literal_path(r["u"], r["k"], r["halvings"])
            steps = r["k"] + 1 + r["halvings"]
        x = n
        for _ in range(steps):
            require(x > 1 and x % 3, "literal source and halt guard")
            sources.add(x)
            x = cd.model.step(x)
        require(x == m, "native long endpoint")
        # Continue at least 12 native steps, covering the immediate repayment.
        for _ in range(12):
            if x == 1:
                break
            sources.add(x)
            x = cd.model.step(x)
    return sorted(sources), packet
