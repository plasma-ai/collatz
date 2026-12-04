"""Exact author certificate; domain and proof bridge are on the owning pages."""

from .checks import require
from fractions import Fraction as F
from pathlib import Path
import json
from .macro_test import P, Q, N, T, ZMIN
from .press_transient_run import MU, H, G, row

L = 16628004660076039
TAILS = {
    'H': (1, 2, 2, 1, 2, 1, 2, 3, 1, 1, 2, 1, 1, 2, 5, 2, 2, 1, 6, 6, 1, 1, 6),
    'G': (1, 2, 3, 1, 1, 2, 1, 1, 2, 5, 2, 2, 5, 2, 1, 1, 3, 1, 1, 3, 2, 6),
}


def native(x, word):
    labels = [x]
    productions = []
    for e in word:
        p = 3 * x + 1
        require(p.denominator % 2, 'press_math: p.denominator % 2')
        v = (p.numerator & -p.numerator).bit_length() - 1
        require(v == e, 'press_math: v == e')
        productions.append(p)
        x = p / 2**e
        labels.append(x)
    return (labels, productions)


def main():
    require(
        2**8 * 11**9 > 20**9 and 2**11 * 43**9 > 100**9,
        'press_math: 2 ** 8 * 11 ** 9 > 20 ** 9 and 2 ** 11 * 43 ** 9 > 100 ** 9',
    )
    require(F(11, 20) + F(43, 100) < 1, 'press_math: F(11, 20) + F(43, 100) < 1')
    leaves = [1]
    q_leaves = []
    for k in range(1, 401):
        leaves.append(leaves[max(0, k - 8)] + leaves[max(0, k - 11)])
        nq = 1 if k <= 11 else leaves[k - 11]
        require(nq**9 <= 2 ** (k - 1), 'press_math: nq ** 9 <= 2 ** (k - 1)')
        q_leaves.append(nq)
    require(F(9, 8 * 2187) == F(1, 1944), 'press_math: F(9, 8 * 2187) == F(1, 1944)')
    require(
        F(243, 256) ** 4 * F(21871, 20480) ** 3 < 1,
        'press_math: F(243, 256) ** 4 * F(21871, 20480) ** 3 < 1',
    )
    require(2 * F(4, 3) + 3 < 6, 'press_math: 2 * F(4, 3) + 3 < 6')
    require(
        F(9, 8) * (18433 + F(14, 3) - 3) == 20739,
        'press_math: F(9, 8) * (18433 + F(14, 3) - 3) == 20739',
    )
    require(
        F(9, 8) * (F(14, 3) - 5) == F(-3, 8),
        'press_math: F(9, 8) * (F(14, 3) - 5) == F(-3, 8)',
    )
    for j in (1, 2, 8, 32):
        pressure = sum(
            (F(1, 2) ** (r + e) for r in range(j + 1) for e in range(2, j + 3)), F(0)
        )
        require(
            pressure == (1 - F(1, 2) ** (j + 1)) ** 2,
            'press_math: pressure == (1 - F(1, 2) ** (j + 1)) ** 2',
        )
    require(
        sum((F(3, 5) ** (r + e) for r in range(11) for e in range(2, 13)), F(0)) > 1,
        'press_math: sum((F(3, 5) ** (r + e) for r in range(11) for e in range(2, 13)), F(0)) > 1',
    )
    require(3 * 13 + 1 == 2**3 * 5, 'press_math: 3 * 13 + 1 == 2 ** 3 * 5')
    for name, nu in (('H', H), ('G', G)):
        w = TAILS[name]
        labels, ps = native(nu, w)
        require(labels[-1] == F(1, 13), 'press_math: labels[-1] == F(1, 13)')
        require(
            (len(w), sum(w)) == ((23, 52) if name == 'H' else (22, 48)),
            "press_math: (len(w), sum(w)) == ((23, 52) if name == 'H' else (22, 48))",
        )
        a, b = (MU, nu)
        for e in w + (4,):
            a, b = (3 * a, 3 * b + 1)
            require(
                T[0] > a and (T[0] - a) * 10 + T[1] - b > 0,
                'press_math: T[0] > a and (T[0] - a) * 10 + T[1] - b > 0',
            )
            a, b = (a / 2**e, b / 2**e)
        require(nu - MU / 139 < 0, 'press_math: nu - MU / 139 < 0')
        for r in range(3, 8):
            require(
                row(nu, 'P' * r + 'Q')['reason'] == 'type_mismatch',
                "press_math: row(nu, 'P' * r + 'Q')['reason'] == 'type_mismatch'",
            )
        for r in range(8, 65):
            wr = w + (4,) * (2 * r - (15 if name == 'H' else 14))
            require(
                len(wr) == 2 * r + 8 and sum(wr) == 8 * r - 8,
                'press_math: len(wr) == 2 * r + 8 and sum(wr) == 8 * r - 8',
            )
            mur = F(16 * L, 13 * 3 ** (3 * r + 13))
            require(
                mur == 256 * 3**8 * MU / F(3 ** (3 * r)),
                'press_math: mur == 256 * 3 ** 8 * MU / F(3 ** (3 * r))',
            )
            require(mur < F(139, 13), 'press_math: mur < F(139, 13)')
            residue = 3 ** (3 * r + 19) - L
            v = (residue & -residue).bit_length() - 1
            require(
                v == (2 if r % 2 == 0 else 1),
                'press_math: v == (2 if r % 2 == 0 else 1)',
            )
            qe = 4 + v
            mup = mur * F(2 ** (11 - qe), 3**6)
            nup = F(1, 13 * 2 ** (qe - 4)) - mup / 2048
            require(mup > 0 and nup > 0, 'press_math: mup > 0 and nup > 0')
            require(
                3 * mur < T[0] and (T[0] - 3 * mur) * 10 + T[1] - F(16, 13) > 0,
                'press_math: 3 * mur < T[0] and (T[0] - 3 * mur) * 10 + T[1] - F(16, 13) > 0',
            )
            require(
                5 * r + 7 - len(wr) > 8 * r + 11 - sum(wr),
                'press_math: 5 * r + 7 - len(wr) > 8 * r + 11 - sum(wr)',
            )
            a, b = (MU, nu)
            for e in wr:
                a, b = (3 * a / 2**e, (3 * b + 1) / 2**e)
            require(
                b == F(1, 13) and a == mur * F(3 ** (5 * r), 2 ** (8 * r)),
                'press_math: b == F(1, 13) and a == mur * F(3 ** (5 * r), 2 ** (8 * r))',
            )
            require(
                mur * F(9, 256) == mur / 27 * F(243, 256),
                'press_math: mur * F(9, 256) == mur / 27 * F(243, 256)',
            )
            require(
                MU / F(139) - MU / mur / F(13) < 0,
                'press_math: MU / F(139) - MU / mur / F(13) < 0',
            )
    require(L % 13 == 9, 'press_math: L % 13 == 9')
    fixtures = []
    A = P + P + Q
    B = P + Q
    for name, nu, past in (('H', H, A + A), ('G', G, A + B)):
        for r in (8, 9, 10, 12, 16):
            future = P * r + Q + A + A
            whole = past + future
            n, E = (len(whole), sum(whole))
            mod = 2 ** (E + 1)
            x = F((2**E - N(whole)) * pow(3**n, -1, mod) % mod)
            labels, prods = native(x, whole)
            entry = labels[len(past)]
            z = (13 * entry - 319) / 93312
            require(
                z.denominator == 1
                and int(z) % 2 ** (8 * r) == 0
                and (int(z) % 13 == 10),
                'press_math: z.denominator == 1 and int(z) % 2 ** (8 * r) == 0 and (int(z) % 13 == 10)',
            )
            y = MU * z + nu
            require(
                y.denominator == 1 and int(y) % 2 == 1 and (y > 1),
                'press_math: y.denominator == 1 and int(y) % 2 == 1 and (y > 1)',
            )
            wr = TAILS[name] + (4,) * (2 * r - (15 if name == 'H' else 14))
            ys, yp = native(y, wr)
            zend = z * F(3 ** (5 * r), 2 ** (8 * r))
            mur = F(16 * L, 13 * 3 ** (3 * r + 13))
            require(
                ys[-1] == mur * zend + F(1, 13),
                'press_math: ys[-1] == mur * zend + F(1, 13)',
            )
            require(
                zend.denominator == 1 and int(zend) % 3 ** (5 * r) == 0,
                'press_math: zend.denominator == 1 and int(zend) % 3 ** (5 * r) == 0',
            )
            require(
                int(zend) % 2 == 1 and int(zend) % 13 == 10,
                'press_math: int(zend) % 2 == 1 and int(zend) % 13 == 10',
            )
            require(
                ys[-1].denominator == 1 and ys[-1] > 1,
                'press_math: ys[-1].denominator == 1 and ys[-1] > 1',
            )
            require(
                (13 * int(ys[-1]) - 1) % 3 ** (2 * r - 13) == 0,
                'press_math: (13 * int(ys[-1]) - 1) % 3 ** (2 * r - 13) == 0',
            )
            peak = T[0] * z + T[1]
            require(
                max(yp) < peak <= max(prods), 'press_math: max(yp) < peak <= max(prods)'
            )
            p = 3 * ys[-1] + 1
            qe = (int(p) & -int(p)).bit_length() - 1
            require(
                qe == (6 if r % 2 == 0 else 5),
                'press_math: qe == (6 if r % 2 == 0 else 5)',
            )
            zn = (2187 * zend + 1) / 2048
            mup = mur * F(2 ** (11 - qe), 3**6)
            nup = F(1, 13 * 2 ** (qe - 4)) - mup / 2048
            require(
                p / 2**qe == mup * zn + nup, 'press_math: p / 2 ** qe == mup * zn + nup'
            )
            u = ys[-1]
            steps = 0
            targetmax = max(yp)
            while u != 1 and steps < 10000:
                p = 3 * u + 1
                a = (int(p) & -int(p)).bit_length() - 1
                targetmax = max(targetmax, p)
                u = p / 2**a
                steps += 1
            require(
                u == 1, 'finite fixture reaches terminal label within the stated cap'
            )
            require(targetmax < peak, 'press_math: targetmax < peak')
            fixtures.append(
                {
                    'state': name,
                    'r': r,
                    'source_entry': str(entry),
                    'source_z': str(z),
                    'target_start': str(y),
                    'target_end': str(ys[-1]),
                    'prefix_full_max': str(max(yp)),
                    'source_full_max': str(max(prods)),
                    'terminal_after_prefix': u == 1,
                    'tail_odd_steps': steps,
                    'native_Q_exit_exponent': qe,
                    'complete_target_max_through_test': str(targetmax),
                    'complete_target_below_source': targetmax < max(prods),
                }
            )
    out = {
        'standing': 'author exact checks; no cycle exclusion',
        'fixed_Q_stopping_thresholds': 400,
        'formal_tails': {k: list(v) for k, v in TAILS.items()},
        'fixtures': fixtures,
    }
    print(
        json.dumps(
            {
                'prefix_checks': 400,
                'fixtures': [
                    (
                        x['state'],
                        x['r'],
                        x['terminal_after_prefix'],
                        x['tail_odd_steps'],
                        x['complete_target_below_source'],
                    )
                    for x in fixtures
                ],
            },
            indent=2,
        )
    )
