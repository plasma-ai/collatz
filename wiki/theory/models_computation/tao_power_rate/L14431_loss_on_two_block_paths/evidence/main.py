"""Replay the distance-four mergers, prefix tests and three loss examples.

Run from the repository root with the shared tools installed
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14431_loss_on_two_block_paths/evidence/main.py

Both modes take a few seconds. Python integers suffice for the 16 block
levels and inverse comparisons through 4 or 6 prefix blocks. The proof
supplies the sign argument, the duration bound and the transfer to lifts.
"""

from __future__ import annotations

from itertools import product

from tools import Checker, evidence_parser


def step(x: int) -> int:
    """Advance the positive shortcut."""
    return (3 * x + 1) // 2 if x % 2 else x // 2


def trace(x: int, steps: int) -> tuple[int, str]:
    """Read the input parities and return the endpoint and word."""
    bits = []
    for _ in range(steps):
        bits.append(str(x % 2))
        x = step(x)
    return x, ''.join(bits)


def first_meeting(x: int, y: int, steps: int) -> tuple[int, int, int] | None:
    """Return the first equal-count meeting by the given deadline."""
    a = b = 0
    for t in range(1, steps + 1):
        a += x % 2
        b += y % 2
        x, y = step(x), step(y)
        if x == y and a == b:
            return t, a, x
    return None


def distance_four(check: Checker) -> None:
    """Lift each residue once for each admissible three-bit word."""
    level = {0: 0}
    for r in range(1, 17):
        lifts = {}
        hits = []
        for x, endpoint in level.items():
            for residue, constant in [(3, 5), (1, 7)]:
                digit = (residue - endpoint) % 8
                v = x + 8 ** (r - 1) * digit
                u = endpoint + 9 ** (r - 1) * digit
                z = (9 * u + constant) // 8
                if not (0 < v < 8**r and u % 8 == residue):
                    raise ValueError('Invalid block lift')
                lifts[v] = z
                hit = first_meeting(v, v + 4, 3 * r)
                if hit is not None:
                    if hit != (3 * r, 2 * r, z):
                        raise ValueError(f'Unexpected first meeting for {v} at {hit}')
                    hits.append(v)
        check.check(f'complete residue set at {r} blocks', len(lifts) == 2**r)
        expected = [36238392974331, 88357787556859] if r == 16 else []
        check.check(
            f'first meetings at {r} blocks', sorted(hits) == expected, str(hits)
        )
        level = lifts


def beats(k: int, q: int, num: int, den: int, budget: int) -> bool:
    """Seek an inverse path with offset strictly above num/den."""
    if k == 0:
        return num < 0
    if q % 3 == 0:
        return False
    for h in range(1, budget - k + 2):
        # Invert the last gap on both the threshold and the terminal residue.
        a, b = 2**h * num - den, 3 * den
        if (a + b) * 2 ** (k - 1) >= b * 3 ** (k - 1):
            break
        parent, remainder = divmod(2**h * q - 1, 3)
        if not remainder and beats(k - 1, parent, a, b, budget - h):
            return True
    return False


def prefix_tests(check: Checker) -> None:
    """List every failing prefix, keeping the two duration bounds separate."""
    for fixed, last, failures in [
        (True, 4, ['ABBA', 'BAAB', 'BABA']),
        (False, 6, ['BBAABB', 'BBBABB']),
    ]:
        for p in range(last + 1):
            m = 2 * p + 1
            budget = 3 * p + 4 if fixed else 4 * m - 2
            failed = []
            count = 0
            for word in product('AB', repeat=p):
                c, d = 0, 1
                for block in word:
                    c = 9 * c + d * (5 if block == 'A' else 7)
                    d *= 8
                a, b = 3 * c - d, 16 * d
                q = a * pow(b, -1, 3**m) % 3**m
                if not beats(m, q, a, b, budget):
                    failed.append(''.join(word))
                count += 1
            expected = failures if p == last else []
            check.check(
                f'prefix length {p}, duration at most {budget}',
                count == 2**p and failed == expected,
                str(failed),
            )


def examples(check: Checker) -> None:
    """Check all three starts, the suffix partners and the delayed pair."""
    tail = 'A' * 6 + 'B' * 9 + 'AABB'
    for prefix, v, n, end in [
        ('', 84277516196904955, 38, 789968281871017955),
        ('BAAB', 921169594140949700489, 46, 13830809853817964025137),
        ('BBAABB', 33547760932280252512377, 50, 637494732572520297658835),
    ]:
        p = len(prefix)
        blocks = prefix + tail
        bits = blocks.replace('A', '110').replace('B', '101')
        check.check(
            f'word, count and odd endpoint at depth {n}',
            trace(v, len(bits)) == (end, bits)
            and bits.count('1') == n
            and end % 2 == 1,
        )
        candidates = [i for i in range(p + 1) if blocks.startswith('AAAA', i)]
        check.check(f'unique eligible cut at depth {n}', candidates == [p])
        x, _ = trace(v, 3 * p)
        z, _ = trace(x, 9)
        check.check(
            f'distance four at depth {n}',
            first_meeting(z, z + 4, 48) == (48, 32, end),
        )
        for shift in (1, 3):
            check.check(
                f'first suffix meeting for shift {shift} at depth {n}',
                first_meeting(x, x - shift, 57) == (57, 38, end),
            )
        if n == 46:
            y = 2 * v - 7
            check.check(
                'first meeting after one initial halving on the reference',
                first_meeting(2 * v, y, 70) == (70, n, end),
            )
            gaps = (1, 2, 3, 2, 1, 3, 2, 2, 1)
            word = ''.join('1' + '0' * (g - 1) for g in gaps)
            check.check(
                'delayed prefix to q',
                trace(y, len(word)) == ((3 * x - 1) // 16, word),
            )


def main() -> int:
    """Run every finite test in either mode."""
    evidence_parser(__doc__ or 'Check the two-block losses.').parse_args()
    check = Checker()
    distance_four(check)
    prefix_tests(check)
    examples(check)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
