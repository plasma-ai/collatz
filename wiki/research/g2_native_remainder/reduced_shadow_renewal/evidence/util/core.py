"""Ordinary native orbits, odd-denominator shadows, and finite cylinders."""

from fractions import Fraction as F
from math import gcd

WORDS = ("1101110", "1110110")
DEPOSITS = (172, 136)
OUTPUTS = (14, 224, 47120, 58100, 4333054444307495012356700)
SOURCES = (
    (463964, "01"),
    (572072, "100"),
    (42663920682412258583204444, "000011101000"),
)


def require(condition, message):
    """Mathematical obligations remain active under python -O."""
    if not condition:
        raise ValueError(message)


def native(z):
    return 3 * z // 2 if z % 2 == 0 else (z + 1) // 2


def rational_step(x):
    x = F(x)
    require(x.denominator % 2 == 1, "rational step requires odd denominator")
    return 3 * x / 2 if x.numerator % 2 == 0 else (x + 1) / 2


def valuation(x):
    x = F(x)
    require(x != 0, "zero valuation is not a finite depth")
    n, d, answer = x.numerator, x.denominator, 0
    while n % 2 == 0:
        n //= 2
        answer += 1
    while d % 2 == 0:
        d //= 2
        answer -= 1
    return answer


def first_word(x, length=7):
    x, bits = F(x), []
    for _ in range(length):
        bits.append("1" if x.numerator % 2 == 0 else "0")
        x = rational_step(x)
    return "".join(bits), x


def source_lift(code):
    """Least ordinary integer >=2 having this full binary source guard."""
    code = tuple(map(int, code))
    modulus = 128 ** len(code)
    inverse = pow(243, -1, modulus)
    r = 0
    for s in reversed(code):
        r = (128 * r - DEPOSITS[s]) * inverse % modulus
    if r < 2:
        r += modulus
    return r


def guarded_source(r, code):
    z = r
    for s in map(int, code):
        word, endpoint = first_word(z)
        require(word == WORDS[s], "actual source word equals its guard")
        for _ in range(7):
            require(z >= r, "entire literal source floor")
            z = native(z)
        require(z == endpoint, "integer and rational source updates agree")
    return z


def orbit(start, steps):
    values, counts = [start], [0]
    for _ in range(steps):
        counts.append(counts[-1] + int(values[-1] % 2 == 0))
        values.append(native(values[-1]))
    return values, counts


def before_cycle(start, cap=100000):
    seen, values = {}, []
    while start not in seen:
        require(len(values) < cap, "ordinary cycle computation exhausted its cap")
        seen[start] = len(values)
        values.append(start)
        start = native(start)
    return values, seen[start]


def reduced(z, y, k):
    q = 3 ** max(-k, 0)
    p = 13 * q * z - 128 * 3 ** max(k, 0) * y
    g = gcd(abs(p), 13 * q)
    return p // g, 13 * q // g, g


def exit_length(x, phase=0, cap=100):
    """Return first illegal position, or None if the cap gives no answer.

    At a partial initial block allow either compatible source block. None
    is never used as an infinite-exit certificate or a finite upper bound.
    """
    x, alive = F(x), set(WORDS)
    for length in range(cap):
        bit = "1" if x.numerator % 2 == 0 else "0"
        alive = {w for w in alive if w[phase] == bit}
        if not alive:
            return length
        x = rational_step(x)
        phase = (phase + 1) % 7
        if phase == 0:
            alive = set(WORDS)
    return None


def qualifies(values, anchor, length, b, c):
    bound = 50 + (21 * (b + c) + 1) // 2
    count = 0
    for j in range(length + 1):
        if j % 7 == 0:
            k = j // 7
            defect = 5 * k - count
            if not (-b <= defect and 3 * defect <= 4 * k + 3 * c):
                return False
        if j < length:
            count += int(values[anchor + j] % 2 == 0)
    endpoint = values[anchor + length]
    return (
        endpoint % 2 == 1
        and endpoint**3 <= 2 ** (2 * length + bound)
        and 3**count >= 2 ** (length + 1)
    )
