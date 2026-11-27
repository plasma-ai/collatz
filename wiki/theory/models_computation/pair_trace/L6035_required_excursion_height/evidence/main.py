"""Check required excursions, whole source guards, and complete corridor certificates.

From the repository root: uv run --no-sync python -O <this path>.
Requires the repository tools package and Python standard library only.
The default exact check takes about one minute and less than 2 GiB;
--quick omits the two largest complete corridor graphs, and says so.
Universal quantifiers use the written proof. Finite source pools and
completed graphs certify only their named endpoints and transferred cells.
No computation here proves that every original source has a gaining head.
"""

from fractions import Fraction as F
import json
from pathlib import Path

from tools import Checker, evidence_parser
from util.arithmetic import actual, affine, require
from util.corridors import base_tight, complete_corridor, family, prefix_lift
from util.source_pool import endpoint46


def original(n, t, a=3):
    x, word = n, ''
    for _ in range(t):
        bit = str(x % 2)
        word += bit
        x = (a * x + 1) // 2 if bit == '1' else x // 2
    return x, word


def check_exit(row):
    """Replay the first cap exit in actual and transferred integer coordinates."""
    n, z, z7 = int(row['source']), int(row['source']), 7
    k, Y, P = F(1), F(1), 0
    for bit in reversed(row['word']):
        if bit == '0':
            z, z7, k, Y = 2 * z, 2 * z7, k / 2, 2 * Y
        else:
            require(
                (2 * z - 1) % 3 == (2 * z7 - 1) % 3 == 0,
                'whole guard transfers through first exit',
            )
            z, z7 = (2 * z - 1) // 3, (2 * z7 - 1) // 3
            k, Y, P = 3 * k / 2, (2 * Y + 1) / 3, P + 1
        require(z7 > 0 and z == z7 + F(n - 7) / k, 'physical lift identity')
        require(Y == F(8) / k - z7, 'base-seven anchor identity')
        if Y > row['C']:
            require(bit == '0' and P < row['K'], 'first exit precedes conductor limit')
            require(z > F((n - 7) * row['C'], 8), 'necessary integer peak')
            return
    raise AssertionError('planted gaining head never left its excluded corridor')


def main():
    args = evidence_parser(__doc__.splitlines()[0]).parse_args()
    checker = Checker()
    checker.check('complete smaller-source pool at seven', len(base_tight()) == 6)

    rows = [family(C) for C in (1, 2, 4, 8, 16, 32)]
    for row in rows:
        check_exit(row)
    checker.check(
        'six full-conductor constructions and literal map controls',
        [r['K'] for r in rows] == [6, 10, 18, 35, 68, 135],
    )

    fixture = json.loads(
        (Path(__file__).parent / 'assets' / 'guarded_sources.json').read_text()
    )
    large = rows[-1]
    fixed = fixture['construction']
    checker.check(
        'retained source, donor and whole word match their construction',
        all(large[key] == val for key, val in fixed.items()),
    )
    n, m, word = int(fixed['source']), int(fixed['donor']), fixed['word']
    p, carry, den = affine(word)
    checker.check(
        'retained literal head and entire ternary conductor',
        0 < m < n and actual(m, word) == n and den * n - carry == p * m,
    )
    lifted = prefix_lift(large)
    checker.check(
        'retained noncontracting binary lift and early changed source bit',
        lifted == fixture['prefix_lift'] and lifted['source_bits'] == 1268,
    )

    x, w = original(1567, 7)
    A = F(3 ** w.count('1'), 2 ** len(w))
    for label, C, Y0, counts in (
        ('fixed original', F(305212, 6561), F(1, 4), (296, 470)),
        ('moving endpoint', F(90943732, 1594323), F(1), (291, 474)),
    ):
        strict = complete_corridor(x, A, C, Y0=Y0, strict=True)
        closed = complete_corridor(x, A, C, Y0=Y0)
        checker.check(
            label + ' strict/inclusive all-head anchor threshold',
            (strict['states'], closed['states']) == counts
            and not strict['gains']
            and any(
                (g['m'], g['M'], g['P']) == (1055, 73, 48) for g in closed['gains']
            ),
        )

    # These are complete capped domains, not absences in unrestricted trees.
    for a, n, t, unit, count in (
        (3, 127, 12, True, 135),
        (3, 27, 27, False, 351),
        (3, 31, 55, True, 58),
        (5, 7, 12, False, 198),
    ):
        x, w = original(n, t, a)
        A = F(a ** w.count('1'), 2**t)
        graph = complete_corridor(x, A, 64, unit=unit, a=a)
        checker.check(
            f'complete cap-64 graph: multiplier {a}, source {n}, time {t}',
            graph['states'] == count and not graph['gains'],
        )

    # A three-minus cycle violates the monotone epsilon premise, not its conclusion.
    z, c, k = 5, F(-1), F(1)
    for bit in reversed('110'):
        if bit == '0':
            z, c, k = 2 * z, 2 * c, k / 2
        else:
            require((2 * z + 1) % 3 == 0, 'literal minus inverse guard')
            z, c, k = (2 * z + 1) // 3, (2 * c + 1) / 3, 3 * k / 2
    checker.check(
        'minus cycle decreases epsilon', z == 5 and k == F(9, 8) and -k * c == F(3, 8)
    )

    pool = endpoint46()
    checker.check(
        'complete endpoint-46 pool refutes both physical-cap repairs',
        pool['completed_source_traces'] == 46
        and [r['source'] for r in pool['all_gain_heads']] == [27, 31, 41],
    )

    cases = [(1211, 589, 28), (4844, 2351, 40), (19376, 9967, 59)]
    if not args.quick:
        cases += [(1211**2, 761054, 124), (1268**2, 838924, 125)]
    else:
        print(
            'QUICK: squared-bit-length graphs omitted; their finite certificates are not checked.'
        )
    for C, count, max_odds in cases:
        graph = complete_corridor(7, 1, C, unit=False)
        checker.check(
            f'complete conductor-transfer certificate at anchor cap {C}',
            graph['states'] == count
            and graph['maximum_odds'] == max_odds
            and max_odds < large['K']
            and not graph['gains'],
        )
        if C == 1268**2:
            checker.check(
                'noncontracting-prefix boundary is fully enumerated',
                graph['boundary_edges'] == 239750,
            )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
