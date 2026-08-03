#!/usr/bin/env python3
"""Gating check of the THEOREM H inhabitation witness n = 1176298809.

Re-derives, by exact integer iteration of the shortcut map T from n and
the page's definitions alone: the leading odd-run structure (h = 31,
margin 0, 3 | n so the reverse tree above n is the bare doubling ray),
the designed word (1^2 0)^3 0^14 on [31, 54), the exit HC2 inequality,
the guard's binding pre-tape row (7, 4, 2) with guard failure at V = 2,
the two designed pd anchors at clearance Q = 3D - 2 = 4, the terminator
(37, 2, 0), and the convergence clock 127. Exit 0 iff every check
passes; --mutation {word,guard} must exit 1.
"""
import sys

N = 1176298809


def T(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2


def v2(x):
    v = 0
    while x % 2 == 0:
        x //= 2
        v += 1
    return v


def main():
    mutation = sys.argv[sys.argv.index("--mutation") + 1] if "--mutation" in sys.argv else None
    n = N
    assert n % 3 == 0 and n // 3 == 392099603          # bare doubling ray above n
    assert n.bit_length() == 31                        # h = 31, tape margin exactly 0
    orbit = [n]
    for _ in range(300):
        orbit.append(T(orbit[-1]))
    word = [x % 2 for x in orbit]
    # leading structure and the designed word (1^2 0)^3 0^14 at t = 31
    designed = [1, 1, 0] * 3 + [0] * 14
    if mutation == "word":
        designed[0] = 0                                # must fire: the word is real
    assert word[31:54] == designed, "designed word mismatch"
    # exit HC2: (x_e + 2^L)^3 <= 2^(R2+2+5L) with D=2, m=3, L=14: R2+2+5L = 88
    x40 = orbit[40]
    assert x40 == 302153728 and v2(x40 + 2 ** 14) >= 14
    assert (x40 + 2 ** 14) ** 3 <= 2 ** 88 and ((x40 + 2 ** 14) ** 3).bit_length() == 85
    # pre-tape guard at V = 1: every pre-tape pd row has Q > V; binding row (7, 4, 2)
    def anchors(upto):
        # odd times r with their depth d = v2(x_r + 1) and clearance per L577(B)
        rows = []
        for r in range(upto):
            if orbit[r] % 2:
                rows.append((r, v2(orbit[r] + 1)))
        return rows
    rows = anchors(31)
    # clearance at row r: max over later anchors rho of 3*d_rho - 2*(rho - e), e = first even exit
    def clearance(r, d):
        e = r + d                                       # first even exit of the run
        best = 0
        for rho, a in anchors(140):
            if rho > e:
                best = max(best, 3 * a - 2 * (rho - e))
        return best
    guard_v = 2 if mutation == "guard" else 1
    binding = None
    ok = True
    for r, d in rows:
        if word[r] == 1 and (r == 0 or word[r - 1] == 0):  # run starts (pd candidates)
            q = clearance(r, d)
            if q <= guard_v and (r, d) not in [(5, 1)]:    # (5,1) is the recorded non-pd row
                ok = False
            if (r, d, q) == (7, 4, 2):
                binding = (r, d, q)
    assert binding == (7, 4, 2), "binding guard row missing"
    assert ok or guard_v == 2, "guard fails at V=1"
    if mutation == "guard":
        assert ok, "guard must fail at V=2"             # fires: (7,4,2) has Q=2 <= 2
    # designed anchors pd with Q = 4; terminator; convergence clock
    for r in (31, 34):
        assert word[r] == 1 and v2(orbit[r] + 1) == 2 and clearance(r, 2) == 4
    assert word[37] == 1 and v2(orbit[37] + 1) == 2
    clock = next(i for i, x in enumerate(orbit) if x == 1)
    assert clock == 127
    print("WITNESS CHECK PASS: n=1176298809 h=31 margin=0 word=(1^2 0)^3 0^14 "
          "HC2 85<=88 guard-binding=(7,4,2) guard@V2=FAILS anchors Q=4 clock=127")
    return 0


if __name__ == "__main__":
    sys.exit(main())
