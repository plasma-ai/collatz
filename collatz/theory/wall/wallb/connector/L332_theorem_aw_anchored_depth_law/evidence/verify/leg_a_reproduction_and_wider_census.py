#!/usr/bin/env python3
"""L332 attack leg A: filed-evidence reproduction plus widened
exception censuses.

Runs the committed evidence (exit 0 + ALL CHECKS PASS required), then
re-derives the two supporting-lemma censuses independently and wider
than the filed fence:

  - AW-1 (climb mechanics): exhaustive on both signs for odd x below
    2^17 (filed: 2^16) -- depth d >= 2 decrements exactly, d = 1
    lands even.
  - AW-2 (climb-step Phi_v descent): the plus-side exception census
    over all climb points (odd, depth >= 2) below 2 * 10^5 (filed:
    10^5) is exactly {3, 7, 11}; the twin-side census below 2 * 10^5
    off-pole is empty. Pure integer power compares.

Deterministic, stdlib only. Runtime ~2 s plus the filed script's
~0.3 s.
"""

import subprocess
import sys
from pathlib import Path

EV = Path(__file__).resolve().parents[1] / 'main.py'

checks = 0


def ok(label, cond):
    global checks
    if not cond:
        print(f"  [FAIL] {label}")
        sys.exit(1)
    checks += 1
    print(f"  [ok] {label}")


def v2(n):
    return (n & -n).bit_length() - 1


def main():
    # -- filed evidence reproduction ---------------------------------
    r = subprocess.run([sys.executable, str(EV)],
                       capture_output=True, text=True)
    ok("filed evidence exits 0", r.returncode == 0)
    ok("filed evidence prints ALL CHECKS PASS",
       "ALL CHECKS PASS" in r.stdout)

    # -- AW-1 widened: both signs, odd x < 2^17 ----------------------
    for c in (1, -1):
        good = True
        for x in range(3, 1 << 17, 2):
            if c == -1 and x == 1:
                continue
            d = v2(x + c)
            if d == 0:
                continue
            t = (3 * x + c) // 2
            if d >= 2:
                good &= (t % 2 == 1) and (v2(t + c) == d - 1)
            else:
                good &= (t % 2 == 0)
            if not good:
                break
        ok(f"AW-1 exhaustive below 2^17 at c = {c:+d}", good)

    # -- AW-2 widened plus-side exception census ---------------------
    exceptions = []
    for x in range(3, 200001, 2):
        if v2(x + 1) < 2:
            continue  # not a climb point
        if (3 * x + 1) ** 24 >= (1 << 39) * x ** 24:
            exceptions.append(x)
    ok("AW-2 plus-side exception census below 2e5 is exactly {3, 7, 11}",
       exceptions == [3, 7, 11])

    # -- AW-2 twin side: empty census off-pole below 2e5 -------------
    twin_exceptions = []
    for x in range(3, 200001, 2):
        if v2(x - 1) < 2:
            continue
        if (3 * x - 1) ** 24 >= (1 << 39) * x ** 24:
            twin_exceptions.append(x)
    ok("AW-2 twin-side exception census below 2e5 is empty",
       twin_exceptions == [])

    print(f"L332 leg A: ALL CHECKS PASS ({checks} checks)")


if __name__ == '__main__':
    main()
