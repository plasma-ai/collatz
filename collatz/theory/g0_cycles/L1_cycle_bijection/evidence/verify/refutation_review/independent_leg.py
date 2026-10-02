#!/usr/bin/env python3
"""Reviewer's independent leg for L1 (cycle bijection).

Route: SET-LEVEL, not traversal-order. A cycle is checked as a finite
set S with f(S) subset S, f|S injective, and one f-orbit covering S.
Phi and Psi are computed exactly as the statement defines them (set
difference / union with {m*u + b : u in S odd}). Both censuses (C-side
and T-side) are discovered independently by sweeping, then Phi and Psi
are checked as mutually inverse bijections between the two censuses,
with the odd-element and length assertions checked per cycle.

The proof's argument uses only: (i) m*u + b is even for odd u, (ii)
T(odd) = C(C(odd)) and T(even) = C(even), (iii) unique preimage within
a cycle, (iv) (m-1)u != -b (parity). All four hold for any odd m, b, on
Z \\ {0}. So the bijection is stress-tested on generalized families
that HAVE nontrivial cycles (3x+1 on Z-, 3x-1, 5x+1, 3x+5, 3x+7, 7x+1,
3x+11, 3x+13 ...) including T-cycles with consecutive odd elements,
which the positive 3x+1 census (only {1,2}) cannot exercise.

Exit 0 iff all checks pass.
"""

import sys


def c_map(m, b):
    return lambda x: x // 2 if x % 2 == 0 else m * x + b


def t_map(m, b):
    return lambda x: x // 2 if x % 2 == 0 else (m * x + b) // 2


def is_cycle_set(f, S):
    """Set-level cycle test: f maps S into S, injectively, as ONE orbit."""
    S = set(S)
    if not S:
        return False
    images = [f(x) for x in S]
    if any(y not in S for y in images):
        return False
    if len(set(images)) != len(S):
        return False
    x0 = next(iter(S))
    seen = {x0}
    x = f(x0)
    while x != x0:
        seen.add(x)
        x = f(x)
    return seen == S


def odd_elems(S):
    return {x for x in S if x % 2 != 0}


def phi(S, m, b):
    return frozenset(S) - {m * u + b for u in odd_elems(S)}


def psi(S, m, b):
    return frozenset(S) | {m * u + b for u in odd_elems(S)}


def census(f, radius, max_steps=2000):
    """All cycles of f reached from a start in [-R, R] \\ {0}, as frozensets."""
    found = set()
    for start in range(-radius, radius + 1):
        if start == 0:
            continue
        seen = set()
        x = start
        for _ in range(max_steps):
            if x in seen:
                cyc = {x}
                y = f(x)
                while y != x:
                    cyc.add(y)
                    y = f(y)
                found.add(frozenset(cyc))
                break
            seen.add(x)
            x = f(x)
    return found


failures = []


def check(name, ok, detail=''):
    tag = 'ok' if ok else 'FAIL'
    print(f'  [{tag}] {name}' + (f' -- {detail}' if detail and not ok else ''))
    if not ok:
        failures.append(name)
    return ok


def audit_family(m, b, radius):
    C = c_map(m, b)
    T = t_map(m, b)
    ccyc = census(C, radius)
    tcyc = census(T, radius)
    label = f'({m}x{b:+d})'
    check(f'{label}: every census member is a set-level cycle',
          all(is_cycle_set(C, S) for S in ccyc)
          and all(is_cycle_set(T, S) for S in tcyc))
    # Phi: C-cycles -> T-cycles, exactly onto the T-census
    phis = {phi(S, m, b) for S in ccyc}
    check(f'{label}: Phi(C-census) == T-census (|C|={len(ccyc)})',
          phis == tcyc, detail=f'Phi image {sorted(map(sorted, phis))} vs T {sorted(map(sorted, tcyc))}')
    psis = {psi(S, m, b) for S in tcyc}
    check(f'{label}: Psi(T-census) == C-census (|T|={len(tcyc)})',
          psis == ccyc)
    check(f'{label}: Psi o Phi = id on C-census',
          all(psi(phi(S, m, b), m, b) == S for S in ccyc))
    check(f'{label}: Phi o Psi = id on T-census',
          all(phi(psi(S, m, b), m, b) == S for S in tcyc))
    check(f'{label}: Phi(S) is a T-cycle for every C-cycle S',
          all(is_cycle_set(T, phi(S, m, b)) for S in ccyc))
    check(f'{label}: Psi(S) is a C-cycle for every T-cycle S',
          all(is_cycle_set(C, psi(S, m, b)) for S in tcyc))
    check(f'{label}: same odd elements and |Phi(S)| = p - w',
          all(odd_elems(phi(S, m, b)) == odd_elems(S)
              and len(phi(S, m, b)) == len(S) - len(odd_elems(S))
              for S in ccyc))
    check(f'{label}: D = {{mu+b : u odd}} subset of the C-cycle, |D| = w',
          all({m * u + b for u in odd_elems(S)} <= S
              and len({m * u + b for u in odd_elems(S)}) == len(odd_elems(S))
              for S in ccyc))
    check(f'{label}: E = {{mu+b : u odd}} disjoint from the T-cycle, |E| = w',
          all(not ({m * u + b for u in odd_elems(S)} & S)
              and len({m * u + b for u in odd_elems(S)}) == len(odd_elems(S))
              for S in tcyc))
    check(f'{label}: no C-cycle has two consecutive odd elements',
          all(all(C(u) % 2 == 0 for u in odd_elems(S)) for S in ccyc))
    check(f'{label}: every cycle has at least one odd element',
          all(odd_elems(S) for S in ccyc) and all(odd_elems(S) for S in tcyc))
    consec = sum(1 for S in tcyc for u in odd_elems(S) if T(u) % 2 != 0)
    print(f'      info {label}: T-cycles with consecutive odd pairs: {consec} pairs; '
          f'cycle sizes C={sorted(len(S) for S in ccyc)} T={sorted(len(S) for S in tcyc)}')
    return ccyc, tcyc


def main():
    # 3x+1 on Z (positive trivial + three negative cycles), the L1 family
    ccyc, tcyc = audit_family(3, 1, 20000)
    check('3x+1: trivial cycles correspond: Phi({1,4,2}) = {1,2}, Psi({1,2}) = {1,4,2}',
          phi({1, 4, 2}, 3, 1) == {1, 2} and psi({1, 2}, 3, 1) == {1, 4, 2})
    check('3x+1: {1,4,2} and {1,2} are set-level cycles of C and T',
          is_cycle_set(c_map(3, 1), {1, 4, 2}) and is_cycle_set(t_map(3, 1), {1, 2}))
    pos_c = {S for S in ccyc if min(S) > 0}
    pos_t = {S for S in tcyc if min(S) > 0}
    check('3x+1 on Z+: positive census is exactly the trivial cycles',
          pos_c == {frozenset({1, 4, 2})} and pos_t == {frozenset({1, 2})})
    check('3x+1: nontrivial <-> nontrivial (negative side, both directions)',
          all(phi(S, 3, 1) != frozenset({1, 2}) for S in ccyc if S != frozenset({1, 4, 2}))
          and all(psi(S, 3, 1) != frozenset({1, 4, 2}) for S in tcyc if S != frozenset({1, 2})))
    # generalized families with nontrivial cycles (proof uses only parity + unique preimage)
    for (m, b, r) in [(3, -1, 20000), (5, 1, 20000), (3, 5, 20000), (3, 7, 20000),
                      (7, 1, 5000), (3, 11, 20000), (3, 13, 20000), (3, -5, 20000),
                      (3, -7, 20000), (5, -1, 5000), (3, 17, 20000), (3, 19, 20000)]:
        audit_family(m, b, r)
    # minimum of a positive C-cycle is odd and survives Phi (supports "min-conditioned" bounds)
    check('5x+1 / 3x-1 / 3x+5 / 3x+7 on Z+: min of each positive C-cycle is odd, min preserved by Phi',
          all(min(S) % 2 != 0 and min(phi(S, m, b)) == min(S)
              for (m, b) in [(5, 1), (3, -1), (3, 5), (3, 7)]
              for S in census(c_map(m, b), 5000) if min(S) > 0))
    print('ALL PASS' if not failures else f'FAILURES: {failures}')
    return 0 if not failures else 1


if __name__ == '__main__':
    sys.exit(main())
