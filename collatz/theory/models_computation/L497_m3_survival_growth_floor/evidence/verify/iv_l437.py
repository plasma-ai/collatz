#!/usr/bin/env python3
"""Independent checks for L437 (m3 survival growth floor).

Written from the L437 statement text alone, before reading its
PROOF.md or evidence. All comparisons exact: fractional parts of
multiples of theta' = log_m 2 are compared through integer
inequalities 2^x vs m^t (bigint); no floats anywhere.

Statement objects:
  f(j) = floor(j theta'), s_j = f(j) - f(j-1)  (driving word),
  P(d) = {d theta'}  (circle point; exact comparisons only),
  window at j of length L = (s_{j+1}, ..., s_{j+L}),
  breakpoints P(0), P(-1), ..., P(-L)  ->  L+1 cells -> L+1 blocks,
  colsum_e(w) = # {0,1}^L parity paths over driving block w with
                running excess e_i = e + (x ones so far) - (w ones so
                far) >= 0 at every step,
  B(m, L) = min over the L+1 blocks of colsum_0,
  claims (i)-(iv) as on the page.
"""

import json
import sys
import tempfile
from functools import cmp_to_key

TMP = tempfile.gettempdir()  # run.py points this at its staging dir


def f_table(m, dmax):
    """f(d) = floor(d log_m 2) for d = 0..dmax, exact bigint scan."""
    out = [0] * (dmax + 1)
    t, mt, two = 0, 1, 1
    for d in range(dmax + 1):
        while mt * m <= two:
            t += 1
            mt *= m
        out[d] = t
        two *= 2
    return out


class Circle:
    """Exact comparisons of P(d) = {d theta'}, theta' = log_m 2."""

    def __init__(self, m, dmax):
        self.m = m
        self.fpos = f_table(m, dmax)

    def f(self, d):
        """floor(d theta') for any |d| <= dmax; no integer collisions
        for d != 0 (m^t = 2^d impossible)."""
        if d >= 0:
            return self.fpos[d]
        return -self.fpos[-d] - 1

    def cmp(self, a, b):
        """sign of P(a) - P(b): sign of (a-b) theta' - (f(a) - f(b)),
        i.e. exact comparison of 2^(a-b) vs m^(f(a)-f(b))."""
        if a == b:
            return 0
        e2 = a - b
        t = self.f(a) - self.f(b)
        num = (2 ** max(e2, 0)) * (self.m ** max(-t, 0))
        den = (2 ** max(-e2, 0)) * (self.m ** max(t, 0))
        if num == den:
            return 0
        return 1 if num > den else -1

    def in_arc(self, x, lo, hi):
        """P(x) in circle arc [P(lo), P(hi)) -- exact, wrap-aware."""
        if self.cmp(lo, hi) < 0:  # linear arc
            return self.cmp(x, lo) >= 0 and self.cmp(x, hi) < 0
        # wrapping arc [P(lo), 1) union [0, P(hi))
        return self.cmp(x, lo) >= 0 or self.cmp(x, hi) < 0


def driving_word(m, jmax):
    """s_1..s_jmax with s_j = f(j) - f(j-1)."""
    ft = f_table(m, jmax)
    return [None] + [ft[j] - ft[j - 1] for j in range(1, jmax + 1)]


def blocks_of(m, L):
    """The L+1 interval blocks, one per cell of the partition of the
    circle by P(0), P(-1), ..., P(-L). Block letter i (1..L) of a cell
    is 1 iff the cell lies in the arc [P(-i), P(-i+1)) (equivalently
    its left breakpoint does -- cells never straddle a breakpoint).
    Returns (circle, sorted breakpoint indices, list of blocks)."""
    circ = Circle(m, max(L + 2, 8))
    bps = sorted(range(0, -(L + 1), -1), key=cmp_to_key(circ.cmp))
    # all breakpoints distinct (interior claim substrate)
    for u, v in zip(bps, bps[1:]):
        assert circ.cmp(u, v) < 0, f"breakpoint collision {u},{v}"
    blocks = []
    for left in bps:
        w = tuple(1 if circ.in_arc(left, -i, -i + 1) else 0
                  for i in range(1, L + 1))
        blocks.append(w)
    return circ, bps, blocks


def colsum_naive(w, e0):
    """Brute-force path count (small L only)."""
    L = len(w)
    cnt = 0
    for bits in range(1 << L):
        e, ok = e0, True
        for i in range(L):
            e += ((bits >> i) & 1) - w[i]
            if e < 0:
                ok = False
                break
        if ok:
            cnt += 1
    return cnt


def colsum(w, e0):
    """DP path count with the guaranteed-survival collapse: once
    e >= ones remaining in w, all 2^(L-i) extensions survive."""
    L = len(w)
    ones_rem = [0] * (L + 1)
    for i in range(L - 1, -1, -1):
        ones_rem[i] = ones_rem[i + 1] + w[i]
    total = 0
    if e0 >= ones_rem[0]:
        return 1 << L
    cur = {e0: 1}
    for i in range(L):
        nxt = {}
        for e, c in cur.items():
            for x in (0, 1):
                e2 = e + x - w[i]
                if e2 < 0:
                    continue
                if e2 >= ones_rem[i + 1]:
                    total += c << (L - i - 1)
                else:
                    nxt[e2] = nxt.get(e2, 0) + c
        cur = nxt
    total += sum(cur.values())
    return total


def check_windows_match_blocks(m, L, jmax):
    """(i): the actual window at j equals the block of the cell
    containing P(j); P(j) never hits a breakpoint."""
    _, bps, blocks = blocks_of(m, L)
    circ = Circle(m, max(jmax, L) + 2)  # wide enough for cmp(j, d)
    s = driving_word(m, jmax + L + 1)
    occurring = set()
    for j in range(1, jmax + 1):
        # locate the cell of P(j): last breakpoint <= P(j) (cyclic)
        cell_idx = None
        for idx, d in enumerate(bps):
            c = circ.cmp(j, d)
            assert c != 0, f"P({j}) equals breakpoint P({d})"
            if c > 0:
                cell_idx = idx
        # cmp(j, bps[0]) with bps[0] the smallest: P(0)=0 <= all, and
        # P(j) > 0, so cell_idx is set
        window = tuple(s[j + i] for i in range(1, L + 1))
        occurring.add(window)
        if window != blocks[cell_idx]:
            return False, j, window, blocks[cell_idx]
    assert occurring <= set(blocks), "occurring window outside blocks"
    return True, len(occurring), len(set(blocks)), None


def main():
    with open(f"{TMP}/N_counts.json") as file:
        data = json.load(file)
    n3 = [int(x) for x in data["N3"]]
    n5 = [int(x) for x in data["N5"]]

    print("== (i) window = cell block; interior; superset ==")
    for m in (3, 5):
        for L in (3, 5, 8, 13):
            ok, nocc, nblk, _ = check_windows_match_blocks(m, L, 1500)
            assert ok
            print(f"  m={m} L={L}: PASS j<=1500; occurring {nocc} of {nblk} blocks")
    # spot-check at the certificate window lengths (few j, big exponents)
    for m, L in ((3, 512), (5, 256)):
        ok, nocc, nblk, _ = check_windows_match_blocks(m, L, 30)
        assert ok
        print(f"  m={m} L={L}: PASS j<=30 (spot); occurring {nocc} of {nblk} blocks")

    print("== (ii) colsum monotone in e; == 2^L iff e >= |w| ==")
    for m in (3, 5):
        for L in (5, 8, 13):
            _, _, blocks = blocks_of(m, L)
            for w in blocks:
                ones = sum(w)
                vals = [colsum(w, e) for e in range(ones + 3)]
                assert all(vals[e] <= vals[e + 1] for e in range(len(vals) - 1))
                assert vals[ones] == 1 << L
                if ones >= 1:
                    assert vals[ones - 1] < 1 << L, "tightness fails"
                # optimized == naive (self-validation of my DP)
                for e in (0, 1, ones):
                    assert colsum(w, e) == colsum_naive(w, e)
        print(f"  m={m}: PASS (L in 5,8,13; all blocks; incl. naive diff)")

    print("== (iii) small-L floor formula against cached N_m(k) ==")
    for m, counts in ((3, n3), (5, n5)):
        for L in (8, 13):
            _, _, blocks = blocks_of(m, L)
            B = min(colsum(w, 0) for w in blocks)
            for k in list(range(1, 60)) + [64, 65, 128, 200, 400, 600]:
                t = (k - 1) // L
                assert counts[k - 1] >= B ** t, f"floor fails m={m} L={L} k={k}"
        print(f"  m={m}: PASS (L in 8,13; k <= 600)")

    print("== (iii) THE CERTIFICATES: B(3,512), B(5,256) (heavy) ==")
    _, _, blocks5 = blocks_of(5, 256)
    B5 = min(colsum(w, 0) for w in blocks5)
    ok5 = B5 * 50 ** 256 > 99 ** 256
    print(f"  B(5,256) computed; B*50^256 > 99^256: {ok5}")
    assert ok5
    _, _, blocks3 = blocks_of(3, 512)
    B3 = min(colsum(w, 0) for w in blocks3)
    ok3 = B3 * 10 ** 512 > 19 ** 512
    print(f"  B(3,512) computed; B*10^512 > 19^512: {ok3}")
    assert ok3
    with open(f"{TMP}/B_values.json", "w") as file:
        json.dump({"B3_512": str(B3), "B5_256": str(B5)}, file)

    print("== (iii)/(iv) final floors against cached N (exact) ==")
    for k in range(1, 601):
        if k <= 512:
            assert n3[k - 1] >= 1
        else:
            assert n3[k - 1] * 10 ** (k - 512) >= 19 ** (k - 512), f"k={k}"
    for k in range(1, 701):
        if k <= 256:
            assert n5[k - 1] >= 1
        else:
            assert n5[k - 1] * 50 ** (k - 256) >= 99 ** (k - 256), f"k={k}"
    print("  N3(k) >= (19/10)^(k-512) k<=600; N5(k) >= (99/50)^(k-256) k<=700: PASS")

    # exponent algebra: B^floor((k-1)/L) >= (19/10)^(k-512) given
    # B > (19/10)^512: with t = floor((k-1)/512), k - 512 <= 512 t.
    for k in (1, 2, 512, 513, 1024, 1025, 5000):
        t = (k - 1) // 512
        assert k - 512 <= 512 * t, f"exponent algebra fails k={k}"
    print("  exponent algebra k-512 <= 512*floor((k-1)/512): PASS")

    # mutation: a colsum that tolerates e = -1 must inflate counts
    def colsum_lax(w, e0):
        L = len(w)
        cur = {e0: 1}
        for i in range(L):
            nxt = {}
            for e, c in cur.items():
                for x in (0, 1):
                    e2 = e + x - w[i]
                    if e2 < -1:
                        continue
                    nxt[e2] = nxt.get(e2, 0) + c
            cur = nxt
        return sum(cur.values())
    _, _, bl = blocks_of(3, 13)
    caught = any(colsum_lax(w, 0) != colsum(w, 0) for w in bl)
    print(f"  mutation (lax excess >= -1) caught: {caught}")
    assert caught

    print("ALL L437 INDEPENDENT LEGS PASS")


if __name__ == "__main__":
    sys.exit(main())
