"""Exact exploration of signed partial-fraction packets on the h=3 tape.

All data are generated from rational affine composition.  No finite table
implies a cofinal fixed-integer result.  Uses standard-library arithmetic.
"""

from fractions import Fraction as F
from functools import reduce
from itertools import product
from math import gcd, lcm, log2, prod
from tools import Checker


CHECKS = 0
CHECKER = Checker(quiet=True)


def ck(condition, message):
    global CHECKS
    CHECKS += 1
    if not CHECKER.check(f"{message} [{CHECKS}]", bool(condition)):
        raise ArithmeticError(message)


def vp(n, p):
    n = abs(n)
    if not n:
        raise ValueError("zero valuation")
    if p == 2:
        return (n & -n).bit_length() - 1
    count = 0
    while n % p == 0:
        count += 1
        n //= p
    return count


def out(n):
    n = abs(n)
    if not n:
        return 0
    return n // (2 ** vp(n, 2) * 3 ** vp(n, 3))


def make(q, multiplier=3, sign=1, gap=1):
    ds = list(range(2, q + 2))
    aa = [multiplier**d for d in ds]
    bb = [2 ** (d + gap) for d in ds]
    hs = [a - b for a, b in zip(aa, bb)]
    cs = [F(sign * (2**gap - 1) * a, h) for a, h in zip(aa, hs)]
    delta = lcm(*map(abs, hs))
    D = 3 * sum(ds)
    K = 3 * sum(d + gap for d in ds)
    slopes = multiplier**D
    lead = (F(delta * slopes), delta * slopes * cs[0])
    signed = [lead]
    packets = []
    monomials = []
    boundaries = []
    kp = dp = 0
    for i, (d, a, b) in enumerate(zip(ds, aa, bb)):
        dp += 3 * d
        tail = 2**kp * multiplier ** (D - dp)
        terms = [
            delta * sign * (2**gap - 1) * tail * a ** (3 - j) * b**j for j in range(3)
        ]
        monomials.append(terms)
        packets.append(sum(terms))
        kp += 3 * (d + gap)
        boundaries.append(delta * 2**kp * multiplier ** (D - dp))
        if i + 1 < q:
            signed.append(
                (0, delta * 2**kp * multiplier ** (D - dp) * (cs[i + 1] - cs[i]))
            )
        else:
            signed.append((0, -delta * 2**K * cs[-1]))
    ck(
        all(F(v).denominator == 1 for row in signed for v in row),
        "integral original rows",
    )
    signed = [tuple(int(v) for v in row) for row in signed]
    direct_a, direct_b = F(1), F(0)
    for a, b in zip(aa, bb):
        for _ in range(3):
            direct_a, direct_b = (
                F(a, b) * direct_a,
                F(a, b) * (direct_b + sign * (2**gap - 1)),
            )
    ck(sum(u for u, v in signed) == delta * 2**K * direct_a, "direct affine slope")
    ck(sum(v for u, v in signed) == delta * 2**K * direct_b, "direct affine intercept")
    ck(sum(packets) == sum(v for u, v in signed), "all-pole sweep preserves intercept")
    return dict(
        q=q,
        ds=ds,
        aa=aa,
        bb=bb,
        hs=hs,
        cs=cs,
        delta=delta,
        D=D,
        K=K,
        signed=signed,
        packets=packets,
        monos=monomials,
        boundaries=boundaries,
        slope=delta * slopes,
    )


def normalize(rows, y):
    content = reduce(gcd, (abs(v) for row in rows for v in row))
    primitive = [(a // content, b // content) for a, b in rows]
    values = [a * y + b for a, b in primitive]
    zero_indices = [i for i, z in enumerate(values) if z == 0]
    evaluated_gcd = reduce(gcd, map(abs, values))
    vals = [z // evaluated_gcd for z in values]
    nonzero = [z for z in vals if z]
    ck(sum(nonzero) > 0, "positive endpoint")
    actual_clock = vp(sum(nonzero), 2) - min(vp(z, 2) for z in nonzero)
    return dict(
        content=content,
        evaluation_gcd=evaluated_gcd,
        values=vals,
        zero_indices=zero_indices,
        outside=prod(out(z) for z in nonzero),
        precision=actual_clock,
        min2=min(vp(z, 2) for z in nonzero),
        height=max(map(abs, nonzero)),
    )


def packet_rows(data, mode="whole", split_tail=0, choices=None):
    vals = data["packets"][:]
    rows = [(data["slope"], 0)]
    if choices is not None:
        for i, t in enumerate(choices):
            flow = t * data["boundaries"][i]
            vals[i] += flow
            vals[i + 1] -= flow
        return rows + [(0, v) for v in vals]
    for i, terms in enumerate(data["monos"]):
        if mode == "raw" or i >= data["q"] - split_tail:
            rows.extend((0, z) for z in terms)
        elif mode == "two":
            rows.extend(((0, terms[0] + terms[1]), (0, terms[2])))
        else:
            rows.append((0, sum(terms)))
    return rows


def finite_y(q):
    """Legal positive exit for q+1 plateaus, initial depth one.

    The seed varies with q.  Exact dyadic valuations are tested at every reset.
    """
    ds = [1] + [d for d in range(2, q + 3) for _ in range(3)]
    power = carry = clock = 0
    for left, right in zip(ds, ds[1:]):
        carry = 3**left * carry + 2**clock
        power += left
        clock += right + 1
    modulus = 2 ** (clock + 1)
    bank = ((2**clock - carry) * pow(3**power, -1, modulus)) % modulus
    y = 3 * bank
    check_realizer(y, q + 1)
    return y


def check_realizer(y, q):
    ck(y > 0 and y % 3 == 0 and y % 2 == 1, "positive initial bank")
    for d in range(2, q + 2):
        for _ in range(3):
            ck(vp(y + 1, 2) == d + 1, "exact next depth")
            y = 3**d * ((y + 1) // 2 ** (d + 1))
    return y


def zero_subsums(values):
    if all(z > 0 for z in values) or all(z < 0 for z in values):
        return []
    found = []
    sums = [0]
    for z in values:
        sums += [s + z for s in sums]
    for mask, s in enumerate(sums):
        if mask and s == 0:
            found.append(mask)
    return found


def greedy(data):
    """Nearest integer signed transfers, without evaluating or changing Y."""
    choices = []
    prior_flow = 0
    for i in range(data["q"] - 1):
        value = data["packets"][i] - prior_flow
        modulus = data["boundaries"][i]
        t = -((2 * value + modulus) // (2 * modulus))
        choices.append(t)
        prior_flow = t * modulus
    return choices


def two_poles(data):
    for i, d in enumerate(data["ds"][:-1]):
        h, hh = data["hs"][i : i + 2]
        ck(hh - 2 * h == 3**d and hh - 3 * h == 2 ** (d + 1), "two reset identities")
        x = F(data["signed"][i + 1][1])
        left3, right3 = x * F(hh, 3**d), -x * F(2 * h, 3**d)
        left2, right2 = x * F(hh, 2 ** (d + 1)), -x * F(3 * h, 2 ** (d + 1))
        ck(left3 + right3 == left2 + right2 == x, "sum preserving two-pole split")
        ck(
            all(z.denominator == 1 for z in (left3, right3, left2, right2)),
            "integer split outputs",
        )
        # The 2-power-denominator split assigns the fixed-point coefficients.
        # The 3-power-denominator split moves one smooth boundary monomial.
        ck(left3 - left2 == data["boundaries"][i], "smooth left transfer")
        ck(right3 - right2 == -data["boundaries"][i], "smooth right transfer")


def barycentric():
    reports = []
    for r in range(1, 9):
        Js = [3**k - 2**k for k in range(1, r + 1)]
        weights = [
            F(
                (-1) ** j * 2 ** (j * (j + 1) // 2) * 3 ** ((r - j) * (r - j + 1) // 2),
                prod(Js[:j]) * prod(Js[: r - j]),
            )
            for j in range(r + 1)
        ]
        ck(sum(weights) == 1, "barycentric mass")
        for d in range(2, 7):
            x = F(2 ** (d + 1), 3**d)
            cs = [1 / (1 - x * F(2, 3) ** j) for j in range(r + 1)]
            ck(
                sum(a * c for a, c in zip(weights, cs)) == prod(cs),
                "barycentric partial fractions",
            )
        clear = lcm(*(w.denominator for w in weights))
        ck(clear == prod(Js), "complete barycentric denominator")
        integers = [int(clear * w) for w in weights]
        content = gcd(clear, *integers)
        ck(content == 1, "barycentric full content")
        for j, v in enumerate(integers):
            gaussian = F(prod(Js), prod(Js[:j]) * prod(Js[: r - j]))
            ck(gaussian.denominator == 1, "integer homogeneous Gaussian coefficient")
            ck(out(v) == gaussian, "exact barycentric coefficient outside part")
        reports.append(
            dict(
                order=r,
                weights=list(map(str, weights)),
                denominator=clear,
                coefficient_outside=prod(out(v) for v in [clear, *integers]),
            )
        )
    return reports


def controls():
    for a, c, g in ((3, -1, 1), (5, 1, 1), (5, 1, 3)):
        for q in range(1, 6):
            data = make(q, a, c, g)
            for d in data["ds"][:-1]:
                h = a**d - 2 ** (d + g)
                hh = a ** (d + 1) - 2 ** (d + 1 + g)
                ck(hh - 2 * h == (a - 2) * a**d, "transported first pole identity")
                ck(
                    hh - a * h == (a - 2) * 2 ** (d + g),
                    "transported second pole identity",
                )
    for a, c, d, g, x in ((3, 1, 1, 1, 1), (3, -1, 2, 1, 5), (5, 1, 2, 3, 1)):
        bank = 1
        ck(((2**d * bank - c) % (a - 2)) == 0, "actual-state integrality filter")
        yy = a**d * bank
        for length in (1, 2, 3, 6):
            slope = F(a**d, 2 ** (d + g))
            offset = F(c * (2**g - 1) * a**d, a**d - 2 ** (d + g))
            direct = F(yy)
            for _ in range(length):
                direct = slope * (direct + c * (2**g - 1))
            ck(
                direct == yy and yy + offset == 0,
                "bounded cycle and zero leading factor",
            )
        actual = x
        for _ in range(d + g):
            actual = (a * actual + c) // 2 if actual % 2 else actual // 2
        ck(actual == x, "actual shortcut cycle")
    # Seed s is the orbit seed here, not the exit coordinate Y above.
    word = list(map(int, "111010010001010"))
    anchor_data = ((0, 3), (4, 1), (7, 1), (11, 1))
    p, carry = 1, 0
    affines = {}
    actual = 7
    for t, bit in enumerate(word):
        ck(actual % 2 == bit, "seed-seven exact parity")
        if (t, 1) in anchor_data or (t, 3) in anchor_data:
            d = dict(anchor_data)[t]
            affines[t] = (F(p, 2 ** (t + d)), F(carry + 2**t, 2 ** (t + d)))
        if bit:
            p *= 3
            carry = 3 * carry + 2**t
        actual = (3 * actual + 1) // 2 if bit else actual // 2
    u = (629, -963, 295, 195)
    tolls = (1, 3, 7, 1)
    ck(sum(v * a for v, a in zip(u, tolls)) == 0, "seed-seven carry kernel")
    A = sum(v * 3 ** (d - 1) * affines[t][0] for v, (t, d) in zip(u, anchor_data))
    B = sum(v * 3 ** (d - 1) * affines[t][1] for v, (t, d) in zip(u, anchor_data))
    ck((A, B) == (F(9, 4096), F(-63, 4096)), "seed-seven affine root")
    ck(A * 7 + B == 0, "seed-seven root retained")
    ck((4 - abs(B)) / abs(A) > 7, "root omission would give a false lower bound")


def run():
    records = []
    fixeds = [3, 93, finite_y(2)]
    ck(fixeds[-1] == 234012487671, "named fixed realizer witness")
    for q in [*range(2, 17), 24, 32, 64]:
        data = make(q)
        two_poles(data)
        legal = finite_y(q)
        for label, y in [("fixed", z) for z in fixeds] + [("finite", legal)]:
            for mode, tail in [
                ("whole", 0),
                ("two", 0),
                ("raw", 0),
                ("tail", max(1, 3 * q // 8)),
            ]:
                rows = packet_rows(data, mode, tail)
                ck(
                    tuple(map(sum, zip(*rows)))
                    == tuple(map(sum, zip(*data["signed"]))),
                    "polynomial total preserved",
                )
                result = normalize(rows, y)
                ck(
                    result["content"] == data["delta"] * 3 ** (q + 1),
                    "complete polynomial content",
                )
                ck(result["evaluation_gcd"] == 1, "complete evaluation gcd")
                ck(
                    not result["zero_indices"] and all(z > 0 for z in result["values"]),
                    "no zero coordinate or nonempty zero subsum",
                )
                if mode == "whole":
                    expected = out(y) * prod(
                        a * a + a * b + b * b for a, b in zip(data["aa"], data["bb"])
                    )
                elif mode == "two":
                    expected = out(y) * prod(
                        a + b for a, b in zip(data["aa"], data["bb"])
                    )
                elif mode == "raw":
                    expected = out(y)
                else:
                    m = q - tail
                    expected = out(y) * prod(
                        a * a + a * b + b * b
                        for a, b in zip(data["aa"][:m], data["bb"][:m])
                    )
                ck(result["outside"] == expected, "exact outside product")
                if label == "finite":
                    ck(result["precision"] == data["K"], "full legal dyadic clock")
                    ck(
                        sum(result["values"])
                        == 2 ** data["K"] * check_realizer(y, q) // 3 ** (q + 1),
                        "primitive actual endpoint",
                    )
                elif y == fixeds[-1]:
                    ck(
                        result["precision"] == ({2: 21, 3: 36}.get(q, 41)),
                        "one fixed witness cannot borrow increasing finite clocks",
                    )
                records.append(
                    dict(
                        q=q,
                        seed_kind=label,
                        Y=str(y),
                        mode=mode,
                        tail=tail,
                        terms=len(rows),
                        K=data["K"],
                        precision=result["precision"],
                        outside=str(result["outside"]),
                        outside_bits=log2(result["outside"]),
                        height_bits=log2(result["height"]),
                        polynomial_content=str(result["content"]),
                        evaluation_gcd=result["evaluation_gcd"],
                    )
                )
        if q <= 8:
            for choice in product((0, 1), repeat=q - 1):
                rows = packet_rows(data, choices=choice)
                ck(
                    sum(b for a, b in rows) == sum(data["packets"]),
                    "binary sweep total",
                )
                for y in (3, legal):
                    result = normalize(rows, y)
                    ck(
                        result["content"] == data["delta"] * 3 ** (q + 1),
                        "binary full coefficient content",
                    )
                    correction_cost = prod(
                        out(v // result["content"]) for _, v in rows[1:]
                    )
                    spread = q * (q + 3) - sum(choice)
                    ck(
                        3**spread <= correction_cost <= 9**q * 3**spread,
                        "binary exact valuation-spread bounds",
                    )
                    ck(
                        result["outside"] * result["evaluation_gcd"] ** (q + 1)
                        == correction_cost * out(y),
                        "binary exact evaluated outside product",
                    )
                    ck(all(z > 0 for z in result["values"]), "binary sweep positive")
                    ck(
                        out(y) % out(result["evaluation_gcd"]) == 0,
                        "fixed original seed gcd fence",
                    )
                    if y == legal:
                        ck(
                            result["precision"] == data["K"],
                            "binary sweep full precision",
                        )
        if q > 16:
            continue
        choice = greedy(data)
        rows = packet_rows(data, choices=choice)
        for label, y in (("fixed", 3), ("finite", legal)):
            result = normalize(rows, y)
            ck(
                result["content"] == data["delta"] * 3 ** (q + 1),
                "integer transfer coefficient content",
            )
            ck(
                out(y) % out(result["evaluation_gcd"]) == 0,
                "integer transfer evaluated gcd fence",
            )
            zeros = zero_subsums(result["values"])
            ck(not zeros, "tested signed transfers have no nonempty zero subsum")
            records.append(
                dict(
                    q=q,
                    seed_kind=label,
                    Y=str(y),
                    mode="greedy",
                    terms=len(rows),
                    K=data["K"],
                    precision=result["precision"],
                    outside=str(result["outside"]),
                    outside_bits=log2(result["outside"]),
                    height_bits=log2(result["height"]),
                    max_transfer_bits=max(abs(t).bit_length() for t in choice),
                    polynomial_content=str(result["content"]),
                    evaluation_gcd=str(result["evaluation_gcd"]),
                    zero_indices=result["zero_indices"],
                    zero_subsum_masks=zeros,
                )
            )
    return fixeds, records
