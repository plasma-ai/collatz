"""First tests of proposed structural repairs, not a coverage census."""

from fractions import Fraction as F
from math import gcd
import json
from graph import graph_full, scalar_cycles
from word import pair
import random


def edges(q, s, f, d, L):
    vertices = set()
    for i, e in enumerate(f):
        limit = (d * s[i] - 1) // q
        modulus = 1 << e + 1
        residue = (d + (1 << e)) * pow(3, -1, modulus) % modulus
        first = -limit + (residue + limit) % modulus
        for r in range(first, limit + 1, modulus):
            if gcd(r, d) == 1:
                vertices.add((i, r))
    edge = {}
    incoming = {}
    for i, r in vertices:
        y = (3 * r - d) // (1 << f[i])
        ni = (i + 1) % len(f)
        for z, parity in [(y, 0), (-y, 1)]:
            if parity and f[i] < L:
                continue
            if (ni, z) in vertices:
                if not (i, r) not in edge:
                    raise AssertionError("Failed obligation: (i,r) not in edge")
                edge[i, r] = ((ni, z), parity)
                if not (ni, z) not in incoming:
                    raise AssertionError("Failed obligation: (ni,z) not in incoming")
                incoming[ni, z] = (i, r)
    return (vertices, edge)


def named_controls():
    for d, sequence, parity in [
        (25, [7, -1], 1),
        (337, [-121, 175, 47, -49], 1),
        (337, [7, 79, -25, 103], 1),
    ]:
        _, following = edges(1, [1], [2], d, 2)
        signs = []
        for j, r in enumerate(sequence):
            target, reversal = following[0, r]
            if target != (0, sequence[(j + 1) % len(sequence)]):
                raise AssertionError("Named signed cycle fails its literal transition")
            signs.append(reversal)
        if sum(signs) % 2 != parity:
            raise AssertionError("Named cycle has wrong reversal parity")
    _, following = edges(1, [1], [2], 337, 2)
    if following[0, 7][0][1] != 79 or following[0, 47][0][1] != -49:
        raise AssertionError("Named closed-cycle distance expansion failed")
    if abs(79 - -49) <= abs(7 - 47):
        raise AssertionError("Named map does not expand distance")
    # The only intervening nonseed is -25.
    if following[0, 79][0][1] != -25 or following[0, -25][0][1] != 103:
        raise AssertionError("Named seed-return cycle failed")
    if following[0, 103][0][1] != 7:
        raise AssertionError("Named seed-return cycle does not close")
    if not all(0 < 3 * r < 337 for r in [7, 79, 103]):
        raise AssertionError("Named return vertices are not small seeds")


def local_tests():
    found = {}
    for d in range(1, 1002, 2):
        if d % 3 == 0:
            continue
        q, s, f, L = (1, [1], [2], 2)
        vv, ee = edges(q, s, f, d, L)
        result = graph_full(q, s, f, d, L, 100000)
        if len(result["odd"]) > 1 and "many_odd" not in found:
            found["many_odd"] = dict(q=q, s=s, f=f, d=d, L=L, cycles=result["odd"])
        for cyc in result["odd"]:
            if len(cyc) > len(f) and "multi_period" not in found:
                found["multi_period"] = dict(q=q, s=s, f=f, d=d, L=L, cycle=cyc)
        for i in range(len(f)):
            es = sorted(((r, ee[i, r][0][1], ee[i, r][1]) for j, r in ee if i == j))
            for (r1, y1, p1), (r2, y2, p2) in zip(es, es[1:]):
                if 4 * abs(y2 - y1) > 3 * abs(r2 - r1) and "not_lipschitz" not in found:
                    found["not_lipschitz"] = dict(
                        q=q,
                        s=s,
                        f=f,
                        d=d,
                        L=L,
                        edge1=[r1, y1, p1],
                        edge2=[r2, y2, p2],
                        ratio=str(F(abs(y2 - y1), abs(r2 - r1))),
                    )
        if len(found) == 3:
            break
    print(json.dumps(found), flush=True)


def projective_order(ratio, d):
    if d == 1:
        return (1, 1)
    z = ratio
    for n in range(1, 2 * d + 1):
        if z in (1, d - 1):
            return (n, 1 if z == 1 else -1)
        z = z * ratio % d
    raise AssertionError("order not found")


def residue_tests():
    checked = 0
    for q, s, f in scalar_cycles(101, 101):
        for d in range(5, 502, 2):
            if d % 3 == 0 or gcd(q, d) > 1:
                continue
            rr = graph_full(q, s, f, d, 2, 20000)
            if rr is None:
                continue
            ratio = pow(2, sum(f), d) * pow(pow(3, len(f), d), -1, d) % d
            n, sgn = projective_order(ratio, d)
            projected = set()
            for cyc in rr["odd"]:
                checked += 1
                m = len(cyc) // len(f)
                if not m % n == 0:
                    raise AssertionError("Failed obligation: m%n==0")
                for i, r in cyc:
                    key = (i, min(r % d, -r % d))
                    if not key not in projected:
                        raise AssertionError("Failed obligation: key not in projected")
                    projected.add(key)
                if m != n or sgn != -1:
                    print(
                        json.dumps(
                            dict(
                                kind="projective_lift",
                                q=q,
                                s=s,
                                f=f,
                                d=d,
                                L=2,
                                projective_order=n,
                                projective_sign=sgn,
                                scalar_periods=m,
                                cycle=cyc,
                                checked=checked,
                            )
                        ),
                        flush=True,
                    )
                    raise AssertionError("Projective period or sign failed")
    if checked != 60:
        raise AssertionError("Expected 60 small odd-cycle projection tests")
    print(
        json.dumps(dict(kind="projective_lift_not_found", checked=checked)), flush=True
    )


def period_checks():
    rng = random.Random(32719)
    checked = 0
    for trial in range(2000):
        base = [rng.randint(1, 5) for _ in range(rng.randint(1, 8))]
        if 1 << sum(base) <= 3 ** len(base):
            continue
        m = rng.randint(1, 21)
        f = base * m
        eligible = [i for i, e in enumerate(f) if e >= 2]
        if not eligible:
            continue
        k = rng.choice(range(1, len(eligible) + 1, 2))
        R = set(rng.sample(eligible, k))
        q, d, D, M, rho, rr = pair(f, R)
        r = rr // gcd(M, rr)
        vals = []
        signs = []
        for i, e in enumerate(f):
            vals.append(r)
            sgn = -1 if i in R else 1
            signs.append(sgn)
            numerator = 3 * r - d
            if not numerator % (1 << e + 1) == 1 << e:
                raise AssertionError("Failed obligation: numerator%(1<<(e+1))==1<<e")
            r = sgn * numerator // (1 << e)
        if not (r == vals[0] and d > 1):
            raise AssertionError("Failed obligation: r==vals[0] and d>1")
        ell = next(
            (
                j
                for j in range(1, len(f) + 1)
                if len(f) % j == 0 and f == f[:j] * (len(f) // j)
            )
        )
        period = next(
            (
                j
                for j in range(ell, len(f) + 1, ell)
                if len(f) % j == 0 and vals == vals[:j] * (len(f) // j)
            )
        )
        cyc_m = period // ell
        tau = pow(2, sum(f[:ell]), d) * pow(pow(3, ell, d), -1, d) % d
        divisors = [j for j in range(1, len(f) // ell + 1) if len(f) // ell % j == 0]
        order = next((j for j in divisors if pow(tau, j, d) in (1, d - 1)))
        if not (order == cyc_m and pow(tau, order, d) == d - 1):
            raise AssertionError(
                "Failed obligation: order==cyc_m and pow(tau,order,d)==d-1"
            )
        shift = order * ell
        for i in range(len(f)):
            j = (i + shift) % len(f)
            if (vals[i] - vals[j]) % d == 0:
                sigma = 1
            else:
                if not (vals[i] + vals[j]) % d == 0:
                    raise AssertionError("Failed obligation: (vals[i]+vals[j])%d==0")
                sigma = -1
            z = (vals[i] - sigma * vals[j]) // (2 * d)
            if not (z == 0 and sigma == 1):
                raise AssertionError("Failed obligation: z==0 and sigma==1")
        checked += 1
    if checked != 1897:
        raise AssertionError("Expected 1897 generated projective period tests")
    print(
        json.dumps(dict(kind="projective_period_checks", checked=checked)), flush=True
    )


def parameter_checks():
    for m in range(1, 41):
        d = 4**m + 3**m
        seq = [2 * 3**i * 4 ** (m - i) - d for i in range(m)]
        if not all((r % 2 and abs(r) < d and (gcd(r, d) == 1) for r in seq)):
            raise AssertionError(
                "Failed obligation: all(r%2 and abs(r)<d and gcd(r,d)==1 for r in seq)"
            )
        for i, r in enumerate(seq):
            u = 3 * r - d
            if not u % 8 == 4:
                raise AssertionError("Failed obligation: u%8==4")
            if not (-1 if i == m - 1 else 1) * (u // 4) == seq[(i + 1) % m]:
                raise AssertionError(
                    "Failed obligation: (-1 if i==m-1 else 1)*(u//4)==seq[(i+1)%m]"
                )
        ratio = 4 * pow(3, -1, d) % d
        if not pow(ratio, m, d) == d - 1:
            raise AssertionError("Failed obligation: pow(ratio,m,d)==d-1")
        if not all((pow(ratio, j, d) not in (1, d - 1) for j in range(1, m))):
            raise AssertionError(
                "Failed obligation: all(pow(ratio,j,d) not in (1,d-1) for j in range(1,m))"
            )
    nc = 0
    for j in range(50):
        d = 17 + 24 * j
        if d % 7 == 0:
            continue
        r = (d + 4) // 3
        vv, ee = edges(1, [1], [2], d, 2)
        if not ee[0, r] == ((0, -1), 1):
            raise AssertionError("Failed obligation: ee[0,r]==((0,-1),1)")
        if not ee[0, r + 8] == ((0, 7), 0):
            raise AssertionError("Failed obligation: ee[0,r+8]==((0,7),0)")
        if not abs(7 - -1) == abs(r + 8 - r) > F(3, 4) * 8:
            raise AssertionError(
                "Failed obligation: abs(7-(-1))==abs((r+8)-r)>F(3,4)*8"
            )
        nc += 1
    print(
        json.dumps(dict(kind="parameter_families", periods=40, non_lipschitz=nc)),
        flush=True,
    )


def changing_word_checks():
    for n in range(51):
        f = [2, 1] + [1, 3] * n + [1, 3, 3]
        R = {2 * n + 3}
        q, d, D, M, rho, rr = pair(f, R)
        expected_D = 1024 * 16**n - 243 * 9**n
        expected_rho = (2816 * 16**n + 243 * 9**n) // 7
        if not (D == q == expected_D and rho == expected_rho and (d == 7)):
            raise AssertionError(
                "Failed obligation: D==q==expected_D and rho==expected_rho and d==7"
            )
        if not 7 * rho + D == 3840 * 16**n:
            raise AssertionError("Failed obligation: 7*rho+D==3840*16**n")
        r = 1
        seq = []
        for i, e in enumerate(f):
            seq.append(r)
            u = 3 * r - 7
            if not u % (1 << e + 1) == 1 << e:
                raise AssertionError("Failed obligation: u%(1<<(e+1))==1<<e")
            r = (-1 if i in R else 1) * (u // (1 << e))
        if not (r == 1 and seq == [1, -1] + [-5, -11] * n + [-5, -11, 5]):
            raise AssertionError(
                "Failed obligation: r==1 and seq==[1,-1]+[-5,-11]*n+[-5,-11,5]"
            )
        if not q > 5:
            raise AssertionError("Failed obligation: q>5")
    print(json.dumps(dict(kind="changing_primitive_word", checked=51)), flush=True)


if __name__ == "__main__":
    named_controls()
    local_tests()
    residue_tests()
    period_checks()
    parameter_checks()
    changing_word_checks()
