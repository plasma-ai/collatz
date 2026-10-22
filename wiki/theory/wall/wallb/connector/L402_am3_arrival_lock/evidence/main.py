#!/usr/bin/env python3
"""L402 (i) evidence: the word-determination congruence.

For every odd start x_0 in range, walk s shortcut steps
(T(x) = (3x+1)/2 at odd x, x/2 at even x), record the parity word
W, the step count s, o(s) = number of odd steps, v_s = v_2(x_s+1),
and the mantissa m_s = (x_s+1)/2^{v_s}.  Check, with exact integer
arithmetic:

  C1  2^(s+v_s) * m_s mod 3^o(s) is CONSTANT on each word class
      (the word constant C_W(s) exists) -- every realized class.

Default: 3 <= x_0 < 400000, s in {12, 16} (< 1 min).  --quick:
3 <= x_0 < 60000, s = 12 (seconds), reduced coverage.  --full is
accepted and runs the default.  Exit 0 iff all checks pass.
"""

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


def main():
    quick = "--quick" in sys.argv[1:]
    jobs = [(60000, 12)] if quick else [(400000, 12), (400000, 16)]
    fails = []
    for top, s_len in jobs:
        fails += run(top, s_len)
    for f in fails:
        print("FAIL " + f)
    print(("GREEN" if not fails else "RED") +
          ": word-determination C1")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
