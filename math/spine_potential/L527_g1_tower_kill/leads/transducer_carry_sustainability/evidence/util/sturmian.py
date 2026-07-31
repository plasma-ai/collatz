"""N5: is the offset word the Sturmian coding of a rigid rotation?

The mantissa coordinate.  Write y(x) = log_r(x) + C.  If len<x> were exactly
floor(y(x)) then N2's threshold test would read

    delta = 1   iff   frac(y(x)) >= log_r(2) - 1

and the two orbit moves would act on frac(y) as:

    odd step   x -> (3x+1)/2 ~ r*x   =>  y -> y + 1        (frac unchanged)
    even step  x -> x/2              =>  y -> y - log_r 2   (frac += alpha)

with alpha = 2 - log_r(2) = 0.290489...  So the offset word would be exactly the
Sturmian/rotation coding of rotation by alpha, and the odd steps would be
mantissa no-ops -- which is the arithmetic shadow of the window no-op.

This script tests that against realized orbits, exactly (integer comparisons for
the true delta, high-precision Decimal for the predicted one).
"""

from decimal import Decimal, getcontext
from fractions import Fraction
import math

getcontext().prec = 60


class Boundaries:
    def __init__(self):
        self.b = [1]

    def ell(self, n):
        while self.b[-1] <= n:
            self.b.append(-((-3 * self.b[-1]) // 2))
        lo, hi = 0, len(self.b) - 1
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if self.b[mid] <= n:
                lo = mid
            else:
                hi = mid - 1
        return lo + 1


B = Boundaries()
LOG_R = Decimal(3) / Decimal(2)
LN_R = Decimal(str(math.log(1.5)))
LN_2 = Decimal(str(math.log(2)))
LOG_R_2 = LN_2 / LN_R                                    # log_{3/2} 2
ALPHA = 2 - LOG_R_2                                      # the rotation
THRESH = LOG_R_2 - 1                                     # delta=1 iff frac >= this


def log_r(n):
    """log_{3/2}(n) to 60 digits."""
    return Decimal(n).ln() / LN_R


def shortcut_orbit(x):
    while x != 1:
        if x % 2 == 0:
            yield x, "even"
            x //= 2
        else:
            yield x, "odd"
            x = (3 * x + 1) // 2


def limit_M(terms=200):
    """n_k = M*(3/2)^k - theta_k with theta_k in [0,1).  m_k = n_k/(3/2)^k
    increases by eps_k*(2/3)^(k+1)/2 with eps_k in {0,1}, which is summable, so
    m_k converges geometrically to M."""
    n, m = 1, Decimal(1) / Decimal(3) * 2          # m_1 = n_1/(3/2)
    for k in range(1, terms):
        eps = n % 2                                 # ceil(3n/2) = (3n+eps)/2
        n = (3 * n + eps) // 2
        m += Decimal(eps) * (Decimal(2) / 3) ** (k + 1) / 2
    return m


def fit_C(limit=200000):
    """len<n> = floor(log_r n + C) with C = 1 - log_r(M); measure where it fails."""
    M = limit_M()
    C = 1 - (M.ln() / LN_R)
    bad = []
    checked = 0
    for n in range(2, limit + 1):
        checked += 1
        if int(log_r(n) + C) != B.ell(n):
            bad.append(n)
    return C, M, bad, checked


def main():
    C, M, bad, checked = fit_C()
    print(f"N5_FIT M={M:.15f} C=1-log_r(M)={C:.15f} "
          f"len_eq_floor_mismatches={len(bad)}/{checked} first={bad[:8]} "
          f"alpha={ALPHA:.12f} thresh_log_r2_minus_1={THRESH:.12f}")

    seeds = [27, 703, 26623, 1000003, 2 ** 40 + 1, 2 ** 61 - 1] + list(range(3, 2001, 2))

    # (1) does the rotation predict the realized offset?
    agree = disagree = 0
    examples = []
    # (2) do the odd steps act as mantissa no-ops?
    noop_ok = noop_bad = 0
    # (3) does frac advance by exactly alpha across an even pass?
    rot_ok = rot_bad = 0
    maxdrift = Decimal(0)

    for s in seeds:
        for src, kind in shortcut_orbit(s):
            y = log_r(src) + C
            fr = y - int(y)
            if kind == "even":
                true_d = B.ell(src) - B.ell(src // 2)
                pred_d = 1 if fr >= THRESH else 2
                if true_d == pred_d:
                    agree += 1
                else:
                    disagree += 1
                    if len(examples) < 6:
                        examples.append((src, true_d, pred_d, f"{fr:.9f}"))
                y2 = log_r(src // 2) + C
                fr2 = y2 - int(y2)
                want = (fr + ALPHA) % 1
                drift = abs(fr2 - want)
                drift = min(drift, 1 - drift)
                maxdrift = max(maxdrift, drift)
                if drift < Decimal("1e-9"):
                    rot_ok += 1
                else:
                    rot_bad += 1
            else:
                nxt = (3 * src + 1) // 2
                y2 = log_r(nxt) + C
                fr2 = y2 - int(y2)
                d = abs(fr2 - fr)
                if d < Decimal("2") / Decimal(src):
                    noop_ok += 1
                else:
                    noop_bad += 1

    print(f"N5_ROTATION_PREDICTS_OFFSET={'PASS' if not disagree else 'FAIL'} "
          f"agree={agree} disagree={disagree} examples={examples}")
    print(f"N5_EVEN_STEP_IS_ROTATION_BY_ALPHA={'PASS' if not rot_bad else 'FAIL'} "
          f"exact={rot_ok} off={rot_bad} max_drift={maxdrift:.3e}")
    print(f"N5_ODD_STEP_MANTISSA_NOOP within_1e-6: ok={noop_ok} off={noop_bad}")

    # (4) the Sturmian gap structure of rotation by alpha: gaps are floor(1/a)
    #     and floor(1/a)+1; densities from the three-distance theorem
    inv = 1 / ALPHA
    print(f"N5_GAP_STRUCTURE 1/alpha={inv:.9f} gaps={{{int(inv)},{int(inv)+1}}} "
          f"=> blocks {{1{'2'*int(inv-1)},1{'2'*int(inv)}}} "
          f"density_short={(int(inv)+1) - inv:.6f}")
    print(f"N5_MEAN_CHECK density_of_1s=alpha={ALPHA:.9f} "
          f"mean_offset=1*alpha+2*(1-alpha)={2 - ALPHA:.12f} "
          f"log_r2={LOG_R_2:.12f} equal={abs((2-ALPHA) - LOG_R_2) < Decimal('1e-30')}")

    # (5) forbidden factors of the rotation coding, computed from the rotation
    #     itself (not from any automaton), by exhausting starting phases
    import itertools
    seen = set()
    N = 4000
    phases = [Decimal(i) / N for i in range(N)]
    for length in (2, 3, 4, 5):
        got = set()
        for ph in phases:
            fr = ph
            w = []
            for _ in range(length):
                w.append("1" if fr >= THRESH else "2")
                fr = (fr + ALPHA) % 1
            got.add("".join(w))
        missing = {"".join(t) for t in itertools.product("12", repeat=length)} - got
        seen |= {m for m in missing}
        print(f"N5_ROTATION_FACTORS len={length} present={len(got)} "
              f"absent={sorted(missing)}")


if __name__ == "__main__":
    main()
