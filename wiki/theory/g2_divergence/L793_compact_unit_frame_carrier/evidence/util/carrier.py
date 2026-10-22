"""Two-vector unit carriers; no determinant or Gaussian solve in a carrier step."""

from __future__ import annotations


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def dot(left: list[int], right: list[int], modulus: int) -> int:
    require(len(left) == len(right), 'dot-product lengths disagree')
    total = 0
    for x, y in zip(left, right):
        total = (total + x * y) % modulus
    return total


def matrix(word: list[int], m: int, n: int, modulus: int) -> list[list[int]]:
    if m == -1:
        return []
    require(m >= 0 and n - m >= 0 and n + m < len(word), 'missing finite digit halo')
    return [[word[n + j - i] % modulus for j in range(m + 1)] for i in range(m + 1)]


class UnitCarrier:
    """Persistent data: determinant and two vectors, each entry in Z/(2^q)."""

    def __init__(
        self,
        word: list[int],
        m: int,
        n: int,
        q: int,
        determinant: int,
        inverse: list[list[int]],
    ):
        self.word, self.m, self.n, self.q = word, m, n, q
        self.modulus = 1 << q
        self.p = determinant % self.modulus
        require(q >= 1 and self.p % 2 == 1, 'carrier determinant is not a unit')
        size = m + 1
        require(
            size >= 0
            and len(inverse) == size
            and all(len(row) == size for row in inverse),
            'wrong inverse shape',
        )
        if not size:
            require(self.p == 1, 'empty determinant is not 1')
            self.x, self.v = [], []
            return
        a = self.matrix()
        self.x = [row[0] % self.modulus for row in inverse]
        s = [0] + [a[i - 1][-1] for i in range(1, size)]
        self.v = [dot(row, s, self.modulus) for row in inverse]

    def matrix(self) -> list[list[int]]:
        return matrix(self.word, self.m, self.n, self.modulus)

    def expand(self) -> list[list[int]]:
        size = len(self.x)
        out = [[0] * size for _ in range(size)]
        for i in range(size):
            out[i][0] = self.x[i]
            for j in range(1, size):
                previous = out[i - 1][j - 1] if i else 0
                out[i][j] = (
                    previous
                    - self.x[i] * self.v[size - j]
                    + self.v[i] * self.x[size - j]
                ) % self.modulus
        return out

    def border_determinant(self) -> int:
        """One larger principal determinant, even or odd; no new inverse."""
        a = matrix(self.word, self.m + 1, self.n, self.modulus)
        size = self.m + 1
        mi = self.expand()
        column = [a[i][-1] for i in range(size)]
        u = [dot(row, column, self.modulus) for row in mi]
        alpha = (a[-1][-1] - dot(a[-1][:-1], u, self.modulus)) % self.modulus
        return self.p * alpha % self.modulus

    def step(self, dm: int, dn: int):
        require((dm, dn) in ((1, 0), (-1, 0), (0, 1), (0, -1)), 'not a unit wall step')
        require(self.m + dm >= -1, 'step below the empty-matrix row')
        modulus, size = self.modulus, self.m + 1
        old, mi = self.matrix(), self.expand()
        new = matrix(self.word, self.m + dm, self.n + dn, modulus)
        if dn and not size:
            p, updated = 1, []
        elif dn:
            order = (
                list(range(1, size)) + [0]
                if dn == 1
                else [size - 1] + list(range(size - 1))
            )
            position = size - 1 if dn == 1 else 0
            c = [[row[j] for j in order] for row in old]
            cinv = [mi[j] for j in order]
            difference = [
                (new[i][position] - c[i][position]) % modulus for i in range(size)
            ]
            h = [dot(row, difference, modulus) for row in cinv]
            lam = (1 + h[position]) % modulus
            require(lam % 2 == 1, 'horizontal step has nonunit determinant')
            scale = pow(lam, -1, modulus)
            updated = [
                [
                    (cinv[i][j] - h[i] * cinv[position][j] * scale) % modulus
                    for j in range(size)
                ]
                for i in range(size)
            ]
            p = (-1 if (size - 1) % 2 else 1) * self.p * lam % modulus
        elif dm == 1:
            column = [new[i][-1] for i in range(size)]
            row = new[-1][:-1]
            u = [dot(line, column, modulus) for line in mi]
            w = [
                dot(row, [mi[i][j] for i in range(size)], modulus) for j in range(size)
            ]
            alpha = (new[-1][-1] - dot(row, u, modulus)) % modulus
            require(alpha % 2 == 1, 'vertical addition has nonunit determinant')
            scale = pow(alpha, -1, modulus)
            updated = [
                [(mi[i][j] + u[i] * scale * w[j]) % modulus for j in range(size)]
                + [-u[i] * scale % modulus]
                for i in range(size)
            ]
            updated.append([-scale * x % modulus for x in w] + [scale])
            p = self.p * alpha % modulus
        elif size == 1:
            p, updated = 1, []
        else:
            h = mi[-1][-1]
            require(h % 2 == 1, 'vertical removal has nonunit determinant')
            scale = pow(h, -1, modulus)
            updated = [
                [
                    (mi[i][j] - mi[i][-1] * mi[-1][j] * scale) % modulus
                    for j in range(size - 1)
                ]
                for i in range(size - 1)
            ]
            p = self.p * h % modulus
        return UnitCarrier(self.word, self.m + dm, self.n + dn, self.q, p, updated)


def walk_frame(seed: UnitCarrier, top: int, left: int, side: int) -> dict:
    require(side >= 1 and (seed.m, seed.n) == (top - 1, left - 1), 'wrong frame seed')
    result = {(seed.m, seed.n): seed}
    current = seed
    for dm, dn in ((0, 1), (1, 0), (0, -1), (-1, 0)):
        for _ in range(side + 1):
            current = current.step(dm, dn)
            result[current.m, current.n] = current
    require(
        (current.m, current.n, current.p, current.x, current.v)
        == (seed.m, seed.n, seed.p, seed.x, seed.v),
        'perimeter carrier did not close',
    )
    for n in range(left, left + side):
        require(
            result[top - 1, n].border_determinant() % 2 == 0,
            'top run is not zero modulo 2',
        )
    return result


def fill_window(
    frame: dict, top: int, left: int, side: int, boundary_value, small_determinant
) -> dict:
    """L792 on generated boundary carriers; no direct large determinant call."""
    seed = frame[top - 1, left - 1]
    out = {}
    for i in range(side):
        for j in range(side):
            m, n = top + i, left + j
            distances = dict(top=i + 1, bottom=side - i, left=j + 1, right=side - j)
            d = min(distances.values())
            if d >= seed.q:
                out[m, n] = 0
                continue
            direction = next(key for key, value in distances.items() if value == d)
            points = dict(
                top=(top - 1, n),
                bottom=(top + side, n),
                left=(m, left - 1),
                right=(m, left + side),
            )
            carrier = frame[points[direction]]
            a = matrix(seed.word, m, n, seed.modulus)
            out[m, n] = boundary_value(
                a,
                carrier.matrix(),
                carrier.expand(),
                carrier.p,
                d,
                direction,
                seed.q,
                small_determinant,
            )
    return out
