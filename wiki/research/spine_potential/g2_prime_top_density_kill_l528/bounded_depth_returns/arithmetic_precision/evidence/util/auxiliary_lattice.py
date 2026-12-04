"""Exact underdetermined Padé/lattice first tests; no asymptotic inference."""

import os
from tools import Checker

CHECKER = Checker(quiet=True)


def require(condition, name):
    if not CHECKER.check(name, bool(condition)):
        raise RuntimeError(name)


from fractions import Fraction as Q
from pathlib import Path
from math import gcd, lcm
from functools import reduce
from itertools import product
import json
import time

from sympy import Matrix
from pade_forms import BASE, TAIL, evaluate, primitive_pair

HERE = Path(
    os.environ.get(
        'P5_PRECISION_OUTPUT', Path(__file__).resolve().parents[1] / 'output'
    )
)
HERE.mkdir(parents=True, exist_ok=True)
REPO = next(
    p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').is_file()
)


def v2(x):
    require(x, 'x')
    x = Q(x)
    return (abs(x.numerator) & -abs(x.numerator)).bit_length() - (
        x.denominator & -x.denominator
    ).bit_length()


def lattice_fit(n, ell, m, eps=None, local_only=False):
    start = time.monotonic()
    if eps is None:
        eps = lambda j: j.bit_count() % 2
    total = [0]
    for j in range(1, m + 2 * n + 24):
        total.append(total[-1] + eps(j))
    delta = [total[k + 1] - total[1] for k in range(len(total) - 1)]
    exps = [k * (k - 1) // 2 + d for k, d in enumerate(delta)]
    ar = []
    for i in range(1, ell + 1):
        k = m + i
        powers = [
            j * (j + 1) // 2 - i * j + delta[k - j] - delta[k] for j in range(n + 1)
        ]
        lo, hi = min(powers), max(powers)
        require(lo <= 0 <= hi, 'lo <= 0 <= hi')
        row = [2 ** (3 * (e - lo)) * 3 ** (2 * (hi - e)) for e in powers]
        g = reduce(gcd, row)
        ar.append([v // g for v in row])
    dim = n + 1 - ell
    # Pigeonhole: H^dim > product(sum(row)+1) suffices for a nonzero
    # exact kernel vector with |x_j|<=H. The integral bit bound is rigorous.
    hbits = (sum((sum(row) + 1).bit_length() for row in ar) + dim - 1) // dim + 1
    penalty = 2 ** (hbits + 2 * n + 20)
    emb = Matrix(
        [
            [int(j == k) for k in range(n + 1)] + [penalty * row[j] for row in ar]
            for j in range(n + 1)
        ]
    )
    reduced = emb.lll(delta=Q(3, 4))
    candidates = []
    for row in reduced.tolist():
        if all(v == 0 for v in row[n + 1 :]):
            vec = [int(v) for v in row[: n + 1]]
            require(any(vec), 'any(vec)')
            require(
                all(sum(a * x for a, x in zip(r, vec)) == 0 for r in ar),
                'all((sum((a * x for a, x in zip(r, vec))) == 0 for r in ar))',
            )
            candidates.append(vec)
    require(candidates, 'candidates')
    # Remove the common old-prefix value from every P/Q pair. Thus image
    # rank depends only on eps[m-n+2 : m+ell+2], not on the earlier prefix.
    local_base = m - n
    local_prefix = [Q(0)]
    local_sum = Q(0)
    for k in range(local_base + 1, m + 1):
        local_sum += BASE ** (exps[k] - exps[local_base]) * t_power(k - local_base)
        local_prefix.append(local_sum)
    images = []
    for vec in candidates:
        q = [x * BASE ** (m * j) for j, x in enumerate(vec)]
        qr = evaluate(q, TAIL * BASE**2)
        pr = sum(
            q[j] * (TAIL * BASE**2) ** j * local_prefix[n - j] for j in range(n + 1)
        )
        images.append((pr, qr))
    pairs = []
    for i in range(len(candidates)):
        for j in range(i):
            if images[i][0] * images[j][1] != images[j][0] * images[i][1]:
                pairs.append(
                    max(
                        max(abs(x).bit_length() for x in candidates[i]),
                        max(abs(x).bit_length() for x in candidates[j]),
                    )
                )
    pair_bits = min(pairs) if pairs else None
    raw_clear = 3 ** (m * m + n * n + 8 * m + n)
    uniform_v = 3 * m * (m + 2 * ell + 1) // 2 + 10 * (m + ell + 1)
    certified_pair_margin = (
        uniform_v - raw_clear.bit_length() - pair_bits - 2
        if pair_bits is not None
        else None
    )
    if local_only:
        return dict(
            n=n,
            ell=ell,
            m=m,
            coefficient_bound_bits=hbits,
            image_rank=2 if pairs else int(any(p or q for p, q in images)),
            best_distinct_pair_bits=pair_bits,
            certified_pair_margin=certified_pair_margin,
            all_basis_bits=max(abs(x).bit_length() for row in candidates for x in row),
            kernel_vectors_found=len(candidates),
        )
    coeff = min(candidates, key=lambda row: max(abs(x) for x in row))
    qc = [x * BASE ** (m * j) for j, x in enumerate(coeff)]
    t = TAIL * BASE**2
    partial = Q(0)
    prefixes = []
    for k in range(m + 1):
        partial += BASE ** exps[k] * t**k
        prefixes.append(partial)
    pp = sum(qc[j] * t**j * prefixes[m - j] for j in range(n + 1))
    qq = evaluate(qc, t)
    require(qq, 'qq')
    require(
        (raw_clear * pp).denominator == (raw_clear * qq).denominator == 1,
        '(raw_clear * pp).denominator == (raw_clear * qq).denominator == 1',
    )
    coeff_bits = max(abs(x).bit_length() for x in coeff)
    require(
        max(abs(raw_clear * pp), abs(raw_clear * qq))
        < raw_clear * 2 ** (coeff_bits + 2),
        'max(abs(raw_clear * pp), abs(raw_clear * qq)) < raw_clear * 2 ** (coeff_bits + 2)',
    )
    aa, bb = primitive_pair(pp, qq)
    qvals = [v2(q) if q else None for q in qc]

    def lower(k):
        return min(
            v + 3 * exps[k - j] + 10 * k for j, v in enumerate(qvals) if v is not None
        )

    residual = Q(0)
    for k in range(m + ell + 1, m + 2 * n + 20):
        c = sum(qc[j] * BASE ** exps[k - j] for j in range(n + 1))
        residual += c * t**k
        if residual and lower(k + 1) > v2(residual):
            break
    else:
        raise AssertionError('No proved first nonzero remainder')
    val = v2(residual) + v2(Q(bb) / qq)
    require(
        v2(raw_clear * residual) >= uniform_v, 'v2(raw_clear * residual) >= uniform_v'
    )
    height = max(abs(aa).bit_length(), bb.bit_length())
    return dict(
        n=n,
        ell=ell,
        m=m,
        free_dimension=dim,
        pigeonhole_coefficient_bits=hbits,
        actual_coefficient_bits=max(abs(x).bit_length() for x in coeff),
        best_distinct_pair_coefficient_bits=pair_bits,
        certified_pair_margin=certified_pair_margin,
        kernel_vectors_found=len(candidates),
        exact_error_v2=val,
        primitive_height_bits=height,
        margin_bits=val - height,
        remainder_cut=k,
        tail_bound=lower(k + 1),
        seconds=round(time.monotonic() - start, 3),
    )


def t_power(k):
    return (TAIL * BASE**2) ** k


def local_profiles():
    result = []
    for n in (4, 6):
        start = time.monotonic()
        ell, m = n // 2, 9 * n
        lower = m - n + 2
        worst = 0
        min_slack = 10**9
        min_margin = 10**9
        count = 0
        for bits in product((0, 1), repeat=n + ell):

            def eps(j):
                return bits[j - lower] if lower <= j < lower + len(bits) else 0

            row = lattice_fit(n, ell, m, eps=eps, local_only=True)
            require(row['image_rank'] == 2, "row['image_rank'] == 2")
            worst = max(worst, row['best_distinct_pair_bits'])
            min_slack = min(
                min_slack,
                row['coefficient_bound_bits'] - row['best_distinct_pair_bits'],
            )
            min_margin = min(min_margin, row['certified_pair_margin'])
            require(
                row['certified_pair_margin'] > 0, "row['certified_pair_margin'] > 0"
            )
            count += 1
        result.append(
            dict(
                n=n,
                ell=ell,
                m=m,
                complete_local_profiles=count,
                maximal_two_image_coefficient_bits=worst,
                minimum_slack_below_one_vector_pigeonhole_bound=min_slack,
                minimum_certified_pair_margin=min_margin,
                seconds=round(time.monotonic() - start, 3),
            )
        )
    return result


def main():
    require(3**991 < 2**1620, '3 ** 991 < 2 ** 1620')
    require(5**82 > 2**135, '5 ** 82 > 2 ** 135')
    # A rational-series control must have rank-one evaluated images and
    # identically zero remainders, despite an abundance of formal solutions.
    t = TAIL * BASE**2
    m = 36
    q1 = [Q(8**m), -Q(8**m)]
    q2 = [Q(0), BASE**m * 8**m, -(BASE**m) * 8**m]
    p1 = Q(8**m)
    p2 = BASE**m * 8**m * t
    require(evaluate(q1, t) / (1 - t) == p1, 'evaluate(q1, t) / (1 - t) == p1')
    require(evaluate(q2, t) / (1 - t) == p2, 'evaluate(q2, t) / (1 - t) == p2')
    require(
        p1 * evaluate(q2, t) == p2 * evaluate(q1, t),
        'p1 * evaluate(q2, t) == p2 * evaluate(q1, t)',
    )
    rows = []
    for n in (4, 8, 12, 16, 24, 32, 48):
        row = lattice_fit(n, n // 2, 9 * n)
        rows.append(row)
        print(json.dumps(row), flush=True)
        (HERE / 'auxiliary_lattice.json').write_text(json.dumps(rows, indent=2) + '\n')
    local = local_profiles()
    print(json.dumps(dict(complete_local_profile_tests=local)), flush=True)
    (HERE / 'auxiliary_lattice_local.json').write_text(
        json.dumps(local, indent=2) + '\n'
    )


if __name__ == '__main__':
    main()
    raise SystemExit(CHECKER.finish())
