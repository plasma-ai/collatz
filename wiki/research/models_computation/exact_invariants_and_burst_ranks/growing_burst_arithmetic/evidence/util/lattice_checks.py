"""Exact first tests for the nested-exception and repetition repairs.

Author calculations only; finite tapes and the 5x+1 test prove no divergence.
"""
from fractions import Fraction
from functools import reduce
from math import gcd, prod
from pathlib import Path
import json
import random

from .bursts import bursts, window, v2, lg



def run():
    def check(ok, msg):
        if not ok:
            raise RuntimeError(msg)


    def determinant(matrix):
        """Fraction-free elimination, with explicit divisibility checks."""
        n = len(matrix)
        if n == 0:
            return 1
        a = [list(row) for row in matrix]
        sign, old = 1, 1
        for j in range(n - 1):
            if a[j][j] == 0:
                pivot = next((i for i in range(j + 1, n) if a[i][j]), None)
                if pivot is None:
                    return 0
                a[j], a[pivot] = a[pivot], a[j]
                sign = -sign
            pivot = a[j][j]
            for i in range(j + 1, n):
                for k in range(j + 1, n):
                    a[i][k], rem = divmod(a[i][k] * pivot - a[i][j] * a[j][k], old)
                    check(rem == 0, "Bareiss divisibility")
            for i in range(j + 1, n):
                a[i][j] = 0
            old = pivot
        return sign * a[-1][-1]


    def extended_gcd(a, b):
        oldr, r, olds, s, oldt, t = a, b, 1, 0, 0, 1
        while r:
            quotient = oldr // r
            oldr, r = r, oldr - quotient * r
            olds, s = s, olds - quotient * s
            oldt, t = t, oldt - quotient * t
        return oldr, olds, oldt


    def coordinate_repair(z):
        """Unimodular U z=e_0, V=U^-1; transformed forms retain old values."""
        d = len(z)
        current = list(z)
        u = [[int(i == j) for j in range(d)] for i in range(d)]
        v = [row[:] for row in u]
        for j in range(1, d):
            a, b = current[0], current[j]
            g, s, t = extended_gcd(a, b)
            check(s * a + t * b == g, "Bezout transformation")
            old0, oldj = u[0][:], u[j][:]
            u[0] = [s * x + t * y for x, y in zip(old0, oldj)]
            u[j] = [-b // g * x + a // g * y for x, y in zip(old0, oldj)]
            for row in v:
                x, y = row[0], row[j]
                row[0], row[j] = a // g * x + b // g * y, -t * x + s * y
            current[0], current[j] = g, 0
        check(current == [1] + [0] * (d - 1), "primitive point sent to coordinate axis")
        check([row[0] for row in v] == z, "inverse retains full primitive point")
        check(determinant(u) == determinant(v) == 1, "unimodular determinant")
        check([[sum(u[i][k] * v[k][j] for k in range(d)) for j in range(d)]
               for i in range(d)] == [[int(i == j) for j in range(d)] for i in range(d)],
              "coordinate change inverse")
        original_forms = [z, [sum(z)] + z[1:], z]
        transformed_forms = [[row[0] for row in v], [sum(row[0] for row in v)] + [row[0] for row in v[1:]],
                             [row[0] for row in v]]
        check(original_forms == transformed_forms, "all placewise form evaluations unchanged")


    def native_bursts(q, c, source, r):
        data, n = [], source
        for _ in range(r):
            shifted = (q - 2) * n + c
            check(n > 0 and n % 2 == 1 and shifted > 0, "native positive odd source")
            k = v2(shifted)
            v = shifted >> k
            e = v2(q**k * v - c)
            nxt, rem = divmod(q**k * v - c, (q - 2) * 2**e)
            check(rem == 0 and nxt > 0 and nxt % 2 == 1, "native full burst conductor")
            actual = n
            for _ in range(k):
                check(actual % 2 == 1, "native odd-run guard")
                actual = (q * actual + c) // 2
            for _ in range(e):
                check(actual % 2 == 0, "native even-tail guard")
                actual //= 2
            check(actual == nxt, "native burst replay")
            data.append((n, k, v, e))
            n = nxt
        return data, n


    def native_window(bs, q=3, c=1, dense=True):
        r = len(bs)
        k, v, e = ([b[i] for b in bs] for i in (1, 2, 3))
        n = sum(k[:-1])
        pos = [sum(k[1:j + 1]) + sum(e[:j]) for j in range(r)]
        b = [sum(k[j + 1:-1]) for j in range(r - 1)]
        h = [2**x - 1 for x in e]
        z = [q**n * v[0]] + [c * h[j] * 2**pos[j] * q**b[j] for j in range(r - 1)]
        check(sum(z) == 2**pos[-1] * v[-1], "native nested identity")
        if not dense:
            factors = [gcd(h[0], q**k[0] * v[0])]
            factors += [gcd(h[j + 1] * 2**(e[j] + k[j + 1]), h[j] * q**k[j + 1])
                        for j in range(r - 2)]
            common = reduce(gcd, z)
            index, rem = divmod(prod(h[:-2]) * common, prod(factors))
            check(rem == 0 and index >= 1, "sparse local relation index")
            return dict(z=z, index=index, gcd=common, k=k, e=e, v=v, pos=pos, n=n, h=h)
        rows = []
        row = [0] * r
        row[0], row[1] = -c * h[0], q**k[0] * v[0]
        rows.append(row)
        for j in range(r - 2):
            row = [0] * r
            row[j + 1] = -h[j + 1] * 2**(e[j] + k[j + 1])
            row[j + 2] = h[j] * q**k[j + 1]
            rows.append(row)
        factors = [reduce(gcd, row) for row in rows]
        primitive_rows = [[x // g for x in row] for g, row in zip(factors, rows)]
        for row in rows:
            check(sum(x * y for x, y in zip(row, z)) == 0, "source-bearing flag relation")
        common = reduce(gcd, z)
        index, rem = divmod(prod(h[:-2]) * common, prod(factors))
        check(rem == 0 and index >= 1, "local relation index")
        return dict(z=z, rows=primitive_rows, index=index, gcd=common, k=k, e=e,
                    v=v, pos=pos, n=n, h=h)


    def least_realizer(labels):
        """Full literal parity cylinder, including the next odd boundary."""
        letters = [bit for k, e in labels for bit in ([1] * k + [0] * e)] + [1]
        source, p, c, modulus = 0, 1, 0, 1
        for wanted in letters:
            current, rem = divmod(p * source + c, modulus)
            check(rem == 0, "parity cylinder conductor")
            if current % 2 != wanted:
                source += modulus
                current += p
            check(current % 2 == wanted, "parity cylinder next bit")
            if wanted:
                p, c = 3 * p, 3 * c + modulus
            modulus *= 2
        check(0 < source < modulus, "positive least cylinder source")
        bs, end = bursts(source, len(labels))
        check([(k, e) for _, k, _, e in bs] == labels, "all prescribed burst guards")
        return source, bs, end


    rng = random.Random(8171)
    counts = dict(flags=0, minors=0, nesting=0, saturated_short_tail=0,
                  primitive_relations_recovered=0, unimodular_repairs=0)
    indices = []
    examples = []
    sources = [1, 27, 703, 1126015, 2**101 - 1, 2**501 - 1]
    sources += [rng.getrandbits(b) | 1 | 2**(b - 1) for b in (12, 80, 600) for _ in range(10)]
    for source in sources:
        bs, _ = bursts(source, 16)
        for r in range(2, 13):
            w = native_window(bs[:r])
            counts["flags"] += 1
            wnext = native_window(bs[:r + 1])
            check(wnext["z"][:-1] == [3**bs[r - 1][1] * x for x in w["z"]], "projective nesting")
            check([row[:-1] for row in wnext["rows"][:-1]] == w["rows"], "nested relation rows")
            counts["nesting"] += 1
            if r <= 8:
                cof = [(-1)**j * determinant([row[:j] + row[j + 1:] for row in w["rows"]])
                       for j in range(r)]
                check(cof == [w["index"] * x // w["gcd"] for x in w["z"]], "all maximal minors")
                check(reduce(gcd, cof) == w["index"], "saturation index by minors")
                counts["minors"] += 1
                coordinate_repair([x // w["gcd"] for x in w["z"]])
                counts["unimodular_repairs"] += 1
            if w["index"] > 1 and len(indices) < 8:
                indices.append(dict(source=str(source), r=r, index=str(w["index"]),
                                    k=w["k"], e=w["e"]))

    # Bounded, nonconstant tapes. Every finite tape is realized and guarded;
    # their least sources change, so this is not an infinite positive orbit.
    for r in (8, 16, 32, 64, 128):
        labels = [(2 + (i.bit_count() % 2), 1) for i in range(r)]
        source, bs, end = least_realizer(labels)
        w = native_window(bs)
        check(w["index"] == w["gcd"] == 1, "e=1 saturated flag")
        check(all(bs[j + 1][0] > bs[j][0] for j in range(r - 1)), "finite noncontracting tape")
        max_repetitions = 1
        for start in range(r):
            for period in range(1, (r - start) // 2 + 1):
                copies = 1
                while start + (copies + 1) * period <= r and (
                    labels[start:start + period] == labels[start + copies * period:start + (copies + 1) * period]
                ):
                    copies += 1
                max_repetitions = max(max_repetitions, copies)
        examples.append(dict(r=r, source_bits=source.bit_length(), source=str(source),
                             end_bits=end.bit_length(), index=w["index"],
                             max_burst_block_repetitions=max_repetitions,
                             max_local_coefficient=max(abs(x) for row in w["rows"][1:] for x in row)))

    for _ in range(250):
        r = rng.randrange(2, 18)
        labels = [(rng.randrange(1, 8), rng.randrange(1, 3)) for _ in range(r)]
        source, bs, _ = least_realizer(labels)
        w = native_window(bs)
        tlast = int(w["e"][-2] == 2)
        check(w["index"] == 1 and w["gcd"] == 3**tlast, "short-tail saturation theorem")
        first = prod(row[i + 1] for i, row in enumerate(w["rows"]))
        last = prod(row[i] for i, row in enumerate(w["rows"]))
        check(gcd(first, last) == 1, "coprime extremal minors")
        counts["saturated_short_tail"] += 1
        # Recover several nonlocal integral relations from this entire row lattice.
        zp = [x // w["gcd"] for x in w["z"]]
        for j in (1, r - 1):
            rel = [0] * r
            g = gcd(zp[0], zp[j])
            rel[0], rel[j] = zp[j] // g, -zp[0] // g
            residual = list(rel)
            coefficients = []
            for i, row in enumerate(w["rows"]):
                factor, rem = divmod(residual[i], row[i])
                check(rem == 0, "integral row-lattice expansion")
                coefficients.append(factor)
                residual = [x - factor * y for x, y in zip(residual, row)]
            check(not any(residual), "complete integral relation recovery")
            counts["primitive_relations_recovered"] += 1

    # A fixed positive anchor with a formal aperiodic label word has all these
    # linear flags, but fails the native intermediate conductor immediately.
    formal_k = [2 + i.bit_count() % 2 for i in range(32)]
    formal_n = sum(formal_k[:-1])
    formal_a = [sum(formal_k[1:j + 1]) + j for j in range(32)]
    formal_z = [3**formal_n] + [2**formal_a[j] * 3**sum(formal_k[j + 1:-1]) for j in range(31)]
    check(-formal_z[0] + 9 * formal_z[1] == 0, "formal fixed-source anchor")
    for j in range(30):
        check(-2**(1 + formal_k[j + 1]) * formal_z[j + 1]
              + 3**formal_k[j + 1] * formal_z[j + 2] == 0, "formal bounded local flag")
    check(v2(formal_z[0] + formal_z[1]) == 1 != formal_a[1], "formal flag fails conductor")
    formal_counterexample = dict(anchor_source=3, anchor_v0=1, prescribed_first_labels=[[2, 1], [3, 1]],
                                 first_sum_v2=1, required_first_sum_v2=formal_a[1],
                                 actual_first_tail=v2(3**2 - 1))

    # The all-small-points-in-one-space wording fails even at Q>1, in our forms.
    # Forms at infinity: X,Y; at two: X+Y,Y; other places: X,Y.
    # c_2=(-1/2,1/2), other weights zero, Q=2, delta=1/4.
    # For (1,1) and (1,-1), H_Q^2=1/2 < (Q^-delta)^2=1/sqrt(2).
    small_q = dict(q=2, delta="1/4", weights_at_two=["-1/2", "1/2"],
                   points=[[1, 1], [1, -1]], height_squared="1/2", cutoff=16)
    check(determinant(small_q["points"]) == -2, "small-Q independent points")
    for x, y in small_q["points"]:
        # Squared twisted two-adic maximum, avoiding square roots.
        sum_norm_sq = 0 if x + y == 0 else Fraction(1, 4**v2(abs(x + y)))
        y_norm_sq = Fraction(1, 4**v2(abs(y)))
        h_squared = max(sum_norm_sq * 2, y_norm_sq / 2) * max(abs(x), abs(y))**2
        check(h_squared == Fraction(1, 2), "small-Q exact twisted height")
        check(h_squared**2 < Fraction(1, 2), "small-Q strict small-height inequality")

    controls = []
    for q, c, source, r in [(3, -1, 5, 8), (3, -1, 17, 8), (5, 1, 13, 8), (5, 1, 17, 8)]:
        bs, end = native_bursts(q, c, source, r)
        check(end == source, "native cycle closure")
        w = native_window(bs, q, c)
        cof = [(-1)**j * determinant([row[:j] + row[j + 1:] for row in w["rows"]])
               for j in range(r)]
        check(cof == [w["index"] * x // w["gcd"] for x in w["z"]], "control native cofactor flag")
        controls.append(dict(q=q, c=c, source=source, k=w["k"], e=w["e"], index=w["index"]))


    def word_affine(q, letters):
        """(q^a x+c B)/2^s for the literal word, without assuming realization."""
        p, b, denominator = 1, 0, 1
        for odd in letters:
            if odd:
                p, b = q * p, q * b + denominator
            denominator *= 2
        return p, b, denominator


    def repetition_test(q, c, source, letters, repetitions):
        p, b, denominator = word_affine(q, letters)
        defect = (p - denominator) * source + c * b
        n = source
        for _ in range(repetitions):
            for odd in letters:
                check(n % 2 == odd, "repeated word full guard")
                n = (q * n + c) // 2 if odd else n // 2
        check(defect % denominator**repetitions == 0, "repetition conductor divisibility")
        check(denominator**repetitions * ((p - denominator) * n + c * b)
              == p**repetitions * defect, "repetition exact defect propagation")
        if defect:
            check(abs(defect) >= denominator**repetitions, "nonzero repetition height charge")
        return dict(q=q, c=c, source_bits=source.bit_length(), s=len(letters),
                    repetitions=repetitions, expansive=p > denominator,
                    defect_zero=(defect == 0), defect_bits=abs(defect).bit_length())


    repetitions = []
    for r in (4, 8, 32, 128):
        # Native OOE word, same family as the primitive short-chain stress test.
        source = 9 * 8**r * 7 - 5
        row = repetition_test(3, 1, source, [1, 1, 0], r)
        check(source + 5 == 9 * 8**r * 7, "OOE defect formula")
        check(v2(source + 5) == 3 * r, "sharp repeated-word conductor")
        repetitions.append(row)
    for source in (1, 27, 703):
        for s in range(1, 9):
            n, letters = source, []
            for _ in range(s):
                odd = n % 2
                letters.append(odd)
                n = (3 * n + 1) // 2 if odd else n // 2
            repetitions.append(repetition_test(3, 1, source, letters, 1))
    for q, c, source, steps in [(3, -1, 5, 3), (3, -1, 17, 11), (5, 1, 13, 7), (5, 1, 17, 7)]:
        n, letters = source, []
        for _ in range(steps):
            odd = n % 2
            letters.append(odd)
            n = (q * n + c) // 2 if odd else n // 2
        check(n == source, "literal native period")
        repetitions.append(repetition_test(q, c, source, letters, 8))

    # Sparse index calculation, no quadratic storage for the long original fixture.
    fixture = json.loads((Path(__file__).resolve().parents[1] / "assets" / "original_source.json").read_text())
    original = int(fixture["source"])
    boundary = original
    for _ in range(86):
        boundary = (3 * boundary + 1) // 2 if boundary % 2 else boundary // 2
    bs, _ = bursts(boundary, 1668)
    w = native_window(bs, dense=False)
    check(sum(w["k"]) == 7436, "J4096 actual burst fixture")
    large_fixture = dict(r=1668, original_bits=original.bit_length(), boundary_bits=boundary.bit_length(),
                         index_log2=lg(w["index"]), primitive_line_height_log2=lg(max(w["z"]) // w["gcd"]),
                         long_tails=sum(e >= 3 for e in w["e"][:-1]),
                         index_bits=w["index"].bit_length())

    result = dict(counts=counts, growing_nonconstant_tapes=examples,
                  unsaturated_examples=indices, small_q_counterexample=small_q, native_controls=controls,
                  repetition_checks=repetitions, large_fixture=large_fixture,
                  formal_flag_counterexample=formal_counterexample)
    return result
