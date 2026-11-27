"""Exact section arithmetic and complete finite inverse comparisons.

The query rank and cutoff are those of L5822. No result is read from a
private path, a discovery cache, or a success summary.
"""

from fractions import Fraction
from functools import cache


def require(ok, message):
    """Reject failed obligations even under python -O."""
    if not ok:
        raise ValueError(message)


def step(n):
    """The literal integer section map S."""
    if n % 2:
        return (3 * n + 1) // 2
    return 3 * n // 4 if n % 4 == 0 else (n - 2) // 4


def branch(n):
    """The actual forward branch selected by n."""
    return 'o' if n % 2 else ('u' if n % 4 == 0 else 'p')


def forward(z, letter):
    """Formal affine branch, retaining its rational offset."""
    if letter == 'o':
        return (3 * z + 1) / 2
    if letter == 'u':
        return 3 * z / 4
    require(letter == 'p', 'Unknown forward branch')
    return (z - 2) / 4


def inverse(n, letter):
    """A guarded actual inverse, checked against its literal forward edge."""
    if letter == 'P':
        y = 4 * n + 2
    elif letter == 'U':
        require(n % 3 == 0, 'U guard')
        y = 4 * n // 3
    else:
        require(letter == 'V' and n % 3 == 2, 'V guard')
        y = (2 * n - 1) // 3
    require(y >= 0 and step(y) == n, 'False integer inverse edge')
    return y


def endpoint(n, word):
    """Replay a finite actual inverse word."""
    for letter in word:
        n = inverse(n, letter)
    return n


def shadow_inverse(z, letter):
    """A guarded inverse on dyadic rational shadows."""
    z = Fraction(z)
    residue = z.numerator * pow(z.denominator, -1, 3) % 3
    if letter == 'P':
        return 4 * z + 2
    if letter == 'U':
        require(residue == 0, 'Shadow U guard')
        return 4 * z / 3
    require(letter == 'V' and residue == 2, 'Shadow V guard')
    return (2 * z - 1) / 3


def smaller(y, budget, target):
    """Complete threshold query with arbitrary P depth and a natural rank."""

    @cache
    def query(y, k):
        if y < target:
            return ''
        if (y + 1) * 2**k > target * 3**k:
            return None
        choices = []
        if k and y % 3 == 0:
            choices.append(('U', 4 * y // 3, k - 1))
        if k and y % 3 == 2:
            choices.append(('V', (2 * y - 1) // 3, k - 1))
        choices.append(('P', 4 * y + 2, k))
        rank = (k, target * 3**k - (y + 1) * 2**k)
        for letter, z, kk in choices:
            child_rank = (kk, target * 3**kk - (z + 1) * 2**kk)
            require(child_rank < rank, 'Inverse query rank did not decrease')
            word = query(z, kk)
            if word is not None:
                return letter + word
        return None

    return query(y, budget)


def minimum(y, budget):
    """Iterated complete queries, decreasing the actual integer minimum."""
    best = y
    while True:
        word = smaller(y, budget, best)
        if word is None:
            return best
        candidate = endpoint(y, word)
        require(candidate < best, 'Minimum did not strictly improve')
        best = candidate


@cache
def terminal_charge(n):
    """Return B-2A only after the entire actual orbit has reached zero."""
    x, charge, seen = n, 0, set()
    while x:
        require(x not in seen and len(seen) < 100000, 'Uncertified terminal orbit')
        seen.add(x)
        charge += -1 if x % 2 else (0 if x % 4 == 0 else 2)
        x = step(x)
    return charge


def smaller_union(bound):
    """Least owner of every state in the certified union of starts <bound."""
    owners = {0: 0}
    for m in range(1, bound):
        x, pending, seen = m, [], set()
        while x not in owners:
            require(x not in seen and len(pending) < 100000, 'Uncertified union orbit')
            seen.add(x)
            pending.append(x)
            x = step(x)
        for y in pending:
            owners[y] = m
    return owners


def native_minimum(n, multiplier, constant):
    """Label a native trajectory only after its own cycle has been closed."""
    seen, values = {}, []
    while n not in seen:
        require(len(values) < 10000, 'Unresolved native control')
        seen[n] = len(values)
        values.append(n)
        n = n // 2 if n % 2 == 0 else (multiplier * n + constant) // 2
    return min(values[seen[n] :])
