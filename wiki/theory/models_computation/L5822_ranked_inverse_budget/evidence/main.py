"""Check the ranked inverse-budget query and complete-union calibration.

Run from the repository root:
  uv run --no-sync python wiki/theory/models_computation/L5822_ranked_inverse_budget/evidence/main.py

Exact integers, no external inputs; runtime is seconds. Independent words
use a derived complete length bound, not a cached success or depth guess.
"""

from __future__ import annotations

from tools import Checker, evidence_parser


def require(ok: bool, message: str) -> None:
    """Reject a missing arithmetic guard or incomplete witness."""
    if not ok:
        raise ValueError(message)


def step(n: int) -> int:
    """Apply the literal section map."""
    return (3 * n + 1) // 2 if n % 2 else (3 * n // 4 if n % 4 == 0 else (n - 2) // 4)


def advance(n: int, count: int) -> int:
    """Replay the specified number of literal forward edges."""
    for _ in range(count):
        n = step(n)
    return n


def inverse(y: int, letter: str) -> int:
    """Apply and check a literal nonnegative integer inverse edge."""
    if letter == 'P':
        z = 4 * y + 2
    elif letter == 'U':
        require(y % 3 == 0, 'U guard')
        z = 4 * y // 3
    else:
        require(letter == 'V' and y % 3 == 2, 'V guard')
        z = (2 * y - 1) // 3
    require(z >= 0 and step(z) == y, 'Literal inverse edge')
    return z


class Query:
    """Search a fixed original threshold with a finite ternary budget."""

    def __init__(self, original: int) -> None:
        """Retain the unchanged original and proven failed budgets."""
        require(original > 0, 'Original is positive')
        self.original = original
        self.failed: dict[int, int] = {}

    def search(self, y: int, budget: int) -> str | None:
        """Return a guarded accepting word or prove its bounded absence."""
        require(y >= 0 and budget >= 0, 'Query domain')
        if y < self.original:
            return ''
        debt = self.original * 3**budget - (y + 1) * 2**budget
        if debt < 0 or self.failed.get(y, -1) >= budget:
            return None
        choices = []
        if budget:
            if y % 3 == 2:
                choices.append(('V', budget - 1))
            elif y % 3 == 0:
                choices.append(('U', budget - 1))
        choices.append(('P', budget))
        for letter, remaining in choices:
            z = inverse(y, letter)
            next_debt = self.original * 3**remaining - (z + 1) * 2**remaining
            require((remaining, next_debt) < (budget, debt), 'Rank descent')
            answer = self.search(z, remaining)
            if answer is not None:
                return letter + answer
        self.failed[y] = max(self.failed.get(y, -1), budget)
        return None


def independent_words(original: int, y: int, budget: int) -> bool:
    """Enumerate complete finite words using the separate P-count bound."""
    p_bound, value = 0, 2 * 2**budget
    while value <= original * 3**budget:
        p_bound += 1
        value *= 3
    layer = [(y, budget)]
    for _ in range(budget + p_bound + 1):
        next_layer = []
        for x, remaining in layer:
            if x < original:
                return True
            next_layer.append((4 * x + 2, remaining))
            if remaining and x % 3 == 0:
                next_layer.append((4 * x // 3, remaining - 1))
            if remaining and x % 3 == 2:
                next_layer.append(((2 * x - 1) // 3, remaining - 1))
        layer = next_layer
    return False


def terminal(n: int) -> tuple[set[int], int]:
    """Certify a smaller orbit and count its ternary multiplications."""
    values: set[int] = set()
    a = 0
    while n != 0:
        require(n not in values and len(values) < 100000, 'Unresolved smaller orbit')
        values.add(n)
        a += bool(n % 2 or n % 4 == 0)
        n = step(n)
    values.add(0)
    return values, a


def ranked_replay(n: int, y: int, word: str) -> int:
    """Check every rank transition and the final common-future identity."""
    merge = y
    budget = sum(letter != 'P' for letter in word)
    for letter in word:
        debt = n * 3**budget - (y + 1) * 2**budget
        require(debt >= 0, 'Successful word was incorrectly pruned')
        z = inverse(y, letter)
        remaining = budget - (letter != 'P')
        next_debt = n * 3**remaining - (z + 1) * 2**remaining
        require((remaining, next_debt) < (budget, debt), 'Certificate rank')
        y, budget = z, remaining
    require(0 <= y < n, 'Unchanged original threshold')
    require(advance(y, len(word)) == merge, 'Common-future replay')
    return y


def native_minimum(n: int, multiplier: int, constant: int) -> int:
    """Label a native basin only after closing its actual trajectory."""
    values: list[int] = []
    seen: dict[int, int] = {}
    while n not in seen:
        require(len(values) < 1000, 'Unknown native orbit; no label assigned')
        seen[n] = len(values)
        values.append(n)
        n = n // 2 if n % 2 == 0 else (multiplier * n + constant) // 2
    return min(values[seen[n] :])


def main() -> int:
    """Compare independent searches and replay the uniform productions."""
    evidence_parser(__doc__ or '', quick=False).parse_args()
    checker = Checker(quiet=True)
    for n in range(1, 25):
        for y in range(n, 65):
            for budget in range(5):
                word = Query(n).search(y, budget)
                checker.check(
                    f'complete words {n} {y} {budget}',
                    (word is not None) == independent_words(n, y, budget),
                )
                if word is not None:
                    require(ranked_replay(n, y, word) < n, 'Returned witness')
    union, complete_budget = {0}, 0
    for n in range(1, 14):
        for y in range(257):
            checker.check(
                f'complete smaller union {n} {y}',
                (Query(n).search(y, complete_budget) is not None) == (y in union),
            )
        orbit, a = terminal(n)
        union.update(orbit)
        complete_budget = max(complete_budget, a)
    essential_p = 'PVVVVVUVUVVVPUVVVUVVUVUUVVVVUV'
    checker.check('P branch witness', ranked_replay(14, 303, essential_p) == 13)
    checker.check(
        'competing U branch misses the complete union',
        303 in union and 1214 in union and 404 not in union,
    )
    answer = Query(14).search(303, 28)
    checker.check(
        'complete query retains the necessary P branch',
        answer is not None and answer.startswith('P'),
    )
    for n, t, word, m in (
        (6, 0, 'UV', 5),
        (135, 4, 'UVV', 67),
        (1215, 7, 'UVVVVV', 607),
        (135135, 117, 'VUV', 84717),
    ):
        merge = advance(n, t)
        checker.check(f'fixture {n}', ranked_replay(n, merge, word) == m)
        answer = Query(n).search(merge, sum(letter != 'P' for letter in word))
        checker.check(f'query accepts fixture {n}', answer is not None)
    checker.check('cancellation is no capture', inverse(3, 'U') == 4 and step(4) == 3)
    checker.check('one-credit query at 3 rejects', Query(3).search(3, 1) is None)
    for k in range(1, 129):
        for lift in range(3):
            unit = (1 if k % 2 else 3) + 4 * lift
            n = 2**k * unit - 1
            x = n
            for _ in range(k):
                require(x % 2 == 1, 'Odd-run guard')
                x = step(x)
            require(x % 4 == 2, 'Odd-run p exit')
            x = step(x)
            checker.check(
                f'odd-run production {k} {unit}',
                ranked_replay(n, x, 'U' + 'V' * (k - 1)) == (n - 1) // 2,
            )
    for r in (20, 52, 84):
        n = 60 * 8**r - 3
        x = advance(n, 2 * r + 6)
        word = 'PVPVU' + 'V' * (2 * r + 2)
        checker.check(
            f'packet tail rank {r}', ranked_replay(n, x, word) == 20 * 4**r - 1
        )
    for r, post_packet, word in (
        (66, 85, ''),
        (127, 80, ''),
        (255, 193, ''),
        (511, 363, ''),
        (1023, 573, 'UVV'),
        (2047, 1034, ''),
        (4095, 2132, ''),
    ):
        q = 12 if r % 2 else 60
        n = q * 8**r - 3
        merge = advance(n, 2 * r + post_packet)
        checker.check(
            f'large packet literal certificate {r}', ranked_replay(n, merge, word) < n
        )
        checker.check(f'large packet query {r}', Query(n).search(merge, 3) is not None)
    checker.check(
        'minus control basins',
        (native_minimum(20, 3, -1), native_minimum(17, 3, -1)) == (5, 17),
    )
    checker.check(
        'five control basins',
        (native_minimum(20, 5, 1), native_minimum(17, 5, 1)) == (13, 17),
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
