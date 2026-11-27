"""A bounded inverse search that refines the original ternary guard.

Each state is an arithmetic progression of original inputs together with
an integer affine inverse image on that progression. A hit is checked on
two ordinary representatives and symbolically by source_repairs.py.
Finite exhaustion is only a search result within the supplied bounds.
"""

from fractions import Fraction as F

from .exact import carry, residue
from .source_repairs import literal, require


def search(depths, next_depth, extra_odds, state_limit=300000):
    incoming = tuple(bit for d in depths for bit in (1,) * d + (0,))
    length, odds = len(incoming), sum(incoming)
    zeros = length - odds
    full = incoming + (1,) * next_depth + (0, 1, 1, 0)
    r, mod2 = residue(full), 2 ** len(full)
    n0 = r + mod2 * (-r * pow(mod2, -1, 729) % 729)
    modulus = mod2 * 729
    lead = 17 * 3 ** odds
    const = 17 * carry(incoming) - (75 if next_depth == 2 else 55) * 2 ** length
    den = 2 ** (length + 5)
    z0, rem = divmod(lead * n0 + const, den)
    step, rem2 = divmod(lead * modulus, den)
    require(rem == rem2 == 0, 'initial progression integral')
    zero_limit = zeros
    while 17 * 2 ** (extra_odds + zero_limit + 1) < 2 ** (5 + zeros) * 3 ** extra_odds:
        zero_limit += 1
    todo = [(n0, modulus, z0, step, 0, 0, ())]
    seen = set()
    while todo and len(seen) < state_limit:
        n0, modulus, z0, step, backward_odds, backward_zeros, rev = todo.pop()
        key = n0, modulus, z0, step, backward_odds, backward_zeros
        if key in seen:
            continue
        seen.add(key)
        if 0 < step < modulus and 0 < z0 < n0:
            slope = F(step, modulus)
            offset = z0 - slope * n0
            word = ''.join(map(str, rev[::-1]))
            for n in (n0, n0 + 64 * modulus):
                source = slope * n + offset
                require(source.denominator == 1 and 0 < source < n, 'accepted progression descent')
                target, actual = literal(int(source), len(word))
                require(actual == word and target * den == lead * n + const,
                        'accepted progression literal endpoint')
            return dict(status='hit', slope=slope, offset=offset, word=word,
                        source=n0, modulus=modulus, odd_modulus=modulus // mod2,
                        guard=n0 % (modulus // mod2), states=len(seen))
        if backward_zeros < zero_limit and (z0 % 3 or step % 3):
            todo.append((n0, modulus, 2 * z0, 2 * step,
                         backward_odds, backward_zeros + 1, rev + (0,)))
        if backward_odds >= odds + extra_odds:
            continue
        if step % 3 == 0:
            if z0 % 3 == 2:
                todo.append((n0, modulus, (2 * z0 - 1) // 3, 2 * step // 3,
                             backward_odds + 1, backward_zeros, rev + (1,)))
        else:
            digit = (2 - z0) * pow(step, -1, 3) % 3
            todo.append((n0 + modulus * digit, 3 * modulus,
                         (2 * (z0 + step * digit) - 1) // 3, 2 * step,
                         backward_odds + 1, backward_zeros, rev + (1,)))
    return dict(status='finite_empty' if not todo else 'state_cap', states=len(seen))


def run():
    specifications = (
        ((5,), 2, 16, F(35651584, 43046721), F(-10657, 6561), 43046721, 37502676),
        ((5, 2), 2, 12, F(139264, 177147), F(-371, 243), 177147, 32076),
        ((5,) + (2,) * 5, 3, 12, F(139264, 177147), F(-371, 243), 177147, 32076),
        ((5,) + (2,) * 8, 3, 12, F(139264, 177147), F(-371, 243), 177147, 32076),
    )
    for depths, d, bound, alpha, beta, odd_modulus, guard in specifications:
        result = search(depths, d, bound)
        require(result['status'] == 'hit', 'refinement reproduces the accepted source')
        require((result['slope'], result['offset'], result['odd_modulus'], result['guard'])
                == (alpha, beta, odd_modulus, guard), 'same original-source formula and guard')
    return len(specifications)
