"""Exact audit of same-source fuel, changing centers, and map controls."""

from fractions import Fraction as F
from pathlib import Path
import json


HERE = Path(__file__).resolve().parent / "output"
HERE.mkdir(exist_ok=True)


def v2(n):
    if n == 0:
        return None
    n = abs(n)
    return (n & -n).bit_length() - 1


def step(x, a=3, b=1):
    return (a * x + b) // 2 if x % 2 else x // 2


def affine(word, a=3, b=1):
    A, B, Q = 1, 0, 1
    for bit in word:
        if bit == "1":
            A, B = a * A, a * B + b * Q
        Q *= 2
    return A, B, Q


def follows(x, word, a=3, b=1):
    for bit in word:
        if x % 2 != int(bit):
            return None
        x = step(x, a, b)
    return x


def audit():
    out = {}
    fuel_rows = []
    E, W = "10", "110"
    for h in (4, 6, 10, 32, 100):
        x = 2 ** (h + 2) - 7
        z = follows(x, E)
        if z != 3 * 2 ** h - 5 or not z < x:
            raise AssertionError("recharge path")
        if (v2(x + 5), v2(z + 5)) != (1, h):
            raise AssertionError("recharge valuation")
        fuel_rows.append({"h": h, "input": x, "output": z,
                          "old_W_fuel": 1, "new_W_fuel": h,
                          "height_ratio": str(F(z, x))})
    out["recharge_without_height_gain"] = fuel_rows
    centered = 0
    for x in range(1, 4097):
        for w, v in ((E, W), (W, E), (E, E), (W, W)):
            A, B, Q = affine(w)
            Av, Bv, Qv = affine(v)
            D, Dv = Q - A, Qv - Av
            delta = Dv * B - D * Bv
            z = x
            for r in range(1, 9):
                z = follows(z, w)
                if z is None:
                    break
                old = D * x - B
                if old % Q ** r:
                    raise AssertionError("repetition divisibility")
                residual = old // Q ** r
                new = Dv * z - Bv
                if D * new != Dv * A ** r * residual + delta:
                    raise AssertionError("two-center transport")
                if residual and delta and v2(residual) != v2(delta):
                    if v2(new) != min(v2(residual), v2(delta)):
                        raise AssertionError("nonresonant valuation")
                centered += 1
    out["two_center_checks"] = centered
    out["EW_resultant"] = -6
    words = ("1", "10", "01", "110", "11000", "10110110110")
    for a, b, name in ((3, 1, "plus"), (3, -1, "minus"), (5, 1, "five")):
        counts = {"nonzero_repetitions": 0, "cycle_zero_numerators": 0}
        for x in range(1, 2049):
            for w in words:
                A, B, Q = affine(w, a, b)
                D = Q - A
                z = x
                for r in range(1, 13):
                    z = follows(z, w, a, b)
                    if z is None:
                        break
                    num = D * x - B
                    if num == 0:
                        if z != x:
                            raise AssertionError("fixed point is not a cycle")
                        counts["cycle_zero_numerators"] += 1
                    else:
                        if num % Q ** r or Q ** r > abs(num):
                            raise AssertionError("finite repetition fuel")
                        if abs(num) > abs(D) * x + abs(B):
                            raise AssertionError("signed height envelope")
                        counts["nonzero_repetitions"] += 1
        out[name + "_fuel"] = counts
    controls = []
    for a, b, cyc in ((3, -1, (5, 7, 10)), (5, 1, (1, 3, 8, 4, 2))):
        c = F(1)
        for i, x in enumerate(cyc):
            if step(x, a, b) != cyc[(i + 1) % len(cyc)]:
                raise AssertionError("control cycle")
            c *= F(a if x % 2 else 1, 2)
        controls.append({"map": [a, b], "cycle": cyc, "clock": str(c),
                         "trace_factor": str(c * c),
                         "dyadic_supplier": str(F(16, 3 * a * a)),
                         "shortcut_haar_diagonal": str(F(1, 4) + F(a, 4)),
                         "accelerated_haar_mean": str(F(a, 3))})
    out["controls"] = controls
    if not 4 ** 4 < 3 ** 6:
        raise AssertionError("critical square entropy defect")
    # p=5/4 accelerated mean Z<1, using integer enclosures for roots.
    # 3^(1/4)< 13161/10000 and 2^(5/4)>23784/10000.
    if not F(13161, 10000) ** 4 > 3:
        raise AssertionError("tempered numerator enclosure")
    if not F(23784, 10000) ** 4 < 32:
        raise AssertionError("tempered denominator enclosure")
    if not F(13161, 10000) / (F(23784, 10000) - 1) < 1:
        raise AssertionError("tempered mean less than one")
    # Entropy H(b)=b log(b)/(b-1)-log(b-1) decreases with b>1.
    # 2^(5/4)<12/5, and H(12/5)>log(3) by the second inequality.
    if not 32 * 5 ** 4 < 12 ** 4 or not 12 ** 12 > 21 ** 7 * 5 ** 5:
        raise AssertionError("tempered entropy above log three")
    out["entropy_integer_certificate"] = "4^4 < 3^6"
    out["tempered_entropy_certificates"] = ["32*5^4 < 12^4", "12^12 > 21^7*5^5"]
    out["tempered_mean_upper"] = str(F(13161, 13784))
    return out


if __name__ == "__main__":
    result = audit()
    (HERE / "exact_repairs.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))
