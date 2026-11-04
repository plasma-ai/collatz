#!/usr/bin/env python3
# evidence: entry
"""Independent finite attacks on the fifteen-generator reduction.

Subject: fixed_generators.md, Target and conventions through Fifteen individual
generators, frozen 2026-11-04 at 00:03 UTC. All mathematical inputs are embedded.
Run from the repository root:
  python3 wiki/research/models_computation/ct_finite_orbits/evidence/verify/fixed_15/check.py
The same command with python3 -O must also succeed. Standard library only;
integer and rational arithmetic throughout. Expected runtime: under one minute.

Coverage: the displayed bases; finite CRT/nondivisor examples; direct interpreter
reader and decoder traces; bounded arbitrary states; exhaustive small functional
graphs with both connector phases; canonical progression maps on signed payloads.
These are defect searches, not finite substitutes for the general proof. Neither
machine universality nor the prime-existence theorem is proved by this program.
Each --defect choice intentionally violates a tested obligation and must exit
nonzero. The default run also requires all of these mutations to be rejected.
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction
from itertools import combinations, product
from math import gcd, isqrt, prod


class Failure(Exception):
    """A failed mathematical obligation, also active under python -O."""


def need(condition, message):
    if not condition:
        raise Failure(message)


PRIMES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29)
BASES = (
    3234846616, 4313128821, 5175754585, 3696967561, 5881539301,
    995337421, 4947412471, 3405101701, 3375492121, 3792578791,
)
PHASE = {"B": (0, 0), "C": (0, 1), "D": (1, 0)}


def crt(congruences):
    """Incrementally solve coprime congruences, returning canonical residue."""
    value, period = 0, 1
    for residue, modulus in congruences:
        need(modulus > 0 and gcd(period, modulus) == 1, "noncoprime CRT")
        value += period * (((residue - value) * pow(period, -1, modulus)) % modulus)
        period *= modulus
    need(0 <= value < period, "CRT residue not canonical")
    return value, period


def validate_bases(primes=PRIMES, bases=BASES):
    need(len(primes) == len(bases), "base count")
    for i, base in enumerate(bases):
        need(base > 1, "base is not greater than one")
        for j, prime in enumerate(primes):
            need(base % prime == int(i != j), "auxiliary-prime congruence")
    for left, right in combinations(bases, 2):
        need(gcd(left, right) == 1, "whole bases share a factor")


def check_bases():
    validate_bases()
    for i, base in enumerate(BASES):
        residue, _ = crt([(int(i != j), p) for j, p in enumerate(PRIMES)])
        need(base == residue, "displayed base is not the least positive CRT value")


def small_primes(limit):
    flags = [True] * (limit + 1)
    flags[:2] = [False, False]
    for p in range(2, isqrt(limit) + 1):
        if flags[p]:
            for q in range(p * p, limit + 1, p):
                flags[q] = False
    return tuple(p for p in range(2, limit + 1) if flags[p])


def prime_tuple(k):
    """A bounded search for test inputs; exhaustion is a failure, not evidence."""
    primes = small_primes(3000)
    for index, p0 in enumerate(primes[:-k]):
        if p0 < 30:
            continue
        ps = primes[index + 1:index + 1 + k]
        pk = ps[-1]
        allowed = tuple(p for p in primes[:index + 1]
                        if p * p > pk and pk // p == p0 // p)
        for start in range(len(allowed)):
            rs = allowed[start:]
            if len(rs) <= 3 or rs[-1] != p0:
                continue
            d = sum(p0 // p for p in rs)
            if 3 * (d + k) < p0 - 3 and pk - rs[0] < 3 * d:
                return rs, ps, d
    raise Failure(f"test tuple search exhausted for k={k}")


def arithmetic_code(rs, ps, values, weaken_powers=False):
    selected = set(rs + ps)
    congruences = [(2, p) for p in rs]
    congruences += list(zip(values, ps))
    for p in small_primes(ps[-1]):
        if p not in selected:
            power = p
            while power * p <= ps[-1] and not weaken_powers:
                power *= p
            congruences.append((0, power))
    value, period = crt(congruences)
    if value < 2:
        value += period
    if weaken_powers and value % 4 == 0:
        value += period
    return value


def verify_nondivisors(N, rs, ps, d, values):
    actual = [m for m in range(1, ps[-1] + 1) if N % m]
    listed = rs + ps
    for t in range(1, ps[-1] + 1):
        need(sum(t // p for p in listed) == sum(m <= t for m in actual),
             f"nondivisor count wrong at t={t}")
    need(actual[d:d + len(ps)] == list(ps), "instruction nondivisor indices")
    for p, value in zip(ps, values):
        need(N % p == value, "instruction CRT residue")


def check_prime_code(weaken_powers=False):
    cases = 0
    marker_residues = set()
    for k in range(2, 7):
        rs, ps, d = prime_tuple(k)
        need(rs[0] > 3 and rs[0] ** 2 > ps[-1], "prime lower bound")
        need(sum(ps[-1] // p for p in rs + ps) == d + k, "H endpoint")
        for marker in range(k):
            rstar = 1 if ps[marker] % 3 == 2 else 3
            marker_residues.add(rstar)
            # Every ordinary test targets 1, so its zero exit also exists.
            values = [3 * (d + 1) + (i % 3) for i in range(k)]
            values[marker] = ps[marker] - rstar
            need((values[marker] - 1) % 3 == 0, "marker code modulo three")
            for i, (p, value) in enumerate(zip(ps, values)):
                need(0 < value < p, "CRT code outside positive residues")
                if i != marker:
                    rho = p - value
                    need(0 < rho < rs[0], "ordinary residual bound")
                    if i % 3 == 1:
                        need(rho >= 5 and rho > rstar, "zero-Y residual")
            N = arithmetic_code(rs, ps, values, weaken_powers)
            verify_nondivisors(N, rs, ps, d, values)
            cases += 1
    need(marker_residues == {1, 3}, "both marker residues were not tested")
    return cases


def check_source_illustration():
    """Recompute the unused numerical illustration on printed page 292."""
    excluded = {59, 61, 67, 101, 149, 151, 197, 199, 307}
    rs = tuple(p for p in small_primes(587) if p >= 53 and p not in excluded)
    ps = (593, 599, 601, 607, 613, 617)
    need(len(rs) == 83, "source illustration prime count")
    N = arithmetic_code(rs, ps, (2,) * len(ps))
    counts = tuple(sum(N % m != 0 for m in range(1, t + 1)) for t in (587, 617))
    need(counts == (189, 195), "source illustration nondivisor counts")
    need(counts == tuple(sum(t // p for p in rs + ps) for t in (587, 617)),
         "source illustration counting routes disagree")
    return counts


@dataclass(frozen=True)
class Rule:
    source: str
    guards: tuple
    delta: tuple
    target: str


def make_rule(source, guards, changes, target):
    return Rule(source, tuple(guards), tuple(changes.get(i, 0) for i in range(6)), target)


def rules(n, rstar, defect=None):
    # Work coordinates: R0,R2,R4,R5,R6,R7.
    result = [
        make_rule("B", [(3, "eq", 0)], {}, "C"),
        make_rule("B", [(3, "ge", 1)], {3: -1, 4: 1}, "B"),
        make_rule("C", [(4, "eq", 0)], {}, "B"),
        make_rule("C", [(4, "ge", 1), (5, "ge", 1)], {3: 1, 4: -1, 5: -1}, "C"),
        make_rule("C", [(4, "eq", 1), (5, "eq", 0)], {3: 1, 5: n}, "B"),
        make_rule("C", [(4, "ge", 2), (5, "eq", 0), (2, "eq", 0)], {4: -1}, "D"),
        make_rule("C", [(4, "ge", 2), (5, "eq", 0), (2, "ge", 1)],
                  {2: -1, 3: 1, 5: n}, "B"),
        make_rule("D", [(3, "eq", 0), (1, "eq", 0), (5, "eq", 0), (4, "ge", rstar)],
                  {4: -rstar, 5: n}, "B"),
        make_rule("D", [(3, "eq", 0), (1, "ge", 1), (2, "ge", 1), (5, "eq", 0)],
                  {1: -1, 2: -1, 4: 1, 5: n}, "B"),
        make_rule("D", [(3, "eq", 1), (2, "ge", 1), (5, "eq", 0)],
                  {0: 1, 1: 1, 2: -1, 3: -1, 4: 1, 5: n}, "B"),
        make_rule("D", [(3, "eq", 2), (0, "eq", 0), (5, "eq", 0)],
                  {2: 1, 3: -2, 4: 1, 5: n}, "B"),
        make_rule("D", [(3, "eq", 2), (0, "ge", 1), (5, "eq", 0)],
                  {0: -1, 3: -2, 4: 1, 5: n}, "B"),
        make_rule("D", [(3, "ge", 3)], {2: 1, 3: -3}, "D"),
    ]
    if defect == "reader":
        result[4] = make_rule("C", result[4].guards, {5: n}, "B")
    if defect == "decoder":
        result[7] = make_rule("D", result[7].guards, {4: -1, 5: n}, "B")
    return result


def matches(values, guards):
    return all(values[i] == t if kind == "eq" else values[i] >= t
               for i, kind, t in guards)


def step(state, table):
    control, work = state
    enabled = [rule for rule in table if rule.source == control and matches(work, rule.guards)]
    need(len(enabled) <= 1, "overlapping interpreter guards")
    if not enabled:
        return None
    rule = enabled[0]
    target = tuple(x + change for x, change in zip(work, rule.delta))
    need(min(target) >= 0, "illegal interpreter subtraction")
    return rule.target, target


def run_until(state, table, control, cap):
    for _ in range(cap):
        state = step(state, table)
        need(state is not None, "unexpected interpreter termination")
        if state[0] == control:
            return state
    raise Failure("interpreter cap exhausted")


def check_reader(defect=None):
    cases = 0
    for n in range(1, 33):
        N = n + 1
        nondivisors = [q for q in range(1, N + 12) if N % q]
        for ell in range(1, 7):
            q = nondivisors[ell - 1]
            for start in range(1, nondivisors[0] + 1):
                initial = ("B", (2, 3, ell - 1, 0, start, n))
                output = run_until(initial, rules(n, 1, defect), "D",
                                   10 * (n + q + 1) * (q - start + 1))
                F = N % q
                need(output == ("D", (2, 3, 0, F - 1, q - F, 0)),
                     "reader differs from integer nondivisor enumeration")
                cases += 1
    return cases


def check_decoder(defect=None):
    cases = 0
    for n, rstar, J, z, X, Y, extra in product((1, 4), (1, 3), range(1, 9),
                                             range(3), range(3), range(3), range(1, 5)):
        rho = rstar + extra
        initial = ("D", (X, Y, 0, 3 * J + z - 1, rho, 0))
        output = run_until(initial, rules(n, rstar, defect), "B", J + 3)
        if z == 0:
            expected = (max(0, X - 1), Y, J - int(X > 0), 0, rho + 1, n)
        elif z == 1:
            expected = (X, max(0, Y - 1), J - int(Y > 0), 0,
                        rho + 1 if Y else rho - rstar, n)
        else:
            expected = (X + 1, Y + 1, J - 1, 0, rho + 1, n)
        need(output == ("B", expected), "decoder differs from normalized instruction")
        cases += 1
    for n, rstar, q in product((1, 4), (1, 3), range(7)):
        table = rules(n, rstar, defect)
        b = (0, 0, q, 0, 0, n)
        output = run_until(("D", (0, 0, 0, 3 * q, rstar, 0)), table, "B", q + 3)
        need(output == ("B", b), "marker misses zero-sum cycle")
        need(step(("B", b), table) == ("C", b), "marker first phase")
        need(step(("C", b), table) == ("B", b), "marker second phase")
    # The positive-residual hypothesis matters: equality creates the marker.
    need(step(("D", (0, 0, 5, 0, 3, 0)), rules(1, 3)) ==
         ("B", (0, 0, 5, 0, 0, 1)), "boundary witness")
    for control, work in product(PHASE, product(range(4), repeat=6)):
        for n, rstar in ((1, 1), (3, 3)):
            step((control, work), rules(n, rstar))
    return cases


class Components:
    def __init__(self, vertices):
        self.parent = {v: v for v in vertices}

    def find(self, v):
        while self.parent[v] != v:
            self.parent[v] = self.parent[self.parent[v]]
            v = self.parent[v]
        return v

    def join(self, a, b):
        self.parent[self.find(a)] = self.find(b)


def terminal(function, state, time, budget):
    while time < budget and function[state] is not None:
        state = function[state]
        time += 1
    return state, time


def check_graph(function, one_phase=False):
    # 0,1 are the b-cycle; 2,3 are a0,a1. Other states may merge arbitrarily.
    limit = 7
    vertices = [(j, t, q) for j in range(limit + 1) for t in range(j + 1) for q in range(6)]
    core = Components(vertices)
    for j, t, q in vertices:
        if t < j and function[q] is not None:
            core.join((j, t, q), (j, t + 1, function[q]))
    for j in range(limit + 1):
        for x, y in product(range(6), repeat=2):
            need((core.find((j, 0, x)) == core.find((j, 0, y))) ==
                 (terminal(function, x, 0, j) == terminal(function, y, 0, j)),
                 "core connectivity is not terminal equality")
    seen, q, h = set(), 2, 0
    while q not in seen and q not in (0, 1) and q is not None:
        seen.add(q)
        q = function[q]
        h += 1
    halted = q in (0, 1)
    if halted:
        epsilon = (q - h) % 2
        for j in range(h, limit + 1):
            for s in (0, 1):
                need(core.find((j, 0, 2 + s)) == core.find((j, 0, (s + epsilon) % 2)),
                     "halting phase equation")
    for j in range(limit):
        for s in ((0,) if one_phase else (0, 1)):
            core.join((j, 0, s), (j + 1, 0, 2 + s))
    budgets = {}
    for vertex in vertices:
        budgets.setdefault(core.find(vertex), set()).add(vertex[0])
    if not halted:
        need(all(max(js) - min(js) <= 1 for js in budgets.values()),
             "nonhalting connector escapes two adjacent budgets")
    else:
        for s in (0, 1):
            reached = budgets[core.find((h, 0, s))]
            need(set(range(h, limit + 1)) <= reached, "halting ladder stops")


def check_graphs(one_phase=False):
    if one_phase:
        check_graph((1, 0, 3, 1, None, None), one_phase=True)
        return 1
    count = 0
    for choices in product((None, 0, 1, 2, 3, 4, 5), repeat=3):
        check_graph((1, 0, 3) + choices)
        count += 1
    return count


def encode(counters, residual=1):
    return residual * prod(b ** c for b, c in zip(BASES, counters))


def decode(payload):
    need(payload != 0, "zero has no counter decoding")
    values = []
    for base in BASES:
        exponent = 0
        while payload % base == 0:
            payload //= base
            exponent += 1
        values.append(exponent)
    return tuple(values), payload


def guard_class(guards):
    congruences = []
    for i, kind, t in guards:
        if kind == "eq":
            congruences.append((BASES[i] ** t, PRIMES[i] * BASES[i] ** t))
        elif t > 0:
            congruences.append((0, BASES[i] ** t))
    return crt(congruences)


def arithmetic_rules(n, d, qstar, rstar):
    result = []
    for rule in rules(n, rstar):
        u, v = PHASE[rule.source]
        next_u, next_v = PHASE[rule.target]
        guards = rule.guards + ((7, "ge", 1), (8, "eq", u), (9, "eq", v))
        delta = rule.delta + (1, -1, next_u - u, next_v - v)
        result.append((guards, delta))
    b = (0, 0, qstar, 0, 0, n)
    guards = tuple((i, "eq", value) for i, value in enumerate(b)) + ((6, "eq", 0), (8, "eq", 0))
    result.append((guards, (0, 0, d - qstar, 0, 1, 0, 0, 1, 0, 0)))
    return result


def check_arithmetic():
    validate_bases()
    cases = 0
    # Include partial factors of composite bases and negative residuals.
    for i, t, exponent, residual in product(range(10), range(4), range(5),
                                           (1, -1, 2, -2, 3, 5, 6, 17, 29)):
        counters = tuple(exponent if j == i else (i + j) % 3 for j in range(10))
        x = encode(counters, residual)
        decoded, _ = decode(x)
        r, m = guard_class(((i, "eq", t),))
        accepted = x % m == r
        need(not accepted or decoded[i] == t, "sparse exact guard false positive")
        if residual == 1:
            need(accepted == (decoded[i] == t), "missing edge in residual-one copy")
        need((x % (BASES[i] ** t) == 0) == (decoded[i] >= t), "lower guard mismatch")
        cases += 1
    for n, d, qstar, rstar in ((1, 2, 5, 1), (3, 5, 2, 3), (2, 4, 4, 3)):
        letters, multipliers = [], []
        for guards, delta in arithmetic_rules(n, d, qstar, rstar):
            r, m = guard_class(guards)
            multiplier = prod(Fraction(base) ** change for base, change in zip(BASES, delta))
            need(r % multiplier.denominator == m % multiplier.denominator == 0,
                 "translation denominator does not divide guard class")
            rp, mp = multiplier * r, multiplier * m
            need(rp.denominator == mp.denominator == 1 and 0 <= rp < mp,
                 "noncanonical target class")
            rp, mp = int(rp), int(mp)
            need(r != 0, "zero payload admitted")
            letters.append((2 * r, 2 * m, 1 + 2 * rp, 2 * mp))
            multipliers.append(multiplier)
            for parameter in range(-3, 4):
                x, y = r + m * parameter, rp + mp * parameter
                before, residual = decode(x)
                after, new_residual = decode(y)
                need(matches(before, guards), "CRT class admits false source guard")
                need(min(a + change for a, change in zip(before, delta)) >= 0,
                     "arithmetic edge makes a negative counter")
                need(after == tuple(a + change for a, change in zip(before, delta)) and
                     new_residual == residual, "arithmetic edge changes unintended data")
                need(Fraction(y) == multiplier * x, "canonical parameter map has an offset")
            # A legitimate residual-one source must always be selected.
            witness = [0] * 10
            for i, _, t in guards:
                witness[i] = t
            for free_v in ((0, 1, 4) if not any(i == 9 for i, _, _ in guards) else (witness[9],)):
                witness[9] = free_v
                need(encode(witness) % m == r, "true residual-one branch omitted")
        need(len(letters) == len(set(letters)) == 14, "branch letters coincide")
        need(all(lam != 1 for lam in multipliers), "branch letter has unit slope")
        for i, j in combinations(range(13), 2):
            r1, m1 = letters[i][:2]
            r2, m2 = letters[j][:2]
            need((r1 - r2) % gcd(m1, m2) != 0, "core source classes intersect")
    for t in range(1, 9):
        for x in range(-40, 41):
            accepted = [j for j in range(t) if (2 * x - 2 * j) % (2 * t) == 0]
            need(accepted == [x % t], "restrictions do not partition J")
            j = accepted[0]
            parameter = (2 * x - 2 * j) // (2 * t)
            need(2 * j + 1 + 2 * t * parameter == 2 * x + 1,
                 "restricted J has the wrong canonical pairing")
    return cases


DEFECTS = {
    "bases": lambda: validate_bases((2, 3), (10, 15)),
    "prime-powers": lambda: check_prime_code(weaken_powers=True),
    "reader": lambda: check_reader(defect="reader"),
    "decoder": lambda: check_decoder(defect="decoder"),
    "connector": lambda: check_graphs(one_phase=True),
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--defect", choices=tuple(DEFECTS))
    args = parser.parse_args()
    if args.defect:
        DEFECTS[args.defect]()
        print("Deliberate defect was not detected.")
        return
    check_bases()
    illustration = check_source_illustration()
    counts = {
        "CRT program examples": check_prime_code(),
        "reader traces": check_reader(),
        "ordinary decoder traces": check_decoder(),
        "functional graphs": check_graphs(),
        "sparse-guard cases": check_arithmetic(),
    }
    for name, probe in DEFECTS.items():
        rejected = False
        try:
            probe()
        except Failure:
            rejected = True
        need(rejected, f"mutation {name} was not rejected")
    for name, count in counts.items():
        print(f"{name}: {count}")
    print(f"Unused source illustration: H(587)={illustration[0]}, H(617)={illustration[1]}")
    print("All finite checks passed; all five deliberate defects were rejected.")


if __name__ == "__main__":
    main()
