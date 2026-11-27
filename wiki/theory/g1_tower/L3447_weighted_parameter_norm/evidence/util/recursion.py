"""First test of one-new-vector induction; exact dimensions and quotient."""

import json, math
from flint import fmpz_mat
from .kernel import coeffs, carry, kernel


def bits(B):
    return max((abs(int(x)).bit_length() for row in B.tolist() for x in row))


def run(D, control):
    L = 9 * D // 5 + 1
    cs = (carry if control else coeffs)(L + 10)
    ans = dict(D=D, L=L, control=control, stages=[])
    for a in [0, (2 * D - L) // 2, 2 * D - L]:
        d = D - a
        l = L - a
        B = fmpz_mat(kernel(cs, d, l)).lll()
        A = fmpz_mat(kernel(cs, d - 1, l - 1)).lll()
        q0 = [int(row[d + 1]) for row in B.tolist()]
        k = min(
            (i for i, v in enumerate(q0) if v),
            key=lambda i: max((abs(int(x)) for x in B.tolist()[i])),
            default=None,
        )
        g = math.gcd(*q0)
        stage = dict(
            D=d,
            L=l,
            r=B.nrows(),
            prior_r=A.nrows(),
            full_bits=bits(B),
            shifted_prior_bits=bits(A),
            q0_gcd_bits=abs(g).bit_length(),
        )
        if k is not None:
            row = B.tolist()[k]
            stage['short_q0_bits'] = max((abs(int(x)).bit_length() for x in row))
            embedded = []
            for v in A.tolist():
                embedded.append([0] + list(v[:d]) + [0] + list(v[d:]))
            combined = fmpz_mat(embedded + [row])
            stage['spans'] = combined.rank() == B.nrows()
        ans['stages'].append(stage)
    return ans


CHECKER = None


def check(label, condition):
    if CHECKER is None:
        raise RuntimeError('evidence checker not initialized')
    if not CHECKER.check(label, bool(condition)):
        raise ArithmeticError(label)
