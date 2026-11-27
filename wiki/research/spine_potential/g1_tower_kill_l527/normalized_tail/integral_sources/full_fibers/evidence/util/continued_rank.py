"""Continued rank: exact finite evidence helpers."""

from pathlib import Path
import sys

BASE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(BASE / 'evidence/util'))
sys.path.insert(0, str(BASE / 'escape_costs/evidence/util'))
from checks import require
from math import lcm
from flint import fmpq_poly, fmpz_mat
from boundary import setup, conv, pair_record


def polyrow(p):
    return [p[i] for i in range(p.degree() + 1)]


def revpair(p, q, D):
    A = [p[D - i] if D - i >= 0 else 0 for i in range(D + 1)]
    B = [q[D - i] if D - i >= 0 else 0 for i in range(D + 1)]
    den = lcm(*(int(x.denominator) for x in A + B))
    return ([int(x * den) for x in A], [int(x * den) for x in B], den)


def case(kind, N=100, cap=40):
    c, pre, sign = setup(kind, 4 * N)
    num = fmpq_poly(list(reversed(c[:N])))
    den = fmpq_poly([0] * (N - 1) + [1])
    pm, pp = (fmpq_poly([0]), fmpq_poly([1]))
    qm, qp = (fmpq_poly([1]), fmpq_poly([0]))
    previous = None
    out = []
    step = 0
    while den:
        a, rem = divmod(num, den)
        p = a * pp + pm
        q = a * qp + qm
        degree = q.degree()
        require(p.degree() <= degree, 'continued_rank: exact obligation 31')
        if previous is not None and degree > cap:
            break
        if previous is not None:
            p0, q0, d0 = previous
            D = degree
            require(D > d0, 'continued_rank: exact obligation 36')
            if 2 * D >= N - 1:
                break
            A, B, m1 = revpair(p, q, D)
            C, E, m0 = revpair(p0, q0, D)
            f1 = conv(B, c, 2 * D)
            f0 = conv(E, c, 2 * D)
            require(
                f1[: D + 1] == A and (not any(f1[D + 1 :])),
                'continued_rank: exact obligation 42',
            )
            require(
                f0[: D + 1] == C and (not any(f0[D + 1 :])),
                'continued_rank: exact obligation 43',
            )
            wedge = [
                x - y for x, y in zip(conv(A, E, 2 * D + 1), conv(C, B, 2 * D + 1))
            ]
            require(
                not any(wedge[: 2 * D]) and abs(wedge[2 * D]) == m0 * m1,
                'continued_rank: exact obligation 45',
            )
            safe = pre if sign == 1 else (*pre[:-1], None)
            recs = [pair_record(bb, c, D, 2 * D, pre[2], safe) for bb in (B, E)]
            require(
                all((not r['zero_image'] for r in recs)),
                'continued_rank: exact obligation 48',
            )
            require(
                recs[0]['image'][0] * recs[1]['image'][1]
                != recs[1]['image'][0] * recs[0]['image'][1],
                'continued_rank: exact obligation 49',
            )
            if pre[-1] is not None:
                for r in recs:
                    value = r['image'][0] * pre[-1] + sign * r['image'][1]
                    if value:
                        require(
                            2 ** max(0, r['V']) * int(r['gcd'])
                            <= 2 ** max(0, -r['V']) * pre[-1] * int(r['raw_cost']),
                            'continued_rank: exact obligation 53',
                        )
            out.append(
                dict(
                    kind=kind,
                    D=D,
                    previous_degree=d0,
                    denominator_bits=[m1.bit_length(), m0.bit_length()],
                    pair_margin=min((r['paid_margin'] for r in recs)),
                    selected=recs,
                )
            )
        previous = (p, q, degree)
        num, den = (den, rem)
        pm, pp = (pp, p)
        qm, qp = (qp, q)
        step += 1
    return out
