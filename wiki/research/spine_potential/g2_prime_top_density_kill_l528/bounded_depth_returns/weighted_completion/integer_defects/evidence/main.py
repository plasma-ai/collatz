"""Exact finite evidence for L9439--L9443 and the integer-defect route.

Run from the repository root with uv run --no-sync python -O <this file>.
Standard-library integer/Fraction arithmetic and the shared Checker only.
The fixed input is assets/first_carry.json. Default and --quick both replay
the complete short suite, normally a few seconds. No search, infinite-orbit
claim, shortest-vector claim or uniform selected-height theorem is checked.
"""

from __future__ import annotations

import json
import sys
from fractions import Fraction
from math import comb, gcd
from pathlib import Path

from tools import Checker, evidence_parser

P, Q, D = 243, 128, 115
HERE = Path(__file__).resolve().parent
CHECK = Checker(quiet=True)


def need(condition, label):
    if not CHECK.check(label, bool(condition)):
        raise ValueError(label)


def v2(value):
    need(value != 0, "valuation has nonzero input")
    value = abs(value)
    return (value & -value).bit_length() - 1


def original(bits, lift=0, multiplier=3):
    """CRT source followed by independent literal shortcut replay."""
    p = multiplier**5
    d = p - Q
    if multiplier == 3:
        offset, scale, residue_class, coordinate = 172, 36, 107, 1
    elif multiplier == 5:
        offset, scale, residue_class, coordinate = 564, 300, 881, 3
    else:
        raise ValueError("undeclared multiplier")
    modulus = Q ** len(bits)
    residue = d * sum(
        s * Q**i * pow(p, -i - 1, modulus) for i, s in enumerate(bits)
    ) % modulus
    y0 = residue + modulus * (
        (residue_class - residue) * pow(modulus, -1, d) % d
    ) + lift * d * modulus
    numerator = scale * y0 - offset
    need(numerator % d == 0 and y0 > 1, "positive original coordinate")
    z0 = numerator // d
    need((z0 - 1) % coordinate == 0, "original x integrality")
    x = (z0 - 1) // coordinate
    need(x > 0, "positive original shortcut source")
    ys = [y0]
    for s in bits:
        need(s in (0, 1) and ys[-1] % Q == s, "legal macro residue")
        ys.append((p * ys[-1] - d * s) // Q)
        word = (1, 1, 0, 1, 1, 1, 0) if s == 0 else (1, 1, 1, 0, 1, 1, 0)
        for bit in word:
            need(x % 2 == bit, "literal shortcut branch")
            x = (multiplier * x + 1) // 2 if bit else x // 2
        need(d * (coordinate * x + 1) == scale * ys[-1] - offset,
             "literal endpoint retains the original source")
    need(all(y % d == residue_class for y in ys), "original conductor retained")
    return ys, z0


def raw_pair(bits, gamma, shift=0):
    degree = len(gamma) - 1
    need(degree + shift <= len(bits), "full original prefix is available")
    deposits = [0]
    for i, bit in enumerate(bits):
        deposits.append(P * deposits[-1] + (172 - 36 * bit) * Q**i)
    a = sum(c * P ** (i + shift) * Q ** (degree - i)
            for i, c in enumerate(gamma))
    b = sum(c * deposits[i + shift] * Q ** (degree - i)
            for i, c in enumerate(gamma))
    return a, b


def values(gamma, ys):
    return [sum(c * ys[i + shift] for i, c in enumerate(gamma))
            for shift in (0, 1)]


def sourceful_triples():
    rows = []
    for first in (0, 1):
        for last in (0, 1):
            bits = [first, 1 - first, last]
            for lift in (0, 1, 7):
                ys, z0 = original(bits, lift)
                a0 = (ys[0] - bits[0]) // Q
                a1 = (ys[1] - bits[1]) // Q
                gamma = [a1, -a0-a1, a0]
                n0, n1 = values(gamma, ys)
                kick = sum(c * s for c, s in zip(gamma, bits))
                a, b = raw_pair(bits, gamma)
                a_next, b_next = raw_pair(bits, gamma, 1)
                content = gcd(a_next, b_next)
                need(gcd(a0, a1) == 1 and sum(gamma) == 0,
                     "triple is primitive and equal-mass")
                need(n0 == 0 and n1 != 0 and Q*n1 == -D*kick,
                     "sourceful triple escapes immediately")
                need(a == D*(bits[1]-bits[0]) and a*z0+b == 0,
                     "triple source is nonzero and evaluation is zero")
                need(a_next == P*a and a_next*z0+b_next == 36*Q**3*n1//D,
                     "triple shifted complete identity")
                evaluation = (a_next*z0+b_next)//content
                height = max(abs(a_next), abs(b_next))//content
                need(2**v2(evaluation) <= (z0+1)*height, "triple consumer at same shift")
                if bits == [0, 1, 0] and lift == 0:
                    need(ys == [29744512, 56468097, 107201152, 203514687],
                         "displayed triple states")
                    need(gamma == [441157, -673536, 232379],
                         "displayed triple coefficients")
                    need((a, b) == (115, -1070802260),
                         "displayed initial triple pair")
                    need((a_next, b_next, content) == (27945, 137062748484, 27),
                         "displayed shifted triple pair")
                    need(v2(evaluation) == 24 and height == 5076398092,
                         "displayed triple precision and height")
                rows.append({"word": bits, "lift": lift, "gamma": gamma,
                             "first_defect": kick, "next_value": n1})
    return rows


def fixed_witness():
    data = json.loads((HERE / "assets" / "first_carry.json").read_text())
    bits = [int(s) for s in data["word"]]
    gamma = data["gamma"]
    need(len(bits) == len(gamma) == 48 and all(type(c) is int for c in gamma),
         "fixed input has 48 integral coefficients and macros")
    ys, z0 = original(bits)
    need((ys[0], z0) == (int(data["y0"]), int(data["z0"])),
         "fixed source reconstructed by CRT")
    n0, n1 = values(gamma, ys)
    mass = sum(max(c, 0) for c in gamma)
    box = max(map(abs, gamma))
    kick = sum(c*s for c, s in zip(gamma, bits))
    need(sum(gamma) == 0 and mass == 805 and box == 86, "fixed coefficient bounds")
    need((n0, kick, n1) == (0, 256, -230), "fixed first carry")
    a, b = raw_pair(bits, gamma)
    a1, b1 = raw_pair(bits, gamma, 1)
    g0, g1 = gcd(a, b), gcd(a1, b1)
    need(a == -970030584975 and a*z0+b == 0 and g0 == abs(a),
         "full initial pair is the sourceful seed zero line")
    need(a1 == -235717432148925 == P*a and g1 == 9,
         "full shifted source and content")
    need(b1 == 1693249537094211729973122576548313305737679276451948301041236356949626601798154353857034728841044156908,
         "displayed complete shifted constant")
    need(a1*z0+b1 == 36*Q**48*n1//D, "full shifted evaluation from actual states")
    evaluation = (a1*z0+b1)//g1
    height = max(abs(a1), abs(b1))//g1
    need(height == 188138837454912414441458064060923700637519919605772033449026261883291844644239372650781636537893795212,
         "displayed primitive height")
    need(v2(evaluation) == 339 and 2**336 < height < 2**337,
         "exact shifted precision and surplus interval")
    need(2**339 <= (z0+1)*height, "nonzero consumer uses the same shifted row")
    repairs = []
    for i in range(len(bits)-1):
        if bits[i] == bits[i+1]:
            continue
        unit_value = D*(bits[i]-bits[i+1])
        scalar = -n1//unit_value
        need(n1+scalar*unit_value == 0, "integral unit correction")
        repaired = [0] + gamma
        for j, c in enumerate((P, -P-Q, Q)):
            repaired[i+j] += scalar*c
        repair_mass = sum(max(c, 0) for c in repaired)
        ra, rb = raw_pair(bits, repaired)
        need(sum(repaired) == 0 and sum(c*y for c, y in zip(repaired, ys)) == 0,
             "single-unit repair restores zero")
        need(ra == a1 and ra*z0+rb == 0 and gcd(ra, rb) == abs(a1),
             "single-unit repair full source and entire content")
        need(repair_mass >= mass+abs(scalar)*(P+Q)-3*box,
             "single-unit correction respects the proved cost")
        repairs.append({"i": i, "scalar": scalar, "mass": repair_mass,
                        "box": max(map(abs, repaired))})
    need(len(repairs) == 26, "all available local digit changes checked")
    need(min(r["mass"] for r in repairs) == 1416, "minimum over all local repairs")
    need(any(r == {"i": 14, "scalar": -2, "mass": 1416, "box": 658}
             for r in repairs), "displayed minimizing local repair")
    return {"source": data["y0"], "mass": mass, "box": box,
            "raw_shifted": [str(a1), str(b1)], "content": g1,
            "precision": v2(evaluation), "height": str(height), "repairs": repairs}


def finite_bounds_and_boundaries():
    bound = Fraction(D*(comb(268, 127)-1)*Q**141, 127*(P**141-Q**141))
    floor = 8095283448019367955201255018460398806790
    need(floor < bound < floor+1, "finite ternary source bound")
    quinary = Fraction(2997*(comb(132, 127)-1)*128**5,
                       127*(3125**5-128**5))
    need(841 < quinary < 842, "finite quinary source bound")
    blocks = []
    for length in (1, 2, 3, 4, 8, 16):
        alphabet = sum(P**(length-1-j)*Q**j for j in range(length))
        need(D*alphabet == P**length-Q**length, "complete block alphabet")
        blocks.append([Fraction(Q**length, alphabet), Fraction(P**length, alphabet)])
    need(blocks[0] == [Q, P] and blocks[4][0] < 1,
         "stated first-step and eight-step thresholds")
    need(all(a[0] > b[0] and a[1] > b[1] for a, b in zip(blocks, blocks[1:])),
         "both block thresholds decrease")
    for k, expected in ((Q, (0, -D)), (P, (D, 0))):
        a = [17]*k
        b = [79]*k
        a[0] += sum(b)-sum(a)-1
        start_a, start_b = [Q*v+1 for v in a], [Q*v for v in b]
        need(all(y % D == 107 for y in start_a+start_b), "threshold conductor class")
        differences = (sum(start_a)-sum(start_b), P*(sum(a)-sum(b))+k)
        need(differences == expected, "local threshold counterexample")
    bits = [0, 0, 1]
    ys, _ = original(bits)
    gamma = [P, -P-Q, Q]
    need(ys == [44449792, 84385152, 160199937, 304129567],
         "source-null same-orbit fixture states")
    need(values(gamma, ys) == [0, -D] and raw_pair(bits, gamma) == (0, 0),
         "source-null factor collision is not a nonzero primitive pair")
    need(sum(max(c, 0) for c in gamma) == P+Q, "sharp source-factor mass")
    original([0, 1, 0], multiplier=5)
    return {"ternary_bound": str(bound), "quinary_bound": str(quinary),
            "block_thresholds": [[str(v) for v in row] for row in blocks]}


def controls():
    ys, bits = [4], []
    for _ in range(6):
        bit = ys[-1] % 2
        bits.append(bit)
        ys.append((3*ys[-1]-bit)//2)
    gamma = [1, 0, 0, -1, -1, 1]
    need(ys == [4, 6, 9, 13, 19, 28, 42] and values(gamma, ys) == [0, 1],
         "Boolean first carry in the everywhere-defined denominator-two map")
    need(sum(c*s for c, s in zip(gamma, bits)) == -2
         and sum(c*Fraction(3, 2)**i for i, c in enumerate(gamma)) == Fraction(5, 32),
         "Boolean control has nonzero source")
    z, digits = [4], []
    for _ in range(4):
        digit = -P*z[-1] % Q
        digits.append(digit)
        z.append((P*z[-1]+digit)//Q)
    gamma = [2, -3, 1]
    need(values(gamma, z) == [0, -1]
         and sum(c*d for c, d in zip(gamma, digits)) == -Q,
         "full-digit seed-four first escape")
    need(sum(c*Fraction(P, Q)**i for i, c in enumerate(gamma)) == Fraction(-1495, Q**2),
         "full-digit bounded filter has nonzero source")
    deposits = [0, digits[0], P*digits[0]+Q*digits[1]]
    a = sum(c*P**i*Q**(2-i) for i, c in enumerate(gamma))
    b = sum(c*deposits[i]*Q**(2-i) for i, c in enumerate(gamma))
    need(a*4+b == 0 and (abs(a)//gcd(a, b), abs(b)//gcd(a, b)) == (1, 4),
         "full-digit bounded filter seed zero line")
    for seed, period in ((5, 3), (17, 11)):
        x, negative = seed, -seed
        for _ in range(period):
            x = (3*x-1)//2 if x % 2 else x//2
            negative = (3*negative+1)//2 if negative % 2 else negative//2
            need(negative == -x and negative+1 < 0, "signed control transport and failed positivity")
        need(x == seed, "signed positive cycle closes")
    need(1*3+1 == 2**2 and gcd(1, 1) == 1, "non-strict consumer ceiling equality")
    parity_words = []
    for initial_z in (7, 71):
        x = initial_z-1
        word = []
        for _ in range(6):
            bit = x % 2
            word.append(bit)
            x = (3*x+1)//2 if bit else x//2
        parity_words.append(word)
    need(parity_words == [[0, 1, 1, 0, 0, 0]]*2, "parity cylinder does not identify an unrestricted source")
    for m in (1, 2, 4, 8, 16, 32):
        x = 1+4**m
        for _ in range(m):
            need(x % 2 == 1, "positive cycle shadow odd branch")
            x = (3*x+1)//2
            need(x % 2 == 0, "positive cycle shadow even branch")
            x //= 2
        need(x == 1+3**m, "positive cycle shadow endpoint")
    points = [Fraction(1, 2)+Fraction(2*j+1, 4*128) for j in range(128)]
    need(all(Fraction(1, 2) <= point < 1 for point in points)
         and not any(point < Fraction(1, 10**12) for point in points),
         "a local empty interval needs no small global discrepancy")
    return {"denominator_two_states": ys, "full_digit_states": z}


def main():
    parser = evidence_parser(__doc__)
    parser.add_argument("--outdir", type=Path)
    args = parser.parse_args()
    report = {
        "triples": sourceful_triples(),
        "fixed_witness": fixed_witness(),
        "bounds": finite_bounds_and_boundaries(),
        "controls": controls(),
    }
    if args.outdir is not None:
        args.outdir.mkdir(parents=True, exist_ok=True)
        (args.outdir / "integer_defects.json").write_text(json.dumps(report, indent=2)+"\n")
    return CHECK.finish()


if __name__ == "__main__":
    sys.exit(main())
