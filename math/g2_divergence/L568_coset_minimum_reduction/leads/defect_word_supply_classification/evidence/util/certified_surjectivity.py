"""Certified depth-wise supply surjectivity at the large
settled rungs (46,29), (65,41), (84,53), plus cross-validation at
(19,12), (27,17).

The rung_domain_probe leg partitions (Z/D)*/<2> by O(D) enumeration and
so stops at D ~ 1e7; the three larger settled rungs carried only the DICH
branch-(a) counting bound.  This driver certifies the occupancy exactly at
those rungs via discrete logarithms:

  * D factored (deterministic Miller-Rabin < 3.3e24 for primality; Brent-
    Pollard rho with fixed parameter sequence), factors re-multiplied.
  * (Z/D)* = prod_p (Z/p)* (D squarefree, asserted), each cyclic with a
    certified generator (all prime factors of p-1 checked).
  * dlog by Pohlig-Hellman + BSGS; every dlog re-verified by pow().
  * Q = (Z/D)*/<2> labelled through the diagonalized relation lattice:
    A = prod Z/(p-1), t = dlog vector of 2, lattice L = rows of
    [diag(p-1); t]; column reduction V with diagonal form s gives
    label(u) = (dlog(u) . V) mod s.  |Q| = prod s_i, cross-checked against
    I = phi(D)/ord_D(2).
  * Supply words: the rung cell's lower mechanical word, n <= 3 seam
    moves, all rotations, both signs — the attack's exact object.  Labels
    of rotations use the exact mod-D transport
    rho(yx) = 2^{E(y)} 3^{-|y|} rho(xy)  (proved from the cocycle law;
    re-verified numerically on sampled words per rung here), so one dlog
    per perturbed word yields all K rotation labels.

Exit 0 iff every internal certification passes (occupancy printed, never
gated).  Search bounds are on the command line of every loop below:
DEPTH <= 3, dlog budget per rung DLOG_CAP.
"""

import math
import sys
from itertools import combinations, product

RUNGS = [(19, 12), (27, 17), (46, 29), (65, 41), (84, 53)]
DEPTH = 3
DLOG_CAP = 9000  # hard per-rung dlog budget (early exit expected long before)

MR_BASES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)  # det. < 3.3e24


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
    """One nontrivial factor of composite n (deterministic seed sweep)."""
    if n % 2 == 0:
        return 2
    for c in range(1, 50):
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


def generator(p: int, fac_p1: dict) -> int:
    for g in range(2, p):
        if all(pow(g, (p - 1) // q, p) != 1 for q in fac_p1):
            return g
    raise AssertionError(f"no generator mod {p}")


class PrimeDlog:
    """Pohlig-Hellman dlog in (Z/p)*, baby tables cached per prime q."""

    def __init__(self, p: int):
        self.p = p
        self.fac = factorize(p - 1)
        assert math.prod(q**e for q, e in self.fac.items()) == p - 1
        self.g = generator(p, self.fac)
        self.tables: dict[int, tuple[dict, int, int]] = {}

    def _table(self, q: int) -> tuple[dict, int, int]:
        """BSGS baby table for the order-q subgroup gen gq = g^((p-1)/q)."""
        if q not in self.tables:
            gq = pow(self.g, (self.p - 1) // q, self.p)
            m = math.isqrt(q - 1) + 1
            baby = {}
            v = 1
            for j in range(m):
                baby.setdefault(v, j)
                v = v * gq % self.p
            self.tables[q] = (baby, m, pow(gq, -m, self.p))
        return self.tables[q]

    def _dlog_prime_order(self, q: int, y: int) -> int:
        baby, m, giant = self._table(q)
        v = y
        for i in range(m + 1):
            if v in baby:
                return (i * m + baby[v]) % q
            v = v * giant % self.p
        raise AssertionError(f"BSGS failed mod {self.p} order {q}")

    def dlog(self, u: int) -> int:
        p, res, mod = self.p, 0, 1
        for q, e in self.fac.items():
            qe = q**e
            gamma = pow(self.g, (p - 1) // qe, p)  # order q^e
            y = pow(u, (p - 1) // qe, p)
            x = 0
            for i in range(e):
                expo = q ** (e - 1 - i)
                digit_target = pow(y * pow(gamma, -x, p) % p, expo, p)
                d = self._dlog_prime_order(q, digit_target)
                x += d * q**i
            # CRT accumulate
            k = (x - res) * pow(mod, -1, qe) % qe
            res += mod * k
            mod *= qe
        assert pow(self.g, res, p) == u % p, "dlog verification failed"
        return res


def diagonalize(rows: list[list[int]], k: int) -> tuple[list[int], list[list[int]]]:
    """Diagonal form of the lattice spanned by `rows` in Z^k.
    Returns (s, V): lattice in z = x.V coordinates is  (+) s_i Z."""
    M = [r[:] for r in rows]
    V = [[int(i == j) for j in range(k)] for i in range(k)]
    n = len(M)
    for t in range(k):
        while True:
            # locate minimal nonzero pivot in submatrix
            piv = None
            for i in range(t, n):
                for j in range(t, k):
                    if M[i][j] and (piv is None or abs(M[i][j]) < abs(M[piv[0]][piv[1]])):
                        piv = (i, j)
            assert piv is not None, "lattice not full rank"
            pi, pj = piv
            M[t], M[pi] = M[pi], M[t]
            if pj != t:
                for r in M:
                    r[t], r[pj] = r[pj], r[t]
                for r in V:
                    r[t], r[pj] = r[pj], r[t]  # V takes the same COLUMN ops as M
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
    s = [abs(M[t][t]) for t in range(k)]
    return s, V


def mechanical_word(a: int, k: int) -> tuple:
    return tuple((i + 1) * a // k - i * a // k for i in range(k))


def rho_mod(word, d: int, inv2: int) -> int:
    """Formal rho mod d by the fold, negative heights via inv2."""
    value, two_h = 0, 1
    for e in word:
        value = (3 * value + two_h) % d
        two_h = two_h * (pow(2, e, d) if e >= 0 else pow(inv2, -e, d)) % d
    return value


def main() -> None:
    failures = 0
    for A, K in RUNGS:
        D = abs(2**A - 3**K)
        fac_d = factorize(D)
        primes = sorted(fac_d)
        assert math.prod(p**e for p, e in fac_d.items()) == D
        if any(e > 1 for e in fac_d.values()):
            print(f"rung ({A},{K}): D not squarefree, driver inapplicable")
            failures += 1
            continue
        for p in primes:
            assert is_prime(p)
        phi = math.prod(p - 1 for p in primes)
        k = len(primes)
        dl = {p: PrimeDlog(p) for p in primes}
        moduli = [p - 1 for p in primes]

        def vec(u: int) -> list:
            return [dl[p].dlog(u % p) for p in primes]

        t = vec(2)
        rows = [[moduli[i] if j == i else 0 for j in range(k)] for i in range(k)]
        rows.append(t)
        s, V = diagonalize(rows, k)
        I_lattice = math.prod(s)
        assert phi % I_lattice == 0, "lattice index does not divide phi"
        # ord_D(2) via the lattice: |A|/|A/<t,relations>| ... cross-check
        # against a direct order certification below.
        live = [j for j in range(k) if s[j] > 1]

        def label(x_vec: list) -> tuple:
            return tuple(
                sum(x_vec[i] * V[i][j] for i in range(k)) % s[j] for j in live
            )

        ord2 = phi // I_lattice
        cert_ok = pow(2, ord2, D) == 1 and all(
            pow(2, ord2 // q, D) != 1 for q in factorize(ord2)
        )
        assert cert_ok, f"order certification failed at ({A},{K})"
        lam3 = label(vec(3))
        lam_m1 = label(vec(D - 1))
        inv2 = pow(2, -1, D)

        base = mechanical_word(A, K)
        # rotation-transport shortcut, verified on sampled words:
        import random

        rng = random.Random(54)
        sample_ok = 0
        for _ in range(12):
            n = rng.randint(0, 3)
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
            rw = w[r:] + w[:r]
            rr = rho_mod(rw, D, inv2)
            Lr = label(vec(rr))
            shortcut = tuple(
                (L0[j] - r * lam3[j]) % s[live[j]] for j in range(len(live))
            )
            if Lr == shortcut:
                sample_ok += 1
            else:
                failures += 1
                print(f"  ROTATION TRANSPORT MISMATCH at ({A},{K}) word {w} r={r}")
        # occupancy by depth with early exit
        occ: set = set()
        occ_by_depth = {}
        surj_at = None
        dlogs_spent = 0
        nonunit = 0
        for n in range(DEPTH + 1):
            if surj_at is not None:
                occ_by_depth[n] = I_lattice
                continue
            configs = (
                [((), ())]
                if n == 0
                else [
                    (sm, sg)
                    for sm in combinations(range(K), n)
                    for sg in product((1, -1), repeat=n)
                ]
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
                if dlogs_spent >= DLOG_CAP:
                    break
                L0 = label(vec(r0))
                dlogs_spent += 1
                for r in range(K):
                    Lr = tuple(
                        (L0[j] - r * lam3[j]) % s[live[j]]
                        for j in range(len(live))
                    )
                    occ.add(Lr)
                    occ.add(
                        tuple(
                            (Lr[j] + lam_m1[j]) % s[live[j]]
                            for j in range(len(live))
                        )
                    )
                if len(occ) == I_lattice:
                    break
            occ_by_depth[n] = len(occ)
            if len(occ) == I_lattice and surj_at is None:
                surj_at = n
        capped = dlogs_spent >= DLOG_CAP
        print(
            f"rung ({A},{K}): D={D} ({len(str(D))} digits), primes={primes},"
            f" I(lattice)={I_lattice}, ord_D(2) certified={ord2}"
        )
        print(
            f"  occupancy by depth {occ_by_depth}  ->"
            f" {'SURJECTIVE at depth ' + str(surj_at) if surj_at is not None else 'NOT surjective by depth 3'}"
            f"  [dlogs={dlogs_spent}{' CAPPED' if capped else ''},"
            f" nonunit_rho={nonunit}, rotation samples ok={sample_ok}]"
        )
    print(f"internal failures: {failures}")
    sys.exit(1 if failures else 0)


if __name__ == "__main__":
    main()
