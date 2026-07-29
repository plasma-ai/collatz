"""Evidence for finding C5: the realizability obstruction.

C1 gave the design rule "put the orbit's residue strictly inside the window".
The natural construction obeying it is the moving-conductor family
(D23), promoted from footnote to carrier: fix a prefix word at index n0 and vary
the TERMINAL word rather than the exponent.  Appending G^k = (1,2)^k gives
    n = n0 + 2k,  A = A0 + 3k,  D(k) = |2^{A0} 8^k - 3^{n0} 9^k|,
with c(k) from the carry recursion -- a window in k specified by word data alone,
whose minimum is a different integer from the orbit's own value.  The scale is
right (log D(k) is comparable to the value scale, unlike the local 3^q family).

This probe shows the family fails anyway, and why: the needed bound
    min_{k in window} rep_{Dbar(k)}(cbar(k) 2^{-A(k)})  >  2^{j+1}
is FALSE at every window position realized by an actual integer orbit.  Exits 0
iff that pattern holds as stated.
"""

import sys
from math import gcd, log2

SEEDS = (27, 703, 9663, 12345678901)


def v2(m):
    return (m & -m).bit_length() - 1


def extend_G(A0, n0, c0, k):
    """Append G^k = (1,2)^k to a prefix; return (n, A, c)."""
    A, n, c = A0, n0, c0
    for _ in range(k):
        for a in (1, 2):
            c = 3 * c + (1 << A)
            A += a
            n += 1
    return n, A, c


def main():
    tally, probed = {}, 0
    for x0 in SEEDS:
        x, A, n, c = x0, 0, 0, 0
        pts, Al, cl, word = [x0], [0], [0], []
        for _ in range(90):
            t = 3 * x + 1
            e = v2(t)
            x = t >> e
            c = 3 * c + (1 << A)
            A += e
            n += 1
            pts.append(x)
            Al.append(A)
            cl.append(c)
            word.append(e)
            if x == 1:
                break
        for n0 in range(4, len(pts) - 1):
            j = pts[n0].bit_length() - 1
            if j < 6:
                continue
            A0, c0 = Al[n0], cl[n0]
            K = max(0, int(log2(j)))           # window length ~ log2 j
            kstar = 0                          # G-runs the ORBIT actually appends
            while n0 + 2 * kstar + 2 <= len(word) and \
                    word[n0 + 2 * kstar:n0 + 2 * kstar + 2] == [1, 2]:
                kstar += 1
            vals = []
            for k in range(K + 1):
                nk, Ak, ck = extend_G(A0, n0, c0, k)
                Dk = abs((1 << Ak) - 3 ** nk)
                if Dk < 3:
                    continue
                g = gcd(ck, Dk)
                Db, cb = Dk // g, ck // g
                if Db < 3:
                    continue
                vals.append((k, (cb * pow(pow(2, Ak, Db), -1, Db)) % Db))
            if not vals:
                continue
            probed += 1
            mn, cap = min(v for _, v in vals), 1 << (j + 1)
            key = (1 <= kstar <= K, mn > cap)
            tally[key] = tally.get(key, 0) + 1

    print(f"windows probed: {probed} over seeds {SEEDS}")
    print("has realized G^k (k>=1) in window | needed bound holds | count")
    for hr in (True, False):
        for gt in (True, False):
            print(f"{str(hr):>33} {str(gt):>20} {tally.get((hr, gt), 0):>7}")
    rf = tally.get((True, False), 0)
    rt = rf + tally.get((True, True), 0)
    nf = tally.get((False, False), 0)
    nt = nf + tally.get((False, True), 0)
    total_false = rf + nf

    ok1 = rt > 0 and rf == rt
    print(f"\n[{'PASS' if ok1 else 'FAIL'}] C5 every window containing a realized "
          f"G^k (k>=1) falsifies the bound :: {rf}/{rt}")
    ok2 = total_false > probed // 2
    print(f"[{'PASS' if ok2 else 'FAIL'}] C5 the bound is false on a majority of "
          f"probed windows :: {total_false}/{probed} "
          f"({100 * total_false / probed:.1f}%); windows with no realized k>=1 "
          f"still fail {nf}/{nt} -- those fail at k=0, which is the orbit's own "
          f"state, i.e. finding C1 again")
    if not (ok1 and ok2):
        return 1
    print("\nC5 confirmed: the re-anchored word-window family is falsified by "
          "realizability, not by scale.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
