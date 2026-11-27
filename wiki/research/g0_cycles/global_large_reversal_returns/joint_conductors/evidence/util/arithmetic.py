"""Exact checks for L2073--L2075 and their controls. No universal exclusion is certified."""

from fractions import Fraction as F
from itertools import product
from math import gcd
import json
import random
from word import pair
from phases import phases


def valuation(n):
    if not n != 0:
        raise AssertionError("Failed obligation: n != 0")
    return (n & -n).bit_length() - 1


def ordinary_control(multiplier, forcing, start):
    x = start
    word = []
    states = []
    while x not in states:
        states.append(x)
        value = multiplier * x + forcing
        e = valuation(value)
        x = value >> e
        word.append(e)
    if not x == start:
        raise AssertionError("Failed obligation: x == start")
    rho, Q = (0, 1)
    for e in word:
        rho = multiplier * rho + Q
        Q <<= e
    D = Q - multiplier ** len(word)
    if not F(forcing * rho, D) == start:
        raise AssertionError("Failed obligation: F(forcing * rho, D) == start")
    print(
        json.dumps(
            dict(
                kind="control",
                multiplier=multiplier,
                forcing=forcing,
                start=start,
                word=word,
                D=D,
            )
        )
    )


def local():
    X, Y, B = (213, 35, 8)
    U, S = (X - B * Y, X + B * Y)
    if not (U, S) == (-67, 493):
        raise AssertionError("Failed obligation: (U,S) == (-67,493)")
    if not (valuation(3 * X + 1), valuation(3 * Y + 1)) == (7, 1):
        raise AssertionError(
            "Failed obligation: (valuation(3*X+1),valuation(3*Y+1)) == (7,1)"
        )
    XX, YY = ((3 * Y + 1) // 2, (3 * X + 1) // 128)
    if not (XX, YY) == (53, 5):
        raise AssertionError("Failed obligation: (XX,YY) == (53,5)")
    v, vv = (F(U, 7), F(XX - B * YY, 7))
    if not YY == F(3, 16) * Y + F(3, 16) * v + vv / B:
        raise AssertionError("Failed obligation: YY == F(3,16)*Y+F(3,16)*v+vv/B")
    if not vv == F(13, 7):
        raise AssertionError("Failed obligation: vv == F(13,7)")
    print("local (213,35) -> (5,53), oriented (53,5): exact")


def minimum_witness():
    f = [2] + [1] * 8 + [4, 4] + [1] * 5 + [4]
    R = {9, 10, 16}
    B, H = (8, 3)
    q, d, rows = phases(f, R, H)
    if not (q, d) == (1015513, 263357891):
        raise AssertionError("Failed obligation: (q,d)==(1015513,263357891)")
    outputs = [(r + 1) % len(f) for r in R]
    m = min(outputs, key=lambda i: rows[i]["Y"])
    if not (m == 11 and rows[m]["v"] < 0):
        raise AssertionError("Failed obligation: m == 11 and rows[m]['v']<0")
    if not min(range(len(rows)), key=lambda i: rows[i]["Y"]) == 11:
        raise AssertionError(
            "Failed obligation: min(range(len(rows)),key=lambda i:rows[i]['Y'])==11"
        )
    if not all((not 0 < 3 * rows[i]["v"] < 1 for i in outputs)):
        raise AssertionError(
            "Failed obligation: all(not (0<3*rows[i]['v']<1) for i in outputs)"
        )
    if not min((r["Y"] for r in rows)) > 30:
        raise AssertionError("Failed obligation: min(r['Y'] for r in rows)>30")
    if not all((r["X"] > r["Y"] for r in rows)):
        raise AssertionError("Failed obligation: all(r['X']>r['Y'] for r in rows)")
    actual = []
    word = []
    h = H
    for _half in range(2):
        for i, e in enumerate(f):
            actual.append(rows[i]["X"] if h > 0 else rows[i]["Y"])
            word.append(e + (h if i in R else 0))
            if i in R:
                h = -h
    if not (h == H and min(word) > 0):
        raise AssertionError("Failed obligation: h == H and min(word)>0")
    if not len(set(actual)) == 34:
        raise AssertionError("Failed obligation: len(set(actual)) == 34")
    forcing = q * d
    integers = [x * forcing for x in actual]
    if not all((x.denominator == 1 and x.numerator % 2 for x in integers)):
        raise AssertionError(
            "Failed obligation: all(x.denominator==1 and x.numerator%2 for x in integers)"
        )
    for i, (x, e) in enumerate(zip(integers, word)):
        value = 3 * x.numerator + forcing
        if not valuation(value) == e:
            raise AssertionError("Failed obligation: valuation(value)==e")
        if not F(value, 1 << e) == integers[(i + 1) % len(integers)]:
            raise AssertionError(
                "Failed obligation: F(value,1<<e)==integers[(i+1)%len(integers)]"
            )
    seed = 5
    if not 0 < 3 * rows[seed]["v"] < 1:
        raise AssertionError("Failed obligation: 0<3*rows[seed]['v']<1")
    if not [i for i in range(len(rows)) if 0 < 3 * rows[i]["v"] < 1] == [seed]:
        raise AssertionError(
            "Failed obligation: [i for i in range(len(rows)) if 0<3*rows[i]['v']<1]==[seed]"
        )
    ff = f[seed:] + f[:seed]
    RR = {(r - seed) % len(f) for r in R}
    _, _, D, M, rho, signed = pair(ff, RR)
    Q = 1 << sum(ff)
    P = 3 ** len(ff)
    mu = F(P, Q)
    theta = F(rho, Q)
    eta = F(signed, Q)
    toll = (theta - eta) / 2
    y = rows[seed]["Y"]
    v = rows[seed]["v"]
    if not (mu > F(1, 2) and toll > 0):
        raise AssertionError("Failed obligation: mu>F(1,2) and toll>0")
    if not eta == (1 + mu) * v:
        raise AssertionError("Failed obligation: eta==(1+mu)*v")
    if not (1 - mu) * y == (mu + F(1, B)) * v + F(B + 1, B) * toll:
        raise AssertionError("Failed obligation: (1-mu)*y==(mu+F(1,B))*v+F(B+1,B)*toll")
    if not (mu + F(1, B)) * v < (1 - mu) * y:
        raise AssertionError("Failed obligation: (mu+F(1,B))*v < (1-mu)*y")
    if not F(B + 1, B) * toll > 1 - mu:
        raise AssertionError("Failed obligation: F(B+1,B)*toll > (1-mu)")
    print(
        json.dumps(
            dict(
                kind="minimum_witness",
                f=f,
                R=sorted(R),
                H=H,
                q=q,
                d=d,
                minimum_index=m,
                minimum=str(rows[m]["Y"]),
                minimum_v=str(rows[m]["v"]),
                seed_index=seed,
                seed_v=str(v),
                seed_Y=str(y),
                mu=str(mu),
                toll=str(toll),
                normalized_ordinary_word=word,
                integer_control_forcing=forcing,
            )
        )
    )


def family():
    count = 0
    for L in range(3, 11):
        base = [1, L]
        Q = 1 << L + 1
        P = 9
        rho = 5
        bound = F(Q * Q - P * P, rho)
        if not bound >= 1 << 2 * L - 2:
            raise AssertionError("Failed obligation: bound>=(1<<(2*L-2))")
        for m in range(1, 10):
            for bits in product((0, 1), repeat=m):
                if sum(bits) % 2 != 1:
                    continue
                R = {2 * j + 1 for j, b in enumerate(bits) if b}
                f = base * m
                q, d, rows = phases(f, R, 1)
                if not q * d >= bound:
                    raise AssertionError("Failed obligation: q*d>=bound")
                coeff = []
                sigma = F(rho, Q - P)
                if not sigma.denominator == q:
                    raise AssertionError("Failed obligation: sigma.denominator==q")
                s = sigma.numerator
                for j in range(m):
                    row = rows[2 * j]
                    A = q * d * (row["x"] + row["v"]) / 2
                    if not (A.denominator == 1 and A.numerator % Q == 0):
                        raise AssertionError(
                            "Failed obligation: A.denominator==1 and A.numerator%Q==0"
                        )
                    coeff.append(A.numerator // Q)
                    if not coeff[-1] > 0:
                        raise AssertionError("Failed obligation: coeff[-1]>0")
                for j, b in enumerate(bits):
                    if b:
                        if not d * s == P * coeff[j] + Q * coeff[(j + 1) % m]:
                            raise AssertionError(
                                "Failed obligation: d*s==P*coeff[j]+Q*coeff[(j+1)%m]"
                            )
                count += 1
    print(
        json.dumps(
            dict(
                kind="repeated_base_family",
                checked=count,
                L_range=[3, 10],
                repetitions=[1, 9],
                all_odd_patterns=True,
            )
        )
    )


def real_floor_counterexample():
    q, d, rows = phases([1, 3], {1}, 1)
    row = rows[0]
    if not (q, d) == (7, 5):
        raise AssertionError("Failed obligation: (q,d)==(7,5)")
    if not row["x"] * abs(row["v"]) == F(1, 7) > F(1, 16):
        raise AssertionError(
            "Failed obligation: row['x']*abs(row['v'])==F(1,7)>F(1,16)"
        )
    if not q * d == 35 >= 16:
        raise AssertionError("Failed obligation: q*d==35>=16")
    print("M3 real floor fails at f=(1,3), R={1}: xbar*abs(v)=1/7 > 1/16; G=35")


def normalization_counterexample():
    q, d, rows = phases([2], {0}, 1)
    Gden = q * d
    Gheight = gcd(4 - 3, 2 + 1) * gcd(4 + 3, 2 - 1)
    zeta = (rows[0]["x"] + rows[0]["v"]) / 2
    if not (Gden == 7 and Gheight == 1):
        raise AssertionError("Failed obligation: Gden==7 and Gheight==1")
    if not Gden * zeta / 4 == 1:
        raise AssertionError("Failed obligation: Gden*zeta/4==1")
    if not Gheight * zeta / 4 == F(1, 7):
        raise AssertionError("Failed obligation: Gheight*zeta/4==F(1,7)")
    if not (rows[0]["X"], rows[0]["Y"]) == (F(11, 7), F(5, 7)):
        raise AssertionError(
            "Failed obligation: (rows[0]['X'],rows[0]['Y'])==(F(11,7),F(5,7))"
        )
    print("normalizations: G_den=7 core=1; G_height=1 core=1/7; ordinary Y=5/7")


def normalization_random():
    rng = random.Random(245)
    checked = 0
    for _ in range(500):
        t = rng.randint(1, 18)
        H = rng.randint(1, 5)
        k = rng.choice([j for j in (1, 3, 5, 7) if j <= t])
        R = set(rng.sample(range(t), k))
        f = [rng.randint(1, 3) for _ in range(t)]
        for i in R:
            f[i] = rng.randint(H + 1, H + 4)
        if 1 << sum(f) <= 3**t:
            continue
        q, d, rows = phases(f, R, H)
        D = (1 << sum(f)) - 3**t
        M = (1 << sum(f)) + 3**t
        B = 1 << H
        Gden = q * d
        Gheight = gcd(D, B + 1) * gcd(M, B - 1)
        delta = Gden // gcd(Gden, Gheight)
        if not delta == q // gcd(q, B + 1) * (d // gcd(d, B - 1)):
            raise AssertionError(
                "Failed obligation: delta==(q//gcd(q,B+1))*(d//gcd(d,B-1))"
            )
        if not all((r["X"].denominator == delta == r["Y"].denominator for r in rows)):
            raise AssertionError(
                "Failed obligation: all(r['X'].denominator==delta==r['Y'].denominator for r in rows)"
            )
        outs = sorted(((i + 1) % t for i in R))
        for j, start in enumerate(outs):
            end = outs[(j + 1) % k]
            length = (end - start) % t or t
            A = sum((f[(start + i) % t] for i in range(length)))
            zeta = (rows[start]["x"] + rows[start]["v"]) / 2
            core = Gden * zeta / (1 << A)
            if not (core.denominator == 1 and core.numerator % 2 == 1 and (core > 0)):
                raise AssertionError(
                    "Failed obligation: core.denominator==1 and core.numerator%2==1 and core>0"
                )
            if not gcd(core.numerator, Gden) == 1:
                raise AssertionError("Failed obligation: gcd(core.numerator,Gden)==1")
            scaled = F(Gheight, Gden) * core
            if not scaled.denominator == delta:
                raise AssertionError("Failed obligation: scaled.denominator==delta")
        checked += 1
    print(json.dumps(dict(kind="normalization_random", checked=checked)))


def unequal_slot_bound():
    lengths = (4, 5, 6)
    f = []
    R = set()
    outs = []
    PP = []
    QQ = []
    for n in lengths:
        outs.append(len(f))
        f.extend([1] * (n - 1) + [4])
        R.add(len(f) - 1)
        PP.append(3**n)
        QQ.append(1 << n + 3)
    q, d, rows = phases(f, R, 3)
    cores = []
    for j, start in enumerate(outs):
        core = q * d * (rows[start]["x"] + rows[start]["v"]) / (2 * QQ[j])
        if not (core.denominator == 1 and core > 0):
            raise AssertionError("Failed obligation: core.denominator==1 and core>0")
        cores.append(core.numerator)
    bounds = []
    for j in range(3):
        nxt = (j + 1) % 3
        s = q * rows[outs[nxt]]["x"]
        if not d * s == PP[j] * cores[j] + QQ[nxt] * cores[nxt]:
            raise AssertionError(
                "Failed obligation: d*s==PP[j]*cores[j]+QQ[nxt]*cores[nxt]"
            )
        bounds.append(F(PP[j] + QQ[nxt], 1) / rows[outs[nxt]]["x"])
    if not max(bounds) < 64 < q * d:
        raise AssertionError("Failed obligation: max(bounds)<64<q*d")
    print(
        json.dumps(
            dict(
                kind="unequal_slot_floor",
                lengths=lengths,
                f=f,
                R=sorted(R),
                q=q,
                d=d,
                bounds=list(map(str, bounds)),
                threshold=64,
            )
        )
    )


def multiplier_five_product():
    Q, P, rho = (32, 25, 7)
    xbar = F(rho, Q - P)
    v = F(rho, Q + P)
    if not (xbar == 1 and v == F(7, 57)):
        raise AssertionError("Failed obligation: xbar==1 and v==F(7,57)")
    if not xbar.denominator * v.denominator == 57 < 64:
        raise AssertionError("Failed obligation: xbar.denominator*v.denominator==57<64")
    if (32 * pow(25, -1, 57)) % 57 != 56:
        raise AssertionError("Multiplier-five projective period is not one")
    if (5 * 7 - 57) // 2 != -11 or -(5 * -11 - 57) // 16 != 7:
        raise AssertionError("Multiplier-five signed calibration does not close")
    states = [281, 731, 29, 101]
    word = [1, 7, 1, 1]
    for i, (x, e) in enumerate(zip(states, word)):
        value = 5 * x + 57
        if not (valuation(value) == e and value // (1 << e) == states[(i + 1) % 4]):
            raise AssertionError(
                "Failed obligation: valuation(value)==e and value//(1<<e)==states[(i+1)%4]"
            )
    print(
        "Multiplier-five product bound fails: f=(1,4), R={1}, qd=57<64; literal forcing-57 control retained."
    )


if __name__ == "__main__":
    local()
    minimum_witness()
    family()
    real_floor_counterexample()
    normalization_counterexample()
    normalization_random()
    unequal_slot_bound()
    multiplier_five_product()
    for M, d, x in [
        (3, -1, 5),
        (3, -1, 17),
        (5, 1, 13),
        (5, 1, 17),
        (3, 1, -1),
        (3, 1, -5),
        (3, 1, -17),
    ]:
        ordinary_control(M, d, x)
    print("All exact author checks passed. The unit-source supplier remains open.")
