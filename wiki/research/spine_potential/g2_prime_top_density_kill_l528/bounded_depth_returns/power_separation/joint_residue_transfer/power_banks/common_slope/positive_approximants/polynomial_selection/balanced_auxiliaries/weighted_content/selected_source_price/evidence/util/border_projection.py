"""A border defect tests the intrinsic complete-basis repair.

The exact last-coordinate image index gives a basis-independent lower
bound, while a proper positive period face remains cheap. Formal words
only; no source or tail is silently substituted for an ordinary source.
"""

from checks import require
import json
from fractions import Fraction as Q
from math import lcm, log
from flint import fmpq_mat, fmpz_mat


def code_lcg(seed, n):
    out = []
    for _ in range(n):
        seed = (1664525 * seed + 1013904223) % 2**32
        out.append(seed >> 31)
    return out


def run(P):
    word = code_lcg(1, P)
    K = P - 1
    h = 2 * K
    e = [word[n % P] for n in range(h + K + 1)]
    F = [[e[m + 1 + k] - e[m + k] for m in range(1, K + 1)] for k in range(K)]
    FM = fmpz_mat(F)
    det = int(FM.det())
    require("det", det)
    rhs = fmpq_mat(K, 1, [0] * (K - 1) + [1])
    sol = fmpq_mat(FM).solve(rhs)
    require("fmpq_mat(FM) * sol == rhs", fmpq_mat(FM) * sol == rhs)
    vv = [Q(int(x.p), int(x.q)) for x in sol.entries()]
    order = lcm(*(x.denominator for x in vv))
    z = [int(order * x) for x in vv]
    require(
        "FM * fmpz_mat(K, 1, z) == fmpz_mat(K, 1, [0] * (K - 1) + [order])",
        FM * fmpz_mat(K, 1, z) == fmpz_mat(K, 1, [0] * (K - 1) + [order]),
    )
    require(
        "all((sum((e[m + 1 + k] - e[m + k] for m in range(1, P + 1))) == 0 for k in range(K)))",
        all(
            (
                sum((e[m + 1 + k] - e[m + k] for m in range(1, P + 1))) == 0
                for k in range(K)
            )
        ),
    )
    old = e[-1]
    e[-1] = 1 - old
    sg = 1 - 2 * old
    for k in range(K):
        for m in range(1, h + 1):
            original = word[(m + 1 + k) % P] - word[(m + k) % P]
            require(
                "e[m + 1 + k] - e[m + k] == original + sg * int(k == K - 1 and m == h)",
                e[m + 1 + k] - e[m + k] == original + sg * int(k == K - 1 and m == h),
            )
    for k in range(K):
        require(
            "sum((e[m + 1 + k] - e[m + k] for m in range(1, P + 1))) == 0",
            sum((e[m + 1 + k] - e[m + k] for m in range(1, P + 1))) == 0,
        )
    if P == 503:
        require("order * 9 ** h > 8 ** (h + K)", order * 9**h > 8 ** (h + K))
    return dict(
        period=P,
        h=h,
        K=K,
        period_word="".join(map(str, word)),
        complete_phase_index=abs(det),
        last_coordinate_image=order,
        log_lower_basis_l1=log(order),
        violates_literal_9_8_basis_rate=order * 9**h > 8 ** (h + K),
        violates_GE_basis_rate=order * 243**h > 128 ** (h + K),
        cheap_proper_face_l1=P,
        defect_position=h + K,
    )


if __name__ == "__main__":
    for P in (17, 31, 61, 127, 251, 503):
        print(json.dumps(run(P)), flush=True)
