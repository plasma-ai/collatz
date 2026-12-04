"""Exact interfaces for the unipotent/rank-one obstruction.

The universal implication is the written proof. This entry point replays
the finite arithmetic and matrix interfaces without a solver.
"""

from fractions import Fraction as Q
from math import comb

from tools import Checker, evidence_parser


def step(n, multiplier=3, sign=1):
    return n // 2 if n % 2 == 0 else (multiplier * n + sign) // 2


def identity(d):
    return [[Q(int(i == j)) for j in range(d)] for i in range(d)]


def mm(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def mv(a, x):
    return [sum(t * u for t, u in zip(row, x)) for row in a]


def plus(x, y):
    return [a + b for a, b in zip(x, y)]


def matrix_word(bits, a, j):
    out = identity(len(a))
    for bit in bits:
        out = mm(j if bit == "1" else a, out)
    return out


def state(n, a, j, s, c0, c1):
    out = list(s)
    for bit in bin(n)[3:]:
        out = plus(mv(j, out), c1) if bit == "1" else plus(mv(a, out), c0)
    return out


def signature(n):
    bits = bin(n)[2:]
    zeros = tail = 0
    phases = [0, 0]
    for bit in reversed(bits):
        if bit == "0":
            zeros += 1
        elif zeros:
            phases[zeros % 2] += 1
        else:
            tail += 1
    leading = len(bits.split("0")[0])
    return len(bits), zeros, tail, *phases, leading


def carry_checks(checker):
    carries_ok = edge_ok = permutation_ok = True
    checked = 0
    for t in (3, 5, 7):
        base, modulus = 1 << t, (1 << t) - 1
        images = []
        for value in range(1, modulus):
            carry, output = divmod(3 * value, modulus)
            images.append(output)
            carries_ok = carries_ok and 3 * value + carry == carry * base + output
            if carry == 0:
                length, low, target_low = 6, ((1 << 6) - 4) // 3, (1 << 6) - 2
            elif carry == 1:
                length, low, target_low = 5, ((1 << 6) - 4) // 3, (1 << 5) - 2
            else:
                length, low, target_low = 4, (1 << 4) - 1, (1 << 4) - 1
            carries_ok = carries_ok and (
                0 <= low < 1 << length and 0 <= target_low < 1 << length
                and 3 * low + 2 == carry * (1 << length) + target_low
            )
            for prefix in range(1, 8):
                before, after = prefix, 3 * prefix + carry
                for repeat in range(5):
                    m = (before << length) + low
                    target = (after << length) + target_low
                    edge_ok = edge_ok and step(2 * m + 1) == target
                    before = before * base + value
                    after = after * base + output
                    checked += 1
        permutation_ok = permutation_ok and sorted(images) == list(range(1, modulus))
    checker.check("all initialized carries in the stated block windows", carries_ok)
    checker.check(f"{checked} actual native block/suffix identities", edge_ok)
    checker.check("multiplication-three block permutations", permutation_ok)


def polynomial_checks(checker):
    rank_ok = eigen_ok = finite_difference_ok = True
    for dimension in (2, 3, 4):
        j = identity(dimension)
        for i in range(dimension - 1):
            j[i][i + 1] = Q(1)
        w = [Q(i + 1) for i in range(dimension)]
        a = [[w[i] * int(k == 0) for k in range(dimension)]
             for i in range(dimension)]
        lam = w[0]
        for r in range(1, 13):
            p = sum(comb(r, i) * w[i] for i in range(min(r, dimension - 1) + 1))
            pm = sum(comb(r - 1, i) * w[i]
                     for i in range(min(r - 1, dimension - 1) + 1))
            m = matrix_word("1" * r + "0", a, j)
            other = matrix_word("1" * (r - 1) + "00", a, j)
            trace = sum(m[i][i] for i in range(dimension))
            eigen_ok = eigen_ok and trace == p and sum(other[i][i] for i in range(dimension)) == lam * pm
            rank_ok = rank_ok and mm(m, m) == [[trace * x for x in row] for row in m]
        # P(r)^2-P(r-1)^2 has nonzero degree 2*degree(P)-1.
        degree = dimension - 1
        values = []
        for r in range(1, 2 * degree + 3):
            p = sum(comb(r, i) * w[i] for i in range(min(r, degree) + 1))
            pm = sum(comb(r - 1, i) * w[i] for i in range(min(r - 1, degree) + 1))
            values.append(p * p - pm * pm)
        for _ in range(2 * degree - 1):
            values = [b - a0 for a0, b in zip(values, values[1:])]
        finite_difference_ok = finite_difference_ok and len(set(values)) == 1 and values[0] != 0
    checker.check("rank-one word power identity", rank_ok)
    checker.check("periodic eigenvalue polynomial interfaces in dimensions two to four", eigen_ok)
    checker.check("nonconstant polynomial square-difference degree", finite_difference_ok)

    residues_ok = True
    for n in range(5, 34, 2):
        base = 2 * ((1 << n) - 1)
        for r in range(8):
            q = ((base + 1) << r) - 1
            residues_ok = residues_ok and q % 3 == 2
    checker.check("visible residue-two prefixes for every tested final-one run", residues_ok)


def transfer_checks(checker):
    source_family_ok = True
    for j in range(1, 33):
        n = (20 * 4 ** j - 5) // 3
        y = 10 * 4 ** j - 2
        source_family_ok = source_family_ok and (
            step(n) == y and bin(n)[2:] == "11" + "01" * (j - 1) + "001"
            and bin(y)[2:] == "100" + "1" * (2 * j) + "0"
        )
    checker.check("bounded-run versus long-run native family", source_family_ok)

    native_ok = signature_ok = padding_ok = True
    low_path = [3774, 1887, 2831, 4247, 6371, 9557, 14336]
    native_ok = [step(n) for n in low_path[:-1]] == low_path[1:]
    native_ok = native_ok and sum(n % 2 for n in low_path[:-1]) == 5
    for b in range(22, 124, 2):
        n, out, nxt = (5 << b) + 3774, (1215 << (b - 6)) + 14336, (5 << (b + 2)) + 3774
        actual = n
        for _ in range(6):
            actual = step(actual)
        native_ok = native_ok and actual == out
        expected = (b + 5, b - 6, 0, 2, 9, 1)
        signature_ok = signature_ok and signature(out) == signature(nxt) == expected
        padding_ok = padding_ok and bin(out)[2:].startswith("10") and bin(nxt)[2:].startswith("10")
    checker.check("six native steps with five odd steps", native_ok)
    checker.check("all six transfer statistics through padding length 122", signature_ok)
    checker.check("identical actual first-zero prefix", padding_ok)

    # J is not a translation on arbitrary seed states. It becomes one on
    # the post-zero invariant affine plane, exactly as required in the proof.
    j = [[Q(1), Q(1), Q(0)], [Q(0), Q(1), Q(0)], [Q(0), Q(0), Q(1)]]
    affine_ok = True
    for lam in (-1, 1):
        a = [[Q(0)] * 3, [Q(0)] * 3, [Q(2), Q(3), Q(lam)]]
        affine_ok = affine_ok and mm(mm(a, a), a) == a
        for basis in range(8):
            theta = [Q(int(i == basis)) for i in range(8)]
            s, c0, c1 = theta[:3], theta[3:6], [theta[6], Q(0), theta[7]]
            for b in range(22, 42, 2):
                out, nxt = (1215 << (b - 6)) + 14336, (5 << (b + 2)) + 3774
                affine_ok = affine_ok and state(out, a, j, s, c0, c1) == state(nxt, a, j, s, c0, c1)
    checker.check("exact affine state bridge for both zero eigenvalues and all eight parameter directions", affine_ok)
    s, c0, c1 = [Q(2), Q(7), Q(1)], [Q(1), Q(2), Q(3)], [Q(4), Q(0), Q(5)]
    drift = [a0 - b0 for a0, b0 in zip(plus(mv(j, c0), c1), c0)]
    checker.check("first-zero qualification is necessary in the test model",
                  plus(mv(j, s), c1) != plus(s, drift))


def controls(checker):
    good = True
    for multiplier, sign, cycle in ((3, -1, [5, 7, 10]),
                                     (5, 1, [1, 3, 8, 4, 2]),
                                     (5, 1, [13, 33, 83, 208, 104, 52, 26])):
        good = good and [step(n, multiplier, sign) for n in cycle] == cycle[1:] + cycle[:1]
    checker.check("bounded control cycles admit constant weak values", good)
    # Do not silently transfer the six-step arithmetic to a different map.
    endpoint = []
    for multiplier, sign in ((3, -1), (5, 1)):
        n = (5 << 22) + 3774
        for _ in range(6):
            n = step(n, multiplier, sign)
        endpoint.append(n)
    checker.check("the displayed six-step pump is specific to 3x+1",
                  all(n != (1215 << 16) + 14336 for n in endpoint))


def main():
    parser = evidence_parser(__doc__, quick=False)
    parser.parse_args()
    checker = Checker(quiet=True)
    try:
        carry_checks(checker)
        polynomial_checks(checker)
        transfer_checks(checker)
        controls(checker)
    except (ArithmeticError, ValueError, TypeError, IndexError) as err:
        checker.check("execution", False, str(err))
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
