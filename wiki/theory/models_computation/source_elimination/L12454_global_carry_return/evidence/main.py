"""Exact author evidence for L12454.

Checks 19340 exact potential edges, 6916 ballot word pairs, 21 fully priced ordinary escape members and their complete carry cycle, one exact 1600-letter packet prefix, and all four control cycles. Infinite scope follows from the four displayed slacks and the ordinary return proof.
Run from the repository root:
  uv run --no-sync python -O wiki/theory/models_computation/source_elimination/L12454_global_carry_return/evidence/main.py

All decisions use integer or rational arithmetic. Inputs are constants in this
file; no cache or external file is read. Default execution is the full stated
scope and normally takes under a minute. Failures remain active under -O.
No file is written; successful execution gives no review tier.
"""

from fractions import Fraction as F
import json
from tools import Checker, evidence_parser


def need(ok, label):
    if not ok:
        raise ArithmeticError(label)


def step(x, m=3, c=1):
    return (m * x + c) // 2 if x % 2 else x // 2


def native(x, word, m=3, c=1):
    for letter in word:
        need(x % 2 == (letter == "O"), "literal parity")
        x = step(x, m, c)
    return x


def transition(d, C, b):
    if C % 2 == 0:
        return (d, C // 2) if b == 0 else (d, (3 * C + 3**d - 1) // 2)
    return (d + 1, (3 * C - 1) // 2) if b == 0 else (
        d - 1, (C + 3 ** (d - 1)) // 2
    )


def potential(D, d, C):
    need(d >= D >= 1, "potential domain")
    n = d - D
    return (F(C - 1, 3**n) + F(1, 2**n)) / (3**D - 1)


def potential_checks():
    count = 0
    for D in range(1, 6):
        for d in range(D, D + 9):
            n, L = d - D, 3**D - 1
            for C in range(-60, 161):
                for b in (0, 1):
                    dd, CC = transition(d, C, b)
                    if dd < D:
                        continue
                    slack = potential(D, dd, CC) - (3**b * potential(D, d, C) + b) / 2
                    if C % 2 == 0 and b == 0:
                        expected = (F(1, 2**n) - F(1, 3**n)) / (2 * L)
                    elif C % 2 == 0:
                        expected = (1 - F(1, 2**n)) / (2 * L)
                    elif b == 0:
                        expected = F(0)
                    else:
                        expected = (1 + F(1, 2**n) - F(3, 3**n)) / (2 * L)
                    need(slack == expected >= 0, "global potential exact slack")
                    count += 1
    return {"edges": count, "K1_at_2_46": str(potential(1, 2, 46)),
            "K2_at_2_46": str(potential(2, 2, 46))}


def ballot_checks():
    # Complete pairs of binary words of each length through eight. Check the
    # constant comparison only at equal odd count and nonnegative prefix gap.
    count = 0
    for length in range(1, 9):
        data = []
        for word in range(2**length):
            odd, carry, counts = 0, 0, []
            for k in range(length):
                b = (word >> k) & 1
                if b:
                    odd += 1
                    carry = 3 * carry + 2**k
                counts.append(odd)
            data.append((odd, carry, counts))
        for ox, cx, nx in data:
            for oy, cy, ny in data:
                if ox == oy and all(a <= b for a, b in zip(nx, ny)):
                    need(cy <= cx, "ballot affine constant order")
                    count += 1
    # A concrete ordinary pair checks the inferred orientation as well.
    X0, Y0 = 128, 1106
    X, Y, ox, oy = X0, Y0, 0, 0
    minimum = 0
    records = []
    for t in range(1, 100):
        ox += X % 2
        oy += Y % 2
        X, Y = step(X), step(Y)
        minimum = min(minimum, oy - ox)
        if oy == ox and minimum == 0:
            need((Y - X) * 2**t <= 3**ox * (Y0 - X0), "native ballot return")
            records.append(t)
    return {"word_pairs": count, "native_return_clocks": records}


def escape_family():
    data = []
    for H in range(7, 128, 6):
        x = 2**H
        need((8 * (x - 5)) % 3 == 0 and (2 * (x + 1)) % 3 == 0,
             "ordinary ranks")
        R, Q = 8 * (x - 5) // 3, 2 * (x + 1) // 3
        need(R % 2 == Q % 2 == 0 and R % 3 and Q % 3 and 2 < Q < R,
             "positive canonical ranks and original price")
        need(native(R - 1, "OOO") == 9 * x - 46, "source prefix")
        need(native(Q - 1, "O") == x, "donor prefix")
        X, Y, d, C = x, 9 * x - 46, 2, 46
        y = R - 1
        for _ in range(3):
            y = step(y)
            need(y > R - 1, "source prefix does not descend")
        max_c = C
        for t in range(1, H + 1):
            need(X % 2 == 0, "full donor even run")
            d, C = transition(d, C, 0)
            X, Y = step(X), step(Y)
            need(Y == 3**d * X - C and Y > R - 1, "actual source escape")
            max_c = max(max_c, C)
        need(X == 1 and Y == 3**d - C, "donor first hit and full relation")
        need(max_c <= 136, "bounded carry does not bound exponent")
        if H <= 25 or H == 127:
            data.append({"H": H, "R": R, "Q": Q, "source_clock": H + 3,
                         "donor_clock": H + 1, "d": d, "C": C,
                         "source_value": Y, "donor_value": X})
    # The cycle supplies the unbounded-family proof, rather than extrapolating
    # the preceding finite checks.
    cycle = [17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34]
    need(native(46, "EOE", 3, -1) == 17, "minus carry entry")
    for a, b in zip(cycle, cycle[1:] + cycle[:1]):
        need(step(a, 3, -1) == b, "complete carry cycle")
    word = "".join("O" if c % 2 else "E" for c in cycle)
    need(word.count("O") == 7 and 3**7 > 2**11, "expanding carry cycle")
    p, b, den = 1, 0, 1
    for c in cycle:
        if c % 2:
            p *= 3
            b = 3 * b - den
        den *= 2
        # Its negative affine constant implies the positive prefix multiplier
        # is at least its cycle point divided by 17, hence at least one.
        need(F(p, den) >= 1 and p * 17 + b >= 17 * den,
             "every cycle prefix has multiplier at least one")
    return {"members_checked": len(range(7, 128, 6)), "samples": data,
            "carry_cycle": cycle, "carry_cycle_word": word}


def actual_packet_prefix(limit=1600):
    N = N0 + P * JSTAR
    A = 2 * N // 3 + 2
    # Four exit letters have already been paid. Enough low binary digits
    # determine every later native parity, without materializing 3**A.
    mod = 2**limit
    z = pow(3, A, 2 ** (limit + 4))
    X, Y = ((9 * z - 1) // 16) % mod, ((81 * z - 745) // 16) % mod
    d, C = 2, 46
    first_exit, first_zero, returns = None, None, []
    ox, oy = 0, 0
    min_d, max_d, max_abs_c_bits = d, d, C.bit_length()
    for t in range(1, limit + 1):
        bx, by = X % 2, Y % 2
        need(by == (bx - C) % 2, "actual pair parity")
        dd, CC = transition(d, C, bx)
        need(dd == d + by - bx, "exponent update")
        d, C = dd, CC
        ox, oy = ox + bx, oy + by
        mod //= 2
        X, Y = step(X) % mod, step(Y) % mod
        need((Y - 3**d * X + C) % mod == 0, "exact residue relation")
        min_d, max_d = min(min_d, d), max(max_d, d)
        max_abs_c_bits = max(max_abs_c_bits, abs(C).bit_length())
        if first_exit is None and not (1 <= d <= 4 and 1 <= C <= 82):
            first_exit = {"after_four_clock": t, "peak_clock": t + 4, "d": d, "C": C}
        if d == 2 and min_d >= 2:
            returns.append({"clock": t, "C": C, "donor_odds": ox,
                            "rho": str(F(3**ox, 2**t))})
        if d == 0:
            first_zero = {"after_four_clock": t, "peak_clock": t + 4,
                          "C": C, "donor_odds": ox, "source_odds": oy}
            break
    need(first_exit == {"after_four_clock": 2, "peak_clock": 6, "d": 3, "C": 109},
         "unchanged fixture old finite-region exit")
    return {"limit": limit, "old_region_first_exit": first_exit,
            "first_zero": first_zero, "initial_floor_returns": returns,
            "min_d": min_d, "max_d": max_d, "max_c_bits": max_abs_c_bits,
            "last": {"after_four_clock": t, "peak_clock": t + 4,
                     "d": d, "C": C, "donor_odds": ox, "source_odds": oy}}


def controls():
    data = []
    for m, c, start in ((3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 17)):
        x, xs = start, []
        while not xs or x != start:
            need(x not in xs and len(xs) < 100, "complete control cycle")
            xs.append(x)
            x = step(x, m, c)
        data.append({"m": m, "c": c, "cycle": xs})
    # The +1 supersolution cannot be transferred to the minus map.
    slack_minus = potential(1, 2, 53) - (3 * potential(1, 2, 38) - 1) / 2
    need(slack_minus == F(-5, 24), "minus control violates putative transfer")
    # Nor can replacing 3 by 5 in the potential preserve its inequalities.
    def km(D, d, C, m):
        n = d - D
        return (F(C - 1, m**n) + F(1, 2**n)) / (m**D - 1)
    C, d, D, m = 2, 2, 1, 5
    CC = (m * C + m**d - 1) // 2
    slack_five = km(D, d, CC, m) - (m * km(D, d, C, m) + 1) / 2
    need(slack_five == F(-1, 80), "five control violates potential transfer")
    return {"cycles": data, "minus_potential_slack": str(slack_minus),
            "five_potential_slack": str(slack_five)}

N0, P = 181549864782, 188286357654
JSTAR = 1459496671757834122103436258709470307111638647474261862182822545006511862668855





def main():
    evidence_parser(__doc__, quick=False).parse_args()
    result = {"potential": potential_checks(), "ballot": ballot_checks(),
              "escape": escape_family(), "packet": actual_packet_prefix(), "controls": controls()}
    ck = Checker()
    ck.check("potential_domain", result["potential"]["edges"] == 19340)
    ck.check("ballot_domain", result["ballot"]["word_pairs"] == 6916)
    ck.check("ordinary_escape_members", result["escape"]["members_checked"] == 21)
    packet = result["packet"]
    ck.check("actual_packet_prefix", packet["min_d"] == 2 and packet["max_d"] == 51 and
             [r["clock"] for r in packet["initial_floor_returns"]] == [1, 3] and
             packet["last"]["d"] == 17 and packet["last"]["C"] == 900940231)
    ck.check("complete_controls", len(result["controls"]["cycles"]) == 4)
    print(json.dumps(result, indent=2))
    return ck.finish()


if __name__ == "__main__":
    raise SystemExit(main())
