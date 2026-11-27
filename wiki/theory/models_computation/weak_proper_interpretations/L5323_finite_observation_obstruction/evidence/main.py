"""Check finite observation replacement chains using actual integer orbits.

Four deterministic forty-stage chains test the residue construction and every
observable equality. The universal obstruction is proved on the claim page.
"""

from tools import Checker, evidence_parser


def shortcut(n):
    return n // 2 if n % 2 == 0 else (3 * n + 1) // 2


def parity_prefix(n, length):
    out = []
    for _ in range(length):
        out.append(n % 2)
        n = shortcut(n)
    return out


def runs(n, count):
    out = []
    even = 0
    while n % 2 == 0:
        n //= 2
        even += 1
    out.append(even)
    for _ in range(count):
        odd = 0
        while n % 2:
            n = shortcut(n)
            odd += 1
        even = 0
        while n % 2 == 0:
            n = shortcut(n)
            even += 1
        out.extend((odd, even))
    return tuple(out)


def observations(n, window, count):
    length = n.bit_length()
    return (length - 1, n >> (length - window), n % 2**window, runs(n, count))


def residue(pattern):
    result = 0
    for j in range(len(pattern)):
        candidates = [
            result + bit * 2**j
            for bit in (0, 1)
            if parity_prefix(result + bit * 2**j + 2 ** (len(pattern) + 3), j + 1)
            == pattern[: j + 1]
        ]
        if len(candidates) != 1:
            raise ValueError('parity cylinder is not uniquely determined')
        result = candidates[0]
    return result


def chain(window, count, sigma):
    pattern = ([1] * sigma + [0]) * (count + 1) + [1]
    q = len(pattern)
    low = residue(pattern)
    length, top = q + window + 5, 2 ** (window - 1)
    previous = None
    expected_runs = (0, *([sigma, 1] * count))
    for _ in range(40):
        start = (top << (length + 1 - window)) + low
        if parity_prefix(start, q) != pattern:
            return False
        before = observations(start, window, count)
        if previous is not None and before != previous:
            return False
        end = start
        for _ in range(sigma + 1):
            end = shortcut(end)
        after = observations(end, window, count)
        if before[2:] != (2**window - 1, expected_runs):
            return False
        if after[2:] != before[2:] or end <= 2 * start or after[0] <= before[0]:
            return False
        previous = after
        length, top = after[:2]
    return True


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    try:
        for window, count, sigma in ((1, 1, 4), (4, 2, 8), (8, 3, 8), (12, 4, 12)):
            checker.check(
                f'forty exact stages K={window}, k={count}, sigma={sigma}',
                chain(window, count, sigma),
            )
    except (ValueError, TypeError, IndexError, ArithmeticError) as error:
        checker.check('well-formed exact construction', False, str(error))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
