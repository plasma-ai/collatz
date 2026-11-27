"""First test of dense predecessor banks ending at a globally shallow pd time.

Full saturated kernels are tested for source escape. LLL only chooses an
attained vector; no optimality or uniform bound is asserted.
"""

from .common import need
from flint import fmpz_mat
from .certificate_geometry import completed_orbit, v2
from .return_data import data, normalize, int_kernel
from .return_sparse import clock_rows, failure
from .return_pairs import normalized_pair


def global_pd(xs):
    B = [3 * v2(x + 1) - 2 * t for t, x in enumerate(xs)]
    high = -(10**100)
    out = []
    for t in range(len(xs) - 1, -1, -1):
        if B[t] >= high:
            high = B[t]
            out.append(t)
    return list(reversed(out))


def test(seed, m, fraction):
    xs = completed_orbit(seed)
    pd = global_pd(xs)
    candidates = [
        j
        for j in range(2 * m + 1, len(pd))
        if v2(xs[pd[j]] + 1) <= 3 and 20 <= pd[j] < len(xs) - 20
    ]
    if not candidates:
        return None
    j = candidates[(len(candidates) - 1) * fraction // 4]
    starts = pd[j - (2 * m + 1) : j + 1]
    T = starts[-1]
    need(
        2 * (T - starts[0]) <= 5 * (len(starts) - 1) + 3 * v2(xs[T] + 1),
        '2 * (T - starts[0]) <= 5 * (len(starts) - 1) + 3 * v2(xs[T] + 1)',
    )
    D = data('collatz', seed, T + 100)
    L = normalize(D)
    _, _, defects = clock_rows(L, 3, 2, starts, 100)
    rows = [[L['u'][t] for t in starts]] + defects[:m]
    K = int_kernel(rows, len(starts))
    reduced = fmpz_mat(K).lll()
    vectors = [
        [int(reduced[i, k]) for k in range(len(starts))] for i in range(reduced.nrows())
    ]
    sources = [normalized_pair(D, L, starts, c)[0] for c in vectors]
    escaping = [c for c, A in zip(vectors, sources) if A]
    record = dict(
        seed=str(seed),
        m=m,
        endpoint=T,
        starts=starts,
        endpoint_depth=v2(xs[T] + 1),
        span=T - starts[0],
        kernel_rank=len(K),
        source_escape=bool(escaping),
        defect_bound=max((abs(x) for row in defects[:m] for x in row)),
    )
    if escaping:
        gamma = min(escaping, key=lambda c: sum((abs(x) for x in c)))
        record.update(
            coefficients=gamma,
            coefficient_l1=sum((abs(x) for x in gamma)),
            coefficient_bits=max((abs(x) for x in gamma)).bit_length(),
            **failure(D, L, starts, gamma, 100),
        )
        need(
            record['first_failure'] is None or record['first_failure'] > m,
            "record['first_failure'] is None or record['first_failure'] > m",
        )
    return record


def run():
    out = []
    for seed in [27, 77671, 837799, 2**181 - 1]:
        for m in [2, 4, 8, 12]:
            for fraction in [1, 3]:
                record = test(seed, m, fraction)
                if record:
                    out.append(record)
    return out
