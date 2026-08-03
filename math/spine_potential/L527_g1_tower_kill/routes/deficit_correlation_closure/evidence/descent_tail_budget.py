"""CONVERGE 72.4 -- is the descent-tail no-hijack device affordable?

The charge names a scout "fusion finding": a descent tail 0^L with
5L > 3 X_0 - 7D - 1 makes the no-hijack event a THEOREM of the word, via the
monotone potential Gamma = 3 log2(x+1) - 2k.  The charge also says: challenge
this reduction before leaning on it.  This script does the arithmetic.

CHALLENGED FALSE PREMISE (kept as the subject, not endorsed): the
five-per-letter tail rate behind 5L > 3 X_0 - 7D - 1 is FALSE -- refuted at
x_e = 2, L = 1 (an even step sends x+1 to (x+2)/2, not (x+1)/2); the corrected
exact law is LEMMA B-tail on rooted_growth_certificate,
H <= max(0, 3 log2(x_e + 2^L) - 5L).  The address-cost obstruction computed
below only LOWER-bounds the ceiling contribution, so it survives the
correction and remains usable against this carrier; it never validates the
premise.

Setting (all objects read live from the tracked leads, not from memory):

* rooted_growth_certificate: an anchor of depth delta with clearance Q has
  D3 = max(3 delta, Q - 2 delta), hence
      pd  <=>  Q <= 5 delta.                                        (R3)
  So a DESIGNED anchor of depth D is pd exactly when its clearance is <= 5D.
  Hijack = the clearance exceeding 5D, which makes the designed anchor non-pd
  and therefore absent from the pd list entirely.
* post_tape_entry_theorem: W1's elementary financing geometry gives the
  unconditional ceiling  D3(x) <= 3 log2(x+1)  (Gamma decreasing: an odd step
  moves Gamma by 3 log2 3 - 5 < 0, an even step by 3 log2((x+2)/(2x+2)) - 2 < 0).  This is
  the only unconditional device available past the seed horizon.
* THEOREM W's family: n = 2^{2q} - 1, bitlength 2q, y = x_{2q+3} = (9^q-1)/8,
  with v2(q - u*) = D forcing depth exactly D at relative clock 3 (Lemma S).
* The address book: post-tape words of length H correspond bijectively to
  q mod 2^H, so prescribing a length-H post-tape word pins q to ONE residue
  class modulo 2^H.

The device needs the ceiling at the far end of the tail to fall below 5D.
Writing X_0 = log2(x_{e_1}+1) at the designed anchor's exit, and the tail as
L even letters after the designed (1^D 0)^3 block, the ceiling contribution
from the tail's end is at least

    3 (X_0 + 2D log2(3/2) - L - 2) - 2 (2D + 1 + L),

because an odd step multiplies x+1 by exactly 3/2 and an even step maps x+1 to
(x+1)/2 + 1/2 >= (x+1)/2.  Requiring that to be <= 5D is the device's own
condition, and it forces L to be LINEAR IN q -- while the address book makes q
EXPONENTIAL IN the word length, and the tail is part of the word.  That is the
self-defeat this script measures exactly.
"""

import sys
from fractions import Fraction


def v2(m):
    return (m & -m).bit_length() - 1


def T(x):
    return (3 * x + 1) // 2 if x & 1 else x // 2


def word_residue(word):
    """The unique n mod 2^len(word) whose T-parity word is `word`.

    Built one bit at a time: the length-j prefix determines n mod 2^j, so
    extend the residue by the bit that makes the next parity letter right.
    """
    res, mod = 0, 1
    for j, bit in enumerate(word):
        mod2 = mod << 1
        for cand in (res, res + mod):
            x, ok = cand, True
            for b in word[:j + 1]:
                if (x & 1) != b:
                    ok = False
                    break
                x = T(x)
            if ok:
                res = cand % mod2
                break
        else:
            raise AssertionError(f"no extension at letter {j}")
        mod = mod2
    return res, mod


def dlog9(t, s):
    """Solve 9^q = t (mod 2^s) for q mod 2^{s-3}.  Requires t = 1 (mod 8).

    ord(9) = 2^{s-3} mod 2^s and 9^{2^j} = 1 + 2^{j+3} (mod 2^{j+4}), so the
    bits of q are read off one at a time.
    """
    assert s >= 4 and t % 8 == 1, (t % 8, s)
    mod = 1 << s
    t %= mod
    q, cur, step = 0, 1, 9 % mod
    for j in range(s - 3):
        if (cur * pow(t, -1, mod)) % (1 << (j + 4)) != 1:
            q += 1 << j
            cur = (cur * step) % mod
        step = (step * step) % mod
    assert pow(9, q, mod) == t, "discrete log failed"
    return q, 1 << (s - 3)


def self_check():
    """Lemma S's executed value: 9^{u*} = -7 (mod 2^m), u* = 599 (mod 2^16)."""
    q, m = dlog9((-7) % (1 << 19), 19)
    print(f"self-check  dlog9(-7 mod 2^19) = {q} (mod {m}); "
          f"q mod 2^16 = {q % (1 << 16)}")
    print(f"            Lemma S records u* = 599 (mod 2^16): "
          f"{'MATCH' if q % (1 << 16) == 599 else 'MISMATCH'}")
    # and a designed-word round trip
    res, mod = word_residue([1, 1, 1, 0] * 2)
    x, got = res, []
    for _ in range(8):
        got.append(x & 1)
        x = T(x)
    print(f"            word_residue((1^3 0)^2) = {res} mod {mod}; "
          f"parity round trip {'MATCH' if got == [1,1,1,0]*2 else 'MISMATCH'}")
    return q % (1 << 16) == 599 and got == [1, 1, 1, 0] * 2


L3 = Fraction(158496250072, 10 ** 11)        # log2(3), truncated DOWN
L32 = L3 - 1                                 # log2(3/2), truncated down


def tail_threshold(D, L):
    """Least q for which the ceiling device can still fire, given D and L.

    Device condition: 3(X_0 + 2D log2(3/2) - L - 2) - 2(2D + 1 + L) <= 5D,
    with X_0 = log2(y+1) + D log2(3/2) and log2(y+1) >= 2q log2(3) - 3.
    Solving for q gives the largest q the device tolerates.
    """
    # 3*(2q*L3 - 3 + D*L32 + 2D*L32 - L - 2) - 2*(2D + 1 + L) <= 5D
    # 6q*L3 <= 5D + 4D + 2 + 2L + 9 + 6 - 9D*L32 + 3L
    rhs = 9 * D + 17 + 5 * L - 9 * D * L32
    return rhs / (6 * L3)                     # q must be <= this


def main():
    print("=" * 78)
    print("self-checks against the filed objects")
    print("=" * 78)
    ok = self_check()
    print()
    print("=" * 78)
    print("the descent-tail budget: q the address book FORCES vs q the device")
    print("TOLERATES.  Word W = (1^D 0)^3 0^L, length H = 3D+3+L.")
    print("=" * 78)
    print(f"{'D':>3} {'V<=':>4} {'L':>6} {'H':>7} "
          f"{'bits(q forced)':>15} {'q tolerated <=':>16} {'device':>8}")
    fired = 0
    for D in (3, 4, 5, 8, 12):
        Vmax = 3 * D - 7                      # D = ceil((V+7)/3) inverted
        for L in (0, 1, 2, 4, 8, 16, 32, 64, 128, 256):
            word = ([1] * D + [0]) * 3 + [0] * L
            c, mod = word_residue(word)
            H = len(word)
            # y = (9^q - 1)/8 must be congruent to c mod 2^H
            q0, qmod = dlog9((8 * c + 1) % (1 << (H + 3)), H + 3)
            tol = tail_threshold(D, L)
            hit = q0 <= tol and q0 >= 1
            fired += bool(hit)
            print(f"{D:>3} {Vmax:>4} {L:>6} {H:>7} "
                  f"{q0.bit_length():>15} {float(tol):>16.1f} "
                  f"{'FIRES' if hit else 'dead':>8}")
            assert qmod == 1 << H
            # the word condition must itself force Lemma S's steering class
            if L == 0:
                us, _ = dlog9((-7) % (1 << (H + 3)), H + 3)
                print(f"      steering check: v2(q0 - u*) = "
                      f"{v2(q0 - us) if q0 != us else 'inf'} "
                      f"(Lemma S predicts exactly D = {D})")
        print()
    print(f"parameter pairs where the ceiling device can fire: {fired}")
    print("RESULT:", "self-checks passed" if ok else "SELF-CHECK FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
