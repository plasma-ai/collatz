"""Exact binary-block branches and six finite least-source exit controls."""

from fractions import Fraction
from .recurrence_scope import require
from .recurrence_fixture import prefix

WORDS = ('1101110', '1110110')


def branch(word, q, c):
    a, carry = (1, 0)
    for i, bit in enumerate(word):
        e = int(bit)
        a *= q**e
        carry = q**e * carry + c * e * 2**i
    return (a, carry, 2 ** len(word))


def run():
    controls = []
    for q, c in ((3, 1), (3, -1), (5, 1)):
        rows = []
        for word in WORDS:
            a, b, d = branch(word, q, c)
            r = -b * pow(a, -1, d) % d
            actual = prefix(r, len(word), q, c)
            require(actual['word'] == word, ('invalid least residue', q, c, word, r))
            require(actual['C'] == b and actual['O'] == 5, 'branch identity')
            rows.append(
                dict(
                    word=word,
                    multiplier=str(Fraction(a, d)),
                    carry=b,
                    denominator=d,
                    least_residue=r,
                    endpoint=actual['x'],
                )
            )
        controls.append(dict(q=q, c=c, rows=rows))
    prefixes = [('', 1, 0, 1)]
    levels = []
    for level in (1, 2):
        next_prefixes = []
        witnesses = []
        for label, a, b, d in prefixes:
            for i, word in enumerate(WORDS):
                aa, bb, dd = branch(word, 3, 1)
                an, bn, dn = (aa * a, aa * b + bb * d, dd * d)
                r = -bn * pow(an, -1, dn) % dn
                label_next = label + str(i)
                actual = prefix(r, 7 * level)
                prescribed = ''.join((WORDS[int(k)] for k in label_next))
                require(actual['word'] == prescribed, 'wrong concatenation')
                require(
                    actual['x'] % 128 not in (39, 91),
                    'least lift continues unexpectedly',
                )
                witnesses.append(
                    dict(
                        blocks=label_next,
                        n=r,
                        B=r.bit_length(),
                        endpoint=actual['x'],
                        next_block_residue=actual['x'] % 128,
                    )
                )
                next_prefixes.append((label_next, an, bn, dn))
        levels.append(dict(level=level, witnesses=witnesses))
        prefixes = next_prefixes
    report = dict(
        controls=controls,
        least_lifts=levels,
        status='GE_bin open: no infinite positive ordinary source is excluded by these finite checks',
    )
    return report
