"""Machine evidence for L139 (tie-forcing theorem).

The theorem is prose over all n and needs no computation; this
evidence exercises every structural fact its proof stands on, on
exact finite instances (integers only, no floats):

1. STEP 3 (-1 self-loop realized): for every modulus M on the grid,
   with P = lcm(4, M): every n = -1 mod 2P is odd and
   T(n) = 3Pk - 1 = -1 mod P exactly.
2. STEP 5 (the CRT walk): with P = 2^v P' (P' odd, v >= 2),
   h = 3^(-v) mod 2^v, u = u0 + 2^v P' m for
   u0 = CRT[0 mod P', h mod 2^v]: each n(u) = 2^v u - 1 is
   = -1 mod P with v_2(n+1) = v exactly; its first v T-steps are
   odd and follow n_j = 3^j u 2^(v-j) - 1; each n_j sits in a class
   rho_j mod P independent of m; the landing class rho_v is
   = 0 mod W = 2^v.
3. STEP 6 (halving cycles): from b0 = rho_v / W mod P', the orbit
   of b0 under multiplication by 2^(-1) mod P' closes into a pure
   cycle; every edge W b_i -> W b_(i+1) is realized by the AP
   n = 2W b_(i+1) mod 2P, whose members satisfy class(n) = W b_i,
   class(n/2) = W b_(i+1), n = 0 mod 2W, n = 0 mod 8,
   v_2(n+1) = 0, n/2 = 0 mod 4, v_2(n/2 + 1) = 0.
4. THE WEAKNESS EXAMPLE: A(n) = n * [3 | n] is weakly T-monotone
   for 2 <= n <= NMAX (exact), and every even n with 3 not dividing
   n is a tie A(n) = A(n/2); every such n = 0 mod 4 carries flat
   v_2 data (v_2(n+1) = 0 = v_2(n/2 + 1)), as the theorem predicts.
5. v_2-STEP FACTS F1-F3 (consumed by L140) for 2 <= n <= NMAX:
   n odd => v_2(T(n)+1) = v_2(n+1) - 1; n = 0 mod 4 =>
   v_2(n+1) = 0 = v_2(T(n)+1); n = 2 mod 4 => v_2(n+1) = 0 and
   v_2(T(n)+1) >= 1.
6. KEY PERIODICITY (consumed by L140 shape (b)): for K <= 6,
   min(v_2(n+1), K) is a function of n mod 2^(K+1) (table built
   from the first period, verified for n <= NMAX).
7. MUTATION PROBE (walk): running the Step-5 walk from the wrong
   odd CRT residue h + 2 in place of h = 3^(-v) mod 2^v is caught —
   the landing class is never = 0 mod W.
8. MUTATION PROBE (sign): under the 3n-1 shortcut
   T'(n) = (3n-1)/2, the class -1 mod P is NOT a self-loop (it maps
   to -2 mod P); the self-loop sits at +1 mod P instead. This is
   the one place the proof consumes the sign of the additive
   constant.

The modulus grid includes both the author-style grid
{1, 2, 3, 4, 8, 12, 16, 24, 36, 48, 60, 96, 384} and the off-grid
moduli {5, 7, 20, 30, 40, 56, 112} from the independent attack
program (see the refute_tie_forcing door), so P covers v = 2..7
with odd parts 1, 3, 5, 7, 9, 15, 21, 45.

Run: python3 main.py [--quick]. Exit 0 iff every check passes.
Measured runtime: full about 1.2 s, quick about 0.1 s.
Exact integer arithmetic; stdlib plus tools only.
"""

import math
import sys

from tools import Checker, evidence_parser

MODULI = [1, 2, 3, 4, 5, 7, 8, 12, 16, 20, 24, 30, 36, 40, 48, 56,
          60, 96, 112, 384]


def t_shortcut(n):
    return n // 2 if n % 2 == 0 else (3 * n + 1) // 2


def t_cousin(n):
    return n // 2 if n % 2 == 0 else (3 * n - 1) // 2


def v2(n):
    v = 0
    while n % 2 == 0:
        n //= 2
        v += 1
    return v


def crt(r1, m1, r2, m2):
    """Smallest nonnegative solution of x = r1 mod m1, x = r2 mod m2
    for coprime m1, m2."""
    if math.gcd(m1, m2) != 1:
        return None
    return (r1 * m2 * pow(m2, -1, m1)
            + r2 * m1 * pow(m1, -1, m2)) % (m1 * m2)


def split_p(modulus):
    """P = lcm(4, M) = W * P' with W = 2^v, P' odd, v >= 2 (the
    lcm with 4 guarantees v >= 2, and P' = P / 2^v is odd by
    construction)."""
    big_p = math.lcm(4, modulus)
    v = v2(big_p)
    return big_p, v, 2 ** v, big_p // 2 ** v


def check_selfloop(n_instances, t_map=t_shortcut):
    """Leg 1 predicate: every n = -1 mod 2P is odd with
    T(n) = -1 mod P, on every grid modulus."""
    for modulus in MODULI:
        big_p = split_p(modulus)[0]
        for k in range(1, n_instances + 1):
            n = 2 * big_p * k - 1
            if n % 2 != 1:
                return False
            if t_map(n) % big_p != big_p - 1:
                return False
    return True


def walk_landing(modulus, n_instances, h_shift=0):
    """Run the Step-5 walk for one modulus; return the fixed class
    sequence rho_0..rho_v mod P, or None on any failure. h_shift=2
    is the mutation probe (wrong odd CRT residue)."""
    big_p, v, w, p_odd = split_p(modulus)
    h = (pow(3, -v, w) + h_shift) % w
    u0 = crt(0, p_odd, h, w)
    if u0 is None or u0 == 0:
        u0 = (u0 or 0) + w * p_odd  # keep u positive
    rho = None
    for m in range(n_instances):
        u = u0 + w * p_odd * m
        if u % 2 != 1:
            return None
        n = w * u - 1
        if n % big_p != big_p - 1 or v2(n + 1) != v:
            return None
        seq = [n % big_p]
        nj = n
        for j in range(v):
            if nj % 2 != 1:
                return None
            nj = t_shortcut(nj)
            if nj != 3 ** (j + 1) * u * 2 ** (v - j - 1) - 1:
                return None
            seq.append(nj % big_p)
        if rho is None:
            rho = seq
        elif seq != rho:
            return None
    return rho


def check_walk(n_instances, h_shift=0):
    """Leg 2 predicate: the walk runs v odd steps through fixed
    classes and lands = 0 mod W, on every grid modulus."""
    for modulus in MODULI:
        big_p, v, w, _ = split_p(modulus)
        rho = walk_landing(modulus, n_instances, h_shift=h_shift)
        if rho is None:
            return False
        if rho[0] != big_p - 1 or rho[v] % w != 0:
            return False
    return True


def check_walk_lands_nonzero(n_instances):
    """Leg 7 predicate (mutation): with the wrong odd residue h + 2
    the walk still runs but the landing class is never = 0 mod W."""
    for modulus in MODULI:
        _, v, w, _ = split_p(modulus)
        rho = walk_landing(modulus, n_instances, h_shift=2)
        if rho is None:
            return False  # the walk itself must still run
        if rho[v] % w == 0:
            return False  # landing must be caught as wrong
    return True


def check_halving_cycles(n_instances):
    """Leg 3 predicate: the halving cycle closes and every edge
    carries witnesses with the claimed class and 2-adic data.
    Returns (ok, total_edges)."""
    total_edges = 0
    for modulus in MODULI:
        big_p, v, w, p_odd = split_p(modulus)
        rho = walk_landing(modulus, 2)
        if rho is None:
            return False, 0
        b0 = (rho[v] // w) % p_odd
        inv2 = pow(2, -1, p_odd) if p_odd > 1 else 0
        cycle = [b0]
        b = (b0 * inv2) % p_odd
        while b != b0:
            cycle.append(b)
            b = (b * inv2) % p_odd
            if len(cycle) > p_odd:
                return False, 0
        t = len(cycle)
        for i in range(t):
            b_i, b_next = cycle[i], cycle[(i + 1) % t]
            if (2 * b_next - b_i) % p_odd != 0:
                return False, 0
            base = (2 * w * b_next) % (2 * big_p)
            for k in range(n_instances):
                n = base + 2 * big_p * k
                if n == 0:
                    continue
                half = n // 2
                if (n % (2 * w) != 0 or n % big_p != (w * b_i) % big_p
                        or t_shortcut(n) != half
                        or half % big_p != (w * b_next) % big_p
                        or n % 8 != 0 or v2(n + 1) != 0
                        or half % 4 != 0 or v2(half + 1) != 0):
                    return False, 0
            total_edges += 1
    return True, total_edges


def check_example(nmax):
    """Leg 4 predicate: A(n) = n * [3 | n] is weakly T-monotone and
    ties on every halving step off 3Z, with flat v_2 data on the
    0-mod-4 steps. Returns (ok, flat_ties)."""
    flat_ties = 0
    for n in range(2, nmax + 1):
        t = t_shortcut(n)
        a_n = n if n % 3 == 0 else 0
        a_t = t if t % 3 == 0 else 0
        if a_n < a_t:
            return False, 0
        if n % 2 == 0 and n % 3 != 0:
            if a_n != a_t:
                return False, 0
            if n % 4 == 0:
                if v2(n + 1) != 0 or v2(t + 1) != 0:
                    return False, 0
                flat_ties += 1
    return flat_ties > 0, flat_ties


def check_v2_facts(nmax):
    """Leg 5 predicate: the v_2-step facts F1-F3."""
    for n in range(2, nmax + 1):
        t = t_shortcut(n)
        if n % 2 == 1:
            if v2(t + 1) != v2(n + 1) - 1:
                return False
        elif n % 4 == 0:
            if v2(n + 1) != 0 or v2(t + 1) != 0:
                return False
        else:
            if v2(n + 1) != 0 or v2(t + 1) < 1:
                return False
    return True


def check_key_periodicity(nmax, kmax):
    """Leg 6 predicate: min(v_2(n+1), K) is periodic mod 2^(K+1)."""
    for cutoff in range(1, kmax + 1):
        period = 2 ** (cutoff + 1)
        table = [min(v2(n + 1), cutoff) for n in range(1, period + 1)]
        for n in range(1, nmax + 1):
            if min(v2(n + 1), cutoff) != table[(n - 1) % period]:
                return False
    return True


def check_sign_probe(n_instances):
    """Leg 8 predicate: under the 3n-1 shortcut the -1 class is not
    a self-loop (it maps to -2 mod P) and the self-loop sits at
    +1 mod P instead."""
    for modulus in MODULI:
        big_p = split_p(modulus)[0]
        for k in range(1, n_instances + 1):
            n = 2 * big_p * k - 1
            if t_cousin(n) % big_p != big_p - 2:
                return False
            m = 2 * big_p * k + 1
            if t_cousin(m) % big_p != 1:
                return False
    return True


def main():
    arguments = evidence_parser(
        'Verify the structural facts of L139 (tie-forcing): the -1 '
        'self-loop, the CRT walk into the 0-mod-W classes, the halving '
        'cycles with flat-v_2 witnesses, the weakness example, the '
        'v_2-step facts, key periodicity, and mutation probes.'
    ).parse_args()
    nmax = 10 ** 4 if arguments.quick else 10 ** 6
    checker = Checker()

    checker.check(
        f'-1 self-loop realized on {len(MODULI)} moduli x 8 instances',
        check_selfloop(8))
    checker.check(
        f'CRT walk: v odd steps, classes fixed across instances, '
        f'landing = 0 mod W on {len(MODULI)} moduli x 4 instances',
        check_walk(4))
    ok_cycles, edges = check_halving_cycles(4)
    checker.check(
        f'halving cycles: closure and per-edge witnesses = 0 mod 2W, '
        f'= 0 mod 8, flat v_2 ({edges} edges across {len(MODULI)} moduli)',
        ok_cycles and edges > 0)
    ok_example, flat_ties = check_example(nmax)
    checker.check(
        f'weakness example A = n * [3|n]: weakly T-monotone on '
        f'[2, {nmax}] with {flat_ties} flat-v_2 ties on 0-mod-4 steps',
        ok_example)
    checker.check(
        f'v_2-step facts F1-F3 on [2, {nmax}]',
        check_v2_facts(nmax))
    checker.check(
        f'key periodicity: min(v_2(n+1), K) is a function of '
        f'n mod 2^(K+1) for K <= 6 on [1, {nmax}]',
        check_key_periodicity(nmax, 6))
    checker.check(
        'mutation probe: the walk from the wrong odd CRT residue h + 2 '
        'never lands = 0 mod W',
        check_walk_lands_nonzero(4))
    checker.check(
        'mutation probe: under the 3n-1 shortcut the -1 class is not a '
        'self-loop; the self-loop sits at +1 (the sign the proof sees)',
        check_sign_probe(8))
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
