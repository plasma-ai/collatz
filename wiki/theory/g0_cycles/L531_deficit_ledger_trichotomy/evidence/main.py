"""Machine evidence for L531 (deficit ledger + survivor trichotomy).

Verifies, in exact integer and rational arithmetic wherever a clause
is exact (floats appear only in base-2 logarithms of exact integers
and in the declared calibrated-model curves):

1. The corner ladder: certified continued-fraction convergents of
   log2(3) from an exact rational enclosure; the level-43/45/47 corner
   cells reproduced integer-for-integer; upper-side signs certified.
2. The ledger prime: 17218217 is prime, divides Delta_43 (common
   residue 5853653), and contributes 24.0374 bits; ord_p(2) = 40609,
   ord_p(2/3) = p - 1 (2/3 is a primitive root), p - 1 = 2^3*53*40609.
3. The deficit arithmetic: W(92) = 11279.7041 bits by exact binomial
   census, Def_word(92) = 11255.667; W(93) - W(92) = 121.14.
4. The quadratic envelope: 2*log2(log2 3) = 1.32890 by enclosure;
   corner(500) = the index-209 convergent under the pinned ceiling
   model and W(500) = 332284.1.
5. The corner ladder: entry rungs 91/102/111/120 for the level
   43/45/47/49 corners; T(conv45) = 2.505629422e24 = 2^81.0514;
   corner thresholds nondecreasing, m = 92..140 in --quick, every
   rung 92..500 in full.
6. LEMMA T: the D1 block identity against the letter-level carry sum
   on random skeletons; S(w_s) = C0 + C1*(2/3)^s fitted from s = 0, 1
   and verified exactly at every family member (exact Fractions).
7. The trichotomy: brute survivor-set classification over random
   small-cell families and every prime p | Delta, p >= 5 - zero
   violations; every branch realized, including the deterministic
   all-survive family at p = 7, cell (6,12) (S values 3619..889).
8. The all-survive branch at the corner primes: freshly constructed
   93-block two-block translate families with C0 == C1 == 0 - at
   p = 13 | Delta_47 on the level-47 corner cell and at p = 17218217
   on the level-43 corner cell, each with a million-member family at
   rung 93, sampled members all surviving, and a perturbation control
   (separator - 1 breaks the degeneracy).
9. The flicker family: the closed form (gamma_f, alpha_f) verified
   letter-level at small cells; at the corner prime its generic
   strata realize the one-class branch (s*(91) = 16607313,
   s*(92) = 1216692 by BSGS), its degenerate strata
   (f == 0 mod ord_p(8/9), ord = 8609108 = (p-1)/2) are whole-family
   kills, and its all-survive branch is empty because
   3^K - 2^K == 10992628 != 0 (mod p).

Runtime: ~10 s with --quick; the full run (the m = 92..500 per-rung
monotonicity sweep and the larger trichotomy scan) takes ~1 min.
"""

from __future__ import annotations

import math
import random
import sys
from collections.abc import Callable
from fractions import Fraction

from flint import arb, ctx

from tools import Checker, evidence_parser, log2_enclosure

# corner cells: the index-43/45/47 continued-fraction convergents of
# log2(3) (upper side), re-derived from scratch in part 1
Q43 = 205632218873398596256
P43 = 325919355854421968365
Q45 = 31150961018190238869556
P45 = 49373105075258054570781
Q47 = 1752190149218482586763461
P47 = 2777155680644301964114340
P_CORNER = 17218217
ORD_2 = 40609
ORD_89 = 8609108
RESIDUE_LEDGER = 5853653
RESIDUE_TF = 10992628

# the pinned ceiling model (SdW band): ceiling(m) = 1.4784 * m * (log2 3)^m
CEIL_C_NUM = 14784
CEIL_C_DEN = 10000

ENCLOSURE_BITS = 2200
ARB_PREC = 1024


# ----------------------------------------------------------------- part 1
# corner ladder from scratch


def cf_interval(lo: Fraction, hi: Fraction, max_terms: int = 260) -> list[int]:
    """Certified partial quotients shared by every x in [lo, hi]."""
    terms = []
    for _ in range(max_terms):
        alo, ahi = int(lo), int(hi)
        if alo != ahi:
            break
        terms.append(alo)
        flo, fhi = lo - alo, hi - ahi
        if flo == 0 or fhi == 0:
            break
        lo, hi = 1 / fhi, 1 / flo
    return terms


def convergents(terms: list[int]) -> tuple[list[int], list[int]]:
    """Compute continued-fraction convergent numerators and denominators."""
    h = [terms[0], terms[0] * terms[1] + 1]
    k = [1, terms[1]]
    for n in range(2, len(terms)):
        h.append(terms[n] * h[-1] + h[-2])
        k.append(terms[n] * k[-1] + k[-2])
    return h, k


def ladder_cells(
    h: list[int], k: list[int], terms: list[int], hi: Fraction
) -> list[tuple[int, int, int, int]]:
    """Upper-side ladder: upper convergents + semiconvergent fans."""
    cells = []
    for n in range(1, len(terms) - 2):
        if h[n] - k[n] * hi > 0:
            cells.append((k[n], h[n], n, 0))
            for i in range(1, terms[n + 2]):
                cells.append((k[n] + i * k[n + 1], h[n] + i * h[n + 1], n, i))
    cells.sort()
    return cells


# ----------------------------------------------------------------- part 2
# certified ball-arithmetic log2 and the census


def log2_arb(n: int, ln2: arb) -> arb:
    """Certified base-2 logarithm of a positive integer."""
    return arb(n).log() / ln2


def census_bits(m: int, q: int, p: int, ln2: arb) -> arb:
    """W(m) at cell (q, p): log2 of the exact m-block word census."""
    return log2_arb(math.comb(q - 1, m - 1), ln2) + log2_arb(
        math.comb(p - q - 1, m - 1), ln2
    )


def rounds_to(val: arb, target_int: int, scale: int) -> bool:
    """Certify that val lies strictly in ((target_int - 0.5)/scale, (target_int + 0.5)/scale)."""
    lo = arb(2 * target_int - 1) / (2 * scale)
    hi = arb(2 * target_int + 1) / (2 * scale)
    return bool(lo < val) and bool(val < hi)


def is_prime(n: int) -> bool:
    """Trial-division primality test."""
    if n < 2:
        return False
    f = 2
    while f * f <= n:
        if n % f == 0:
            return False
        f += 1
    return True


def order_mod(a: int, p: int, group_order: int, prime_factors: tuple[int, ...]) -> int:
    """Multiplicative order of a mod p given the group order's factors."""
    o = group_order
    for q in prime_factors:
        while o % q == 0 and pow(a, o // q, p) == 1:
            o //= q
    return o


# ----------------------------------------------------------------- part 3
# words, blocks, Lemma T


def s_word(word: tuple[int, ...]) -> int:
    """Exact carry sum S(w) = sum_i 3^{K-1-i} 2^{c_i}."""
    s, e = 0, 0
    for a in word:
        s = 3 * s + (1 << e)
        e += a
    return s


def blocks_to_word(ks: list[int], ls: list[int]) -> tuple[int, ...]:
    """Expand block lengths and separator lengths into an exponent word."""
    w: list[int] = []
    for k, sep in zip(ks, ls, strict=True):
        w += [1] * (k - 1) + [sep + 1]
    return tuple(w)


def s_blocks(ks: list[int], ls: list[int]) -> int:
    """The D1 block form S = sum_b 3^{K>b} 2^{A<b} (3^{k_b} - 2^{k_b})."""
    s, alt, kgt = 0, 0, sum(ks)
    for k, sep in zip(ks, ls, strict=True):
        kgt -= k
        s += 3**kgt * 2**alt * (3**k - 2**k)
        alt += k + sep
    return s


def s_blocks_mod(ks: list[int], ls: list[int], p: int) -> int:
    """The D1 block form mod p, exponents reduced mod p - 1."""
    e = p - 1
    s, alt, kgt = 0, 0, sum(ks)
    for k, sep in zip(ks, ls, strict=True):
        kgt -= k
        s = (
            s
            + pow(3, kgt % e, p)
            * pow(2, alt % e, p)
            * (pow(3, k % e, p) - pow(2, k % e, p))
        ) % p
        alt += k + sep
    return s


def family_fit(s_at: Callable[[int], int]) -> tuple[Fraction, Fraction]:
    """C0, C1 with S(w_s) = C0 + C1*(2/3)^s, fitted exactly from s = 0, 1."""
    s0, s1 = Fraction(s_at(0)), Fraction(s_at(1))
    c1 = (s1 - s0) / (Fraction(2, 3) - 1)
    return s0 - c1, c1


def bsgs(base: int, target: int, p: int, order: int) -> int | None:
    """Discrete log of target in <base> mod p, or None if outside."""
    mm = math.isqrt(order) + 1
    table: dict[int, int] = {}
    cur = 1
    for a in range(mm):
        table.setdefault(cur, a)
        cur = cur * base % p
    giant = pow(pow(base, mm, p), p - 2, p)
    g = target % p
    for b in range(mm + 1):
        if g in table:
            return b * mm + table[g]
        g = g * giant % p
    return None


def construct_all_survive(
    k_cell: int, a_cell: int, p: int, m_blocks: int, fam: int, ord2: int, seed: int
) -> dict[str, object] | None:
    """A rung-m_blocks two-block translate family with C0 == C1 == 0 mod p.

    Blocks 0 and 1 are the transfer pair; the separator after block 0
    is ord_p(2), forcing C1 == 0 (adjacent closed form
    C1 = 3^{K-k1} 2^{k1} (2^{l1} - 1)); the separator after block 1 is
    the discrete-log knob that forces C0 == 0; the last block and last
    separator absorb the cell. Retries re-randomize k1 and the filler
    blocks until the dlog target lands in <2>.
    """
    rng = random.Random(seed)
    tau = 2 * pow(3, p - 2, p) % p
    for attempt in range(20000):
        k1 = rng.randint(1, 40)
        ks = [k1, fam + 1, *(rng.randint(1, 9) for _ in range(m_blocks - 3)), 0]
        ls = [ord2, 0, *(rng.randint(1, 9) for _ in range(m_blocks - 3)), 0]
        ks[-1] = k_cell - sum(ks[:-1])

        def s_of_u(u: int, ks_ref: list[int] = ks, ls_ref: list[int] = ls) -> int:
            ls2 = list(ls_ref)
            ls2[1] = u
            ls2[-1] = 1  # S is independent of the last separator
            return s_blocks_mod(ks_ref, ls2, p)

        s0, s1 = s_of_u(0), s_of_u(1)
        z = (s1 - s0) % p  # S(u) = x + 2^u z
        x = (s0 - z) % p
        if z == 0:
            if x != 0:
                continue
            u = 1
        else:
            target = (-x) * pow(z, p - 2, p) % p
            if target == 0:
                continue
            u_found = bsgs(2, target, p, ord2)
            if u_found is None:
                continue
            u = ord2 if u_found == 0 else u_found
        ls[1] = u
        ls[-1] = a_cell - k_cell - sum(ls[:-1])

        def s_fam(
            s: int,
            ls_use: list[int] | None = None,
            ks_ref: list[int] = ks,
            ls_ref: list[int] = ls,
        ) -> int:
            ks2 = list(ks_ref)
            ks2[0] += s
            ks2[1] -= s
            return s_blocks_mod(ks2, ls_use or ls_ref, p)

        f0, f1 = s_fam(0), s_fam(1)
        c1 = (f1 - f0) * pow(tau - 1, p - 2, p) % p
        c0 = (f0 - c1) % p
        if c0 == 0 and c1 == 0:
            samples = [0, 1, 2, fam // 2, fam - 1, fam]
            samples += [rng.randrange(fam) for _ in range(20)]
            survivors = all(s_fam(s) == 0 for s in samples)
            ls_pert = list(ls)
            ls_pert[0] = ord2 + 1
            control = any(s_fam(s, ls_pert) != 0 for s in range(6))
            legal = (
                min(ks) >= 1
                and min(ls) >= 1
                and sum(ks) == k_cell
                and sum(ks) + sum(ls) == a_cell
                and ks[1] - fam >= 1
            )
            return {
                'survivors': survivors,
                'control': control,
                'legal': legal,
                'attempt': attempt,
                'k1': k1,
                'u': u,
            }
    return None


def flicker_blocks(
    k_cell: int, a_cell: int, s: int, f: int
) -> tuple[list[int], list[int]]:
    """The stratum-f flicker family: (s, 2, .., 2, K-s-2(f-1); 1^f, A-K-f)."""
    ks = [s] + [2] * (f - 1) + [k_cell - s - 2 * (f - 1)]
    ls = [1] * f + [a_cell - k_cell - f]
    return ks, ls


# ----------------------------------------------------------------- main


def main() -> None:
    """Run all L531 verification checks and exit with status 0 iff all pass."""
    parser = evidence_parser(__doc__.splitlines()[0])
    args = parser.parse_args()
    ctx.prec = ARB_PREC
    ln2 = arb(2).log()
    l3_arb = arb(3).log() / ln2
    ceil_c = arb(CEIL_C_NUM) / CEIL_C_DEN
    checker = Checker()
    rng = random.Random(531)

    # part 1: the corner ladder from scratch
    lo, hi = log2_enclosure(3, ENCLOSURE_BITS)
    terms = cf_interval(lo, hi)
    checker.check('enclosure certifies >= 215 CF terms', len(terms) >= 215)
    h, k = convergents(terms)
    checker.check('level-43 corner cell reproduced', (k[43], h[43]) == (Q43, P43))
    checker.check('level-45 corner cell reproduced', (k[45], h[45]) == (Q45, P45))
    checker.check('level-47 corner cell reproduced', (k[47], h[47]) == (Q47, P47))
    checker.check(
        'levels 43/45/47/49 are upper-side cells',
        all(h[n] - k[n] * hi > 0 for n in (43, 45, 47, 49)),
    )
    checker.check(
        'small upper convergents certified by 2^p vs 3^q',
        all(3 ** k[n] < 2 ** h[n] for n in (1, 3, 5, 7, 9, 11, 13) if n < len(terms)),
    )

    # part 2: ledger prime and deficit arithmetic
    checker.check('17218217 is prime', is_prime(P_CORNER))
    r2, r3 = pow(2, P43, P_CORNER), pow(3, Q43, P_CORNER)
    checker.check('17218217 | Delta_43, residue 5853653', r2 == r3 == RESIDUE_LEDGER)
    checker.check(
        'p - 1 = 2^3 * 53 * 40609, 40609 prime',
        P_CORNER - 1 == 2**3 * 53 * ORD_2 and is_prime(ORD_2),
    )
    checker.check(
        'ord_p(2) = 40609',
        order_mod(2, P_CORNER, P_CORNER - 1, (2, 53, ORD_2)) == ORD_2,
    )
    tau = 2 * pow(3, P_CORNER - 2, P_CORNER) % P_CORNER
    checker.check(
        'ord_p(2/3) = p - 1 (2/3 primitive root)',
        order_mod(tau, P_CORNER, P_CORNER - 1, (2, 53, ORD_2)) == P_CORNER - 1,
    )
    ledger = log2_arb(P_CORNER, ln2)
    checker.check('ledger = 24.0374 bits', rounds_to(ledger, 240374, 10000))
    w92 = census_bits(92, Q43, P43, ln2)
    w93 = census_bits(93, Q43, P43, ln2)
    checker.check(
        'W(92) = 11279.7041 (exact binomial census)', rounds_to(w92, 112797041, 10000)
    )
    checker.check('Def_word(92) = 11255.667', rounds_to(w92 - ledger, 11255667, 1000))
    checker.check('W(93) - W(92) = 121.14', rounds_to(w93 - w92, 12114, 100))

    # part 3: the quadratic envelope
    env = 2 * l3_arb.log() / ln2
    checker.check('2*log2(log2 3) = 1.32890', rounds_to(env, 132890, 100000))
    ladder = ladder_cells(h, k, terms, hi)

    def ceiling(m: int) -> arb:
        return ceil_c * m * (l3_arb**m)

    def corner(m: int) -> tuple[int, int, int, int]:
        cm = ceiling(m)
        best = None
        for q, p, n, i in ladder:
            if bool(arb(q) <= cm):
                best = (q, p, n, i)
            elif bool(arb(q) > cm):
                break
            else:
                msg = f'ambiguous ceiling comparison at m={m}, q={q}'
                raise ValueError(msg)
        if best is None:
            msg = f'no corner found for m={m}'
            raise ValueError(msg)
        return best

    c500 = corner(500)
    checker.check(
        'corner(500) is the index-209 convergent', (c500[2], c500[3]) == (209, 0)
    )
    w500 = census_bits(500, c500[0], c500[1], ln2)
    checker.check('W(500) = 332284.1', rounds_to(w500, 3322841, 10))
    checker.check(
        'W(500) tracks the envelope within 0.1 pct',
        bool(abs(w500 / (env * 500**2) - 1) < arb(1) / 1000),
    )

    # part 4: the corner ladder
    for level, expect in ((43, 91), (45, 102), (47, 111), (49, 120)):
        m = 1
        while bool(ceiling(m) < k[level]):
            m += 1
        checker.check(
            f'entry rung of the level-{level} corner is {expect}', m == expect
        )

    def log2_threshold(q: int, p: int) -> arb:
        d = arb(p) - arb(q) * l3_arb
        return -(d * ln2).expm1().log() / ln2

    t45_bits = log2_threshold(Q45, P45)
    t45 = arb(2) ** t45_bits
    checker.check(
        'T(conv45) = 2.505629422e24 = 2^81.0514',
        rounds_to(t45 / arb(10) ** 24, 2505629422, 10**9)
        and rounds_to(t45_bits, 810514, 10000),
    )

    prev_corner: tuple[int, int] | None = None
    prev_bits = arb(0)
    monotone = True
    top = 500 if not args.quick else 140
    sample = list(range(92, top + 1))
    for m in sample:
        q, p, _, _ = corner(m)
        if prev_corner == (q, p):
            continue
        bits = log2_threshold(q, p)
        if prev_corner is not None and not bool(bits >= prev_bits):
            monotone = False
        prev_corner = (q, p)
        prev_bits = bits
    checker.check(f'corner thresholds nondecreasing, m = 92..{top}', monotone)

    # part 5: Lemma T - D1 identity and translate rigidity, exact
    n_ident = 200 if args.quick else 600
    ok = True
    for _ in range(n_ident):
        m = rng.randint(1, 5)
        ks = [rng.randint(1, 4) for _ in range(m)]
        ls = [rng.randint(1, 3) for _ in range(m)]
        s_exact = s_blocks(ks, ls)
        ok = ok and s_word(blocks_to_word(ks, ls)) == s_exact
        ok = ok and all(s_exact % p == s_blocks_mod(ks, ls, p) for p in (5, 7, 11, 13))
    checker.check(f'D1 block identity letter-exact on {n_ident} skeletons', ok)

    n_fam = 150 if args.quick else 500
    ok, done = True, 0
    while done < n_fam:
        m = rng.randint(2, 6)
        ks = [rng.randint(1, 6) for _ in range(m)]
        ls = [rng.randint(1, 3) for _ in range(m)]
        i, j = sorted(rng.sample(range(m), 2))
        if ks[j] < 3:
            continue

        def s_at(
            s: int,
            ks_ref: list[int] = ks,
            ls_ref: list[int] = ls,
            i_ref: int = i,
            j_ref: int = j,
        ) -> int:
            ks2 = list(ks_ref)
            ks2[i_ref] += s
            ks2[j_ref] -= s
            return s_blocks(ks2, ls_ref)

        c0, c1 = family_fit(s_at)
        ok = ok and all(
            Fraction(s_at(s)) == c0 + c1 * Fraction(2, 3) ** s for s in range(ks[j])
        )
        done += 1
    checker.check(
        f'Lemma T exact (fit at s = 0,1; predict all) on {n_fam} families', ok
    )

    # part 6: the trichotomy and its realized branches
    n_scan = 400 if args.quick else 2000
    viol = 0
    branches = {'empty': 0, 'everything': 0, 'one_class': 0}
    for _ in range(n_scan):
        m = rng.randint(2, 5)
        ks = [rng.randint(1, 5) for _ in range(m)]
        ls = [rng.randint(1, 3) for _ in range(m)]
        delta = 2 ** (sum(ks) + sum(ls)) - 3 ** sum(ks)
        if delta <= 0:
            continue
        i, j = sorted(rng.sample(range(m), 2))
        if ks[j] < 4:
            continue
        for p in (5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43):
            if delta % p:
                continue
            ord_tau = 1
            t = 2 * pow(3, p - 2, p) % p
            x = t
            while x != 1:
                x = x * t % p
                ord_tau += 1
            surv = set()
            for s in range(ks[j]):
                ks2 = list(ks)
                ks2[i] += s
                ks2[j] -= s
                if s_blocks(ks2, ls) % p == 0:
                    surv.add(s)
            if len(surv) == ks[j]:
                branches['everything'] += 1
            elif not surv:
                branches['empty'] += 1
            else:
                classes = {s % ord_tau for s in surv}
                full = {s for s in range(ks[j]) if s % ord_tau in classes}
                if len(classes) == 1 and surv == full:
                    branches['one_class'] += 1
                else:
                    viol += 1
    checker.check(
        f'trichotomy scan: 0 violations over {sum(branches.values())}'
        ' (family, prime) pairs',
        viol == 0,
    )
    checker.check(
        f'all three branches realized in the random scan ({branches})',
        all(v > 0 for v in branches.values()),
    )

    family_7 = [s_word(blocks_to_word([1 + s, 5 - s], [3, 3])) for s in range(5)]
    checker.check(
        'p = 7 all-survive family at cell (6,12): S = 3619, 2485, '
        '1729, 1225, 889, all divisible by 7',
        family_7 == [3619, 2485, 1729, 1225, 889] and all(v % 7 == 0 for v in family_7),
    )
    checker.check(
        'cell (6,12): Delta = 3367 = 7*13*37 and S(w_0) = 3619 = 7*11*47',
        2**12 - 3**6 == 3367 == 7 * 13 * 37 and family_7[0] == 3619 == 7 * 11 * 47,
    )

    # part 7: all-survive families at the corner primes, rung 93
    checker.check(
        '13 | Delta_47 at the level-47 corner cell', pow(2, P47, 13) == pow(3, Q47, 13)
    )
    r13 = construct_all_survive(Q47, P47, 13, 93, 10**6, 12, seed=1)
    checker.check(
        'constructed million-member all-survive family at p = 13, '
        'level-47 corner, rung 93 (sampled members all survive; '
        'legal skeleton; perturbation control)',
        r13 is not None and r13['survivors'] and r13['control'] and r13['legal'],
    )
    rc = construct_all_survive(Q43, P43, P_CORNER, 93, 10**6, ORD_2, seed=1)
    checker.check(
        'constructed million-member all-survive family at the '
        'corner prime 17218217, level-43 corner, rung 93 '
        '(sampled members all survive; legal skeleton; '
        'perturbation control)',
        rc is not None and rc['survivors'] and rc['control'] and rc['legal'],
    )

    # part 8: the flicker family at the corner prime
    ok = True
    for kc, ac, f in ((40, 64, 4), (60, 95, 6), (30, 48, 3)):
        gamma = Fraction(3**kc - 2 ** (kc + f))
        alpha = Fraction(3 ** (kc + 2)) * (1 - Fraction(8, 9) ** f)
        for s in (2, 3, 5, 7):
            ks, ls = flicker_blocks(kc, ac, s, f)
            ok = ok and (
                Fraction(s_word(blocks_to_word(ks, ls)))
                == gamma + alpha * Fraction(2, 3) ** s
            )
    checker.check(
        'flicker closed form gamma_f + alpha_f (2/3)^s letter-exact at small cells', ok
    )
    p, e = P_CORNER, P_CORNER - 1
    r89 = 8 * pow(9, p - 2, p) % p
    o89 = order_mod(r89, p, e, (2, 53, ORD_2))
    checker.check(
        'ord_p(8/9) = 8609108 = (p-1)/2, a multiple of ord_p(2)',
        o89 == ORD_89 == e // 2 and o89 % ORD_2 == 0,
    )
    g0 = (pow(3, Q43 % e, p) - pow(2, Q43 % e, p)) % p
    checker.check(
        '3^K - 2^K == 10992628 != 0 (mod p): the flicker '
        'all-survive branch is empty at every stratum',
        g0 == RESIDUE_TF != 0,
    )
    for f, expect in ((91, 16607313), (92, 1216692)):
        gam = (pow(3, Q43 % e, p) - pow(2, (Q43 + f) % e, p)) % p
        alp = pow(3, (Q43 + 2) % e, p) * (1 - pow(r89, f % o89, p)) % p
        s_star = bsgs(tau, (-gam) * pow(alp, p - 2, p) % p, p, e)
        checker.check(
            f'flicker stratum f = {f}: one-class branch with s* = {expect}',
            alp != 0 and s_star == expect,
        )
    f_deg = o89
    alp_deg = pow(3, (Q43 + 2) % e, p) * (1 - pow(r89, f_deg % o89, p)) % p
    gam_deg = (pow(3, Q43 % e, p) - pow(2, (Q43 + f_deg) % e, p)) % p
    checker.check(
        'flicker degenerate stratum f = 8609108 is a whole-family '
        'kill (alpha == 0, gamma != 0): the empty branch at the '
        'corner prime',
        alp_deg == 0 and gam_deg != 0,
    )

    sys.exit(checker.finish())


if __name__ == '__main__':
    main()
