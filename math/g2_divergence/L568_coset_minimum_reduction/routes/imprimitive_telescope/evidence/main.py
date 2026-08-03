#!/usr/bin/env python3
"""Exact witness censuses and fiber-product identity checks at the two
imprimitive cells (130,82) = 2*(65,41) and (110,66) = 22*(5,3).

Self-contained, stdlib-only, exact integer arithmetic throughout.  The
membership machinery is the corpus's certified quotient convention: local
subgroup membership at every prime-power part plus generalized-CRT
compatibility of local discrete logarithms, with every local order derived
from an embedded, product-checked factorization and re-verified by direct
exponentiation.  The census convention is the deep-regime convention of the
sibling route's census engine: with P = ord_D(2) and v = ceil(log2(P)),
enumerate every odd y with 1 <= y <= H = floor((D-1)/2^v) and test +y
("plus") and -y ("twin") for membership in the diagonal subgroup <2> of
(Z/D)^*; group members into chains by the least power 3^s lying in <2>;
nonanchor roots are the chain roots different from 1.

Checks pinned here (each an assert; exit 0 is the recorded verdict):

1. (130,82): D = (2^65 - 3^41)(2^65 + 3^41) exactly; the census domain has
   exactly 47,532 odd values; the plus census is exactly the 3^2-anchor
   chain {1, 9, 81, 729, 6561, 59049} together with the TWO nonanchor
   roots 21903 and 91171; the twin census is empty.  Two roots on one
   sign refute the at-most-one-nonanchor-root law at this cell.
2. (130,82) mutation: dropping the cross-block dlog-compatibility leg of
   the fiber-product identity (membership mod D1 = 2^65 - 3^41 AND mod
   C = 2^65 + 3^41 separately, no compatibility) admits 17 values of the
   47,532 -- including 9 spurious values the full identity rejects -- so
   the compatibility leg is load-bearing.
3. (110,66): D = 2^110 - 3^66 with 2^5 - 3^3 = 5 dividing it; the census
   domain has exactly 1,023,613 odd values; the three recorded plus
   members {1, 180999, 294849} are members and the control 3 is not; the
   least power of 3 in <2> is 3^66, so both nontrivial members are
   nonanchor roots -- two roots on one sign refute the law at this cell.
   (The exhaustive 1,023,613-value scan re-runs from
   util/full_scan_110_66.py; this driver pins the root memberships and
   the domain size.)

The embedded prime factors are checked by product and by every order
identity; they are not re-certified by a primality proof here.
"""

from __future__ import annotations

import math
from collections import Counter, defaultdict

# --- embedded certified tables ------------------------------------------

D1_FACTORS = {19: 1, 29: 1, 17021: 1, 44835377399: 1}          # 2^65 - 3^41
C_FACTORS = {5: 1, 1091: 1, 13449401379393197: 1}              # 2^65 + 3^41
F110 = {5: 1, 23: 1, 59: 1, 10370141: 1, 25549723: 1,
        704878942127449: 1}                                     # 2^110 - 3^66

PM1 = {
    5: {2: 2},
    19: {2: 1, 3: 2},
    23: {2: 1, 11: 1},
    29: {2: 2, 7: 1},
    59: {2: 1, 29: 1},
    1091: {2: 1, 5: 1, 109: 1},
    17021: {2: 2, 5: 1, 23: 1, 37: 1},
    10370141: {2: 2, 5: 1, 11: 1, 47137: 1},
    25549723: {2: 1, 3: 3, 11: 1, 43013: 1},
    44835377399: {2: 1, 7: 3, 953: 1, 68581: 1},
    704878942127449: {2: 3, 3: 1, 11: 1, 31: 1, 47: 1, 2099: 1, 873049: 1},
    13449401379393197: {2: 2, 7: 1, 4373: 1, 8713: 1, 12606593: 1},
}

# --- certified membership machinery (corpus quotient convention) ---------


def product(factors: dict[int, int] | Counter[int]) -> int:
    result = 1
    for prime, exponent in factors.items():
        result *= prime**exponent
    return result


def exact_order_from_multiple(base: int, modulus: int, factors: Counter[int]) -> int:
    order = product(factors)
    assert pow(base, order, modulus) == 1
    for prime in sorted(factors):
        for _ in range(factors[prime]):
            if pow(base, order // prime, modulus) == 1:
                order //= prime
            else:
                break
    for prime in Counter(dict.fromkeys([p for p in factors if order % p == 0], 1)):
        if order % prime == 0:
            assert pow(base, order // prime, modulus) != 1
    return order


def components(factors: dict[int, int]) -> list[dict[str, int]]:
    parts = []
    for prime, exponent in factors.items():
        modulus = prime**exponent
        assert product(PM1[prime]) == prime - 1
        ff = Counter(PM1[prime])
        ff[prime] += exponent - 1
        parts.append({"modulus": modulus,
                      "order": exact_order_from_multiple(2, modulus, ff)})
    return parts


def tiny_log(base: int, target: int, order: int, modulus: int) -> int | None:
    value = 1
    for exponent in range(order):
        if value == target:
            return exponent
        value = value * base % modulus
    return None


def local_member(value: int, parts: list[dict[str, int]]) -> bool:
    return all(
        math.gcd(value, part["modulus"]) == 1
        and pow(value, part["order"], part["modulus"]) == 1
        for part in parts
    )


def diagonal_member(value: int, parts: list[dict[str, int]]) -> bool:
    if not local_member(value, parts):
        return False
    reduced_logs: dict[tuple[int, int], int | None] = {}
    for left_index, left in enumerate(parts):
        for right_index in range(left_index + 1, len(parts)):
            right = parts[right_index]
            common = math.gcd(left["order"], right["order"])
            if common == 1:
                continue
            logs = []
            for index, part in ((left_index, left), (right_index, right)):
                key = (index, common)
                if key not in reduced_logs:
                    quotient = part["order"] // common
                    reduced_logs[key] = tiny_log(
                        pow(2, quotient, part["modulus"]),
                        pow(value, quotient, part["modulus"]),
                        common,
                        part["modulus"],
                    )
                logs.append(reduced_logs[key])
            if logs[0] is None or logs[0] != logs[1]:
                return False
    return True


def chains(values: list[int], anchor: int) -> list[dict[str, object]]:
    value_set = set(values)
    grouped: defaultdict[int, list[int]] = defaultdict(list)
    for value in values:
        root = value
        while root % anchor == 0 and root // anchor in value_set:
            root //= anchor
        grouped[root].append(value)
    return [{"root": root, "members": sorted(members)}
            for root, members in sorted(grouped.items())]


def nonanchor_roots(chain_rows: list[dict[str, object]]) -> list[int]:
    return [int(row["root"]) for row in chain_rows if row["root"] != 1]


def census_frame(D: int, parts: list[dict[str, int]]) -> tuple[int, int, int]:
    order = math.lcm(*(part["order"] for part in parts))
    assert pow(2, order, D) == 1
    v = (order - 1).bit_length()
    return order, v, (D - 1) // 2**v


# --- check 1: the (130,82) census ----------------------------------------

D1 = 2**65 - 3**41
C = 2**65 + 3**41
D130 = 2**130 - 3**82
assert D130 == D1 * C
assert product(D1_FACTORS) == D1
assert product(C_FACTORS) == C

parts130 = components(D1_FACTORS | C_FACTORS)
order130, v130, H130 = census_frame(D130, parts130)
assert (H130 + 1) // 2 == 47532

anchor_exp = next(s for s in range(1, 83)
                  if diagonal_member(pow(3, s, D130), parts130))
assert anchor_exp == 2
anchor130 = 3**anchor_exp

plus130 = [y for y in range(1, H130 + 1, 2) if diagonal_member(y, parts130)]
twin130 = [y for y in range(1, H130 + 1, 2)
           if diagonal_member((-y) % D130, parts130)]
assert plus130 == [1, 9, 81, 729, 6561, 21903, 59049, 91171]
assert twin130 == []
plus_chains = chains(plus130, anchor130)
roots130 = nonanchor_roots(plus_chains)
assert roots130 == [21903, 91171]
assert len(roots130) == 2  # the refutation: two nonanchor roots on one sign
print(f"(130,82): domain {(H130+1)//2} odd values; plus census {plus130}; "
      f"twin empty; nonanchor roots {roots130} -- law refuted")

# --- check 2: the fiber-product mutation ----------------------------------

parts_d1 = components(D1_FACTORS)
parts_c = components(C_FACTORS)
blocks_only = [
    y for y in range(1, H130 + 1, 2)
    if diagonal_member(y % D1, parts_d1) and diagonal_member(y % C, parts_c)
]
assert len(blocks_only) == 17
assert set(plus130) < set(blocks_only)
assert all(diagonal_member(y, parts130) == (y in set(plus130))
           for y in blocks_only)
print(f"(130,82) mutation: block memberships alone admit {len(blocks_only)}; "
      f"cross-block dlog compatibility rejects "
      f"{len(blocks_only) - len(plus130)} of them -- leg load-bearing")

# --- check 3: the (110,66) roots ------------------------------------------

D110 = 2**110 - 3**66
assert D110 % (2**5 - 3**3) == 0
assert product(F110) == D110
parts110 = components(F110)
order110, v110, H110 = census_frame(D110, parts110)
assert (H110 + 1) // 2 == 1023613

anchor_exp110 = next(s for s in range(1, 67)
                     if diagonal_member(pow(3, s, D110), parts110))
assert anchor_exp110 == 66  # no proper power of 3 lies in <2>: chains trivial
for member in (1, 180999, 294849):
    assert diagonal_member(member, parts110)
assert not diagonal_member(3, parts110)
assert not diagonal_member((-1) % D110, parts110)
print(f"(110,66): domain {(H110+1)//2} odd values; recorded plus members "
      f"{{1, 180999, 294849}} verified, control 3 rejected; anchor exponent "
      f"{anchor_exp110} -- both nontrivial members are nonanchor roots; "
      f"law refuted (full scan: util/full_scan_110_66.py)")

print("ALL CHECKS PASS")
