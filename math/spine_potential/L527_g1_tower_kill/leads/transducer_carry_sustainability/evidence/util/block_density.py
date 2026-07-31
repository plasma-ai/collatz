"""N3's block characterisation and the forced density, checked as arithmetic.

With {11, 121, 2222} all forbidden, an infinite offset word decomposes uniquely
into blocks `122` and `1222`:
  * no `11`  => a 1 is followed by a 2
  * no `121` => the letter after that 2 is also a 2
  * no `2222`=> at most three consecutive 2s, so a 1 recurs
  * a tail of all 2s is excluded by `2222`
"""

from fractions import Fraction
import itertools
import math

FORBIDDEN = ("11", "121", "2222")


def decomposes(w):
    """Is w a concatenation of 122 / 1222 ?"""
    i = 0
    while i < len(w):
        if w[i : i + 4] == "1222":
            i += 4
        elif w[i : i + 3] == "122":
            i += 3
        else:
            return False
    return True


def avoids(w):
    return not any(f in w for f in FORBIDDEN)


def main():
    # exhaustive: every avoiding word that starts with 1 and ends a block
    # decomposes; and every decomposition avoids.
    bad_fwd = bad_rev = 0
    checked = 0
    for n in range(3, 17):
        for tup in itertools.product("12", repeat=n):
            w = "".join(tup)
            if decomposes(w):
                checked += 1
                if not avoids(w):
                    bad_rev += 1
            # forward direction: an avoiding word that starts with 1 and whose
            # last block is complete must decompose
            if w[0] == "1" and avoids(w) and (w.endswith("122") or w.endswith("1222")):
                checked += 1
                if not decomposes(w):
                    bad_fwd += 1
    print(f"BLOCK_CHARACTERISATION={'PASS' if not (bad_fwd or bad_rev) else 'FAIL'} "
          f"words_checked={checked} decomposition_violates_avoidance={bad_rev} "
          f"avoiding_not_decomposable={bad_fwd}")

    # block means and the forced density
    L = math.log(2) / math.log(1.5)
    lo, hi = Fraction(5, 3), Fraction(7, 4)
    p = (7 - 4 * L) / (2 - L)
    print(f"BLOCK_MEANS min=122->{lo} max=1222->{hi} "
          f"log_r2={L:.12f} inside_band={lo < Fraction(L).limit_denominator(10**9) < hi}")
    print(f"FORCED_DENSITY p_122={p:.6f} p_1222={1-p:.6f} "
          f"check_mean={(5*p + 7*(1-p))/(3*p + 4*(1-p)):.12f}")


if __name__ == "__main__":
    main()
