"""Independent exact audit of L575's cell identity and corner constants."""

from __future__ import annotations

import sys


XSTAR = 17_233_559_145_553_948_757_361
EXPECTED_PAIR_COUNT = 2_397
EXPECTED_TRIPLE_COUNT = 328_389


def v2(value: int) -> int:
    if value == 0:
        raise ValueError("v2(0) is undefined")
    value = abs(value)
    return (value & -value).bit_length() - 1


def floor_log2(value: int) -> int:
    if value <= 0:
        raise ValueError("positive value required")
    return value.bit_length() - 1


checks: list[tuple[str, bool, str]] = []


def check(name: str, condition: bool, detail: str) -> None:
    checks.append((name, condition, detail))
    print(f"{'PASS' if condition else 'FAIL'} {name}: {detail}")


# The statement quantifies every cell and every odd n.  This input lies exactly
# on the domain seam omitted by the proof: v2(n+1)=A, so the two low-valuation
# summands can cancel.
K0, A0, N0 = 1, 3, 7
delta0 = 2**A0 - 3**K0
lhs = v2(N0 * delta0 - 3**K0)
rhs = v2(N0 + 1)
check(
    "false-universal-cell-identity",
    delta0 == 5 and lhs == 5 and rhs == 3 and lhs != rhs,
    f"K={K0}, A={A0}, Delta={delta0}, n={N0}: lhs={lhs}, rhs={rhs}",
)

# Direct bit-length computation: max g with
# 2^(g+t+1) <= 3^t(X*+1)+2^t; s2=t+g.
def s2_cap(t: int) -> int:
    bound = 3**t * (XSTAR + 1) + 2**t
    gap = floor_log2(bound) - t - 1
    return t + gap


caps = {t: s2_cap(t) for t in range(1, 75)}
max_26 = max(caps[t] for t in range(1, 27))
max_all = max(caps.values())
first_150 = min(t for t, cap in caps.items() if cap >= 150)
check("s2-cap-t<=26", max_26 == 114, f"maximum={max_26}")
check("s2-cap-all", max_all == 190, f"maximum={max_all}")
check("first-t-reaching-150", first_150 == 49, f"first={first_150}")
check(
    "s1-round-cap",
    2**73 <= XSTAR + 1 < 2**74,
    f"bit_length(X*+1)={(XSTAR + 1).bit_length()}",
)


def gap_cap(s: int, m: int) -> int:
    bound = 3**s * (XSTAR + 2**m) + 2 ** (s + m)
    return floor_log2(bound) - s - m


hcap = max(gap_cap(r, 2) for r in range(16, 115))
check("comb-gap-cap", hcap == 138, f"hcap={hcap}")

# Closed range count; no exponent-increment loop and no word generation.
pair_count = sum(114 - max(16, t + 2) + 1 for t in range(2, 27))
triple_count = pair_count * (138 - 2 + 1)
check(
    "closed-sparse-comb-count",
    pair_count == EXPECTED_PAIR_COUNT
    and triple_count == EXPECTED_TRIPLE_COUNT,
    f"pairs={pair_count}, triples={triple_count}",
)

if not all(ok for _, ok, _ in checks):
    raise SystemExit(1)
print("L575 INDEPENDENT AUDIT: COUNTEREXAMPLE AND SURVIVING CAPS VERIFIED")
