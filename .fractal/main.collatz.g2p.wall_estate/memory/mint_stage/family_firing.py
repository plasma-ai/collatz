#!/usr/bin/env python3
"""The family firing lemma, machine-asserted structurally.

For t == 0 mod 4, head_t = (3^(t+3)+5)/16, l = 2 companion y_0 = 3^(t+3)+5.
Claims (each asserted exactly, per member):

  P1. Prefix: y_1 = 8*3^(t+2) + 13, y_2 = 32*3^(t+1) + 17,
      y_3 = 64*3^t + 11, via steers 2, 1, 0 read from residues 5, 13, 17.
  P2. Tail closed form: y_j = 2^(c_j) * 3^(t+3-j) + r_j for 3 <= j <= t+2,
      where r_3 = 11, r_{j+1} = steered backstep of r_j (the r-orbit is the
      backward orbit of 5: 5 -> 13 -> 17 -> 11 -> ...), c_3 = 6,
      c_{j+1} = c_j + steer(r_j) + 1; and steer(y_j) == steer(r_j) for
      j <= t+1 (the 3-part is 0 mod 9 there, so steering is t-independent).
  P3. Contraction: 3 * r_{j+1} * 2^(c_j) < r_j * 2^(c_{j+1}) (q_{j+1} <
      q_j / 3), and r_j < 2^(c_j) throughout (q_3 = 11/64 < 1).
  P4. Firing: bitlen(y_{t+2}) = c_{t+2} + 2 and
      m(y_{t+2}) = r_{t+2} > 0 (companion SHALLOW), while the base state
      x_{t+2} = 3*2^t - 1 has m = -1 (DEEP): the margin event fires, with
      eta_{t+2} = (1 + r_{t+2}/2^(c_{t+2} - t)) / 2^... (reported, > 1).
  P5. Base word: steers (0, 1, 1, 0, 0, ..., 0) — S_{t+2} = 2, so
      j + S_j = beta_j + 2: inside the l = 2 window with equality, outside
      the l = 1 window (the window law).

Exits 0 after printing coverage.
"""

from __future__ import annotations

import argparse
from fractions import Fraction

STEER = {1: 1, 2: 0, 4: 1, 5: 2, 7: 3, 8: 0}


def steer(x: int) -> int:
    assert x % 3
    a = 0
    while (x << a) % 9 not in (2, 8):
        a += 1
    return a


def backstep(x: int) -> tuple[int, int]:
    a = steer(x)
    u, rem = divmod((x << (a + 1)) - 1, 3)
    assert rem == 0 and u & 1 and u % 3
    return a, u


def margin(x: int) -> int:
    return x - 3 * (1 << (x.bit_length() - 2))


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--t-max", type=int, default=400)
    args = ap.parse_args()

    # the r-orbit: backward orbit of 5 (t-independent), precomputed far out
    r_orbit = [5]
    while len(r_orbit) < args.t_max + 4:
        r_orbit.append(backstep(r_orbit[-1])[1])
    assert r_orbit[:4] == [5, 13, 17, 11]

    members = 0
    for t in range(4, args.t_max + 1, 4):
        num = 3 ** (t + 3) + 5
        assert num % 16 == 0
        head = num // 16

        # walk the actual companion orbit and check every claim
        y = num                              # y_0 = 16 * head
        c, r = 0, 0                          # set at jj == 3 (t >= 4 always)
        for j in range(t + 2):
            b = steer(y)
            if j <= t + 1:
                # steering is read from the residual r_j (t-independent)
                assert b == steer(r_orbit[j]), (t, j)
            _, y = backstep(y)
            # closed forms
            if j + 1 == 1:
                assert y == 8 * 3 ** (t + 2) + 13                      # P1
            elif j + 1 == 2:
                assert y == 32 * 3 ** (t + 1) + 17                     # P1
            elif j + 1 >= 3:
                jj = j + 1
                if jj == 3:
                    c = 6
                else:
                    c = c + steer(r_orbit[jj - 1]) + 1
                r = r_orbit[jj]
                assert y == (1 << c) * 3 ** (t + 3 - jj) + r, (t, jj)  # P2
                assert r < (1 << c), (t, jj)                           # P3
        # P4: the companion at the event epoch is shallow with margin r
        assert y.bit_length() == c + 2
        assert margin(y) == r > 0
        # the base state is deep with margin -1
        x = 3 * (1 << t) - 1
        assert margin(x) == -1
        # eta > 1 (T1b: m(y) = 2^e (m(x) + eta) with e = bitlen diff)
        e = y.bit_length() - x.bit_length()
        eta = Fraction(y, 1 << e) - x
        assert eta > 1, (t, eta)
        # P5: the base word from head_t
        v, word = head, []
        for _ in range(t + 2):
            a, v = backstep(v)
            word.append(a)
        assert v == x
        assert word == [0, 1, 1] + [0] * (t - 1), (t, word[:6])
        assert sum(word) == 2
        members += 1

    # P3 contraction as a standalone exact-integer fact on the r-orbit
    c = 6
    for j in range(3, args.t_max + 2):
        b = steer(r_orbit[j])
        c_next = c + b + 1
        assert 3 * r_orbit[j + 1] * (1 << c) < r_orbit[j] * (1 << c_next)
        c = c_next

    print(f"FAMILY FIRING LEMMA CHECK PASSED: {members} members "
          f"(t = 4..{args.t_max} step 4)")
    print("P1/P2 companion closed form y_j = 2^c_j 3^(t+3-j) + r_j with the")
    print("  r-orbit = backward orbit of 5 (steering t-independent), P3")
    print("  contraction q_{j+1} < q_j/3 with q_3 = 11/64, P4 firing")
    print("  m(y_(t+2)) = r_(t+2) > 0 vs base m = -1 (eta > 1), P5 base word")
    print("  (0,1,1,0^(t-1)) with S = 2 (window law: in l=2, out l=1)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
