"""Exact reached residue spans with actual numeral witnesses."""

from collections import deque
from fractions import Fraction as Q

from tools import Checker, evidence_parser


def eye(d):
    return [[Q(int(i == j)) for j in range(d)] for i in range(d)]


def mm(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def mv(a, x):
    return [sum(v * w for v, w in zip(row, x)) for row in a]


def rank(rows):
    if not rows:
        return 0
    rows = [list(row) for row in rows]
    pivot = 0
    for column in range(len(rows[0])):
        selected = next((i for i in range(pivot, len(rows)) if rows[i][column]), None)
        if selected is None:
            continue
        rows[pivot], rows[selected] = rows[selected], rows[pivot]
        scale = rows[pivot][column]
        rows[pivot] = [x / scale for x in rows[pivot]]
        for i in range(len(rows)):
            if i != pivot:
                factor = rows[i][column]
                rows[i] = [a - factor * b for a, b in zip(rows[i], rows[pivot])]
        pivot += 1
        if pivot == len(rows):
            break
    return pivot


def homogeneous(a, c):
    d = len(a)
    return [[Q(x) for x in row] + [Q(c[i])] for i, row in enumerate(a)] + [[Q(0)] * d + [Q(1)]]


def closure(maps, seed):
    """Basis insertion terminates by dimension, not by an integer cutoff."""
    spans = [[], [], []]
    witnesses = [[], [], []]
    queue = deque()

    def add(n, value):
        residue = n % 3
        if rank(spans[residue] + [value]) > len(spans[residue]):
            spans[residue].append(value)
            witnesses[residue].append(n)
            queue.append((n, value))

    add(1, list(seed))
    while queue:
        n, value = queue.popleft()
        for bit in (0, 1):
            add(2 * n + bit, mv(maps[bit], value))
        if sum(map(len, spans)) > 3 * len(seed):
            raise RuntimeError("dimension bound violated")
    return spans, witnesses


def validate_closure(maps, seed, spans, witnesses):
    good = True
    for residue in range(3):
        good = good and rank(spans[residue]) == len(spans[residue])
        for value, n in zip(spans[residue], witnesses[residue]):
            actual = list(seed)
            for bit in bin(n)[3:]:
                actual = mv(maps[int(bit)], actual)
            good = good and n > 0 and n % 3 == residue and actual == value
            for bit in (0, 1):
                target = spans[(2 * residue + bit) % 3]
                good = good and rank(target + [mv(maps[bit], value)]) == len(target)
    return good


def square_root_checks(checker):
    good = True
    for d in range(1, 7):
        j = eye(d)
        for i in range(d - 1):
            j[i][i + 1] = Q(1)
        b = homogeneous(j, [int(i == d - 1) for i in range(d)])
        size = d + 1
        square = mm(b, b)
        nilpotent = [[square[i][k] - int(i == k) for k in range(size)] for i in range(size)]
        power = eye(size)
        total = [[Q(0) for _ in range(size)] for _ in range(size)]
        coefficient = Q(1)
        for k in range(size):
            total = [[total[i][j] + coefficient * power[i][j] for j in range(size)] for i in range(size)]
            power = mm(power, nilpotent)
            coefficient *= (Q(1, 2) - k) / (k + 1)
        good = good and total == b and power == [[0] * size for _ in range(size)]
    checker.check("finite unipotent square-root polynomial through homogeneous dimension seven", good)


def span_checks(checker):
    j3 = eye(3)
    j3[0][1] = j3[1][2] = Q(1)
    projection = [[1, 0, 0], [0, 1, 0], [0, 0, 0]]
    cases = [
        (projection, j3, [0, 0, 0], [1, -1, 2], [0, 0, 1]),
        (projection, eye(3), [0, 0, 1], [0, 1, 0], [1, 0, 0]),
        ([[0] * 3 for _ in range(3)], j3, [1, 2, 3], [0, 0, 0], [0, 0, 1]),
        ([[1, 0, 0], [2, 0, 0], [3, 0, 0]], j3, [0, 0, 0], [0, 0, 0], [1, 0, 0]),
        ([[2, 1], [-1, 0]], [[1, 1], [0, 1]], [0, 1], [0, 0], [0, 0]),
    ]
    closure_ok = equality_ok = image_ok = True
    proper_example = None
    for index, (a, j, s, c0, c1) in enumerate(cases):
        maps = [homogeneous(a, c0), homogeneous(j, c1)]
        seed = [Q(x) for x in s] + [Q(1)]
        spans, witnesses = closure(maps, seed)
        closure_ok = closure_ok and validate_closure(maps, seed, spans, witnesses)
        full = [value for group in spans for value in group]
        dimension = rank(full)
        equality_ok = equality_ok and len(spans[0]) == len(spans[1]) == dimension
        image_ok = image_ok and all(rank(spans[2] + [mv(maps[0], value)]) == len(spans[2]) for value in full)
        odd_images = [mv(maps[1], value) for value in spans[2]]
        image_ok = image_ok and rank(odd_images + spans[2]) == rank(odd_images) == len(spans[2])
        if index == 1:
            proper_example = (dimension, len(spans[2]), all(value[2] == 0 for value in spans[2]))
    checker.check("every residue basis has actual numeral witnesses and invariant closure", closure_ok)
    checker.check("residue zero and one equal the entire reached span in all test systems", equality_ok)
    checker.check("zero image containment and odd invariance of residue two", image_ok)
    checker.check("residue two can be proper even for an idempotent zero map", proper_example == (4, 3, True))

    d = 9
    maps = []
    for bit in (0, 1):
        matrix = [[0] * d for _ in range(d)]
        for r in range(d):
            matrix[(2 * r + bit) % d][r] = 1
        maps.append(homogeneous(matrix, [0] * d))
    seed = [Q(int(i == 1)) for i in range(d)] + [Q(1)]
    spans, witnesses = closure(maps, seed)
    checker.check("nonunipotent modular control has exact reached closure",
                  validate_closure(maps, seed, spans, witnesses))
    checker.check("modulo-nine permutation disproves dropping unipotence",
                  list(map(len, spans)) == [3, 3, 3] and rank(spans[0] + spans[1]) == 6)


def carry_checks(checker):
    good = True
    for t in (3, 5, 7):
        modulus = (1 << t) - 1
        for a in range(1, modulus):
            j, output = divmod(3 * a, modulus)
            good = good and 3 * a + j == j * (1 << t) + output
            for b in range(2, 13):
                if j == 0:
                    if b % 2:
                        continue
                    u, w = ((1 << b) - 4) // 3, (1 << b) - 2
                elif j == 1:
                    if b % 2 == 0:
                        continue
                    u, w = ((1 << (b + 1)) - 4) // 3, (1 << b) - 2
                else:
                    u = w = (1 << b) - 1
                good = good and 0 <= u < 1 << b and 0 <= w < 1 << b and 3 * u + 2 == j * (1 << b) + w
    checker.check("exact initialized-carry table", good)


def main():
    parser = evidence_parser(__doc__, quick=False)
    parser.parse_args()
    checker = Checker(quiet=True)
    try:
        square_root_checks(checker)
        span_checks(checker)
        carry_checks(checker)
    except (ArithmeticError, ValueError, TypeError, IndexError, RuntimeError) as err:
        checker.check("execution", False, str(err))
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
