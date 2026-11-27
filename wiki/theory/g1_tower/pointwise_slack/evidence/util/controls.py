"""Exact controls for the retained algebra and finite counterexamples."""

from __future__ import annotations

import random
from fractions import Fraction
from functools import reduce

import gmpy2
from gmpy2 import mpq, mpz

from .model import (IntegerPath, gain_ratio, log2, outside, product,
                    replay_tree, require, subtotal_node, valuation)


def interval_gain(checker, path):
    """All interval binary trees: toll-only nodes have no positive gain."""
    best = [mpq(1)]
    for t in range(1, path.n + 1):
        options = []
        for s in range(t):
            c = path.block_toll(s, t)
            g = gmpy2.gcd(path.m[s], c)
            k = path.B[t] - path.B[s]
            h = (path.m[t] << k) // g
            require(checker, "interval block toll is a positive unit", c > 0 and gmpy2.gcd(c, 6) == 1)
            ratio = mpq((mpz(1) << (100 * k)) * g**200,
                        path.m[s]**100 * c**100 * h)
            options.append(best[s] * max(mpq(1), ratio))
        best.append(max(options))
    return best[-1]


def two_edge_source(sequence):
    (d1, k1, c1), (d2, k2, c2) = sequence
    modulus = mpz(1) << (k1 + k2 + 1)
    numerator = (mpz(1) << (k1 + k2)) - mpz(3)**d2 * c1 - (mpz(1) << k1) * c2
    source = numerator * gmpy2.invert(mpz(3)**(d1 + d2), modulus) % modulus
    return source if source % 3 else source + modulus


def finite_tail(path):
    value = mpq(0)
    for d, k, c in reversed(path.seq):
        value = (c + (mpz(1) << k) * value) / mpz(3)**d
    return value


def fixed_counterexamples(checker, fixtures):
    rows = []
    for name in ("source_113", "source_one"):
        path = fixtures[name]
        xs = path.leaves(checker)
        nodes = []
        source = xs[0]
        offset = 0
        if name == "source_one":
            for i in (1, 2):
                node = subtotal_node(checker, [source, xs[i]])
                nodes.append(node)
                source = node["total"]
            offset = 2
        packet = subtotal_node(checker, [xs[offset + 1], xs[offset + 3]])
        nodes.append(packet)
        record = subtotal_node(checker, [source, packet["total"]])
        nodes.append(record)
        final = subtotal_node(checker, [record["total"], xs[offset + 2]])
        nodes.append(final)
        replay_tree(checker, path, nodes)
        require(checker, f"{name}: useful internal gcd", record["gcd"] == 113)
        require(checker, f"{name}: primitive height", record["height"] == 2188)
        require(checker, f"{name}: primitive functional",
                mpq(record["numerator"], record["denominator"]) == 4)
        best = interval_gain(checker, path)
        expected = mpq(1) if offset == 0 else mpq(mpz(1) << 300, mpz(7)**100 * 88)
        require(checker, f"{name}: exact interval optimum", best == expected)
        chosen = product(gain_ratio(node) for node in nodes)
        carry = mpq(path.X, xs[0])
        require(checker, f"{name}: exact tree advantage",
                chosen / best == mpq(mpz(1) << 200, 2188))
        require(checker, f"{name}: chronology-plus-carry inequality fails",
                chosen > best * carry**100)
        if path.M == 1:
            require(checker, "source one: original-source charge also fails",
                    chosen > best * (path.M * carry)**100)
        rows.append(dict(path=name, interval_gain=float(gmpy2.log2(best) / 100),
                         chosen_gain=float(gmpy2.log2(chosen) / 100),
                         carry=float(gmpy2.log1p(carry - 1) / gmpy2.log(2))))

    path = fixtures["scaled_two_edge"]
    xs = path.leaves(checker)
    star = subtotal_node(checker, xs)
    require(checker, "arity control: common outside divisor", star["gcd"] == 5)
    correct = .01 * path.logX - 3.01 * log2(star["gcd"])
    wrong = .01 * path.logX - 2.01 * log2(star["gcd"])
    require(checker, "arity control: exact primitive height", star["height"] * 5 == path.X)
    replay_tree(checker, path, [star])
    rows.append(dict(path="scaled_two_edge", ternary_node_price=correct,
                     erroneous_binary_credit_price=wrong))

    seq = [(601, 1000, mpz(1)), (601, 1000, (mpz(1) << 950) - 5)]
    path = IntegerPath(checker, two_edge_source(seq), seq, "tail_guard")
    require(checker, "tail guard: all floors", not path.floor_failures())
    path.check_envelope(checker, 0)
    for d, k, _ in seq:
        require(checker, "tail guard: each ternary guard",
                mpz(3)**(1000 * d) > mpz(1) << (951 * k + 1000))
    tail = finite_tail(path)
    require(checker, "tail guard: finite tail greater than one", tail > 1)
    rows.append(dict(path="tail_guard", finite_tail=float(tail)))

    seq = [(1000, 1000, mpz(1)), (30, 30, (mpz(1) << 28) - 5)]
    path = IntegerPath(checker, two_edge_source(seq), seq, "clock_drop")
    require(checker, "clock drop: all floors", not path.floor_failures())
    path.check_envelope(checker, 1)
    tail = finite_tail(path)
    scale = mpq(mpz(1) << 951, mpz(3)**1000)
    require(checker, "clock drop: current-clock decay fails", tail > scale)
    require(checker, "clock drop: uniform repaired bound holds", tail < mpq(4, 5))
    rows.append(dict(path="clock_drop", ratio_to_current_clock_scale=float(tail / scale)))
    return rows


def random_source_trees(checker, xs, E, prime, trials):
    rng = random.Random(839293 + prime)
    joins, backfills, arities = 0, 0, set()
    for trial in range(trials):
        units = [(x, 1 << i) for i, x in enumerate(xs)]
        backfill_product = mpq(1)
        while len(units) > 1:
            r = rng.randrange(2, min(8, len(units)) + 1)
            indices = sorted(rng.sample(range(len(units)), r), reverse=True)
            children = [units.pop(i) for i in indices]
            mask = reduce(int.__or__, (m for _, m in children))
            node = subtotal_node(checker, [x for x, _ in children], prime)
            P, d = node["total"], node["gcd"]
            functional = mpq(node["numerator"], node["denominator"])
            if mask & 1:
                si = next(i for i, (_, m) in enumerate(children) if m & 1)
                A, source_mask = children[si]
                s, q = source_mask.bit_length() - 1, mask.bit_length() - 1
                p = outside(P, prime)
                require(checker, "source join: divisor divides parent outside", p % d == 0)
                tau = p // d
                for i, (child, _) in enumerate(children):
                    b = outside(child, prime)
                    require(checker, "source join: divisor divides child outside", b % d == 0)
                    if i != si:
                        tau *= b // d
                require(checker, "source join: integral payment", tau >= 1)
                rhs = mpq(P, A) * mpz(prime)**(E[q] - E[s]) / tau
                require(checker, "source join: exact rational identity", functional == rhs)
                if q == s:
                    require(checker, "backfill: local price bound", functional <= mpq(P, A))
                    backfill_product *= max(functional, mpq(1))
                    backfills += 1
                joins += 1
                arities.add(r)
            else:
                require(checker, "toll-only node: no positive functional",
                        functional <= 1 and node["smooth"] == 1)
            units.append((P, mask))
        require(checker, f"backfill: total product bound trial {trial}",
                backfill_product <= mpq(sum(xs), xs[0]))
    return dict(multiplier=prime, trials=trials, source_joins=joins,
                backfills=backfills, arities=sorted(arities))


def algebra_controls(checker, fixtures, quick):
    path = fixtures["slow_256"]
    count = 0
    for s in range(path.n):
        c = mpz(0)
        for t in range(s + 1, path.n + 1):
            d, k, toll = path.seq[t - 1]
            last = toll << (path.B[t - 1] - path.B[s])
            c = mpz(3)**d * c + last
            require(checker, "chronological block: exact composition", c == path.block_toll(s, t))
            require(checker, "chronological block: final summand lower bound", c >= last)
            count += 1
    rows = [dict(chronological_blocks=count)]
    for name, trials in (("slow_256", 5 if quick else 40),
                         ("source_one", 20 if quick else 200)):
        p = fixtures[name]
        rows.append(random_source_trees(checker, p.leaves(checker), p.E, 3, trials))
    n = 8
    E = [2 * j for j in range(n + 1)]
    xs = [mpz(5)**(2 * n)] + [(mpz(5)**(2 * (n - i - 1)) * 7) << (5 * i)
                              for i in range(n)]
    require(checker, "native five: compressed positive cycle", mpz(1) << 5 == mpz(5)**2 + 7)
    require(checker, "native five: sum of eight cycle rows", sum(xs) == mpz(1) << (5 * n))
    require(checker, "native five: displayed finite floor", mpz(7)**1000 <= mpz(1) << (951 * 5))
    rows.append(random_source_trees(checker, xs, E, 5, 20 if quick else 200))
    require(checker, "native minus: signed toll cycle", 2**3 * 5 == 3**2 * 5 - 5)
    return rows


def interpolation_controls(checker, fixtures):
    rows = []
    for name in ("slow_256", "clock_120", "clock_160"):
        path = fixtures[name]
        for i in (0, path.n // 4, path.n // 2, path.n - 2):
            exponent = path.E[i + 1]
            parity, d = exponent % 2, exponent // 2
            precision = path.N - path.B[i]
            count = (precision + 2) // 3
            modulus, coefficient, power, value = mpz(1) << precision, mpz(1), mpz(1), mpz(0)
            maxbits = 0
            for j in range(count):
                term = coefficient * power
                value += term
                maxbits = max(maxbits, abs(term).bit_length())
                numerator = coefficient * (d + j)
                require(checker, "Taylor coefficient is an integer", numerator % (j + 1) == 0)
                coefficient = numerator // (j + 1)
                power *= -8
            require(checker, "Taylor truncation: exact dyadic inverse",
                    (value - gmpy2.invert(mpz(9)**d, modulus)) % modulus == 0)
            value = value * gmpy2.invert(mpz(3)**parity, modulus) % modulus
            require(checker, "Taylor truncation: full exponent inverse",
                    value == gmpy2.invert(mpz(3)**exponent, modulus))
            rows.append(dict(path=name, toll=i, precision=precision,
                             guaranteed_terms=count, original_terms=path.n + 1,
                             largest_integer_term_bits=maxbits))
    return rows


def rank(matrix):
    a = [[Fraction(x) for x in row] for row in matrix]
    r = 0
    for c in range(len(a[0])):
        pivot = next((i for i in range(r, len(a)) if a[i][c]), None)
        if pivot is None:
            continue
        a[pivot], a[r] = a[r], a[pivot]
        for i in range(r + 1, len(a)):
            if a[i][c]:
                factor = a[i][c] / a[r][c]
                for j in range(c, len(a[0])):
                    a[i][j] -= factor * a[r][j]
        r += 1
    return r


def flag_controls(checker, path, quick):
    rows = []
    for n in (4, 8, 12):
        p = IntegerPath(checker, path.M, path.seq[:n], f"flag_{n}")
        xs = p.leaves(checker)
        d, rng = len(xs), random.Random(8833)
        prefix = [[int(j <= i) for j in range(d)] for i in range(d)]
        arrays = [prefix] + [[[rng.randrange(2) for _ in range(d)] for _ in range(d)]
                             for _ in range(30 if quick else 300)]
        tested = signed = best = 0
        for mat in arrays:
            if rank(mat) != d:
                continue
            sums = [sum(c * x for c, x in zip(row, xs)) for row in mat]
            v2 = sum(valuation(x, 2) for x in sums)
            require(checker, "positive flag: binary bound", v2 <= sum(p.B))
            require(checker, "positive flag: ternary bound",
                    sum(valuation(x, 3) for x in sums) <= sum(valuation(x, 3) for x in xs))
            require(checker, "positive flag: real product bound", product(sums) >= product(xs))
            best = max(best, v2)
            tested += 1
        require(checker, "positive flag: prefix attains binary bound", best == sum(p.B))
        height = 4
        require(checker, "signed flag: coefficient size hypothesis", 2 * height < 2**min(k for _, k, _ in p.seq))
        for _ in range(10 if quick else 100):
            mat = [[rng.randint(-height, height) for _ in range(d)] for _ in range(d)]
            if rank(mat) != d:
                continue
            sums = [sum(c * x for c, x in zip(row, xs)) for row in mat]
            require(checker, "signed flag: no vanishing row", all(sums))
            extra = 0
            for row, value in zip(mat, sums):
                b = [row[i] - row[i + 1] for i in range(d - 1)] + [row[-1]]
                j = next(i for i, x in enumerate(b) if x)
                require(checker, "signed flag: exact first coefficient valuation",
                        valuation(value, 2) == p.B[j] + valuation(b[j], 2))
                extra += valuation(b[j], 2)
            require(checker, "signed flag: sum bound",
                    sum(valuation(x, 2) for x in sums) <= sum(p.B) + extra)
            signed += 1
        rows.append(dict(edges=n, binary_matrices=tested, signed_matrices=signed,
                         prefix_v2_sum=best))
    return rows
