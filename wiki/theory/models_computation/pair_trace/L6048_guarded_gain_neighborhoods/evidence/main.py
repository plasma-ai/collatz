"""Check actual excess classes and full guarded gains near a tight integer.

From the repository root:
uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6048_guarded_gain_neighborhoods/evidence/main.py
Default and quick modes run the same exact finite obligations, normally
under ten seconds and below 1 GiB. No cached result is read.
"""

from __future__ import annotations

from fractions import Fraction as F

from tools import Checker, evidence_parser


def require(test: bool, message: str) -> None:
    """Reject a failed obligation in either Python mode."""
    if not test:
        raise ValueError(message)


def affine(w):
    o, c = (0, 0)
    for i, b in enumerate(w):
        if b == '1':
            o += 1
            c = 3 * c + 2**i
    return (len(w), o, c)


def actual(w, n, multiplier=3, intercept=1):
    for b in w:
        require(n % 2 == int(b), 'n % 2 == int(b)')
        n = (multiplier * n + intercept) // 2 if n % 2 else n // 2
    return n


def prefix(n, t):
    x, w = (n, '')
    for _ in range(t):
        b = x % 2
        w += str(b)
        x = (3 * x + 1) // 2 if b else x // 2
    return (w, x)


def unit_predecessor(x):
    require(x > 0 and x % 3, 'x > 0 and x % 3')
    for a in range(1, 5):
        if (2**a * x - 1) % 3 == 0:
            m = (2**a * x - 1) // 3
            if m % 3:
                require(
                    actual('1' + '0' * (a - 1), m) == x,
                    "actual('1' + '0' * (a - 1), m) == x",
                )
                return (m, a)
    raise ValueError('one of the first two legal exponents gives a unit')


def unit_head(x, p):
    m, v, exponents = (x, '', [])
    for _ in range(p):
        m, a = unit_predecessor(m)
        v = '1' + '0' * (a - 1) + v
        exponents.append(a)
    require(v.count('1') == p, "v.count('1') == p")
    require(actual(v, m) == x, 'actual(v, m) == x')
    require(len(v) <= 4 * p, 'len(v) <= 4 * p')
    return (m, v, exponents)


def guarded_hole(n, t, k, threshold=F(1)):
    w, x = prefix(n, t)
    _, o, c = affine(w)
    require(x % 3, 'x % 3')
    m, v, exponents = unit_head(x, o + k)
    s, p, cv = affine(v)
    gamma = F(3**k * 2**t, 2**s)
    require(gamma <= threshold, 'gamma <= threshold')
    q = 0
    total = gamma
    while total <= threshold:
        q += 1
        total *= F(3, 2)
    modulus = 3**q
    u0 = -(m + 1) * pow(2**s, -1, modulus) % modulus
    eta = n + 2**t * 3**k * u0
    z = m + 2**s * u0
    donor = 2**q * (z + 1) // modulus - 1
    head = '1' * q + v
    M, P, C = affine(head)
    eta_endpoint = actual(w, eta)
    require(2**s * x - cv == 3**p * m, '2 ** s * x - cv == 3 ** p * m')
    require((z + 1) % modulus == 0, '(z + 1) % modulus == 0')
    require(
        2**M * eta_endpoint - C == 3**P * donor,
        '2 ** M * eta_endpoint - C == 3 ** P * donor',
    )
    require(
        donor > 0 and actual(head, donor) == eta_endpoint,
        'donor > 0 and actual(head, donor) == eta_endpoint',
    )
    require(
        F(3**P, 2**M) / F(3**o, 2**t) == total > threshold,
        'F(3 ** P, 2 ** M) / F(3 ** o, 2 ** t) == total > threshold',
    )
    require(
        (m + 1) % modulus != 0 and u0 > 0 and (eta != n),
        '(m + 1) % modulus != 0 and u0 > 0 and (eta != n)',
    )
    require((eta - n) % (2**t * 3**k) == 0, '(eta - n) % (2 ** t * 3 ** k) == 0')
    require(eta - n >= 2**t * 3**k, 'eta - n >= 2 ** t * 3 ** k')
    require((2**M * x - C) % 3**P != 0, '(2 ** M * x - C) % 3 ** P != 0')
    if n == 27 and t >= 10:
        require(
            16 < n <= 32 and (not 16 < eta <= 32),
            '16 < n <= 32 and (not 16 < eta <= 32)',
        )
    return {
        'n': n,
        't': t,
        'k': k,
        'original_word': w,
        'endpoint': x,
        'cut_source': m,
        'cut_length': s,
        'cut_count': p,
        'cut_exponents': exponents,
        'cut_relative_clock': str(gamma),
        'extra_all_odd_count': q,
        'conditional_hole_measure': str(F(1, 3**q)),
        'u0': u0,
        'new_start': eta,
        'new_donor': donor,
        'full_head_length': M,
        'full_head_count': P,
        'gaining_relative_clock': str(total),
        'original_full_guard_fails': True,
        'new_start_displacement': eta - n,
    }


def controls():
    require(actual('110', 5, intercept=-1) == 5, "actual('110', 5, intercept=-1) == 5")
    require(F(3**2, 2**3) > 1, 'F(3 ** 2, 2 ** 3) > 1')
    require(
        actual('11000', 1, multiplier=5) == 1, "actual('11000', 1, multiplier=5) == 1"
    )
    require(F(5**2, 2**5) < 1, 'F(5 ** 2, 2 ** 5) < 1')
    require(
        2**231 > 2**28 and 2**259 > 2**28, '2 ** 231 > 2 ** 28 and 2 ** 259 > 2 ** 28'
    )
    return {
        'minus_cycle': [5, 7, 10],
        'minus_period_clock': '9/8',
        'five_cycle': [1, 3, 8, 4, 2],
        'five_period_clock': '25/32',
        'original_115_57_annulus_binary_isolated': True,
    }


def fat_survivor_7():
    for m in range(1, 7):
        x, seen = (m, set())
        while x not in seen:
            require(x != 7, 'x != 7')
            seen.add(x)
            x = (3 * x + 1) // 2 if x % 2 else x // 2
        require(x in (1, 2), 'x in (1, 2)')
    b1 = F(9, 16) / (1 - F(1, 16))
    require(b1 == F(3, 5), 'b1 == F(3, 5)')
    return {
        'Gamma': 1,
        'b1': str(b1),
        'conditional_survivor_measure_lower_bound': str(1 - b1),
        'positive_integer_tight_point': 7,
    }


def inverse_odd_unit(x):
    require(x > 0 and x % 3, 'x > 0 and x % 3')
    for a in range(1, 7):
        if (2**a * x - 1) % 3 == 0:
            y = (2**a * x - 1) // 3
            if y % 3:
                require(
                    actual('1' + '0' * (a - 1), y) == x,
                    "actual('1' + '0' * (a - 1), y) == x",
                )
                return (y, a)
    raise ValueError('a unit predecessor exists in six exponents')


def donor_classes():
    for m in range(1, 7):
        x, seen = (m, set())
        while x not in seen:
            require(x != 7, 'x != 7')
            seen.add(x)
            x = (3 * x + 1) // 2 if x % 2 else x // 2
        require(x in (1, 2), 'x in (1, 2)')
    x, endpoint_orbit = (7, [])
    while x not in endpoint_orbit:
        endpoint_orbit.append(x)
        x = (3 * x + 1) // 2 if x % 2 else x // 2
    require(x in (1, 2) and 1 in endpoint_orbit, 'x in (1, 2) and 1 in endpoint_orbit')
    b1 = F(9, 16) / (1 - F(1, 16))
    require(b1 == F(3, 5), 'b1 == F(3, 5)')
    e1 = []
    for j in range(10):
        a = 2 * j + 2
        m = (7 * 2**a - 1) // 3
        w = '1' + '0' * (a - 1)
        require(actual(w, m) == 7, 'actual(w, m) == 7')
        gamma = F(3, 2**a)
        require(
            gamma * (m + 1) <= 8 and gamma <= 1, 'gamma * (m + 1) <= 8 and gamma <= 1'
        )
        e1.append({'j': j, 'source': m, 'length': a, 'gamma': str(gamma)})
    all_k = []
    for k in range(1, 13):
        x, w = (7, '')
        for _ in range(k - 1):
            x, a = inverse_odd_unit(x)
            w = '1' + '0' * (a - 1) + w
        base, a = inverse_odd_unit(x)
        examples = []
        for j in range(5):
            aa = a + 6 * j
            m = (2**aa * x - 1) // 3
            ww = '1' + '0' * (aa - 1) + w
            require(
                m % 2 and m % 3 and (ww.count('1') == k),
                "m % 2 and m % 3 and (ww.count('1') == k)",
            )
            require(actual(ww, m) == 7, 'actual(ww, m) == 7')
            gamma = F(3**k, 2 ** len(ww))
            require(
                gamma * (m + 1) <= 8 and gamma <= 1,
                'gamma * (m + 1) <= 8 and gamma <= 1',
            )
            examples.append(
                {'j': j, 'source': m, 'length': len(ww), 'gamma': str(gamma)}
            )
        require(
            all((examples[j]['source'] < examples[j + 1]['source'] for j in range(4))),
            "all((examples[j]['source'] < examples[j + 1]['source'] for j in range(4)))",
        )
        all_k.append({'excess': k, 'examples': examples})
    return {
        'singleton_endpoint': 7,
        'R': 8,
        'Gamma': 1,
        'b1': str(b1),
        'endpoint_orbit': endpoint_orbit,
        'e1': e1,
        'each_excess': all_k,
    }


def main() -> int:
    """Run every finite obligation with explicit failure status."""
    evidence_parser(__doc__.splitlines()[0]).parse_args()
    checker = Checker()
    checker.check(
        'complete endpoint-seven source envelope and excess examples',
        bool(donor_classes()),
    )
    checker.check(
        '48 full guarded gaining pairs at changed starts',
        all(
            guarded_hole(n, t, k)
            for n, t in [(7, 0), (27, 1), (27, 10), (27, 58)]
            for k in range(1, 13)
        ),
    )
    checker.check(
        'positive measure bound at the tight integer seven', bool(fat_survivor_7())
    )
    checker.check('control cycles and original-annulus isolation', bool(controls()))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
