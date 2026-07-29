#!/usr/bin/env python3
"""Evidence for L90 (polynomial trajectory impossibility).

Corroboration, not proof-bearing (the claim's proof is prose and
self-contained): this script exercises the three load-bearing
arithmetic facts the proof consumes, the mirror-rig sign datum, and
mutation controls showing each leg can fail.

What this checks
----------------
1. Chain-family arithmetic (the Step 3 object): for
   n_i(m) = 3^i 2^(K+1-i) m - 1, T(n_i) = n_(i+1) for 1 <= i < K,
   every n_i is odd, and n_i = -1 (mod 3) for every i >= 1 (all
   chain classes are good), over a grid of K and m.
2. The primitive-root fact (the Step P object): ord(2) mod 3^B =
   2 3^(B-1) = phi(3^B) for B = 1..b_max (so <2> is the full unit
   group of Z/3^B), plus the valuation ladder that proves it:
   v_3(2^(2 3^j) - 1) = j + 1 for j <= b_max - 1.
3. Coprime-to-3 closure under T (the Step C object): no n < n_max
   with 3 not dividing n has 3 dividing T(n), plus the two residue
   cases as exact congruences.
4. The mirror sign datum: the +1 chain n'_i = 3^i 2^(K+1-i) m + 1
   satisfies T'(n'_i) = n'_(i+1) under the 3n-1 shortcut T' of L42,
   and the -1 chain does NOT propagate under T' (first-step break)
   -- sign enters through WHICH arithmetic progression carries the
   chains, the sign-gate-visible datum.
5. Mutation falsifiability: (a) the +1 chain under T breaks at the
   first step; (b) a corrupted order table (phi(3^B) off by one) is
   rejected; (c) the closure search on the mutated map
   T_bad(n) = (3n + 3)/2 (odd case) finds violations immediately.

Exact integer arithmetic only; deterministic, no sampling, no
floats. Built on the shared ``tools`` harness (Checker transcript,
standard --quick flag).

Runtime: ~0.07 s (--quick), ~0.09 s (default = full).
"""

import sys

from tools import Checker, evidence_parser


def shortcut(n):
    """The 3n+1 shortcut map T (L17 map convention)."""
    return (3 * n + 1) // 2 if n % 2 else n // 2


def mirror_shortcut(n):
    """The 3n-1 shortcut map T' (the L42 mirror rig)."""
    return (3 * n - 1) // 2 if n % 2 else n // 2


def bad_shortcut(n):
    """Mutated odd branch (3n+3)/2: breaks coprime-to-3 closure."""
    return (3 * n + 3) // 2 if n % 2 else n // 2


def chain(k, m, offset):
    """The chain n_i = 3^i 2^(K+1-i) m + offset, i = 1..K."""
    return [3 ** i * 2 ** (k + 1 - i) * m + offset for i in range(1, k + 1)]


def check_chain_families(checker, ks, m_max):
    """Fact 1: chain identity, oddness, and goodness of every class."""
    ok = True
    for k in ks:
        for m in range(1, m_max + 1):
            ns = chain(k, m, -1)
            ok = ok and all(n % 2 == 1 for n in ns)
            ok = ok and all(n % 3 == 2 for n in ns)
            ok = ok and all(shortcut(ns[i]) == ns[i + 1]
                            for i in range(k - 1))
    checker.check(f'chain families: T(n_i) = n_(i+1), all n_i odd, '
                  f'all n_i = -1 mod 3, for K in {tuple(ks)}, '
                  f'm <= {m_max}', ok)


def check_primitive_root(checker, b_max):
    """Fact 2: 2 is a primitive root mod 3^B, via order and ladder."""
    ok_order = True
    for b in range(1, b_max + 1):
        modulus = 3 ** b
        phi = 2 * 3 ** (b - 1)
        order, power = 1, 2 % modulus
        while power != 1:
            power = power * 2 % modulus
            order += 1
        ok_order = ok_order and order == phi
    checker.check(f'ord(2) mod 3^B = 2 3^(B-1) = phi(3^B) for '
                  f'B = 1..{b_max} (<2> is the full unit group)',
                  ok_order)
    ok_ladder = True
    for j in range(b_max):
        value = 2 ** (2 * 3 ** j) - 1
        v3 = 0
        while value % 3 == 0:
            value //= 3
            v3 += 1
        ok_ladder = ok_ladder and v3 == j + 1
    checker.check(f'valuation ladder: v_3(2^(2 3^j) - 1) = j + 1 for '
                  f'j <= {b_max - 1}', ok_ladder)


def check_coprime_closure(checker, n_max):
    """Fact 3: coprime-to-3 is closed under T."""
    violations = [n for n in range(1, n_max)
                  if n % 3 and shortcut(n) % 3 == 0]
    checker.check(f'coprime-to-3 closure under T, n < {n_max} '
                  f'(zero violations expected)', not violations)
    # The two residue cases as exact congruences: for odd n coprime
    # to 3, 2 T(n) = 3n + 1 = 1 (mod 3); for even n, T(n) = n/2.
    ok = all((2 * shortcut(n) - 1) % 3 == 0
             for n in range(1, 400, 2) if n % 3)
    checker.check('odd-case congruence 2 T(n) = 1 (mod 3) on '
                  'coprime odd n < 400', ok)


def check_mirror_sign(checker, ks, m_max):
    """Fact 4: the +1 AP carries the chains for T', not for T."""
    ok_plus = True
    for k in ks:
        for m in range(1, m_max + 1):
            ns = chain(k, m, +1)
            ok_plus = ok_plus and all(n % 2 == 1 for n in ns)
            ok_plus = ok_plus and all(
                mirror_shortcut(ns[i]) == ns[i + 1] for i in range(k - 1))
    checker.check(f"mirror chains: T'(n'_i) = n'_(i+1) on the +1 AP "
                  f'for K in {tuple(ks)}, m <= {m_max}', ok_plus)
    broken = all(mirror_shortcut(chain(k, m, -1)[0]) != chain(k, m, -1)[1]
                 for k in ks for m in range(1, m_max + 1))
    checker.check("sign gate: the -1 chain does NOT propagate under "
                  "T' (first step breaks for every K, m in the grid)",
                  broken)


def check_mutation_controls(checker, k, m_max, n_max):
    """Fact 5: each leg fails on the mutated object."""
    broken = all(shortcut(chain(k, m, +1)[0]) != chain(k, m, +1)[1]
                 for m in range(1, m_max + 1))
    checker.check(f'mutation control: the +1 chain breaks under T at '
                  f'the first step (K = {k}, m <= {m_max})', broken)
    modulus, corrupted_phi = 27, 2 * 9 + 1
    order, power = 1, 2
    while power != 1:
        power = power * 2 % modulus
        order += 1
    checker.check('mutation control: a corrupted order table '
                  '(phi(27) off by one) is rejected',
                  order != corrupted_phi)
    hits = [n for n in range(1, n_max)
            if n % 3 and bad_shortcut(n) % 3 == 0]
    checker.check(f'mutation control: T_bad(n) = (3n+3)/2 violates '
                  f'coprime-to-3 closure (hits found below {n_max})',
                  bool(hits))


def main():
    arguments = evidence_parser('Evidence for L90 (polynomial '
                                'trajectory impossibility): the '
                                'chain-family, primitive-root, and '
                                'coprime-closure facts the proof '
                                'consumes, the mirror-rig sign '
                                'datum, and mutation controls.'
                                ).parse_args()
    quick = arguments.quick
    checker = Checker()

    if quick:
        check_chain_families(checker, ks=(3, 5), m_max=60)
        check_primitive_root(checker, b_max=5)
        check_coprime_closure(checker, n_max=10 ** 4)
        check_mirror_sign(checker, ks=(3, 5), m_max=60)
        check_mutation_controls(checker, k=5, m_max=60, n_max=200)
    else:
        check_chain_families(checker, ks=(3, 5, 8, 12), m_max=500)
        check_primitive_root(checker, b_max=8)
        check_coprime_closure(checker, n_max=10 ** 5)
        check_mirror_sign(checker, ks=(3, 5, 8, 12), m_max=500)
        check_mutation_controls(checker, k=8, m_max=500, n_max=200)

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
