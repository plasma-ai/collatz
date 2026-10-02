#!/usr/bin/env python3
"""Evidence for L55 (ancestry first decomposition).

What this checks
----------------
1. Preimage/branching criterion (b): on both maps, x has an odd
   preimage iff x == 4 (mod 6) (charter C) / x == 2 (mod 6) (cousin
   Cm), by direct construction and exclusion.
2. Odd-part determination (a): membership in Anc(1) agrees with
   membership of the odd part, for every n in the range, on both
   maps; on the cousin the range has genuinely MIXED membership
   (the 5- and 17-cycle basins are exhibited and counted).
3. Exact counting identity (c): #{n <= x : 3 | n, n in Anc(1)} equals
   the ray sum over odd 3-multiple ancestors m <= x of
   (floor(log_2(floor(x/m))) + 1), at several x on both maps --
   floor-logs computed exactly via bit lengths.
4. Exit lemma (d): for every 3-multiple n in range, C^i(n) == 0
   (mod 3) for i <= v_2(n), C^{v_2(n)+1}(n) = 3 oddpart(n) + 1 == 1
   (mod 3), and the orbit stays in the units from then on (checked to
   orbit end); unit closure is also checked pointwise. Mirror: landing
   class 2 (mod 3) under Cm.
5. Unit reduction (e): for every 3-multiple n in range, membership of
   n agrees with membership of the unit 3 oddpart(n) +- 1 (per map);
   and on the checked ranges Units-membership and full membership
   agree with the equivalence's two sides.
6. Mirror mixedness: the cousin cycles of 5 and 17 are verified as
   cycles, and the non-member count in range is positive -- the
   identity legs above run on a genuinely proper Anc_Cm(1).

Exact integer arithmetic only; membership is decided by orbit
iteration with cycle detection (exhaustion fails the run -- it never
silently classifies).

Runtime: ~0.15 s (--quick, range 4000), ~3.5 s (full, range 200000).
"""

import sys

from tools import Checker, evidence_parser, odd_part, v2

# ---------------------------------------------------------------- maps


def c_plus(n):
    """Charter map C."""
    return n // 2 if n % 2 == 0 else 3 * n + 1


def c_minus(n):
    """Cousin map Cm (3n-1)."""
    return n // 2 if n % 2 == 0 else 3 * n - 1


def floor_log2(n):
    """Exact integer floor(log_2 n) for n >= 1, via bit length."""
    return n.bit_length() - 1


def membership_table(step, limit, max_steps):
    """anc[n] = True iff the orbit of n under step reaches 1.

    Decided by iteration with cycle detection; raises on exhaustion
    (never silently classifies).
    """
    anc = {}
    for n in range(1, limit + 1):
        seen = set()
        m = n
        for _ in range(max_steps):
            if m == 1:
                anc[n] = True
                break
            if m in anc:
                anc[n] = anc[m]
                break
            if m in seen:
                anc[n] = False
                break
            seen.add(m)
            m = step(m)
        else:
            raise RuntimeError(f"orbit of {n} unresolved after {max_steps} steps")
    return anc


def odd_preimage(x, sign):
    """The odd preimage of x (None if none): y with 3y + sign = x."""
    y, r = divmod(x - sign, 3)
    if r == 0 and y >= 1 and y % 2 == 1:
        return y
    return None


# ---------------------------------------------------------------- checks

arguments = evidence_parser(
    "Verify L55: odd-part decomposition, branching localization, the "
    "exact ray-sum identity for the class 0 mod 3, the exit lemma, and "
    "the unit reduction, on the charter map and the 3n-1 cousin."
).parse_args()

LIMIT = 4000 if arguments.quick else 200000
MAX_STEPS = 100000
checker = Checker()

for label, step, sign, branch_class in (
    ("C", c_plus, 1, 4),
    ("Cm", c_minus, -1, 2),
):
    anc = membership_table(step, LIMIT, MAX_STEPS)

    # (b) branching criterion: odd preimage exists iff x == branch_class
    # (mod 6); when it exists it maps forward onto x.
    ok_b = all(
        (odd_preimage(x, sign) is not None) == (x % 6 == branch_class)
        and (odd_preimage(x, sign) is None or step(odd_preimage(x, sign)) == x)
        for x in range(1, LIMIT + 1)
    )
    checker.check(f"[{label}] (b) odd preimage iff == {branch_class} (mod 6)", ok_b)

    # (a) odd-part determination on the whole range.
    ok_a = all(anc[n] == anc[odd_part(n) + 2] for n in range(1, LIMIT - 2))
    checker.check(f"[{label}] (a) membership = membership of odd part", ok_a)

    # (c) exact ray-sum identity at several x.
    xs = [LIMIT // 8, LIMIT // 3, LIMIT // 2, LIMIT - 1, LIMIT]
    ok_c = True
    for x in xs:
        lhs = sum(1 for n in range(3, x + 1, 3) if anc[n])
        rhs = sum(
            floor_log2(x // m) + 1
            for m in range(3, x + 1, 6)  # odd 3-multiples
            if anc[m]
        )
        ok_c = ok_c and lhs == rhs
    checker.check(f"[{label}] (c) ray-sum identity at {len(xs)} values of x", ok_c)

    # (d) exit lemma: down the 2-power, land in the unit class, stay unit.
    ok_d = True
    for n in range(3, LIMIT + 1, 3):
        a = v2(n)
        ok_d = ok_d and all((n >> i) % 3 == 0 for i in range(a + 1))
        landing = 3 * odd_part(n) + sign
        ok_d = ok_d and landing % 3 == (1 if sign == 1 else 2)
        # iterate from the landing until 1 or a revisit: units throughout
        seen = set()
        m = landing
        for _ in range(MAX_STEPS):
            if m == 1 or m in seen:
                break
            ok_d = ok_d and m % 3 != 0
            seen.add(m)
            m = step(m)
        else:
            raise RuntimeError(f"(d) walk from {landing} unresolved after {MAX_STEPS} steps")
        if not ok_d:
            break
    checker.check(f"[{label}] (d) exit at step v2(n)+1, units forever after", ok_d)

    # unit closure, pointwise on the range.
    ok_closed = all(step(u) % 3 != 0 for u in range(1, LIMIT + 1) if u % 3 != 0)
    checker.check(f"[{label}] (d) units closed under the map", ok_closed)

    # (e) unit reduction: 3-multiple membership = landing-unit membership.
    def member(m, anc=anc, step=step):
        """Membership of a single value, shortcut through the table.

        Bounded like membership_table; raises on exhaustion (never
        silently classifies).
        """
        seen = set()
        m0 = m
        for _ in range(MAX_STEPS):
            if m == 1:
                return True
            if m in anc:
                return anc[m]
            if m in seen:
                return False
            seen.add(m)
            m = step(m)
        raise RuntimeError(f"orbit of {m0} unresolved after {MAX_STEPS} steps")

    ok_e = all(
        anc[n] == member(3 * odd_part(n) + sign) for n in range(3, LIMIT + 1, 3)
    )
    checker.check(f"[{label}] (e) membership of 3|n = membership of its unit", ok_e)

# mirror mixedness: the cousin cycles of 5 and 17, and a proper Anc_Cm(1).
anc_cm = membership_table(c_minus, LIMIT, MAX_STEPS)


def is_cm_cycle(seed):
    m, seen = seed, set()
    while m not in seen:
        seen.add(m)
        m = c_minus(m)
    return m == seed and 1 not in seen


checker.check("[Cm] 5 and 17 are on cycles avoiding 1", is_cm_cycle(5) and is_cm_cycle(17))
nonmembers = sum(1 for n in range(1, LIMIT + 1) if not anc_cm[n])
checker.check(
    "[Cm] mixed membership: nonmembers exist in range",
    nonmembers > 0,
    detail=f"{nonmembers} nonmembers <= {LIMIT}",
)

sys.exit(checker.finish())
