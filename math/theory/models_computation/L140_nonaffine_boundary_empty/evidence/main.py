"""Machine evidence for L140 (nonaffine boundary empty).

What this checks (see the claim page and _proof.md):

1. The v_2-step facts F1-F3: F1 (odd n: v_2(T(n)+1) drops by
   exactly 1), F2 (n == 0 mod 4: flat, v_2(n+1) = 0 = v_2(n/2+1)),
   F3 (n == 2 mod 4: v_2(n/2+1) >= 1, achieving every value >= 1).
2. Exact key periodicity: min(v_2(n+1), K) is a function of
   n mod 2^(K+1), with the class table (key j < K exactly on
   n == 2^j - 1 mod 2^(j+1); key K on n == -1 mod 2^K) — the
   shape-(b) reduction to per-residue affine.
3. Flat-tie kill instances: on every modulus of the grid, the
   realized halving cycle (seeded by the CRT walk landing, as in
   L139) carries edge instances with n == 0 mod 2W, n == 0 mod 8,
   and v_2(n+1) = 0 = v_2(n/2+1) — the shape-(a) demand
   f(0) > f(0), and equal capped keys on both endpoints for every
   cutoff (the shape-(b) reading of the same flatness).
4. Generalized-secondary constancy: refining the modulus to
   lcm(4, M, Q), each cycle edge fixes n mod Q across instances,
   so any B = g(n mod Q, min(v_2(n+1), K)) is constant per edge
   source and the lex demand around the t-edge cycle is a strictly
   descending cycle beta_0 > ... > beta_{t-1} > beta_0 (t >= 1
   verified).
5. The B = n scope note: on the -1 self-loop family every odd
   step increases n (T(n) = (3n+1)/2 > n).
6. Mutation probe: keying by n mod 2^(K-1) (below the exact
   period 2^K) collides — two members of one class with different
   keys — so the key observation's periodicity is genuinely
   2-adic, not an artifact of a generous modulus.
7. Mutation probe: the flat facts fail off the 0-mod-4 classes —
   on n == 2 mod 4 halving steps the image valuation is >= 1, so
   a flatness claim there is caught.

Exact integer arithmetic throughout; no floats. Quick mode runs
the same legs at reduced ranges. Measured runtime: quick about
0.1 s, full about 1.4 s.
"""

import math
import sys

from tools import Checker, evidence_parser

# The 13-modulus grid: the odd-part, 2-part, and mixed stress
# directions for the halving-cycle legs.
MODULI = [1, 2, 3, 4, 5, 6, 7, 8, 12, 16, 20, 24, 48]


def t_shortcut(n):
    return n // 2 if n % 2 == 0 else (3 * n + 1) // 2


def v2(n):
    v = 0
    while n % 2 == 0:
        n //= 2
        v += 1
    return v


def key(n, cutoff):
    return min(v2(n + 1), cutoff)


def crt(r1, m1, r2, m2):
    """Smallest nonnegative solution of x = r1 mod m1, x = r2 mod m2
    for coprime m1, m2."""
    if math.gcd(m1, m2) != 1:
        return None
    return (r1 * m2 * pow(m2, -1, m1)
            + r2 * m1 * pow(m1, -1, m2)) % (m1 * m2)


def split_p(modulus, extra=1):
    """P = lcm(4, modulus, extra) = W * P' with W = 2^v, P' odd,
    v >= 2."""
    big_p = math.lcm(4, modulus, extra)
    v = v2(big_p)
    return big_p, v, 2 ** v, big_p // 2 ** v


def walk_landing_class(modulus, extra=1):
    """Land the L139 CRT walk for one modulus: from n = -1 mod 2P
    with v_2(n+1) = v, run v odd steps; return the landing class
    (= 0 mod W) or None on failure."""
    big_p, v, w, p_odd = split_p(modulus, extra)
    h = pow(3, -v, w) % w
    u0 = crt(0, p_odd, h, w)
    if u0 is None or u0 == 0:
        u0 = (u0 or 0) + w * p_odd
    n = w * u0 - 1
    if n % big_p != big_p - 1 or v2(n + 1) != v:
        return None
    for _ in range(v):
        if n % 2 != 1:
            return None
        n = t_shortcut(n)
    return None if n % w != 0 else n % big_p


def halving_cycle(modulus, extra=1):
    """The realized halving cycle mod P = lcm(4, modulus, extra):
    classes W b_0 -> W b_1 -> ... with b_{i+1} = 2^{-1} b_i mod P',
    seeded at the walk landing. Returns (P, W, [b_0..b_{t-1}]) or
    None on failure."""
    big_p, _, w, p_odd = split_p(modulus, extra)
    landing = walk_landing_class(modulus, extra)
    if landing is None:
        return None
    b0 = (landing // w) % p_odd
    inv2 = pow(2, -1, p_odd) if p_odd > 1 else 0
    cycle = [b0]
    b = (b0 * inv2) % p_odd
    while b != b0:
        cycle.append(b)
        b = (b * inv2) % p_odd
        if len(cycle) > p_odd:
            return None
    return big_p, w, cycle


def edge_instances(big_p, w, b_next, n_instances):
    """The instance AP of an edge into W b_next: members
    n == 2 W b_next mod 2P (so n/2 == W b_next mod P)."""
    base = (2 * w * b_next) % (2 * big_p)
    out = []
    for k in range(n_instances):
        n = base + 2 * big_p * k
        if n != 0:
            out.append(n)
    return out


def check_v2_facts(nmax):
    """Leg 1 predicate: F1-F3 for 2 <= n <= nmax, plus F3's
    achievement of every value 1..8."""
    achieved = set()
    for n in range(2, nmax + 1):
        if n % 2 == 1:
            if v2(t_shortcut(n) + 1) != v2(n + 1) - 1:
                return False
        elif n % 4 == 0:
            if v2(n + 1) != 0 or v2(n // 2 + 1) != 0:
                return False
        else:
            if v2(n + 1) != 0 or v2(n // 2 + 1) < 1:
                return False
            achieved.add(v2(n // 2 + 1))
    return all(v in achieved for v in range(1, 9))


def check_key_periodicity(nmax, kmax):
    """Leg 2 predicate: key(n, K) = key(n mod 2^(K+1), K) for all
    n <= nmax, K <= kmax, with the exact class table."""
    for cutoff in range(0, kmax + 1):
        period = 2 ** (cutoff + 1)
        table = {r: key(r, cutoff) for r in range(period)}
        for j in range(cutoff):
            if table[(2 ** j - 1) % period] != j:
                return False
        if table[period - 1] != cutoff:
            return False
        for n in range(1, nmax + 1):
            if key(n, cutoff) != table[n % period]:
                return False
    return True


def check_flat_ties(n_instances, kmax):
    """Leg 3 predicate: every halving-cycle edge instance carries
    the flat data (n == 0 mod 2W and mod 8; v_2(n+1) = 0 =
    v_2(n/2+1); equal capped keys at both endpoints for every
    cutoff <= kmax). Returns (ok, total_edges)."""
    total_edges = 0
    for modulus in MODULI:
        hc = halving_cycle(modulus)
        if hc is None:
            return False, 0
        big_p, w, cycle = hc
        t = len(cycle)
        for i in range(t):
            b_i, b_next = cycle[i], cycle[(i + 1) % t]
            if (2 * b_next - b_i) % (big_p // w) != 0:
                return False, 0
            for n in edge_instances(big_p, w, b_next, n_instances):
                half = n // 2
                if (n % (2 * w) != 0 or n % 8 != 0
                        or n % big_p != (w * b_i) % big_p
                        or t_shortcut(n) != half
                        or half % big_p != (w * b_next) % big_p
                        or v2(n + 1) != 0 or v2(half + 1) != 0):
                    return False, 0
                for cutoff in range(0, kmax + 1):
                    if key(n, cutoff) != key(half, cutoff):
                        return False, 0
            total_edges += 1
    return True, total_edges


def check_secondary_constancy(n_instances, q_extra):
    """Leg 4 predicate: refining to P = lcm(4, M, Q), each edge of
    each cycle fixes n mod Q across its instances (so any
    B = g(n mod Q, min(v_2(n+1), K)) is constant per edge source),
    and each cycle has t >= 1 edges (the strictly-descending-cycle
    demand beta_0 > ... > beta_{t-1} > beta_0 is nonvacuous)."""
    for modulus in MODULI:
        hc = halving_cycle(modulus, extra=q_extra)
        if hc is None:
            return False
        big_p, w, cycle = hc
        t = len(cycle)
        if t < 1:
            return False
        for i in range(t):
            b_next = cycle[(i + 1) % t]
            residues = {n % q_extra
                        for n in edge_instances(big_p, w, b_next,
                                                n_instances)}
            if len(residues) != 1:
                return False
    return True


def check_b_equals_n_scope(n_instances):
    """Leg 5 predicate: on the -1 self-loop family (n = 2Pk - 1,
    P = lcm(4, M)), every member is odd with T(n) > n — the
    secondary B = n increases where the primary ties."""
    for modulus in MODULI:
        big_p = split_p(modulus)[0]
        for k in range(1, n_instances + 1):
            n = 2 * big_p * k - 1
            if n % 2 != 1 or t_shortcut(n) <= n:
                return False
    return True


def check_short_key_collides(nmax, kmax):
    """Leg 6 predicate (mutation): keying by n mod 2^(K-1) (below
    the exact period 2^K) collides for every cutoff
    1 <= K <= kmax — some class mod 2^(K-1) contains members with
    different keys, so the key genuinely consumes 2-adic data."""
    for cutoff in range(1, kmax + 1):
        period = 2 ** (cutoff - 1)
        seen = {}
        collided = False
        for n in range(1, nmax + 1):
            r, k_val = n % period, key(n, cutoff)
            if r in seen and seen[r] != k_val:
                collided = True
                break
            seen.setdefault(r, k_val)
        if not collided:
            return False
    return True


def check_flatness_fails_off_grid(nmax):
    """Leg 7 predicate (mutation): a flatness claim on the 2-mod-4
    halving steps is caught — there v_2(n/2+1) >= 1 always, and
    the F2 conclusion v_2(n/2+1) = 0 never holds."""
    for n in range(2, nmax + 1, 4):
        if v2(n // 2 + 1) == 0:
            return False
    return True


def main():
    arguments = evidence_parser(
        'Verify the arithmetic spine of L140 (nonaffine boundary '
        'empty): the v_2-step facts F1-F3, exact key periodicity of '
        'min(v_2(n+1), K) mod 2^(K+1), flat-tie kill instances on '
        'the realized halving cycles, generalized-secondary '
        'constancy, the B = n scope note, and mutation probes.'
    ).parse_args()
    quick = arguments.quick
    nmax = 10 ** 4 if quick else 10 ** 6
    n_instances = 3 if quick else 8
    kmax = 6

    checker = Checker()

    checker.check(
        f'v_2-step facts F1-F3 for n <= {nmax}, F3 achieving every '
        'value 1..8',
        check_v2_facts(nmax))

    checker.check(
        f'key periodicity: min(v_2(n+1), K) is exactly the class '
        f'table mod 2^(K+1), K <= {kmax}, n <= {nmax}',
        check_key_periodicity(nmax, kmax))

    ok_flat, edges = check_flat_ties(n_instances, kmax)
    checker.check(
        f'flat-tie kill instances: {edges} halving-cycle edges on '
        f'the {len(MODULI)}-modulus grid, all instances == 0 mod 8 '
        'with v_2(n+1) = 0 = v_2(n/2+1) and equal capped keys '
        f'(K <= {kmax}) at both endpoints',
        ok_flat and edges > 0)

    checker.check(
        'generalized secondaries: refined to lcm(4, M, 5), every '
        'edge fixes n mod 5 across instances (B constant per edge '
        'source; the cyclic descent demand is nonvacuous)',
        check_secondary_constancy(n_instances, 5))

    checker.check(
        'B = n scope note: the -1 self-loop family is odd with '
        'T(n) > n at every member',
        check_b_equals_n_scope(n_instances))

    checker.check(
        f'mutation probe: keying by n mod 2^(K-1) (below the exact '
        f'period 2^K) collides for every 1 <= K <= {kmax}',
        check_short_key_collides(nmax, kmax))

    checker.check(
        f'mutation probe: flatness fails off the 0-mod-4 classes '
        f'(v_2(n/2+1) >= 1 on every 2-mod-4 halving step, '
        f'n <= {nmax})',
        check_flatness_fails_off_grid(nmax))

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
