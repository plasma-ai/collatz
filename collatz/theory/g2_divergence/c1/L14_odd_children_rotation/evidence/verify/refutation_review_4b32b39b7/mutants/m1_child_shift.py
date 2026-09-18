#!/usr/bin/env python3
"""Evidence for L14 (odd children rotation).

What this checks
----------------
1. Parameterization (0)/(1): for a sweep of odd u, the brute-force
   odd-child list (odd v with 3v + 1 = 2^k u, k scanned to a bound)
   equals the closed form v_t = (2^{eps+2t} u - 1)/3 with eps = 2 for
   u == 1 (mod 3), 1 for u == 2 (mod 3); 3-multiples have none.
2. Rotation (2): v_{t+1} = 4 v_t + 1 along every computed child list.
3. Full cycle (3): sigma(x) = 4x + 1 is a single 3^h-cycle on Z/3^h
   for h <= 7 (explicit orbit of 0 has period 3^h and hits every
   class); the inline valuation identity v_3(4^N - 1) = 1 + v_3(N)
   is checked numerically for N <= bound and via the order of 4 in
   (Z/3^h)* (= 3^{h-1}) for h <= 12.
4. Equidistribution (4): for sample u and offsets t, the 3^h
   consecutive children v_t..v_{t+3^h-1} realize every class mod 3^h
   exactly once, h <= 4.
5. Rigidity (R) sufficiency: for D <= 5 (quick) / D <= 8 (full),
   over every residue class mod 2*3^{J(D)} and shift multipliers
   1, 2, 7, 61, 199, the depth-D backward-tree shape (path-word set
   with E/O edge types, O admissible iff x == 4 (mod 6)) is constant
   on the class. Minimality witnesses: for each D in 2..6, two
   integers congruent mod 2*3^{J(D)-1} with different depth-D shapes
   are found by search.
6. The u = 1 self-loop: v_0(1) = 1 = u itself; tree children of 1
   are the t >= 1 list 5, 21, 85, ...
7. Cousin blocks (sign-blindness): mirrored parameterization
   w_t = (2^{eps_- + 2t} u + 1)/3 vs brute force (3v - 1 = 2^k u),
   rotation w_{t+1} = 4 w_t - 1, sigma_- a single 3^h-cycle mod 3^h
   (h <= 7), and the conjugation sigma_-(-z) == -sigma(z) mod 3^h.

Exact integer arithmetic only. Deterministic.
Runtime: ~0.1 s (--quick: u <= 999, N <= 729, D <= 5),
~0.2 s (default: u <= 4999, N <= 6561, D <= 8).
Exit 0 iff all checks pass.
"""

import sys

from tools import Checker, evidence_parser, vp


def eps(u, b):
    """Least admissible exponent: k >= 1 minimal with
    2^k u == b (mod 3) -- b = 1 for C, b = -1 (== 2 mod 3) for Cm."""
    return 1 if (2 * u - b) % 3 == 0 else 2


def children(u, b, count):
    """First `count` odd children of u under the (3n+b)-charter map:
    v_t = (2^{eps+2t} u - b) / 3."""
    e = eps(u, b)
    return [(2 ** (e + 2 * t + 2) * u - b) // 3 for t in range(count)]


def brute_children(u, b, k_max):
    """Odd v with 3v + b = 2^k u for some 1 <= k <= k_max, by scan."""
    out = []
    for k in range(1, k_max + 1):
        numerator = 2 ** k * u - b
        if numerator % 3 == 0:
            v = numerator // 3
            if v >= 1 and v % 2 == 1:
                out.append(v)
    return out


def check_parameterization(checker, label, b, u_max):
    """Legs 1-2 (and 7): closed form vs brute force, plus rotation."""
    k_max = 20
    formula_ok = rotation_ok = barren_ok = True
    for u in range(1, u_max + 1, 2):
        if u % 3 == 0:
            barren_ok &= brute_children(u, b, k_max) == []
            continue
        expected_count = (k_max - eps(u, b)) // 2 + 1
        vs = children(u, b, expected_count)
        formula_ok &= brute_children(u, b, k_max) == vs
        rotation_ok &= all(vs[t + 1] == 4 * vs[t] + b
                           for t in range(len(vs) - 1))
    checker.check(f'{label}: child formula = brute force (odd u <= {u_max}, '
                  f'k <= {k_max})', formula_ok)
    checker.check(f'{label}: 3-multiples have no odd children', barren_ok)
    checker.check(f'{label}: rotation v_(t+1) = 4 v_t + ({b})', rotation_ok)


def check_full_cycle(checker, label, b, h_max):
    """Leg 3 (and 7): sigma_b(x) = 4x + b is a single 3^h-cycle."""
    cycle_ok = True
    for h in range(1, h_max + 1):
        modulus = 3 ** h
        seen, x = set(), 0
        for _ in range(modulus):
            seen.add(x)
            x = (4 * x + b) % modulus
        cycle_ok &= x == 0 and len(seen) == modulus
    checker.check(f'{label}: sigma is a single 3^h-cycle mod 3^h '
                  f'(h <= {h_max})', cycle_ok)


def check_valuation_identity(checker, n_max):
    """Leg 3: v_3(4^N - 1) = 1 + v_3(N), numerically and by orders."""
    numeric_ok = all(vp(4 ** n - 1, 3) == 1 + vp(n, 3)
                     for n in range(1, n_max + 1))
    checker.check(f'valuation identity v3(4^N - 1) = 1 + v3(N), '
                  f'N <= {n_max}', numeric_ok)
    orders_ok = True
    for h in range(1, 13):
        modulus, order, power = 3 ** h, 1, 4 % 3 ** h
        while power != 1 % modulus:
            power = power * 4 % modulus
            order += 1
        orders_ok &= order == 3 ** max(h - 1, 0)
    checker.check('order of 4 mod 3^h is 3^(h-1) (h <= 12)', orders_ok)


def check_equidistribution(checker, h_max):
    """Leg 4: 3^h consecutive children hit every class exactly once."""
    ok = True
    for u in (1, 5, 7, 11, 25, 1001):
        if u % 3 == 0:
            continue
        for h in range(1, h_max + 1):
            window = 3 ** h
            for t0 in (0, 1, window - 1, window + 2):
                vs = children(u, 1, t0 + window)[t0:]
                ok &= sorted(v % window for v in vs) == list(range(window))
    checker.check(f'zero-error equidistribution over any 3^h consecutive '
                  f'children (h <= {h_max})', ok)


def tree_shape(m, depth):
    """Depth-D backward-tree shape of m: the frozen set of admissible
    path words in {E, O}* (E: x -> 2x always; O: x -> (x-1)/3 iff
    x == 4 (mod 6)), words encoded as strings."""
    shape, frontier = [], [('', m)]
    for _ in range(depth):
        next_frontier = []
        for word, x in frontier:
            next_frontier.append((word + 'E', 2 * x))
            if x % 6 == 4:
                next_frontier.append((word + 'O', (x - 1) // 3))
        frontier = next_frontier
        shape.extend(word for word, _ in frontier)
    return tuple(shape)


def j_exponent(depth):
    """J(D) = 1 + floor((D-1)/2)."""
    return 1 + (depth - 1) // 2


def check_rigidity(checker, d_max):
    """Leg 5: sufficiency over all residues mod 2*3^J(D) with several
    shifts, and minimality witnesses for D in 2..6."""
    sufficiency_ok = True
    for depth in range(1, d_max + 1):
        modulus = 2 * 3 ** j_exponent(depth)
        for residue in range(modulus):
            base = residue if residue >= 1 else modulus
            reference = tree_shape(base, depth)
            sufficiency_ok &= all(
                tree_shape(base + modulus * shift, depth) == reference
                for shift in (1, 2, 7, 61, 199))
    checker.check(f'rigidity sufficiency: shape constant on classes mod '
                  f'2*3^J(D), D <= {d_max}, shifts x1 x2 x7 x61 x199',
                  sufficiency_ok)

    witnesses_ok = True
    for depth in range(2, 7):
        coarse = 2 * 3 ** (j_exponent(depth) - 1)
        found = False
        for m in range(1, 20 * coarse):
            if tree_shape(m, depth) != tree_shape(m + coarse, depth):
                found = True
                break
        witnesses_ok &= found
    checker.check('rigidity minimality witnesses exist for D = 2..6 '
                  '(coarser modulus 2*3^(J(D)-1) fails)', witnesses_ok)


def check_self_loop(checker):
    """Leg 6: the u = 1 exception."""
    vs = children(1, 1, 4)
    checker.check('u = 1 self-loop: v_0 = 1 = u; tree children are '
                  't >= 1: 5, 21, 85', vs == [1, 5, 21, 85])


def check_conjugation(checker, h_max):
    """Leg 7: sigma_-(-z) == -sigma(z) mod 3^h."""
    ok = all((4 * (-z) - 1) % 3 ** h == (-(4 * z + 1)) % 3 ** h
             for h in range(1, h_max + 1) for z in range(3 ** h))
    checker.check(f'conjugation sigma_-(-z) == -sigma(z) mod 3^h '
                  f'(h <= {h_max})', ok)


def main():
    arguments = evidence_parser(
        'Verify L14: odd-child parameterization and rotation, single '
        '3^h-cycles, zero-error equidistribution, depth-D rigidity, the '
        'u = 1 self-loop, and the mirrored cousin blocks.'
    ).parse_args()
    quick = arguments.quick
    checker = Checker()
    check_parameterization(checker, 'C (3n+1)', 1, 999 if quick else 4999)
    check_full_cycle(checker, 'C (3n+1)', 1, 7)
    check_valuation_identity(checker, 729 if quick else 6561)
    check_equidistribution(checker, 4)
    check_rigidity(checker, 5 if quick else 8)
    check_self_loop(checker)
    check_parameterization(checker, 'Cm (3n-1) cousin', -1,
                           999 if quick else 4999)
    check_full_cycle(checker, 'Cm (3n-1) cousin', -1, 7)
    check_conjugation(checker, 7)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
