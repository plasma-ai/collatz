"""Exact arithmetic checks for complete return cells; author evidence."""

from __future__ import annotations

import random
from fractions import Fraction as F
from itertools import product

from .checks import require
from .exact import block_data, orbit


def log_interval(x, n=80):
    z = (x - 1) / (x + 1)
    value = 2 * sum((z ** (2 * j + 1) / F(2 * j + 1) for j in range(n)), F(0))
    return (value, value + 2 * z ** (2 * n + 1) / ((2 * n + 1) * (1 - z * z)))


def floor(x):
    return x.numerator // x.denominator


def frac(x):
    return x - floor(x)


def allowed_masks(eligible, up):
    off, on = (1, 0)
    for j, yes in enumerate(eligible):
        off, on = (off + on, (off if j and up[j - 1] else off + on) if yes else 0)
    return off + on


def mask_factor_test():
    l2, u2 = log_interval(F(2))
    l3, u3 = log_interval(F(3))
    alo, ahi = (l3 / u2 - 1, u3 / l2 - 1)
    alpha = (alo + ahi) / 2
    require(F(1, 2) < alo < ahi < F(3, 5), 'F(1, 2) < alo < ahi < F(3, 5)')
    total = 0
    for depth in (F(3, 5), F(2, 3), F(4, 5), F(19, 20)):
        for length in range(1, 25):
            cuts = {F(0), F(1)}
            for j in range(length + 1):
                cuts.add(frac(-j * alpha))
                cuts.add(frac(depth - j * alpha))
            ordered = sorted(cuts)
            require(
                min((b - a for a, b in zip(ordered, ordered[1:])))
                > 4 * (length + 1) * (ahi - alo),
                'min((b - a for a, b in zip(ordered, ordered[1:]))) > 4 * (length + 1) * (ahi - alo)',
            )
            for a, b in zip(ordered, ordered[1:]):
                theta = (a + b) / 2
                phases = [frac(theta + j * alpha) for j in range(length)]
                eligible = [x < depth for x in phases]
                up = [
                    floor(theta + (j + 1) * alpha) == floor(theta + j * alpha)
                    for j in range(length - 1)
                ]
                require(
                    all((not (up[j] and up[j + 1]) for j in range(len(up) - 1))),
                    'all((not (up[j] and up[j + 1]) for j in range(len(up) - 1)))',
                )
                edges = sum(
                    (
                        eligible[j] and eligible[j + 1] and up[j]
                        for j in range(length - 1)
                    )
                )
                e = sum(eligible)
                exact = 2 ** (e - 2 * edges) * 3**edges
                require(
                    allowed_masks(eligible, up) == exact,
                    'allowed_masks(eligible, up) == exact',
                )
                require(
                    edges == sum((x < depth - alpha for x in phases[:-1])),
                    'edges == sum((x < depth - alpha for x in phases[:-1]))',
                )
                if length <= 8:
                    brute = sum(
                        (
                            all(
                                (
                                    (not z[j] or eligible[j])
                                    and (not j or not (up[j - 1] and z[j - 1] and z[j]))
                                    for j in range(length)
                                )
                            )
                            for z in product((0, 1), repeat=length)
                        )
                    )
                    require(exact == brute, 'exact == brute')
                total += 1
    approximants = []
    for p, q in [(3, 5), (7, 12), (10, 17), (24, 41), (31, 53), (179, 306)]:
        require(
            max(abs(alo - F(p, q)), abs(ahi - F(p, q))) < F(1, q * q),
            'max(abs(alo - F(p, q)), abs(ahi - F(p, q))) < F(1, q * q)',
        )
        approximants.append((p, q))
    return (total, approximants)


def source_test():
    rng = random.Random(119319)
    accepted = []
    for k, a in [(41, 65), (306, 485)]:
        mechanical = [(j + 1) * a // k - j * a // k for j in range(k)]
        for ratio in (F(3, 2), F(8, 5), F(7, 4), F(19, 10)):
            dl, du = log_interval(ratio)
            l2, u2 = log_interval(F(2))
            depth = dl / u2 - F(1, 50)
            available = [j for j in range(k) if F(j * a % k, k) < depth]
            found = 0
            for trial in range(60):
                marks = []
                for j in rng.sample(available, len(available)):
                    if rng.randrange(3):
                        continue
                    prev = (j - 1) % k
                    nxt = (j + 1) % k
                    if prev in marks and mechanical[prev] == 1:
                        continue
                    if nxt in marks and mechanical[j] == 1:
                        continue
                    marks.append(j)
                marks.sort()
                if len(marks) < 2:
                    continue
                blocks = []
                for j, nxt in zip(marks, marks[1:] + [marks[0] + k]):
                    s = nxt - j
                    q = sum((mechanical[t % k] - 1 for t in range(j, nxt)))
                    require(q >= 1, 'q >= 1')
                    blocks.append((q, s))
                word = [e for q, s in blocks for e in [q + 1] + [1] * (s - 1)]
                xs, _, _ = orbit(word)
                data = block_data(word, xs)
                vs = [v for v, q, s, t in data]
                base = min(vs)
                if max(vs) > ratio * base:
                    continue
                if any((v + 2**q - 1 >= 2 * base for v, q, s, t in data)):
                    continue
                bulk = []
                marks2 = []
                offset = 0
                for v, q, s, t in data:
                    marks2.append(offset)
                    u = v + 2**q - 1
                    local = []
                    for _ in range(s):
                        require(base <= u < 2 * base, 'base <= u < 2 * base')
                        e = 1 if 3 * u < 4 * base else 2
                        local.append(e)
                        bulk.append(e)
                        u = 3 * u / 2**e
                    require(
                        sum((e - 1 for e in local)) == q,
                        'sum((e - 1 for e in local)) == q',
                    )
                    require(
                        u == vs[len(marks2) % len(vs)], 'u == vs[len(marks2) % len(vs)]'
                    )
                    offset += s
                for length in range(1, min(k, 24) + 1):
                    codes = {}
                    for j in range(k):
                        physical = tuple((word[(j + t) % k] for t in range(length)))
                        rows = tuple((bulk[(j + t) % k] for t in range(length)))
                        mask = tuple((t for t, e in enumerate(physical) if e > 1))
                        last = physical[mask[-1]] if mask else 0
                        code = (rows, mask, last)
                        if code in codes:
                            require(codes[code] == physical, 'codes[code] == physical')
                        codes[code] = physical
                        for r, nxt in zip(mask, mask[1:]):
                            require(
                                physical[r] - 1
                                == sum((rows[t] - 1 for t in range(r, nxt))),
                                'physical[r] - 1 == sum((rows[t] - 1 for t in range(r, nxt)))',
                            )
                        require(
                            all(
                                (
                                    not (
                                        physical[t] > 1
                                        and physical[t + 1] > 1
                                        and (rows[t] == 1)
                                    )
                                    for t in range(length - 1)
                                )
                            ),
                            'all((not (physical[t] > 1 and physical[t + 1] > 1 and (rows[t] == 1)) for t in range(length - 1)))',
                        )
                accepted.append(
                    (k, a, str(ratio), len(data), sum((s == 1 for _, _, s, _ in data)))
                )
                found += 1
                if found == 4:
                    break
    require(
        len(accepted) >= 16 and sum((row[-1] for row in accepted)) > 0,
        'len(accepted) >= 16 and sum((row[-1] for row in accepted)) > 0',
    )
    return accepted


def perturbation_test():
    rng = random.Random(119327)
    l2, u2 = log_interval(F(2))
    l3, u3 = log_interval(F(3))
    alo, ahi = (l3 / u2 - 1, u3 / l2 - 1)
    alpha = (alo + ahi) / 2
    cases = 0
    for length in (3, 8, 16, 32):
        separation = min(
            (min(frac(j * alpha), 1 - frac(j * alpha)) for j in range(1, length + 1))
        )
        eps = separation / 7
        for trial in range(50):
            theta = F(rng.randrange(1000000), 1000000)
            errors = [F(0)] + [
                eps * t / 10001 for t in sorted(rng.sample(range(1, 10001), length))
            ]
            wants = [floor(theta + j * alpha + errors[j]) for j in range(length + 1)]
            left = max([theta] + [wants[j] - j * alpha for j in range(length + 1)])
            right = min(
                [theta + eps] + [wants[j] + 1 - j * alpha for j in range(length + 1)]
            )
            require(left < right, 'left < right')
            chosen = (left + right) / 2
            require(
                all((floor(chosen + j * alpha) == wants[j] for j in range(length + 1))),
                'all((floor(chosen + j * alpha) == wants[j] for j in range(length + 1)))',
            )
            for j in range(1, length + 1):
                pre = frac(theta + j * alpha + errors[j - 1])
                pure = frac(chosen + j * alpha)
                dist = min(frac(pre - pure), frac(pure - pre))
                require(dist <= 2 * eps, 'dist <= 2 * eps')
            cases += 1
    return cases
