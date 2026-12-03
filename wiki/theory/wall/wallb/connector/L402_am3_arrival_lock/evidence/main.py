#!/usr/bin/env python3
"""L402 (i) and (ii) evidence: word determination and canonicalization.

For every odd start x_0 in range, walk s shortcut steps
(T(x) = (3x+1)/2 at odd x, x/2 at even x), record the parity word
W, the step count s, o(s) = number of odd steps, v_s = v_2(x_s+1),
and the mantissa m_s = (x_s+1)/2^{v_s}.  Check, with exact integer
arithmetic:

  C1  2^(s+v_s) * m_s mod 3^o(s) is CONSTANT on each word class
      (the word constant C_W(s) exists) -- every realized class.

  C2  with y = x + 1, at every index 1 <= s <= 64 of every start:
      2^o 3^(s-o) y_s <= 3^o 2^(s-o) y_0 (the bound (8) of the
      proof); whenever 2^(s-o) y_0 < 2^(o+v_s) 3^(s-o) (the
      condition (9)), m_s < 3^o; and at every index with
      m_s >= 3^o, 3^s <= 2^s y_0, so that index is at most
      log2(y_0)/(log2 3 - 1).  The largest ratio s/log2(y_0) at an
      index with m_s >= 3^o is printed.

Default: C1 on 3 <= x_0 < 400000, s in {12, 16}, and C2 on
3 <= x_0 < 100000 (< 1 min).  --quick: C1 on
3 <= x_0 < 60000, s = 12, and C2 on 3 <= x_0 < 10000 (seconds),
reduced coverage.  --full is accepted and runs the default.  Exit 0
iff all checks pass.
"""

import math
import sys


def v2(n):
    return (n & -n).bit_length() - 1


def run(top, s_len):
    classes = {}
    fails = []
    n_stretch = 0
    for x0 in range(3, top, 2):
        x = x0
        word = []
        for _ in range(s_len):
            if x % 2:
                word.append(1)
                x = (3 * x + 1) // 2
            else:
                word.append(0)
                x //= 2
        n_stretch += 1
        o = sum(word)
        mod = 3 ** o
        vs = v2(x + 1)
        ms = (x + 1) >> vs
        inv = (pow(2, s_len + vs, mod) * ms) % mod if o else 0
        key = tuple(word)
        if key in classes:
            if classes[key] != inv:
                fails.append(f"C1: s={s_len} word={key} start={x0} "
                             f"invariant {inv} != {classes[key]}")
        else:
            classes[key] = inv
    print(f"s={s_len}, x_0 < {top}: {n_stretch} stretches, "
          f"{len(classes)} word classes, {len(fails)} failures")
    return fails


def run_canonical(top, s_max):
    fails = []
    points = 0
    late = 0
    worst = 0.0
    for x0 in range(3, top, 2):
        y0 = x0 + 1
        x = x0
        two_o = three_o = two_e = three_e = 1
        for s in range(1, s_max + 1):
            if x % 2:
                x = (3 * x + 1) // 2
                two_o *= 2
                three_o *= 3
            else:
                x //= 2
                two_e *= 2
                three_e *= 3
            points += 1
            y = x + 1
            vs = v2(y)
            ms = y >> vs
            if two_o * three_e * y > three_o * two_e * y0:
                fails.append(f"C2 bound (8): start={x0} s={s}")
            if two_e * y0 < (two_o << vs) * three_e and ms >= three_o:
                fails.append(f"C2 canonical: start={x0} s={s}")
            if ms >= three_o:
                late += 1
                worst = max(worst, s / math.log2(y0))
                if three_o * three_e > two_o * two_e * y0:
                    fails.append(f"C2 threshold: start={x0} s={s}")
    print(f"x_0 < {top}, s <= {s_max}: {points} orbit points, "
          f"{late} with m_s >= 3^o, largest s/log2(y_0) among them "
          f"{worst:.4f} (bound 1/(log2 3 - 1) = "
          f"{1 / (math.log2(3) - 1):.4f}), {len(fails)} failures")
    return fails


def main():
    quick = "--quick" in sys.argv[1:]
    jobs = [(60000, 12)] if quick else [(400000, 12), (400000, 16)]
    fails = []
    for top, s_len in jobs:
        fails += run(top, s_len)
    canonical = run_canonical(10000 if quick else 100000, 64)
    for f in fails + canonical:
        print("FAIL " + f)
    print(("GREEN" if not fails else "RED") +
          ": word-determination C1")
    print(("GREEN" if not canonical else "RED") +
          ": canonicalization C2")
    return 1 if fails or canonical else 0


if __name__ == "__main__":
    sys.exit(main())
