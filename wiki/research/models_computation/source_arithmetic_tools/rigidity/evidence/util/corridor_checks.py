"""Exact checks of the saturation and strict-corridor corrections."""

from .checks import require
import json
import math
import random
import itertools
from fractions import Fraction as F
from pathlib import Path
from flint import fmpz_mat
from .bordered_carries import lift

OUT = Path(__file__).resolve().parents[1] / 'output'


def nearest(x):
    return (2 * x.numerator + x.denominator) // (2 * x.denominator)


def main():
    rng = random.Random(11284)
    count = 0
    for p, q in [(3, 2), (9, 8), (243, 128), (2187, 2048)]:
        for N in range(2, 9):
            M = 2 * N
            ys = [rng.randrange(-100, 101) for _ in range(M + 1)]
            digits = [q * ys[j + 1] - p * ys[j] for j in range(M)]
            mat = fmpz_mat(
                [[digits[k - i] for i in range(N + 1)] for k in range(N + 1, M)]
            )
            ker, dim = mat.nullspace()
            require(dim >= 2, 'dim >= 2')
            for col in range(dim):
                aa = [int(ker[i, col]) for i in range(N + 1)]
                g = math.gcd(*aa)
                aa = [a // g for a in aa]
                w = sum((aa[i] * ys[N + 1 - i] for i in range(N + 1)))
                require(w % q ** (M - N - 1) == 0, 'w % q ** (M - N - 1) == 0')
                if w:
                    require(
                        sum(map(abs, aa)) * max(map(abs, ys[1 : N + 2]))
                        >= abs(w)
                        >= q ** (M - N - 1),
                        'sum(map(abs, aa)) * max(map(abs, ys[1:N + 2])) >= abs(w) >= q ** (M - N - 1)',
                    )
                PP = [
                    sum((aa[i] * digits[k - i] for i in range(min(k, N) + 1)))
                    for k in range(N + 1)
                ]
                G = p * ys[0] * sum((a * F(q, p) ** i for i, a in enumerate(aa))) + sum(
                    (b * F(q, p) ** i for i, b in enumerate(PP))
                )
                require(p**N * G == q ** (N + 1) * w, 'p ** N * G == q ** (N + 1) * w')
                count += 1
    corridors = []
    grouped = []
    for p, q, c0 in [(9, 8, 0), (243, 128, 106), (2187, 2048, 0)]:
        word = [rng.randrange(2) for _ in range(25)]
        ys = lift(word, p, q, c0)
        for k in [1, 2, 3, 4, 6, 8]:
            values = []
            for block in itertools.product([0, 1], repeat=k):
                f = sum((e * p ** (k - 1 - i) * q**i for i, e in enumerate(block)))
                values.append(f)
            require(math.gcd(*values) == 1, 'math.gcd(*values) == 1')
            require(
                (p - q) * max(values) == p**k - q**k,
                '(p - q) * max(values) == p ** k - q ** k',
            )
            checks = 0
            for start in range(0, len(word) - k + 1, k):
                f = sum((word[start + i] * p ** (k - 1 - i) * q**i for i in range(k)))
                require(
                    q**k * ys[start + k] == p**k * ys[start] + (p - q) * f,
                    'q ** k * ys[start + k] == p ** k * ys[start] + (p - q) * f',
                )
                checks += 1
            grouped.append(
                dict(
                    p=p,
                    q=q,
                    k=k,
                    full_block_gcd=p - q,
                    maximum_carry=p**k - q**k,
                    same_source_blocks=checks,
                )
            )
        beta = F(q, p)
        theta = beta ** len(word) * (ys[-1] + 1 / (1 + beta))
        xi = theta / q
        hh = []
        for j, e in enumerate(word):
            power = xi * F(p, q) ** j
            h = nearest(power)
            xx = power - h
            require(abs(xx) < F(1, p), 'abs(xx) < F(1, p)')
            require(h == (ys[j] + e) // q, 'h == (ys[j] + e) // q')
            require(q * h - int(xx < 0) == ys[j], 'q * h - int(xx < 0) == ys[j]')
            hh.append(h)
        require(
            all(
                (
                    q * hh[j + 1] - p * hh[j] == word[j + 1] - word[j]
                    for j in range(len(word) - 1)
                )
            ),
            'all((q * hh[j + 1] - p * hh[j] == word[j + 1] - word[j] for j in range(len(word) - 1)))',
        )
        boundary = []
        for h in range(25):
            for sign in [-1, 1]:
                x = F(h) + F(sign, p)
                if x <= 0:
                    continue
                start = x
                for t in range(1, 30):
                    x *= F(p, q)
                    if abs(x - nearest(x)) > F(1, p):
                        boundary.append(t)
                        break
                else:
                    require(False, ('unescaped boundary', p, q, start))
        require(q**4 > p**3, 'q ** 4 > p ** 3')
        corridors.append(
            dict(
                p=p,
                q=q,
                finite_same_source_corridor=25,
                boundary_inputs=len(boundary),
                max_boundary_escape=max(boundary),
            )
        )
    word = []
    for L in range(1, 31):
        word.extend([0] + [1] * L)
    largest = 0
    for i in range(len(word)):
        for j in range(i + 1, len(word)):
            k = 0
            while j + k < len(word) and word[i + k] == word[j + k]:
                k += 1
            require(word[j : j + k].count(0) <= 1, 'word[j:j + k].count(0) <= 1')
            largest = max(largest, k)
    result = dict(
        saturation_rows=count,
        corridors=corridors,
        increasing_run_word_length=len(word),
        max_repeated_length=largest,
        grouping_checks=grouped,
    )
    (OUT / 'corridor_checks.json').write_text(json.dumps(result, indent=2) + '\n')
    print(
        json.dumps(
            {k: v for k, v in result.items() if k != 'grouping_checks'}
            | {'grouped_cases': len(grouped)}
        )
    )


if __name__ == '__main__':
    main()
