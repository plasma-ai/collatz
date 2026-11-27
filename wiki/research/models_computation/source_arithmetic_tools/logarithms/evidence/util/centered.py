"""Exact centered endpoints, primitive prices, and retained slope certificates."""
from collections import Counter
from fractions import Fraction as F
from functools import reduce
from itertools import product
from math import gcd, lcm
from pathlib import Path
import json
import random

import flint

from checks import require
import fixtures
import ge

P, Q, R, C = 243, 128, 115, 371
LAM = F(P, Q)
ASSETS = Path(__file__).resolve().parents[1] / 'assets'


def dot(a, b):
    require(len(a) == len(b), 'complete dot product endpoints')
    return sum(x * y for x, y in zip(a, b))


def v2(n):
    require(n != 0, 'valuation is taken only at a nonzero integer')
    return ge.v2(n)


def primitive(alpha, beta):
    den = lcm(alpha.denominator, beta.denominator)
    aa, bb = int(den * alpha), int(den * beta)
    content = gcd(aa, bb)
    if not content:
        return 0, 0, den, 0
    aa, bb = aa // content, bb // content
    if aa < 0 or (aa == 0 and bb < 0):
        aa, bb = -aa, -bb
    require(gcd(aa, bb) == 1, 'full primitive affine content')
    return aa, bb, den, content


def realizer(word):
    """Horner construction of the least positive native CRT representative."""
    num, powerq = 0, 1
    for bit in word:
        require(bit in (0, 1), 'binary realizer input')
        num = P * num + bit * powerq
        powerq *= Q
    residue = -R * num * pow(pow(P, len(word), powerq), -1, powerq) % powerq
    y0 = residue + powerq * ((106 - residue) * pow(powerq, -1, R) % R)
    require(y0 > 0 and y0 % R == 106, 'one positive native CRT source')
    return y0


def native_chain(y0, word):
    require(y0 > 0 and y0 % R == 106, 'positive native source chart')
    ys = [y0]
    for bit in word:
        nxt, actual = ge.step(ys[-1])
        require(actual == bit and nxt is not None, 'actual native integer step')
        ys.append(nxt)
    return ys


def rows(matrix):
    return [[int(matrix[i, j]) for j in range(matrix.ncols())]
            for i in range(matrix.nrows())]


def kernel(matrix):
    trans = flint.fmpz_mat(matrix).transpose()
    hermite, transform = trans.hnf(transform=True)
    require(transform * trans == hermite and abs(int(transform.det())) == 1,
            'unimodular Hermite transform certifies the saturated kernel')
    basis = [row for row, image in zip(rows(transform), rows(hermite)) if not any(image)]
    require(len(basis) == trans.nrows() - int(trans.rank()), 'complete kernel rank')
    require(all(dot(row, vector) == 0 for row in matrix for vector in basis),
            'every kernel vector annihilates every centered row')
    return basis


def weighted_basis(basis, weights):
    matrix = flint.fmpz_mat([[v * w for v, w in zip(row, weights)] for row in basis])
    reduced, transform = matrix.lll(transform=True)
    require(transform * matrix == reduced and abs(int(transform.det())) == 1,
            'weighted reduction preserves the whole integer kernel')
    answer = []
    for row in rows(reduced):
        require(all(x % w == 0 for x, w in zip(row, weights)),
                'exact removal of artificial weights')
        answer.append([x // w for x, w in zip(row, weights)])
    return answer


def lift(w):
    require(len(w) >= 2 and sum(w) % (2 * R) == 0, 'integral joint image condition')
    degree = len(w) - 1
    u = [sum(w) // 2 - w[0]] + [sum(w[i + 1:]) for i in range(1, degree)]
    v = [sum(w) // (2 * R)] + [0] * (degree - 1)
    image = [0] * len(w)
    for i, (a, b) in enumerate(zip(u, v)):
        image[i] += -a + R * b
        image[i + 1] += a + R * b
    require(image == w, 'complete polynomial inverse lift')
    hw = sum(abs(a) * LAM**i for i, a in enumerate(w))
    huv = sum((abs(a) + C * abs(b)) * LAM**i for i, (a, b) in enumerate(zip(u, v)))
    require(huv <= F(Q, R) * hw + abs(w[0]) <= F(P, R) * hw,
            'degree-independent weighted inverse-lift bound')
    return u, v


def check_row(w, word, k, y0=None):
    require(k >= 1 and len(w) >= 2 and len(word) >= len(w) + k - 1,
            'nonempty constraint window and complete terminal endpoint')
    if y0 is None:
        y0 = realizer(word)
    ys = native_chain(y0, word)
    bs = [2 * y + 1 for y in ys]
    h = [2 * bit - 1 for bit in word]
    require(all(dot(w, h[j:j + len(w)]) == 0 for j in range(k)),
            'exact centered annihilation')
    require(sum(w) % 2 == 0, 'nonempty odd row forces even augmentation')
    doubled = [dot(w, bs[j:j + len(w)]) for j in range(k + 1)]
    require(all(value % 2 == 0 for value in doubled), 'every centered endpoint is integral')
    values = [value // 2 for value in doubled]
    require(all(Q * values[j + 1] == P * values[j] for j in range(k)),
            'all homogeneous endpoint steps')
    value = values[0]
    require(value % Q**k == 0, 'complete centered conductor')
    aa = [y + bit for y, bit in zip(ys, word)]
    zz = [C * y + Q + R * bit for y, bit in zip(ys, word)]
    require(value == dot(w, aa[:len(w)]), 'centered value equals ordinary source row')
    require((value + 17 * (sum(w) // 2)) % R == 0, 'native augmentation congruence')
    native_guard = (sum(w) // 2) % R != 0
    require(not native_guard or value != 0, 'native residue guard implies nonzero value')
    powers = [LAM**i for i in range(len(w))]
    alpha = dot(w, powers)
    height = dot(list(map(abs, w)), powers)
    norm = sum(map(abs, w))
    terminal_guard = y0 * LAM**k * abs(alpha) > F(norm, 2)
    require(not terminal_guard or value != 0, 'terminal-tail nonzero guard')
    ceiling = (y0 + 1) * height - F(norm, 2)
    require(abs(value) <= ceiling, 'full weighted endpoint ceiling')
    u, v = lift([2 * R * a for a in w])
    joint = [dot(u, aa[j:j + len(u)]) + dot(v, zz[j:j + len(v)])
             for j in range(k + 1)]
    require(all(s == 2 * Q * e for s, e in zip(joint, values)),
            'scaled joint lift retains every endpoint and its factor two')
    require(joint[0] % (2 * Q**(k + 1)) == 0, 'full last native factor in joint conductor')
    offsets = [F(0)]
    for bit in word[:len(w) - 1]:
        offsets.append(LAM * offsets[-1] + F(R * bit, Q))
    beta = dot(w, offsets) + F(sum(w), 2)
    require(alpha * y0 + beta == value, 'complete affine source identity')
    physical = (36 * y0 - 251) // R
    require(physical > 0 and R * physical + 251 == 36 * y0,
            'unchanged positive physical original')
    pa, pb, den, content = primitive(alpha * F(R, 36), beta + alpha * F(251, 36))
    if content:
        primitive_value = pa * physical + pb
        precision = 7 * k + v2(den) - v2(content)
        require(abs(primitive_value) * content == abs(value) * den,
                'all affine content and denominators paid')
        joint_primitive = primitive(2 * Q * alpha * F(R, 36),
                                    2 * Q * (beta + alpha * F(251, 36)))
        require(joint_primitive[:2] == (pa, pb), 'same full primitive affine direction')
        joint_precision = 7 * (k + 1) + 1 + v2(joint_primitive[2]) - v2(joint_primitive[3])
        require(joint_precision == precision, 'scaled full conductor survives primitive normalization')
        if primitive_value:
            require(v2(primitive_value) >= precision, 'guaranteed primitive precision')
            require(ceiling * F(den, content) >= F(2)**precision,
                    'nonzero fixture pays its entire original-source price')
    return dict(nonzero=value != 0, native_guard=native_guard,
                terminal_guard=terminal_guard, height=height, value=value)


def exhaustive():
    counts = Counter()
    for length in range(1, 13):
        for word in product((0, 1), repeat=length):
            k = max(1, length // 3)
            width = length - k + 1
            h = [2 * bit - 1 for bit in word]
            basis = kernel([h[j:j + width] for j in range(k)])
            if basis:
                weights = [(1024 * P**i + Q**i - 1) // Q**i for i in range(width)]
                basis = weighted_basis(basis, weights)
            found = False
            for w in basis:
                result = check_row(w, word, k)
                found |= result['nonzero']
                counts['basis_rows'] += 1
            counts['words'] += 1
            counts['useful_words'] += found
    require(counts['words'] == 8190 and counts['useful_words'] == 8188,
            'all binary words through length twelve; two one-letter kernels are trivial')
    rng = random.Random(243128)
    for length in (2, 3, 7, 12, 32, 100):
        for _ in range(50):
            w = [rng.randrange(-1000, 1001) for _ in range(length)]
            w[0] -= sum(w) % (2 * R)
            lift(w)
    counts['extra_lifts'] = 300
    return dict(counts)


def zero_rows():
    gamma = fixtures.GAMMA
    w = [-gamma[0]] + [gamma[i - 1] - gamma[i] for i in range(1, len(gamma))] + [gamma[-1]]
    y0 = R * fixtures.V0 - 9
    result = check_row(w, fixtures.WORD, 5, y0)
    require(result['value'] == 0 and not result['native_guard'] and not result['terminal_guard'],
            'positive affine-zero fixture is not declared nonzero by either guard')
    require(sum(w) == 0 and sum(a * LAM**i for i, a in enumerate(w)) != 0,
            'zero value retains a nonzero formal source coefficient')
    require(-P * (-1) + Q * (-1) == R,
            'first zero fixture fails centered annihilation with residual 115')
    return dict(centered_zero_windows=5, centered_zero_endpoints=6, first_fixture_residual=115)


def slope_certificates():
    data = json.loads((ASSETS / 'slope_certificates.json').read_text())
    require(data['schema'] == 'integral-polynomial-positive-slope-v1', 'certificate schema')
    expected = {(k, name) for k in (2, 3, 4, 6, 8, 12, 16, 24, 32, 48, 64)
                for name in ('constant', 'thue', 'step', *(f'random_{i}' for i in range(12)))}
    expected |= {(2 * m, f'semigroup_{m}') for m in (12, 16, 24)}
    expected |= {(24, f'perturbed_{degree}') for degree in (41, 37, 31)}
    require(len(data['certificates']) == 171 and
            {(row['K'], row['name']) for row in data['certificates']} == expected,
            'entire declared set of 171 structured and random inputs')
    for row in data['certificates']:
        k, ell = row['K'], row['L']
        e, p0, p1, w = row['word'], row['P0'], row['P1'], row['w']
        content = row['filter_content']
        require(ell == 2 * k and len(e) == 3 * k + 1 and set(e) <= {0, 1},
                'actual prescribed binary window')
        require(len(p0) == ell + 2 and len(p1) == ell + 1 and len(w) == ell + 2,
                'complete positive-cone coefficient dimensions')
        require(all(isinstance(a, int) and a >= 0 for a in p0 + p1) and any(p0 + p1),
                'nontrivial nonnegative rational cone certificate before content division')
        image = p0[:]
        for i, a in enumerate(p1):
            image[i] -= 3 * a
            image[i + 1] += 2 * a
        require(content > 0 and image == [content * a for a in w] and reduce(gcd, w, 0) == 1,
                'entire integral polynomial with its full scalar content')
        result = check_row(w, e, k)
        require(result['value'] > 0, 'actual positive value of the certified slope row')
        require(result['height'] <= F(2)**(6 * k), 'exact proposed height bound on this finite certificate')
    return dict(exact_certificates=171, uniform_feasibility_proved=False, uniform_height_proved=False)
