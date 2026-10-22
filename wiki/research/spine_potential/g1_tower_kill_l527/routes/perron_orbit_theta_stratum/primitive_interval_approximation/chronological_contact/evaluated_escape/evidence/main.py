"""Exact finite controls for paid evaluated rows and the literal-line gap.

Run from the repository root with uv run --no-sync python. Default and
--quick are identical, normally taking a few seconds. Uses exact integers
and Fraction arithmetic, stdlib, tools.Checker/evidence_parser, and the
explicit L850 evidence helper path loaded below. No external inputs,
discovery output, private paths or parallel jobs are consumed. Guards and
checks remain active under python -O.

Checks the nonmonotone odd-content cancellation, actual seed-27 repeated
jet counterexample and corrected certificate, overlapping-block counting,
a finite choice-avoidance and parity-parsing control, positive two-column
rows and root padding on a logarithmic-depth prefix, the signed fiber
antichain, and integer-weight saturation versus coefficient-only division.
Infinite existence and membership are proved on the owning page;
the finite choice prefix is not asserted to extend to its infinite witness.
"""

from fractions import Fraction
from functools import reduce
from importlib.util import module_from_spec, spec_from_file_location
from itertools import product
from math import comb, gcd
from pathlib import Path
from random import Random

from tools import Checker, evidence_parser

ROOT = next(
    p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').is_file()
)
HELPER = (
    ROOT / 'wiki/theory/g1_tower/L850_limiting_growth_evaluated_rows/evidence/main.py'
)
SPEC = spec_from_file_location('chronological_root_helpers', HELPER)
if SPEC is None or SPEC.loader is None:
    raise RuntimeError('missing declared L850 helper')
H = module_from_spec(SPEC)
SPEC.loader.exec_module(H)


def monotonicity(checks):
    m, u = 64, 66
    word = [1] * (u + 10)
    r = [2 ** (m - 1 - j) for j in range(m)]
    p = H.scale(H.mul([-2, 1], r), 3**u)
    q = H.mul([3, -1], p)
    before = H.price(word, u, q)
    pp, qq = (
        H.scale(H.divroot(p), Fraction(1, 3)),
        H.scale(H.divroot(q), Fraction(1, 3)),
    )
    after = H.price(word, u - 1, qq)
    checks.check(
        'monotonicity control: original and quotient are chronological contact rows',
        H.reconstruct(word, u, H.weights(word, u, q)) == (p, q)
        and H.reconstruct(word, u - 1, H.weights(word, u - 1, qq)) == (pp, qq),
    )
    checks.check(
        'removing an available factor of three still increases the actual price',
        after / before
        == Fraction(57228063671541874744297484821350, 44637889663765768812404619057421)
        and after > before,
    )


def taylor(p, j):
    return sum(comb(i, j) * a * 2 ** (i - j) for i, a in enumerate(p) if i >= j)


def repeated_jet(checks):
    # Exact retained base rows, discovered by rational nullspace elimination.
    a = [0, 0, 0, 0, 0, 0, 243, 81, -81, 0, 18, -3, -3]
    b = [0, 0, 0, 0, 0, 0, 729, 0, -243, 0, 27, 0, -3]
    c = [0, 0, 0, 0, 0, 61965, 20655, -22842, -2916, 6993, -657, -1329, 228]
    d = [0, 0, 0, 0, 0, 185895, 0, -68526, -6561, 16281, -2079, -792, -27]
    word = []
    y = 27
    for _ in range(18):
        bit = y % 2
        word.append(bit)
        y = (3 * y + 1) // 2 if bit else y // 2
    checks.check(
        'jet control is an actual positive integer orbit prefix',
        ''.join(map(str, word)) == '110111110101101110',
    )
    for i, (p, q) in enumerate(((a, b), (c, d))):
        checks.check(
            f'base row {i}: width 13, order 18, literal seed 27',
            H.reconstruct(word, 13, H.weights(word, 13, q)) == (p, q)
            and H.ev(p) + 27 * H.ev(q) == 0,
        )
    t = [-2, 1]
    for prime in (5, 7, 11):
        up = H.scale(H.add(H.scale(a, prime), H.mul(t, c)), 3)
        uq = H.scale(H.add(H.scale(b, prime), H.mul(t, d)), 3)
        vp = H.scale(H.add(H.mul(H.add([prime], t), a), H.mul(t, c)), 3)
        vq = H.scale(H.add(H.mul(H.add([prime], t), b), H.mul(t, d)), 3)
        checks.check(
            f'prime {prime}: integral width-14 contact and nonzero equality pairs',
            all(
                H.reconstruct(word, 14, H.weights(word, 14, q)) == (p, q)
                and H.ev(q) != 0
                and H.ev(p) + 27 * H.ev(q) == 0
                for p, q in ((up, uq), (vp, vq))
            ),
        )
        delta = H.add(H.mul(up, vq), H.scale(H.mul(vp, uq), -1))
        mu = next(j for j in range(len(delta)) if taylor(delta, j))
        jet = int(taylor(delta, mu))
        common = gcd(int(H.ev(uq)), int(H.ev(vq)))
        wrong = common // gcd(common, jet)
        jet_gcd = reduce(gcd, (int(taylor(q, j)) for q in (uq, vq) for j in range(mu)))
        normalized = jet // 2 ** len(word)
        H.guard(
            jet == normalized * 2 ** len(word), 'integer normalized determinant jet'
        )
        correct = jet_gcd // gcd(jet_gcd, normalized)
        checks.check(
            f'prime {prime}: repeated root and full lower-jet certificate',
            mu == 3 and not any(delta[:18]) and correct == 1,
        )
        if prime == 7:
            checks.check(
                'higher-derivative substitution falsely requires 7 to divide 1',
                wrong == 7,
            )


def normalized_controls(checks):
    """Retained strict dyadic control and true odd-denominator control."""
    cases = (
        (
            'wrong integer candidate',
            list(map(int, '110111110101101110')),
            13,
            Fraction(29),
            2048,
            [
                0,
                0,
                0,
                0,
                0,
                0,
                45280134,
                15095565,
                -15090462,
                2187,
                3353976,
                -558960,
                -558732,
            ],
            [0, 0, 0, 0, 0, 0, 135840402, 6561, -45273573, 4374, 5028615, 27, -558987],
            [
                0,
                0,
                0,
                0,
                0,
                271680804,
                90560268,
                -100141515,
                -12774996,
                30667761,
                -2880936,
                -5826714,
                1000614,
            ],
            [
                0,
                0,
                0,
                0,
                0,
                815042412,
                0,
                -300424545,
                -28743741,
                71397774,
                -9123813,
                -3472371,
                -118287,
            ],
        ),
        (
            'true rational literal',
            [1, 1, 1, 0] * 3,
            10,
            Fraction(-19, 11),
            11,
            [0, 0, 0, 0, 0, 0, 126, 51, 26, -13],
            [0, 0, 0, 0, 0, 0, 378, 27, 27, -51],
            [0, 0, 0, 0, 0, 27, 9, 3],
            [0, 0, 0, 0, 0, 81, 0, 0, 0, -3],
        ),
    )
    for label, word, u, seed, expected, p, q, a, b in cases:
        checks.check(
            f'{label}: actual order and evaluated ratio',
            all(
                H.reconstruct(word, u, H.weights(word, u, qq)) == (pp, qq)
                and H.ev(qq) != 0
                and H.ev(pp) + seed * H.ev(qq) == 0
                for pp, qq in ((p, q), (a, b))
            ),
        )
        delta = H.add(H.mul(p, b), H.scale(H.mul(a, q), -1))
        mu = next(j for j in range(len(delta)) if taylor(delta, j))
        g = reduce(gcd, (int(taylor(qq, j)) for qq in (q, b) for j in range(mu)))
        jet = int(taylor(delta, mu))
        s = jet // 2 ** len(word)
        old, new = g // gcd(g, jet), g // gcd(g, s)
        checks.check(
            f'{label}: exact normalized certificate',
            mu == 1 and jet == 2 ** len(word) * s and new == expected,
        )
        if seed == 29:
            actual, y = [], 29
            for _ in word:
                bit = y % 2
                actual.append(bit)
                y = (3 * y + 1) // 2 if bit else y // 2
            checks.check(
                'dyadic normalization is strict and rejects a wrong prefix',
                old == 1
                and new == 2048
                and actual != word
                and g == 393216
                and s == 20013470403264,
            )
        else:
            actual, y = [], seed
            for _ in range(20):
                bit = y.numerator % 2
                actual.append(bit)
                y = (3 * y + 1) / 2 if bit else y / 2
            checks.check(
                'nontrivial certificate divides the true odd literal denominator',
                actual == [1, 1, 1, 0] * 5 and seed.denominator % new == 0,
            )
            _, values, series = H.data(actual, seed)
            tail_ok = True
            for pp, qq in ((p, q), (a, b)):
                full = H.add(H.mul(qq, series), H.scale(pp, -1))
                tail_ok &= not any(full[: len(word)])
                e = full[len(word) :]
                tail_ok &= H.ev(e) * seed.denominator == (
                    2 ** (len(actual) - len(word))
                    * H.ev(qq)
                    * values[-1]
                    * seed.denominator
                    / 3 ** sum(actual)
                )
                tail_ok &= all(Fraction(x).denominator % 2 == 1 for x in e)
            checks.check(
                'normalized certificate retains literal tail and odd coefficient denominators',
                tail_ok and seed.denominator * s % g == 0,
            )
            saturation_control(checks, word, u, p, q, a, b)


def saturation_control(checks, word, u, p, q, a, b):
    """A true rational cylinder distinguishes two integral lattices."""
    v, w = H.weights(word, u, q), H.weights(word, u, b)
    checks.check(
        'weight saturation: retained basis has a unit coordinate minor',
        v == [-17, 3, 1, 14, 0, 0, 0, 0, 0, 0]
        and w == [-1, 0, 0, 0, 1, 0, 0, 0, 0, 0]
        and v[2] * w[4] - v[4] * w[2] == 1,
    )
    old_p, old_q = H.scale(p, 11), H.scale(q, 11)
    old_v = H.weights(word, u, old_q)
    index = reduce(
        gcd,
        (old_v[i] * w[j] - old_v[j] * w[i] for i in range(u) for j in range(i + 1, u)),
    )
    checks.check(
        'weight saturation: exact index eleven and original contact',
        index == 11 and H.reconstruct(word, u, old_v) == (old_p, old_q),
    )
    checks.check(
        'weight saturation: weighted price and coefficient height do not increase',
        H.price(word, u, q) == 92672
        and H.price(word, u, b) == 6976
        and max(H.price(word, u, q), H.price(word, u, b))
        <= max(H.price(word, u, old_q), H.price(word, u, b))
        and max(map(abs, p + q + a + b)) <= max(map(abs, old_p + old_q + a + b)),
    )
    certificates, jets = [], []
    for pp, qq in ((old_p, old_q), (p, q)):
        delta = H.add(H.mul(pp, b), H.scale(H.mul(a, qq), -1))
        mu = next(j for j in range(len(delta)) if taylor(delta, j))
        common = reduce(gcd, (int(taylor(qi, j)) for qi in (qq, b) for j in range(mu)))
        jet = int(taylor(delta, mu))
        H.guard(jet % 2 ** len(word) == 0, 'normalized saturation jet')
        residual = jet // 2 ** len(word)
        certificates.append(common // gcd(common, residual))
        jets.append((mu, common, residual))
    checks.check(
        'weight saturation: certificate grows from one to the true denominator eleven',
        certificates == [1, 11] and jets == [(1, 1056, 13728), (1, 1056, 1248)],
    )
    aa, bb = H.scale(a, Fraction(1, 3)), H.scale(b, Fraction(1, 3))
    _, _, series = H.data(word)
    residual = H.add(H.mul(bb, series), H.scale(aa, -1))
    checks.check(
        'coefficient-only division by three preserves integrality and contact',
        all(Fraction(x).denominator == 1 for x in aa + bb)
        and not any(residual[: len(word)]),
    )
    rejected = False
    try:
        H.weights(word, u, bb)
    except ValueError as exc:
        rejected = str(exc) == 'integer weights'
    checks.check(
        'coefficient-only division by three fails chronological integer membership',
        rejected,
    )


def constraints(checks):
    rank_ok = True
    for length in range(1, 25):
        for shift in range(1, 25):
            parent = list(range(length + shift))

            def root(a):
                while parent[a] != a:
                    parent[a] = parent[parent[a]]
                    a = parent[a]
                return a

            joins = 0
            for i in range(length):
                left, right = root(i), root(i + shift)
                if left != right:
                    parent[left] = right
                    joins += 1
            rank_ok &= joins == length
    checks.check(
        'overlapping equality constraints have exactly L independent joins', rank_ok
    )
    count = sum(bits[:5] == bits[2:7] for bits in product((0, 1), repeat=7))
    checks.check(
        'overlap probability checked by direct finite enumeration',
        count == 4 and Fraction(count, 2**7) == Fraction(1, 2**5),
    )
    checks.check(
        'infinite union bound leaves positive room',
        Fraction(1, 2) * Fraction(1, 4**4) / (1 - Fraction(1, 4)) < 1,
    )


def logarithmic_word(bits):
    word, anchors, depths, gaps = [], [], [], []
    for j, bit in enumerate(bits):
        depth = (j + 1).bit_length() - 1 + 6
        gap = (3**depth).bit_length() - 1 - depth - 1 - bit
        H.guard(gap > 0, 'positive zero gap')
        anchors.append(len(word))
        depths.append(depth)
        gaps.append(gap)
        word.extend([1] * depth + [0] * gap)
    return word, anchors, depths, gaps


def sparse_controls(checks):
    rng = Random(527)
    bits = [rng.randrange(2) for _ in range(1100)]
    for k in range(4, 11):
        blocks = {tuple(bits[i : i + 4 * k]) for i in range(2**k)}
        checks.check(
            f'finite choice prefix: distinct length-{4 * k} blocks at scale {k}',
            len(blocks) == 2**k,
        )
    word, anchors, depths, gaps = logarithmic_word(bits)
    text = ''.join(map(str, word))
    for k in range(5, 9):
        length = 2 * (k + 7) * (4 * k + 3)
        stop = anchors[2**k - 2]
        H.guard(stop + length <= len(word), 'complete parsing windows')
        factors = {text[b : b + length] for b in range(stop)}
        checks.check(
            f'finite parity parsing: no repeated length-{length} factor at scale {k}',
            len(factors) == stop and '0' * length not in factors,
        )
    checks.check(
        'finite anchor scores and suffix-clearance lower bounds',
        all(
            3 * depths[j + 1] - 2 * anchors[j + 1] < 3 * depths[j] - 2 * anchors[j]
            and 3 * depths[j + 1] - 2 * gaps[j] >= depths[j]
            for j in range(len(bits) - 1)
        ),
    )
    # A different choice sequence supplies the positive control.
    word, anchors, _, _ = logarithmic_word([0] * 128)
    b, c = anchors[32], anchors[33]
    u, r = c, 200
    word = word[: u + r]
    weights = [0] * u
    weights[b - 1], weights[c - 1] = -1, 1
    p, q = H.reconstruct(word, u, weights)
    before = H.price(word, u, q)
    checks.check(
        'constant-choice plateau has a paid positive two-column row',
        H.ev(p) > 0 and H.ev(q) > 0 and before < 2 ** len(word),
    )
    for g in (1, 2, 3):
        factor = [comb(g, j) * (-2) ** (g - j) for j in range(g + 1)]
        pp, qq = H.scale(H.mul(factor, p), 3**g), H.scale(H.mul(factor, q), 3**g)
        after = H.price(word, u + g, qq)
        checks.check(
            f'padding {g}: contact, integer weights and priced common roots',
            H.reconstruct(word, u + g, H.weights(word, u + g, qq)) == (pp, qq)
            and after <= 3 * 12**g * before
            and taylor(pp, g) != 0
            and taylor(qq, g) != 0
            and all(taylor(pp, j) == taylor(qq, j) == 0 for j in range(g))
            and max(map(abs, pp + qq)) <= 9**g * max(map(abs, p + q)),
        )


def signed_fibers(checks):
    word, u = [1, 0] * 6, 8
    odd, x, series = H.data(word)
    s = [Fraction(0)]
    for i, a in enumerate(series):
        s.append(s[-1] + a * 2**i)
    matrix = H.matrix(word, u)
    aq = [3 ** odd[b] * 2 ** (u - b) for b in range(1, u + 1)]
    ap = [aq[b - 1] * s[b] for b in range(1, u + 1)]
    groups = {}
    for point in product((0, 1), repeat=u):
        key = tuple(sum(a * t for a, t in zip(row, point)) for row in matrix)
        pair = (
            sum(a * t for a, t in zip(ap, point)),
            sum(a * t for a, t in zip(aq, point)),
        )
        groups.setdefault(key, set()).add(pair)
    checks.check(
        'paid cyclic box has many distinct evaluated images',
        2**u * sum(x[1 : u + 1]) == 3072 < 2 ** len(word)
        and len(groups) == 25
        and max(map(len, groups.values())) == 36,
    )
    checks.check(
        'every fiber is an antichain on the literal line A+B=constant',
        all(len({a + b for a, b in pairs}) == 1 for pairs in groups.values())
        and all(
            not (a <= c and b <= d and (a, b) != (c, d))
            for pairs in groups.values()
            for a, b in pairs
            for c, d in pairs
        ),
    )


if __name__ == '__main__':
    evidence_parser(__doc__).parse_args()
    checks = Checker()
    monotonicity(checks)
    repeated_jet(checks)
    normalized_controls(checks)
    constraints(checks)
    sparse_controls(checks)
    signed_fibers(checks)
    raise SystemExit(checks.finish())
