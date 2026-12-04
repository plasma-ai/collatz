"""Close every possible source for the terminal-digit cutoff counterexample.

From the repository root: uv run --no-sync python -O <this path>.
Default and --quick both resolve all 1568 possible gaining sources at
n=1567,t=11, plus stated adjacent-endpoint and geometric-word checks.
Normally under ten seconds and below 1 GiB. Dependencies: Python and tools.
Every source reaches a first endpoint hit or a repeated state; exhaustion
raises an error. The positive-cycle attenuation proof covers later hits.
All comparisons and source guards are exact, with checks active under -O.
"""

from fractions import Fraction as F

from tools import Checker, evidence_parser


def require(condition, message):
    if not condition:
        raise ValueError(message)


def step(x):
    return (3 * x + 1) // 2 if x & 1 else x // 2


def affine(word, multiplier=3):
    carry = 0
    for i, bit in enumerate(word):
        if bit == '1':
            carry = multiplier * carry + 2**i
    return len(word), word.count('1'), carry


def full_pool(n, t):
    x, odd, original = n, 0, ''
    for _ in range(t):
        original += str(x & 1)
        odd += x & 1
        x = step(x)
    clock = F(3**odd, 2**t)
    level = F(x) / clock
    bound = (level.numerator - 1) // level.denominator
    gains = []
    for source in range(1, bound + 1):
        y, count, length, carry, word = source, 0, 0, 0, ''
        seen = {}
        while y not in seen and y != x:
            require(length < 10000, 'unresolved source trajectory')
            seen[y] = (count, length)
            bit = y & 1
            if bit:
                carry = 3 * carry + 2**length
            word += str(bit)
            count += bit
            y = step(y)
            length += 1
        if y == x:
            require(2**length * x - carry == 3**count * source, 'full first-hit guard')
            if 3**count * 2**t > 3**odd * 2**length:
                gains.append((source, length, count, word))
        else:
            old_count, old_length = seen[y]
            require(3**(count - old_count) < 2**(length - old_length), 'pool cycle does not attenuate')
    return dict(n=n, t=t, x=x, odd=odd, level=level, bound=bound,
                original=original, gains=gains)


def cofactor_replay(pool):
    n, t, odd, x = (pool[key] for key in ('n', 't', 'odd', 'x'))
    cw = affine(pool['original'])[2]
    checked = 0
    for source, _, _, word in pool['gains']:
        z, suffix = x, ''
        old_beta = None
        old_gamma = None
        old_b = None
        for bit in reversed(word):
            suffix = bit + suffix
            if bit == '1':
                require((2 * z - 1) % 3 == 0, 'illegal inverse odd')
                z = (2 * z - 1) // 3
            else:
                z *= 2
            length, count, cv = affine(suffix)
            if count < odd:
                continue
            excess = count - odd
            numerator = 2**length * cw - 2**t * cv
            require(numerator % 3**odd == 0, 'missing exposed conductor')
            b = numerator // 3**odd
            require(2**length * n + b == 2**t * 3**excess * z, 'whole cofactor equation')
            beta = F(b, 2**length)
            gamma = F(2**t * 3**excess, 2**length)
            require(gamma * z == n + beta > 0, 'physical cofactor identity')
            if excess and 3**excess > n:
                residue = (-pow(2**length, -1, 3**excess) * b) % 3**excess
                require(residue == n, 'terminal least residue differs from fixed original')
            if old_beta is not None:
                require(beta == old_beta - (old_gamma / 2 if bit == '1' else 0),
                        'inverse budget recurrence')
                expected_b = 2 * old_b - (2**t * 3**(excess - 1) if bit == '1' else 0)
                require(b == expected_b, 'unreduced cofactor recurrence')
            old_beta, old_gamma, old_b = beta, gamma, b
            checked += 1
        require(z == source, 'inverse replay did not reach the original source')
    return checked


def geometric_counterexample():
    w, v = '111100', '11101'
    _, _, cw = affine(w)
    _, _, cv = affine(v)
    require((cw, cv) == (65, 73), 'geometric counterexample carries')
    require(2**5 * cw - 2**6 * cv == -2**5 * 3**4, 'forced full ternary guard')
    for n, word in ((15, w), (7, v)):
        x = n
        for bit in word:
            require(x % 2 == int(bit), 'geometric witness parity')
            x = step(x)
        require(x == 20, 'geometric common endpoint')
    difference = 2**5 * affine(w, 5)[2] - 2**6 * affine(v, 5)[2]
    require(difference % 625 == 492, 'five-map guard control')
    return True


def main():
    evidence_parser(__doc__.splitlines()[0]).parse_args()
    checker = Checker()
    pool = full_pool(1567, 11)
    checker.check('natural endpoint and entire positive source bound',
                  (pool['x'], pool['odd'], pool['level'], pool['bound'])
                  == (5024, 8, F(10289152, 6561), 1568)
                  and 1567 < 2**11 and 5024 < 3**8
                  and 3**6 < pool['level'] < 3**7)
    rows = [entry[:3] for entry in pool['gains']]
    checker.check('all improving first-hit sources and minimum excess 42',
                  rows == [(703, 78, 51), (937, 80, 52), (1055, 77, 50),
                           (1249, 82, 53), (1406, 79, 51), (1407, 79, 51)]
                  and min(row[2] - pool['odd'] for row in rows) == 42)
    checker.check('full post-exposure cofactor and inverse-budget transport', cofactor_replay(pool) == 385)
    following = [full_pool(1567, t) for t in (12, 13)]
    checker.check('later endpoint keeps then repairs this particular cutoff failure',
                  min(row[2] - following[0]['odd'] for row in following[0]['gains']) == 42
                  and any(row[:3] == (837, 1, 1) for row in following[1]['gains'])
                  and any(row[1] == 0 for row in following[1]['gains']))
    checker.check('geometric-word forced gain and literal five-map failure', geometric_counterexample())
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
