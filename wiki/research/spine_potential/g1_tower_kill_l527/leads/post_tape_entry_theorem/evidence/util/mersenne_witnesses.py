"""Independent verification of the constructed Mersenne k=2
witnesses, and the hijack window bound.

The seed brief names constructed k=2 witnesses at V=1 (n = 2^2366 - 1, from
COROLLARY C on post_tape_entry_theorem) and, from the parent's earlier survey pass, at V=5
(2^35598 - 1) and V=7 (2^360686 - 1).  The brief says: verify on arrival, cite
only what you can read.  This script reads them by exact computation, with the
same independent implementation used for A1.

It also measures the HIJACK WINDOW.  A designed anchor of depth D at exit clock
e is pd iff its clearance is <= 5D (run-sequence calculus D1).  Hijack means
some later run (rho, Delta) has 3*Delta - 2*(rho - e) > 5D.  The unconditional
ceiling D3(x) <= 3 log2(x+1) of post_tape_entry_theorem (W1) bounds that
contribution by 3 log2(x_rho + 1) - 2(rho - e), and the potential
Gamma_k = 3 log2(x_k+1) - 2k strictly decreases (odd step 3log2 3 - 5, even step
1 - 3log2 3, both negative), so once the ceiling contribution drops below 5D it
can never return.  Hence the no-hijack event is decided by a FINITE window, and
this script reports the first offset at which the window closes.
"""

import sys


def v2(m):
    return (m & -m).bit_length() - 1


def T(x):
    return (3 * x + 1) // 2 if x & 1 else x // 2


def analyse(beta, V, window_cap=None, label=""):
    """n = 2^beta - 1: anchors, compliant prefix at V, and the hijack window."""
    n = (1 << beta) - 1
    xs = [n]
    while xs[-1] != 1:
        xs.append(T(xs[-1]))
    d3 = [0] * len(xs)
    d3[-1] = 3
    for j in range(len(xs) - 2, -1, -1):
        d3[j] = max(3 * v2(xs[j] + 1), d3[j + 1] - 2)

    anchors = []
    for r, x in enumerate(xs):
        if x & 1 and (r == 0 or xs[r - 1] % 2 == 0):
            d = v2(x + 1)
            e = r + d
            q = d3[e] if e < len(xs) else None
            anchors.append((r, d, q, d3[r] == 3 * d))

    pd = [a for a in anchors if a[3]]
    pref, post = [], []
    for a in pd:
        if a[2] is None or a[2] <= V:
            break
        pref.append(a)
        if a[0] >= beta:
            post.append(a)

    print(f"{label}n = 2^{beta} - 1   bitlength = {beta}   orbit to 1 = "
          f"{len(xs)} clocks   anchors = {len(anchors)}   pd = {len(pd)}")
    print(f"   first 6 pd anchors (clock, depth, Q): "
          f"{[(a[0], a[1], a[2]) for a in pd[:6]]}")
    print(f"   V={V}: compliant pd prefix (first 6) = "
          f"{[(a[0], a[1], a[2]) for a in pref[:6]]}"
          f"{' ...' if len(pref) > 6 else ''}  (len {len(pref)})")
    print(f"   post-tape members (clock >= {beta}) = "
          f"{[(a[0], a[1], a[2]) for a in post[:6]]}   k = {len(post)}"
          f"   -> {'WITNESS at V=' + str(V) if len(post) >= 2 else 'NOT a witness'}")

    # (W2): a zero-anchor prelude -- no anchor strictly between 0 and beta+3
    between = [a for a in anchors if 0 < a[0] < beta + 3]
    v2_exit = v2(xs[beta] - 1 + 1) if beta < len(xs) else None
    print(f"   (W2) anchors strictly between clock 0 and {beta+3}: "
          f"{len(between)} (theorem says 0);  v2(9^q - 1) = "
          f"{v2(xs[beta])} (theorem says 3 for odd q)")
    if post:
        # (W3): depth of the anchor at clock beta+3
        a3 = [a for a in anchors if a[0] == beta + 3]
        if a3:
            print(f"   (W3) depth at clock {beta+3} = {a3[0][1]}; "
                  f"D = ceil((V+7)/3) = {-(-(V + 7) // 3)}")

    # the hijack window at the FIRST post-tape pd anchor
    if post:
        r0, D0, Q0, _ = post[0]
        e0 = r0 + D0
        closes = None
        for off in range(1, len(xs) - e0):
            ceil_contrib = 3 * (xs[e0 + off].bit_length()) - 2 * off
            if ceil_contrib < 5 * D0:
                closes = off
                break
        print(f"   hijack window at the first post-tape anchor "
              f"(clock {r0}, depth {D0}, Q {Q0}, pd needs Q <= {5*D0}): "
              f"closes at offset {closes} of {len(xs)-e0} available")
        worst = max(
            (3 * v2(xs[e0 + off] + 1) - 2 * off, off)
            for off in range(1, min(closes or len(xs) - e0, len(xs) - e0))
        )
        print(f"   worst actual contribution inside the window = {worst[0]} "
              f"at offset {worst[1]}  ->  "
              f"{'no hijack' if worst[0] <= 5 * D0 else 'HIJACKED'}")
    print()
    return len(post)


def main():
    print("=" * 78)
    print("constructed Mersenne k=2 witnesses, verified from the integers")
    print("=" * 78)
    k1 = analyse(2366, 1, label="COROLLARY C's V=1 instance (q=1183):  ")
    k5 = analyse(35598, 5, label="earlier survey V=5 witness:  ")
    print("RESULT: k(V=1) =", k1, " k(V=5) =", k5)
    return 0 if (k1 >= 2 and k5 >= 2) else 1


if __name__ == "__main__":
    sys.exit(main())
