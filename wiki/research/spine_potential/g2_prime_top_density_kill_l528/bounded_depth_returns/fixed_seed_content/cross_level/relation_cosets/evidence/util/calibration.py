"""Checks for cofinal affine rank and the deletion-index first test.

The increasing common-prefix fixtures are symbolic ordinary integers that
converge to the 2,3 cycle. Only residues needed for exact minors/gcds are
computed. The enormous sources themselves are never materialized.
"""

from itertools import combinations
from math import gcd, lcm

from .checks import require
from .relations import history, v2
from .singleton import delta, probe


def line_checks():
    count = 0
    examples = []
    for p, sigma, z0 in (
        (3, 1, 28),
        (3, 1, 704),
        (3, -1, 2**30 + 12345),
        (5, 1, 3 * (2**30 + 7) + 1),
    ):
        zs, bits, A, E = history(z0, p, sigma, steps=100)
        for t, s in combinations(range(min(30, len(bits))), 2):
            u = E[t] * 2**s - E[s] * 2**t
            v = 2**t * A[s] - A[t] * 2**s
            w = E[t] * A[s] - A[t] * E[s]
            content = gcd(u, v, w)
            u, v, w = (u // content, v // content, w // content)
            require(
                u * A[t] + v * E[t] == w * 2**t,
                'calibration: u * A[t] + v * E[t] == w * 2 ** t',
            )
            require(
                u * A[s] + v * E[s] == w * 2**s,
                'calibration: u * A[s] + v * E[s] == w * 2 ** s',
            )
            defect = v * z0 - u
            require(defect, 'calibration: defect')
            ceiling = v2(defect)
            collinear = []
            for j in range(len(bits)):
                if u * A[j] + v * E[j] == w * 2**j:
                    collinear.append(j)
                    require(
                        2**j * (v * zs[j] - w) == defect * A[j],
                        'calibration: 2 ** j * (v * zs[j] - w) == defect * A[j]',
                    )
                    require(j <= ceiling, 'calibration: j <= ceiling')
            require(max(t, s) <= ceiling, 'calibration: max(t, s) <= ceiling')
            count += 1
            if t == 0 and s in (3, 5, 12):
                examples.append(
                    dict(
                        p=p,
                        sigma=sigma,
                        z0=z0,
                        times=[t, s],
                        line=[u, v, w],
                        ceiling=ceiling,
                        collinear_times=collinear,
                    )
                )
    return dict(checked_lines=count, examples=examples)


def log2_mod_three_power(target, exponent):
    """Digit lifting, not an exponential enumeration of the exponent."""
    require(exponent >= 1 and target % 3, 'calibration: exponent >= 1 and target % 3')
    k = 0 if target % 3 == 1 else 1
    period = 2
    modulus = 3
    for _ in range(1, exponent):
        modulus *= 3
        choices = [
            k + j * period
            for j in range(3)
            if pow(2, k + j * period, modulus) == target % modulus
        ]
        require(len(choices) == 1, 'calibration: len(choices) == 1')
        k = choices[0]
        period *= 3
    require(
        pow(2, k, modulus) == target % modulus,
        'calibration: pow(2, k, modulus) == target % modulus',
    )
    require(pow(2, period, modulus) == 1, 'calibration: pow(2, period, modulus) == 1')
    return (k, period)


def index_family(m):
    B = [1, 1, 0] * m
    word = []
    ts = []
    for zeros in (1, 2, 3, 4):
        ts.append(len(word))
        word += B + [0] * zeros
    A, E = ([1], [0])
    for t, bit in enumerate(word):
        A.append(3 * A[-1] if bit else A[-1])
        E.append(3 * E[-1] if bit else E[-1] + 2**t)
    exponent = sum(word)
    target = (E[-1] * pow(2 ** len(word), -1, A[-1]) - 1) % A[-1]
    k0, period = log2_mod_three_power(target, exponent)
    k = k0 + period
    N = max(ts)
    mismatch = 3 * m + 1
    require(
        all((len({word[t + j] for t in ts}) == 1 for j in range(mismatch))),
        'calibration: all((len({word[t + j] for t in ts}) == 1 for j in range(mismatch)))',
    )
    require(
        [word[t + mismatch] for t in ts] == [1, 0, 0, 0],
        'calibration: [word[t + mismatch] for t in ts] == [1, 0, 0, 0]',
    )
    columns = [[1, A[t] * 2 ** (N - t), E[t] * 2 ** (N - t)] for t in ts]
    full = delta(columns) // 2**N
    deleted = delta(columns[1:]) // 2**N
    require(
        full > 0 and deleted > 0 and (deleted % full == 0),
        'calibration: full > 0 and deleted > 0 and (deleted % full == 0)',
    )
    modulus_values = lcm(full, deleted)
    modulus_source = 2**N * modulus_values
    denominator = A[-1]
    numerator_mod = (
        2 ** len(word) * (pow(2, k, denominator * modulus_source) + 1) - E[-1]
    ) % (denominator * modulus_source)
    require(
        numerator_mod % denominator == 0,
        'calibration: numerator_mod % denominator == 0',
    )
    source_residue = numerator_mod // denominator
    vals = []
    for t in ts:
        numerator = A[t] * source_residue + E[t]
        require(numerator % 2**t == 0, 'calibration: numerator % 2 ** t == 0')
        vals.append(numerator // 2**t % modulus_values)
    gfull = gcd(full, *(z - vals[0] for z in vals[1:]))
    gdeleted = gcd(deleted, *(z - vals[1] for z in vals[2:]))
    d, ddeleted = (full // gfull, deleted // gdeleted)
    q = deleted // full
    require(ddeleted % d == 0, 'calibration: ddeleted % d == 0')
    index = ddeleted // d
    require(
        index == q * gfull // gdeleted, 'calibration: index == q * gfull // gdeleted'
    )
    block_a, block_b = (9**m, 8**m)
    require(
        full == 10 * block_b * (block_a - block_b),
        'calibration: full == 10 * block_b * (block_a - block_b)',
    )
    require(
        deleted == 20 * block_a * block_b * (block_a - block_b),
        'calibration: deleted == 20 * block_a * block_b * (block_a - block_b)',
    )
    require(
        (gfull, gdeleted) == (2 * block_b, 4 * block_b),
        'calibration: (gfull, gdeleted) == (2 * block_b, 4 * block_b)',
    )
    require(
        (d, q, index) == (5 * (block_a - block_b), 2 * block_a, block_a),
        'calibration: (d, q, index) == (5 * (block_a - block_b), 2 * block_a, block_a)',
    )
    if m == 1:
        z0 = (2 ** len(word) * (2**k + 1) - E[-1]) // denominator
        rec = probe(z0, ts)
        require(
            rec['mismatch'] == mismatch and rec['singleton_index'] == 0,
            "calibration: rec['mismatch'] == mismatch and rec['singleton_index'] == 0",
        )
        require(
            rec['initial_kernel_generator'] == d,
            "calibration: rec['initial_kernel_generator'] == d",
        )
        require(
            rec['coefficient_step'] == q, "calibration: rec['coefficient_step'] == q"
        )
        require(
            q // gcd(q, rec['coefficient_residue']) == index,
            "calibration: q // gcd(q, rec['coefficient_residue']) == index",
        )
        require(
            rec['branch_primitive'] == [block_a, 4 * (block_a - block_b)],
            "calibration: rec['branch_primitive'] == [block_a, 4 * (block_a - block_b)]",
        )
        nu = block_a * z0 + 4 * (block_a - block_b)
        require(nu % block_b == 0, 'calibration: nu % block_b == 0')
        require(
            rec['maximal_content'] == d * (nu // block_b),
            "calibration: rec['maximal_content'] == d * (nu // block_b)",
        )
    return dict(
        m=m,
        word_length=len(word),
        word_ones=exponent,
        times=ts,
        common_prefix_length=mismatch,
        terminal_exponent=k,
        terminal_exponent_period=period,
        source_residue_modulus=modulus_source,
        source_residue=source_residue,
        initial_kernel_generator=d,
        deletion_kernel_generator=ddeleted,
        coefficient_step=q,
        deletion_index=index,
        dyadic_index=v2(index),
        fixed_raw_valuation=N + mismatch + v2(q) - v2(index)
        if index % 2 == 0
        else None,
    )
