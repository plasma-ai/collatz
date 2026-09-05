"""Certified depth-wise supply occupancy at the deepest rung
(149,94), D = 2^149 - 3^94 = 7^3 * 30809 * 1765553 * 1009273943 * P21,
P21 = 353617911534038093791.

Same method as certified_surjectivity.py, generalized to the prime-power
component (Z/7^3)* (cyclic, phi = 294): unit group = product of five
cyclic components; Pohlig-Hellman + BSGS dlogs per component (every dlog
pow-verified); quotient (Z/D)*/<2> labelled through the diagonalized
relation lattice; rotation labels by the exact transport
rho(yx) = 2^{E(y)} 3^{-|y|} rho(xy) (mod D), sample-verified.

Cross-checks: the lattice index must equal 1920 (= phi/ord, computed
independently in index_149_94.py).

Bounds on the command line here: DEPTH <= 3, DLOG_CAP = 1200 (the big
BSGS subgroup has order 1751621773151, ~1.3e6 steps per dlog).  A capped,
unfilled run reports the occupancy curve honestly and exits 0.
"""

import math
import random
import sys
import time
from itertools import combinations, product

A, K = 149, 94
D = abs(2**A - 3**K)
COMPONENTS = [(7, 3), (30809, 1), (1765553, 1), (1009273943, 1),
              (353617911534038093791, 1)]
DEPTH = 3
DLOG_CAP = 25000
EXPECT_I = 1920

MR_BASES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    for p in MR_BASES:
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in MR_BASES:
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def brent(n: int) -> int:
    if n % 2 == 0:
        return 2
    for c in range(1, 100):
        y, m, g, r, q = 2, 128, 1, 1, 1
        x = ys = y
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                for _ in range(min(m, r - k)):
                    y = (y * y + c) % n
                    q = q * abs(x - y) % n
                g = math.gcd(q, n)
                k += m
            r <<= 1
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = math.gcd(abs(x - ys), n)
        if g != n:
            return g
    raise AssertionError(f"brent failed on {n}")


def factorize(n: int) -> dict:
    fac: dict[int, int] = {}
    stack = [n]
    while stack:
        m = stack.pop()
        if m == 1:
            continue
        if is_prime(m):
            fac[m] = fac.get(m, 0) + 1
            continue
        d = 2
        found = False
        while d * d <= m and d < 10000:
            if m % d == 0:
                stack += [d, m // d]
                found = True
                break
            d += 1
        if not found:
            d = brent(m)
            stack += [d, m // d]
    return fac


class CyclicDlog:
    """PH + BSGS dlog in the cyclic group (Z/pe)*, pe an odd prime power."""

    def __init__(self, p: int, e: int):
        self.pe = p**e
        self.order = p ** (e - 1) * (p - 1)
        self.fac = factorize(self.order)
        assert math.prod(q**x for q, x in self.fac.items()) == self.order
        for g in range(2, self.pe):
            if math.gcd(g, self.pe) == 1 and all(
                pow(g, self.order // q, self.pe) != 1 for q in self.fac
            ):
                self.g = g
                break
        else:
            raise AssertionError(f"no generator mod {self.pe}")
        self.tables: dict[int, tuple[dict, int, int]] = {}

    def _table(self, q: int):
        if q not in self.tables:
            gq = pow(self.g, self.order // q, self.pe)
            m = math.isqrt(q - 1) + 1
            baby = {}
            v = 1
            for j in range(m):
                baby.setdefault(v, j)
                v = v * gq % self.pe
            self.tables[q] = (baby, m, pow(gq, -m, self.pe))
        return self.tables[q]

    def _dlog_prime_order(self, q: int, y: int) -> int:
        baby, m, giant = self._table(q)
        v = y
        for i in range(m + 1):
            if v in baby:
                return (i * m + baby[v]) % q
            v = v * giant % self.pe
        raise AssertionError(f"BSGS failed mod {self.pe} order {q}")

    def dlog(self, u: int) -> int:
        res, mod =0, 1
        for q, e in self.fac.items():
            qe = q**e
            gamma = pow(self.g, self.order // qe, self.pe)
            y = pow(u, self.order // qe, self.pe)
            x = 0
            for i in range(e):
                expo = q ** (e - 1 - i)
                tgt = pow(y * pow(gamma, -x, self.pe) % self.pe, expo, self.pe)
                x += self._dlog_prime_order(q, tgt) * q**i
            k = (x - res) * pow(mod, -1, qe) % qe
            res += mod * k
            mod *= qe
        assert pow(self.g, res, self.pe) == u % self.pe, "dlog verify failed"
        return res


def diagonalize(rows, k):
    M = [r[:] for r in rows]
    V = [[int(i == j) for j in range(k)] for i in range(k)]
    n = len(M)
    for t in range(k):
        while True:
            piv = None
            for i in range(t, n):
                for j in range(t, k):
                    if M[i][j] and (
                        piv is None or abs(M[i][j]) < abs(M[piv[0]][piv[1]])
                    ):
                        piv = (i, j)
            assert piv is not None
            pi, pj = piv
            M[t], M[pi] = M[pi], M[t]
            if pj != t:
                for r in M:
                    r[t], r[pj] = r[pj], r[t]
                for r in V:
                    r[t], r[pj] = r[pj], r[t]
            done = True
            for i in range(t + 1, n):
                q = M[i][t] // M[t][t]
                if q:
                    for j in range(t, k):
                        M[i][j] -= q * M[t][j]
                if M[i][t]:
                    done = False
            for j in range(t + 1, k):
                q = M[t][j] // M[t][t]
                if q:
                    for i in range(n):
                        M[i][j] -= q * M[i][t]
                    for i in range(k):
                        V[i][j] -= q * V[i][t]
                if M[t][j]:
                    done = False
            if done:
                break
    return [abs(M[t][t]) for t in range(k)], V


def mechanical_word(a, k):
    return tuple((i + 1) * a // k - i * a // k for i in range(k))


def rho_mod(word, d, inv2):
    value, two_h = 0, 1
    for e in word:
        value = (3 * value + two_h) % d
        two_h = two_h * (pow(2, e, d) if e >= 0 else pow(inv2, -e, d)) % d
    return value


def main():
    t0 = time.monotonic()
    assert math.prod(p**e for p, e in COMPONENTS) == D
    for p, _ in COMPONENTS:
        assert is_prime(p)
    dls = [CyclicDlog(p, e) for p, e in COMPONENTS]
    moduli = [dl.order for dl in dls]
    k = len(dls)
    print(f"components ready ({time.monotonic()-t0:.0f}s)", flush=True)

    def vec(u):
        return [dl.dlog(u % dl.pe) for dl in dls]

    t = vec(2)
    rows = [[moduli[i] if j == i else 0 for j in range(k)] for i in range(k)]
    rows.append(t)
    s, V = diagonalize(rows, k)
    I = math.prod(s)
    print(f"I(lattice) = {I}  (expected {EXPECT_I}: {'MATCH' if I == EXPECT_I else 'MISMATCH'})")
    assert I == EXPECT_I
    live = [j for j in range(k) if s[j] > 1]

    def label(x):
        return tuple(sum(x[i] * V[i][j] for i in range(k)) % s[j] for j in live)

    lam3 = label(vec(3))
    lam_m1 = label(vec(D - 1))
    inv2 = pow(2, -1, D)
    base = mechanical_word(A, K)
    slive = [s[j] for j in live]

    rng = random.Random(54)
    rot_ok = 0
    for _ in range(6):
        n = rng.randint(0, 2)
        seams = tuple(sorted(rng.sample(range(K), n)))
        signs = tuple(rng.choice((1, -1)) for _ in range(n))
        wl = list(base)
        for sm, sg in zip(seams, signs):
            wl[(sm - 1) % K] += sg
            wl[sm] -= sg
        w = tuple(wl)
        r0 = rho_mod(w, D, inv2)
        if math.gcd(r0, D) != 1:
            continue
        L0 = label(vec(r0))
        r = rng.randint(1, K - 1)
        rr = rho_mod(w[r:] + w[:r], D, inv2)
        Lr = label(vec(rr))
        shortcut = tuple((L0[j] - r * lam3[j]) % slive[j] for j in range(len(live)))
        assert Lr == shortcut, f"rotation transport mismatch r={r}"
        rot_ok += 1
    print(f"rotation transport verified on {rot_ok} samples"
          f" ({time.monotonic()-t0:.0f}s)", flush=True)

    occ, occ_by_depth, surj_at = set(), {}, None
    dlogs = nonunit = 0
    for n in range(DEPTH + 1):
        if surj_at is not None:
            occ_by_depth[n] = I
            continue
        configs = (
            [((), ())]
            if n == 0
            else (
                (sm, sg)
                for sm in combinations(range(K), n)
                for sg in product((1, -1), repeat=n)
            )
        )
        for seams, signs in configs:
            wl = list(base)
            for sm, sg in zip(seams, signs):
                wl[(sm - 1) % K] += sg
                wl[sm] -= sg
            r0 = rho_mod(tuple(wl), D, inv2)
            if math.gcd(r0, D) != 1:
                nonunit += 1
                continue
            if dlogs >= DLOG_CAP:
                break
            L0 = label(vec(r0))
            dlogs += 1
            for r in range(K):
                Lr = tuple((L0[j] - r * lam3[j]) % slive[j] for j in range(len(live)))
                occ.add(Lr)
                occ.add(tuple((Lr[j] + lam_m1[j]) % slive[j] for j in range(len(live))))
            if len(occ) == I:
                break
        occ_by_depth[n] = len(occ)
        print(f"depth {n}: occupancy {len(occ)}/{I}  [dlogs={dlogs},"
              f" {time.monotonic()-t0:.0f}s]", flush=True)
        if len(occ) == I and surj_at is None:
            surj_at = n
        if dlogs >= DLOG_CAP:
            break
    capped = dlogs >= DLOG_CAP
    print(f"rung (149,94): I={I}, occupancy by depth {occ_by_depth} ->"
          f" {'SURJECTIVE at depth ' + str(surj_at) if surj_at is not None else 'not settled (capped)' if capped else 'NOT surjective by depth 3'}"
          f"  [dlogs={dlogs}{' CAPPED' if capped else ''}, nonunit={nonunit}]")
    sys.exit(0)


if __name__ == "__main__":
    main()
