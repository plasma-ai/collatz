"""Exact shifted shortcut arithmetic used by the original-source certificates."""

from fractions import Fraction as F

from tools import Checker

CHECKER = Checker(quiet=True)
I, J, K = "110", "101", "011"
G = F(9, 8)


class EvidenceFailure(Exception):
    """A retained mathematical obligation failed."""


def require(condition, label):
    if not CHECKER.check(str(label), bool(condition)):
        raise EvidenceFailure(str(label))


def affine(word, multiplier=3, constant=1):
    """F_word(z)=a*z+b, z=x+1, for the native (multiplier,constant) map."""
    a, b = F(1), F(0)
    for bit in word:
        require(bit in "01", "binary word")
        if bit == "1":
            a, b = multiplier * a / 2, (multiplier * b + constant + 2 - multiplier) / 2
        else:
            a, b = a / 2, (b + 1) / 2
    return a, b


def compose(f, h):
    return f[0] * h[0], f[0] * h[1] + f[1]


def step(z):
    return 3 * z // 2 if z % 2 == 0 else (z + 1) // 2


def literal(z, word):
    require(isinstance(z, int) and z > 1, "positive ordinary original")
    for bit in word:
        require((z % 2 == 0) == (bit == "1"), "literal ordinary guard")
        z = step(z)
    return z


def rational_word(z, word):
    z = F(z)
    for bit in word:
        require(z.denominator % 2 == 1, "odd rational denominator")
        require((z.numerator % 2 == 0) == (bit == "1"), "literal rational guard")
        z = 3 * z / 2 if bit == "1" else (z + 1) / 2
    return z


def residue(word):
    c = 0
    for t, bit in enumerate(word):
        c = 3 * c if bit == "1" else c + 2**t
    modulus = 2 ** len(word)
    return (-c * pow(3 ** word.count("1"), -1, modulus)) % modulus


def depth(z):
    require(isinstance(z, int) and z > 0, "positive depth argument")
    return (z & -z).bit_length() - 1


def price(z):
    return z**9 // 2 ** (8 * depth(z))


def full_depth(z):
    """Complete D using the proved logarithmic time cutoff, not a trace window.

    z_t <= (3/2)^t*z_0, so 3*d(z_t)-2*t <=
    3*log2(z_0)-(2-3*log2(3/2))*t. For t >= 15*bit_length(z_0)
    this is negative, since 2-3*log2(3/2)>1/5. D is nonnegative.
    """
    limit = 15 * z.bit_length() + 1
    result = 0
    for t in range(limit):
        result = max(result, 3 * depth(z) - 2 * t)
        z = step(z)
    return result


def floor_check(z, word):
    initial = price(z)
    for bit in word:
        if price(z) < initial:
            return False
        z = literal(z, bit)
    return price(z) >= initial


def edge(state, following):
    """Transport one three-letter H block with six-bit input lookahead.

    Odd denominator parts are retained. Since 64*a is divisible by 8
    in the odd-denominator rationals, all three source guards are fixed
    throughout the indicated binary cylinder, not only at its residue.
    """
    a, b, current = state
    x = residue(current + following)
    y = a * x + b
    require(y.denominator % 2 == 1, "state binary integrality")
    require((8 * a).denominator % 2 == 1, "full cylinder source precision")
    word = ""
    for _ in range(3):
        bit = "1" if y.numerator % 2 == 0 else "0"
        word += bit
        y = 3 * y / 2 if bit == "1" else (y + 1) / 2
    q, h = affine(word)
    g, B = affine(current)
    na = q * a / g
    nb = q * b + h - na * B
    require(y == na * (g * x + B) + nb, "both transported coordinates")
    return (na, nb, following), word


def walk(state, blocks, following=I):
    source = ""
    for i, current in enumerate(blocks):
        require(state[2] == current, "current H block")
        nxt = blocks[i + 1] if i + 1 < len(blocks) else following
        state, word = edge(state, nxt)
        source += word
    return state, source


def run_step(state, length):
    """L4937 reference recurrence, retaining its primitive ternary conductor."""
    e, R, p = state
    y = R
    odds = 0
    for _ in range(3 * length):
        odd = y.numerator % 2 == 0
        y = 3 * y / 2 if odd else (y + 1) / 2
        odds += odd
    ne = e + odds - 2 * length
    np = -10 - p
    nr = y + F(np - p, 2) * F(3) ** ne
    require((nr - 1).denominator == 3 ** max(-ne, 0), "primitive reference conductor")
    return ne, nr, np
