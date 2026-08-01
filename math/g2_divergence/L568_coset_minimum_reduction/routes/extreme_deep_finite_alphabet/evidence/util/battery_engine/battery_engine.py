#!/usr/bin/env python3
"""R-1 deep-census battery engine (the deferred decision instrument, delivered).

Python stdlib only.  Exact integer arithmetic on every decision path; floats
appear only in display fields (suffix _float) and never feed a verdict.

Census convention (imprimitive_telescope's, pinned; archived report 01 S2.1):
    P = ord_D(2), v = ceil(log2 P), domain = odd y <= H = (D-1) >> v,
    plus sign  = y in <2> mod D,
    minus sign = D - y in <2> mod D,
    chains grouped by division by 3^s with s = least s >= 1, 3^s in <2>,
    roots = chain minima, anchor chain = the chain of 1,
    violation = a sign-cell with >= 2 nonanchor chain roots.
Membership in <2> is decided from the factorization of D: local exponent
tests at every prime-power block plus pairwise discrete-log compatibility
mod gcd(local orders), evaluated by Pohlig-Hellman restricted to the gcd.
No grouping ever crosses a <2>-coset.

Instruments per sign-cell (JSON-lines rows):
  * exact census, chains, nonanchor roots, violation flag;
  * exact per-cell null lambda ledger:
      - banded    H*P/(2D)                       (E-7 display form),
      - exact     n_eff * q with q = P*2^(m-r)/phi(D), the order-2
                  (quadratic-signature) layer consumed, n_eff = eligible
                  candidates minus deterministic members  (R-2 rider),
      - exact binomial P(>=1) and P(>=2) as rationals (decision path);
  * Jacobi pre-screen + eligibility densities: (2|D) = (-1)^K asserted,
    (-1|D), (3|D) recorded; K even => <2> inside the Jacobi kernel
    (deterministic filter, twin-SEEING when (-1|D) = -1); K odd => symbol
    is the dlog-parity ledger (recorded per member);
  * conspiracy-dimension rider: local quadratic signature vectors v2, v3,
    rank(v2), dim{quadratic chi : chi(2)=1}, dim{chi(2)=chi(3)=1}, and the
    diagonal tie A*v2 == K*v3 (mod 2) asserted (Q-5 layer);
  * min-e alphabet instrument (archived report 01 S2.7): with predecessor
    (A',K') at unimodular delta = A*K' - A'*K = +-1 and w = 3^K' * 2^-A'
    mod D, mine(y) = min{e >= 1 : y*(1-w^e)^-1 in <2>} (strict), enriched
    form allows an extra unit +-3^{0..2}; per-e letter-loss skip when
    gcd(1-w^e, D) > 1; deterministic random-unit controls per cell;
    self-check enriched-mine(D_pred) = 1 enforced.

Modes:
  --cells "(A,K);(A,K)..."   run named cells
  --selftest                 spot validation battery (rungs <= (46,29) only)
  --enumerate AMIN AMAX      emit the pre-registered battery cell list only
  --plant                    planted-control rider (synthetic roots injected,
                             recovery + verdict flip asserted)
  --mutate SPEC              mutation rider: depth:C (v -> v-C), hminus, hplus
  --out FILE                 JSON-lines output (default: stdout summary only)

Factoring is Brent-rho + deterministic trial division with an ITERATION
budget (deterministic skip-and-log protocol: skip decisions are made before
any census is run and are blind to census outcomes).  Primality: Miller-
Rabin, deterministic below 3.317e24 (12-base theorem), flagged
"probable-MR12" above.  Algebraic pre-split at imprimitive cells.
"""

from __future__ import annotations

import argparse
import json
import math
import random
import sys
import time
from collections import Counter
from fractions import Fraction

# ---------------------------------------------------------------- primality

_MR_DET_LIMIT = 3317044064679887385961981
_MR_BASES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)
_SMALL_PRIMES = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]


def is_probable_prime(n: int) -> bool:
    if n < 2:
        return False
    for p in _SMALL_PRIMES:
        if n % p == 0:
            return n == p
    d = n - 1
    s = ((d & -d).bit_length()) - 1
    d >>= s
    for a in _MR_BASES:
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def prime_certainty(n: int) -> str:
    return "deterministic-MR12" if n < _MR_DET_LIMIT else "probable-MR12"


# ---------------------------------------------------------------- factoring


class FactorBudget(Exception):
    pass


def _iroot(n: int, k: int) -> int:
    if n < 2:
        return n
    x = 1 << (-(-n.bit_length() // k))
    while True:
        y = ((k - 1) * x + n // x ** (k - 1)) // k
        if y >= x:
            return x
        x = y


def _perfect_power(n: int):
    for k in range(2, n.bit_length() + 1):
        r = _iroot(n, k)
        if r ** k == n:
            return r, k
        if r < 2:
            break
    return None


def _brent_rho(n: int, budget: int) -> int | None:
    """Deterministic Brent rho; returns a nontrivial factor or None."""
    if n % 2 == 0:
        return 2
    spent = 0
    for c in range(1, 64):
        y, m = 2, 128
        g = r = q = 1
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
                spent += min(m, r - k)
                g = math.gcd(q, n)
                k += m
            r <<= 1
            if spent > budget:
                return None
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = math.gcd(abs(x - ys), n)
                spent += 1
                if spent > budget:
                    return None
        if g != n:
            return g
    return None


def factorize(n: int, budget: int = 4_000_000) -> Counter:
    """Full factorization as Counter; raises FactorBudget on exhaustion."""
    fac: Counter = Counter()
    for p in _SMALL_PRIMES:
        while n % p == 0:
            fac[p] += 1
            n //= p
    p = 51
    while p * p <= n and p < 100_000:
        while n % p == 0:
            fac[p] += 1
            n //= p
        p += 2
    stack = [n] if n > 1 else []
    while stack:
        m = stack.pop()
        if m == 1:
            continue
        if is_probable_prime(m):
            fac[m] += 1
            continue
        pp = _perfect_power(m)
        if pp:
            r, k = pp
            for _ in range(k):
                stack.append(r)
            continue
        d = _brent_rho(m, budget)
        if d is None or d in (1, m):
            raise FactorBudget(f"factoring stalled at {m.bit_length()}-bit cofactor")
        stack.append(d)
        stack.append(m // d)
    return fac


def product(fac) -> int:
    out = 1
    for p, e in fac.items():
        out *= p ** e
    return out


def algebraic_presplit(A: int, K: int) -> list[int]:
    """Algebraic block split of |2^A - 3^K| at imprimitive cells."""
    g = math.gcd(A, K)
    D = abs(2 ** A - 3 ** K)
    parts = [D]
    if g > 1:
        a, k = A // g, K // g
        for e in sorted(d for d in range(1, g) if g % d == 0):
            blk = abs(2 ** (a * e) - 3 ** (k * e))
            new = []
            for q in parts:
                h = math.gcd(q, blk)
                while 1 < h < q:
                    new.append(h)
                    q //= h
                    h = math.gcd(q, h)
                new.append(q)
            parts = [q for q in new if q > 1]
    return parts


# --------------------------------------------------- group / membership core


def _bsgs(g: int, h: int, order: int, mod: int) -> int | None:
    """x in [0, order) with g^x = h (mod mod); g has exact order `order`."""
    if order == 1:
        return 0 if h % mod == 1 % mod else None
    m = math.isqrt(order - 1) + 1
    table = {}
    e = 1
    for j in range(m):
        table.setdefault(e, j)
        e = e * g % mod
    factor = pow(g, -m, mod)
    gamma = h % mod
    for i in range(m):
        if gamma in table:
            x = i * m + table[gamma]
            if x < order:
                return x
        gamma = gamma * factor % mod
    return None


def _ph_dlog(g: int, h: int, ell: int, f: int, mod: int) -> int | None:
    """dlog of h base g in the cyclic group of order ell^f (mod mod)."""
    x = 0
    gamma = pow(g, ell ** (f - 1), mod)
    for i in range(f):
        exp = ell ** (f - 1 - i)
        hi = pow(h * pow(g, -x, mod) % mod, exp, mod)
        d = _bsgs(gamma, hi, ell, mod)
        if d is None:
            return None
        x += d * ell ** i
    return x


class CellGroup:
    """<2> mod D from the prime-power blocks of D; exact membership."""

    def __init__(self, D: int, fac: Counter, budget: int):
        self.D = D
        self.blocks = []  # (p, e, modulus, order, order_fac)
        for p in sorted(fac):
            e = fac[p]
            pm1 = factorize(p - 1, budget)
            o = p - 1
            ofac = Counter(pm1)
            for q in sorted(pm1):
                while ofac[q] and pow(2, o // q, p) == 1:
                    o //= q
                    ofac[q] -= 1
            ofac += Counter()
            modulus = p ** e
            while pow(2, o, modulus) != 1:
                o *= p
                ofac[p] += 1
            assert pow(2, o, modulus) == 1
            for q in ofac:
                assert pow(2, o // q, modulus) != 1
            self.blocks.append((p, e, modulus, o, ofac))
        self.P = math.lcm(*(b[3] for b in self.blocks))
        assert pow(2, self.P, D) == 1
        self.phi = 1
        for p, e, *_ in self.blocks:
            self.phi *= p ** (e - 1) * (p - 1)
        self.index = self.phi // self.P
        # pairwise compatibility plan: (i, j, [(ell, f)])
        self._pairs = []
        n = len(self.blocks)
        for i in range(n):
            for j in range(i + 1, n):
                oi, oj = self.blocks[i][4], self.blocks[j][4]
                common = [
                    (ell, min(oi[ell], oj[ell]))
                    for ell in oi
                    if ell in oj and min(oi[ell], oj[ell]) > 0
                ]
                if common:
                    self._pairs.append((i, j, common))

    def local_member(self, y: int) -> bool:
        for p, e, modulus, o, _ in self.blocks:
            if y % p == 0 or pow(y, o, modulus) != 1:
                return False
        return True

    def member(self, y: int) -> bool:
        y %= self.D
        if y == 0 or not self.local_member(y):
            return False
        cache: dict[tuple[int, int, int], int | None] = {}
        for i, j, common in self._pairs:
            for ell, f in common:
                logs = []
                for idx in (i, j):
                    key = (idx, ell, f)
                    if key not in cache:
                        p, e, modulus, o, _ = self.blocks[idx]
                        quot = o // ell ** f
                        g = pow(2, quot, modulus)
                        h = pow(y, quot, modulus)
                        cache[key] = _ph_dlog(g, h, ell, f, modulus)
                    logs.append(cache[key])
                if logs[0] is None or logs[0] != logs[1]:
                    return False
        return True


# ------------------------------------------------------------ jacobi symbol


def jacobi(a: int, n: int) -> int:
    assert n > 0 and n % 2 == 1
    a %= n
    r = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5):
                r = -r
        a, n = n, a
        if a % 4 == 3 and n % 4 == 3:
            r = -r
        a %= n
    return r if n == 1 else 0


# --------------------------------------------------------------- chain logic


def chains(values: list[int], anchor: int) -> list[dict]:
    value_set = set(values)
    grouped: dict[int, list[int]] = {}
    for value in values:
        root = value
        while root % anchor == 0 and root // anchor in value_set:
            root //= anchor
        grouped.setdefault(root, []).append(value)
    return [
        {"root": root, "members": sorted(members)}
        for root, members in sorted(grouped.items())
    ]


def nonanchor_roots(chain_rows: list[dict]) -> list[int]:
    return [int(r["root"]) for r in chain_rows if r["root"] != 1]


# -------------------------------------------------- semiconvergent machinery


def sb_chain(a_max: int) -> list[tuple[int, int]]:
    """Stern-Brocot / semiconvergent chain of log2(3), exact comparisons."""
    aL, kL, aR, kR = 1, 1, 2, 1
    out = [(1, 1), (2, 1)]
    while True:
        aM, kM = aL + aR, kL + kR
        if aM > a_max:
            break
        out.append((aM, kM))
        if (1 << aM) < 3 ** kM:
            aL, kL = aM, kM
        else:
            aR, kR = aM, kM
    return out


def predecessor(A: int, K: int) -> tuple[int, int, int] | None:
    """Nearest unimodular semiconvergent predecessor (A', K', delta)."""
    chain = [c for c in sb_chain(A + 1) if c[0] < A and abs(2 ** c[0] - 3 ** c[1]) > 1]
    for a2, k2 in reversed(chain[-6:]):
        delta = A * k2 - a2 * K
        if abs(delta) == 1:
            return a2, k2, delta
    return None


def argmin_K(A: int) -> int:
    t = 1 << A
    K, p = 0, 1
    while p * 3 <= t:
        p *= 3
        K += 1
    return K if (t - p) <= (3 * p - t) else K + 1


def enumerate_cells(a_min: int, a_max: int) -> list[dict]:
    rows = []
    for A in range(a_min, a_max + 1):
        K = argmin_K(A)
        D = abs(2 ** A - 3 ** K)
        if D == 1:
            continue
        margin = A - D.bit_length()
        rows.append(
            {
                "A": A,
                "K": K,
                "sign_epsilon": 1 if 2 ** A > 3 ** K else -1,
                "D_bits": D.bit_length(),
                "margin": margin,
                "strict_band": D * A <= 2 ** A,
                "primitive": math.gcd(A, K) == 1,
            }
        )
    return rows


# ----------------------------------------------------------- min-e instrument


def mine_instrument(
    y: int, w: int, group: CellGroup, emax: int
) -> dict:
    D = group.D
    inv3 = pow(3, -1, D)
    strict = None
    enriched = None
    skipped = []
    for e in range(1, emax + 1):
        u = (1 - pow(w, e, D)) % D
        if u == 0 or math.gcd(u, D) > 1:
            skipped.append(e)
            continue
        base = y * pow(u, -1, D) % D
        # strict form: y == +-2^t * X^(e), i.e. +-base in <2>  (sign-inclusive,
        # matching the archived S2.7 record's strict hit 65 == -2^t * X^(4))
        if strict is None and (group.member(base) or group.member(D - base)):
            strict = e
        if enriched is None:
            z = base
            found = False
            for _gamma in range(3):
                if group.member(z) or group.member(D - z):
                    found = True
                    break
                z = z * inv3 % D
            if found:
                enriched = e
        if strict is not None and enriched is not None:
            break
    return {"strict": strict, "enriched": enriched, "skipped_e": skipped}


# ------------------------------------------------------------- cell pipeline


def sig_vector(y: int, blocks) -> tuple[int, ...]:
    """Quadratic signature: F2 coordinates over the odd prime blocks."""
    out = []
    for p, e, modulus, o, _ in blocks:
        s = pow(y, (p - 1) // 2, p)
        out.append(0 if s == 1 else 1)
    return tuple(out)


def xor(u, v):
    return tuple(a ^ b for a, b in zip(u, v))


def run_cell(
    A: int,
    K: int,
    budget: int = 4_000_000,
    emax: int = 40,
    plant: bool = False,
    mutate: str | None = None,
    controls: int = 20,
) -> list[dict]:
    t0 = time.time()
    D = abs(2 ** A - 3 ** K)
    assert D > 1 and D % 2 == 1
    eps = 1 if 2 ** A > 3 ** K else -1
    fac: Counter = Counter()
    for part in algebraic_presplit(A, K):
        fac += factorize(part, budget)
    assert product(fac) == D
    for p in fac:
        assert is_probable_prime(p)
    grp = CellGroup(D, fac, budget)
    P, phi, index = grp.P, grp.phi, grp.index
    m = len(grp.blocks)

    v = (P - 1).bit_length()
    if mutate and mutate.startswith("depth:"):
        v -= int(mutate.split(":")[1])
        assert v >= 1
    H = (D - 1) >> v
    if mutate == "hminus":
        H -= 1
    elif mutate == "hplus":
        H += 1

    # --- deterministic quadratic layer ------------------------------------
    j2 = jacobi(2, D)
    assert j2 == (-1) ** K, "Jacobi identity (2|D)=(-1)^K violated"
    jm1 = jacobi(D - 1, D)
    j3 = jacobi(3, D)
    v2 = sig_vector(2, grp.blocks)
    v3 = sig_vector(3, grp.blocks)
    vm1 = sig_vector(D - 1, grp.blocks)
    assert tuple((A * c) % 2 for c in v2) == tuple(
        (K * c) % 2 for c in v3
    ), "diagonal quadratic tie A*v2 == K*v3 violated"
    rank_v2 = 0 if all(c == 0 for c in v2) else 1
    zero = tuple(0 for _ in range(m))
    allowed_plus = {zero, v2}
    dim_kill2 = m - rank_v2
    span = {zero}
    for vec in (v2, v3):
        span |= {xor(t, vec) for t in span}
    rank_v23 = (len(span) - 1).bit_length()
    dim_kill23 = m - rank_v23

    # --- census ------------------------------------------------------------
    sign_blind = grp.member(D - 1)
    cand = [y for y in range(1, H + 1, 2) if math.gcd(y, D) == 1]
    plus = [y for y in cand if grp.member(y)]
    twin = plus if sign_blind else [y for y in cand if grp.member(D - y)]

    s = 1
    while not grp.member(pow(3, s, D)):
        s += 1
        assert s <= max(index, K) + 1
    anchor = 3 ** s

    w_pack = predecessor(A, K)
    w = None
    if w_pack:
        a2, k2, delta = w_pack
        w = pow(3, k2, D) * pow(pow(2, a2, D), -1, D) % D
        d_pred = abs(2 ** a2 - 3 ** k2)
        selfcheck = mine_instrument(d_pred % D, w, grp, 3)
        assert selfcheck["enriched"] == 1, "Lemma A(ii) self-check failed"

    rng = random.Random(f"battery:{A},{K}")
    rows = []
    for sign, members in (("+", plus), ("-", twin)):
        planted_vals: list[int] = []
        base_rows = chains(members, anchor)
        base_roots = nonanchor_roots(base_rows)
        if plant and sign == "+":
            pool = [
                y
                for y in cand
                if y % 3 != 0 and y not in set(members)
            ]
            planted_vals = pool[:2]
            for y in planted_vals:
                assert not grp.member(y), "planted value is a real member"
            members = sorted(set(members) | set(planted_vals))
        chain_rows = chains(members, anchor)
        roots = nonanchor_roots(chain_rows)
        if planted_vals:
            assert set(planted_vals) <= set(roots), "planted roots not recovered"
            assert len(roots) >= 2 and len(base_roots) < 2, (
                "planted verdict flip failed"
            )
        violation = len(roots) >= 2

        # deterministic members of this sign
        det = []
        if sign == "+" or sign_blind:
            t = 1
            while t <= H:
                det.append(t)
                t *= anchor
        det_set = set(det)
        assert det_set <= set(members), "anchor chain missing from census"

        # eligibility layers
        allowed = allowed_plus if sign == "+" else {xor(vm1, t) for t in allowed_plus}
        elig2 = [y for y in cand if sig_vector(y, grp.blocks) in allowed]
        if K % 2 == 0:
            need = 1 if sign == "+" else jm1
            eligJ = [y for y in cand if jacobi(y, D) == need]
        else:
            eligJ = list(cand)
        n_eff = len([y for y in elig2 if y not in det_set])
        q = Fraction(P * 2 ** (m - rank_v2), phi)
        assert q <= 1
        lam_exact = n_eff * q
        lam_banded = Fraction(H * P, 2 * D)
        if n_eff == 0:
            p_ge1 = p_ge2 = Fraction(0)
        else:
            p0 = (1 - q) ** n_eff
            p1 = n_eff * q * (1 - q) ** (n_eff - 1)
            p_ge1 = 1 - p0
            p_ge2 = 1 - p0 - p1

        # min-e on every nonanchor root + per-cell null controls
        mine_rows = []
        ctrl = {"n": 0, "strict_hits": 0, "enriched_hits": 0}
        if w is not None:
            for r in roots:
                mm = mine_instrument(r % D, w, grp, emax)
                mm["root"] = r
                mm["planted"] = r in planted_vals
                mine_rows.append(mm)
            for _ in range(controls):
                y = rng.randrange(1, D)
                if math.gcd(y, D) != 1:
                    continue
                mm = mine_instrument(y, w, grp, emax)
                ctrl["n"] += 1
                ctrl["strict_hits"] += mm["strict"] is not None
                ctrl["enriched_hits"] += mm["enriched"] is not None

        member_symbols = {str(y): jacobi(y if sign == "+" else D - y, D) for y in members}
        rows.append(
            {
                "A": A,
                "K": K,
                "sign": sign,
                "epsilon": eps,
                "primitive": math.gcd(A, K) == 1,
                "strict_band": D * A <= 2 ** A,
                "margin": A - D.bit_length(),
                "D": str(D),
                "D_bits": D.bit_length(),
                "factors": {str(p): fac[p] for p in sorted(fac)},
                "factor_certainty": {
                    str(p): prime_certainty(p) for p in sorted(fac)
                },
                "m_blocks": m,
                "P": str(P),
                "index": str(index),
                "v": v,
                "H": str(H),
                "s_anchor": s,
                "sign_blind": sign_blind,
                "duplicate_of_plus": sign == "-" and sign_blind,
                "members": [str(y) for y in members],
                "chains": [
                    {"root": str(c["root"]), "members": [str(x) for x in c["members"]]}
                    for c in chain_rows
                ],
                "nonanchor_roots": [str(r) for r in roots],
                "violation": violation,
                "jacobi": {
                    "sym2": j2,
                    "symm1": jm1,
                    "sym3": j3,
                    "K_parity": K % 2,
                    "kernel_filter_active": K % 2 == 0,
                    "twin_seeing": K % 2 == 0 and jm1 == -1,
                    "eligible_J": len(eligJ),
                    "member_symbols": member_symbols,
                },
                "conspiracy": {
                    "v2": list(v2),
                    "v3": list(v3),
                    "vm1": list(vm1),
                    "rank_v2": rank_v2,
                    "dim_kill2": dim_kill2,
                    "dim_kill23": dim_kill23,
                    "tie_ok": True,
                },
                "candidates": {
                    "odd_le_H": (H + 1) // 2,
                    "units": len(cand),
                    "eligible2": len(elig2),
                    "det_members": len(det),
                    "n_eff": n_eff,
                },
                "lambda": {
                    "banded": str(lam_banded),
                    "banded_float": float(lam_banded),
                    "exact2": str(lam_exact),
                    "exact2_float": float(lam_exact),
                    "q_per_candidate": str(q),
                    "p_ge1": str(p_ge1),
                    "p_ge1_float": float(p_ge1),
                    "p_ge2": str(p_ge2),
                    "p_ge2_float": float(p_ge2),
                },
                "mine": {
                    "predecessor": list(w_pack[:2]) if w_pack else None,
                    "delta": w_pack[2] if w_pack else None,
                    "roots": mine_rows,
                    "controls": ctrl,
                },
                "planted": [str(y) for y in planted_vals],
                "mutation": mutate,
                "runtime_ms": int((time.time() - t0) * 1000),
            }
        )
    return rows


# ------------------------------------------------------------------ summary


def summarize(rows: list[dict], min_margin: int | None = None) -> dict:
    """Decision-line tracker over decision-eligible sign-cells.

    Default gate = L1's literal pre-registration (strict band D*A <= 2^A);
    min_margin replaces it by the margin stratification (margin >= M), the
    corrected gate the supply theorem forces (see the survey report).
    """
    sum_lam = Fraction(0)
    prod1 = Fraction(1)
    prod2 = Fraction(1)
    n_cells = 0
    violations = []
    for r in rows:
        if r.get("summary") or r.get("skipped"):
            continue
        if r["mutation"] or r["planted"] or r["duplicate_of_plus"]:
            continue
        band_ok = (
            r["margin"] >= min_margin if min_margin is not None else r["strict_band"]
        )
        if not (r["primitive"] and band_ok):
            continue
        n_cells += 1
        sum_lam += Fraction(r["lambda"]["exact2"])
        prod1 *= 1 - Fraction(r["lambda"]["p_ge1"])
        prod2 *= 1 - Fraction(r["lambda"]["p_ge2"])
        if r["violation"]:
            violations.append((r["A"], r["K"], r["sign"]))
    if violations:
        status = f"LAW-DEAD at {violations}"
    elif prod2 <= Fraction(1, 100):
        status = "NULL-REJECTED-0.01 (law survived past the flip line)"
    elif prod2 <= Fraction(1, 20):
        status = "NULL-REJECTED-0.05 (law survived past the flip line)"
    else:
        status = "UNDECIDED"
    return {
        "summary": True,
        "decision_cells": n_cells,
        "sum_lambda_exact": str(sum_lam),
        "sum_lambda_float": float(sum_lam) if sum_lam else 0.0,
        "prob_no_violation_null": str(prod2),
        "prob_no_violation_null_float": float(prod2),
        "prob_no_accident_null": str(prod1),
        "prob_no_accident_null_float": float(prod1),
        "violations": violations,
        "status": status,
        "flip_thresholds": {
            "reject_0.05": "prod(1-p_ge2) <= 1/20 with zero violations",
            "reject_0.01": "prod(1-p_ge2) <= 1/100 with zero violations",
        },
    }


# ------------------------------------------------------------------ selftest


EXPECTED_SPOT = {
    # committed records: extreme_deep_finite_alphabet EXPECTED table +
    # archived report 01 S2.7 census reproduction (cells <= (46,29) only)
    (5, 3): ([], []),
    (8, 5): ([], []),
    (19, 12): ([], []),
    (27, 17): ([], []),
    (46, 29): ([], []),
}
EXPECTED_KILLERS = {
    (16, 17): (["35", "119"], []),
    (29, 8): ([], ["19", "21"]),
    # committed orders, asserted as cross-checks
    "order": {(16, 17): 609180, (29, 8): 16775556},
}


def selftest(out_rows: list[dict]) -> int:
    fails = 0

    def check(label: str, ok: bool):
        nonlocal fails
        print(f"  [{'PASS' if ok else 'FAIL'}] {label}")
        fails += not ok

    print("== spot censuses (spine cells <= (46,29)) ==")
    for (A, K), (er_plus, er_twin) in EXPECTED_SPOT.items():
        rows = run_cell(A, K)
        out_rows.extend(rows)
        rp = [r for r in rows if r["sign"] == "+"][0]
        rt = [r for r in rows if r["sign"] == "-"][0]
        check(
            f"({A},{K}) plus roots {rp['nonanchor_roots']} == {er_plus}, "
            f"twin roots {rt['nonanchor_roots']} == {er_twin}",
            rp["nonanchor_roots"] == er_plus and rt["nonanchor_roots"] == er_twin,
        )
        print(
            f"        plus census {rp['members']} twin census {rt['members']} "
            f"s={rp['s_anchor']} H={rp['H']} index={rp['index']} "
            f"sign_blind={rp['sign_blind']} lam_banded={rp['lambda']['banded_float']:.4f} "
            f"lam_exact2={rp['lambda']['exact2_float']:.4f}"
        )

    print("== killer controls (violation machinery must fire) ==")
    for (A, K), (er_plus, er_twin) in list(EXPECTED_KILLERS.items())[:2]:
        rows = run_cell(A, K)
        out_rows.extend(rows)
        rp = [r for r in rows if r["sign"] == "+"][0]
        rt = [r for r in rows if r["sign"] == "-"][0]
        check(
            f"({A},{K}) plus roots {rp['nonanchor_roots']} == {er_plus}, "
            f"twin roots {rt['nonanchor_roots']} == {er_twin}",
            rp["nonanchor_roots"] == er_plus and rt["nonanchor_roots"] == er_twin,
        )
        check(
            f"({A},{K}) order == committed",
            int(rp["P"]) == EXPECTED_KILLERS["order"][(A, K)],
        )
        check(
            f"({A},{K}) violation flag fires on the 2-root sign",
            (rp["violation"] if er_plus else rt["violation"]),
        )

    print("== planted-control mode at (46,29) ==")
    try:
        rows = run_cell(46, 29, plant=True)
        out_rows.extend(rows)
        rp = [r for r in rows if r["sign"] == "+"][0]
        check(
            f"planted {rp['planted']} recovered as roots {rp['nonanchor_roots']} "
            "and verdict flipped to violation",
            rp["violation"] and set(rp["planted"]) <= set(rp["nonanchor_roots"]),
        )
    except AssertionError as exc:
        check(f"planted mode: {exc}", False)

    print("== mutation mode: depth ladder at (46,29) ==")
    base = run_cell(46, 29)
    base_n = len(base[0]["members"])
    prev = base_n
    flip_c = None
    for c in range(1, 7):
        rows = run_cell(46, 29, mutate=f"depth:{c}")
        out_rows.extend(rows)
        rp = [r for r in rows if r["sign"] == "+"][0]
        n = len(rp["members"])
        print(
            f"        depth v-{c}: H={rp['H']} members={n} "
            f"roots={rp['nonanchor_roots']}"
        )
        if flip_c is None and rp["violation"]:
            flip_c = c
        check(f"depth:{c} census monotone ({prev} -> {n})", n >= prev)
        prev = n
    check(f"depth:6 census strictly grew over base ({base_n} -> {prev})", prev > base_n)
    check(
        f"depth mutation flips the verdict at some c <= 6 (flip at c={flip_c})",
        flip_c is not None,
    )

    print("== mutation mode: H off-by-one at (19,12) ==")
    b = run_cell(19, 12)
    hm = run_cell(19, 12, mutate="hminus")
    out_rows.extend(hm)
    nb, nm = len(b[0]["members"]), len(hm[0]["members"])
    check(
        f"H-1 drops the boundary member ({nb} -> {nm})",
        nm == nb - 1,
    )
    hp = run_cell(19, 12, mutate="hplus")
    out_rows.extend(hp)
    print(
        f"        H+1 members={len(hp[0]['members'])} "
        f"(inert unless an even boundary value exists: odd domain)"
    )

    print("== battery cell supply (enumerator, exact) ==")
    cells = enumerate_cells(30, 800)
    strict = [c for c in cells if c["strict_band"] and c["primitive"]]
    print(
        f"        A in [30,800]: argmin cells {len(cells)}, strict-band "
        f"primitive {len(strict)}: "
        + ", ".join(f"({c['A']},{c['K']})m{c['margin']}" for c in strict)
    )
    fair = [c for c in cells if c["margin"] >= 0 and c["primitive"]]
    print(f"        margin>=0 primitive cells (stratified supply): {len(fair)}")
    check("strict-band supply counted (design datum, no assertion)", True)

    print(f"== selftest {'PASS' if fails == 0 else f'FAIL({fails})'} ==")
    return fails


# ---------------------------------------------------------------------- main


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--cells", type=str, help='e.g. "(19,12);(46,29)"')
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--enumerate", nargs=2, type=int, metavar=("AMIN", "AMAX"))
    ap.add_argument("--plant", action="store_true")
    ap.add_argument("--mutate", type=str, default=None)
    ap.add_argument("--emax", type=int, default=40)
    ap.add_argument("--controls", type=int, default=20)
    ap.add_argument("--factor-budget", type=int, default=4_000_000)
    ap.add_argument(
        "--min-margin",
        type=int,
        default=None,
        help="decision gate: margin >= M replaces the strict band",
    )
    ap.add_argument("--out", type=str, default=None)
    args = ap.parse_args()

    out_rows: list[dict] = []
    code = 0
    if args.enumerate:
        out_rows = enumerate_cells(*args.enumerate)
        for r in out_rows:
            print(json.dumps(r))
    elif args.selftest:
        code = selftest(out_rows)
        out_rows.append(summarize(out_rows, args.min_margin))
    elif args.cells:
        for part in args.cells.replace(" ", "").split(";"):
            A, K = map(int, part.strip("()").split(","))
            try:
                rows = run_cell(
                    A,
                    K,
                    budget=args.factor_budget,
                    emax=args.emax,
                    plant=args.plant,
                    mutate=args.mutate,
                    controls=args.controls,
                )
            except FactorBudget as exc:
                rows = [
                    {
                        "A": A,
                        "K": K,
                        "skipped": True,
                        "reason": str(exc),
                        "protocol": "skip-and-log before census (selection-blind)",
                    }
                ]
            out_rows.extend(rows)
            for r in rows:
                if r.get("skipped"):
                    print(f"({A},{K}) SKIPPED: {r['reason']}")
                    continue
                print(
                    f"({r['A']},{r['K']}){r['sign']} H={r['H']} "
                    f"members={len(r['members'])} roots={r['nonanchor_roots']} "
                    f"violation={r['violation']} lam={r['lambda']['exact2_float']:.4f} "
                    f"p_ge2={r['lambda']['p_ge2_float']:.5f}"
                )
        out_rows.append(summarize(out_rows, args.min_margin))
        print(json.dumps(out_rows[-1]["status"]))
    else:
        ap.print_help()
        return

    if args.out:
        with open(args.out, "w") as fh:
            for r in out_rows:
                fh.write(json.dumps(r) + "\n")
        print(f"WROTE {args.out} ({len(out_rows)} rows)")
    sys.exit(code)


if __name__ == "__main__":
    main()
