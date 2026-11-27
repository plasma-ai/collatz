"""Exact author evidence for L1054.

Enumerates all bit assignments at prime K=5,7,11,13,17, checking exact family cardinalities, primitive positive words, pairwise distinct numerators, 0<rho<K Delta, and at most K words per residue. The proof establishes the general counting obstruction.

Uses integers and fractions, the standard library, and tools.Checker.
Default coverage is full; expected runtime is seconds to a minute.
From the repository root: uv run --no-sync python wiki/theory/g0_cycles/L1054_additive_congruence_compression_obstruction/evidence/main.py
The associated proof supplies every infinite reduction; these checks
alone do not establish an infinite theorem or independent verification.
"""

from fractions import Fraction
from math import gcd

from tools import Checker, evidence_parser

checker = Checker(quiet=True)


def require(condition, label):
    """Record obligations without optimization-sensitive asserts."""
    if not checker.check(label, bool(condition)):
        raise ValueError(label)


def data(word, multiplier=3, offset=1):
    rho = 0
    power = 1
    for e in word:
        rho = multiplier * rho + offset * power
        power <<= e
    return (rho, power - multiplier ** len(word))


def primitive(word):
    pi = [0] * len(word)
    for i in range(1, len(word)):
        j = pi[i - 1]
        while j and word[i] != word[j]:
            j = pi[j - 1]
        if word[i] == word[j]:
            j += 1
        pi[i] = j
    period = len(word) - pi[-1]
    return period == len(word) or len(word) % period != 0


def additive_compression_count_family():
    for k in (5, 7, 11, 13, 17):
        a = (3**k).bit_length() + 1
        require(gcd(a, k) == 1 and k < a < 2 * k, 'gcd(a, k) == 1 and k < a < 2 * k')
        base = [(i + 1) * a // k - i * a // k for i in range(k)]
        allowed = [i for i, e in enumerate(base) if e == 2]
        require(
            0 not in allowed and len(allowed) == a - k,
            '0 not in allowed and len(allowed) == a - k',
        )
        delta = 2**a - 3**k
        require(3**k < delta < 3 * 3**k, '3 ** k < delta < 3 * 3 ** k')
        numerators = set()
        residues = {}
        for mask in range(1 << len(allowed)):
            bits = [0] * k
            for j, i in enumerate(allowed):
                bits[i] = mask >> j & 1
            word = [base[i] + bits[(i + 1) % k] - bits[i] for i in range(k)]
            require(
                min(word) >= 1 and primitive(word), 'min(word) >= 1 and primitive(word)'
            )
            rho, d = data(word)
            require(
                d == delta and 0 < rho < k * delta, 'd == delta and 0 < rho < k * delta'
            )
            require(rho not in numerators, 'rho not in numerators')
            numerators.add(rho)
            residue = rho % delta
            residues[residue] = residues.get(residue, 0) + 1
        require(len(numerators) == 2 ** (a - k), 'len(numerators) == 2 ** (a - k)')
        require(max(residues.values()) <= k, 'max(residues.values()) <= k')
        print(
            'additive-compression family',
            {
                'K': k,
                'A': a,
                'words': len(numerators),
                'residues': len(residues),
                'max_fiber': max(residues.values()),
            },
        )


def main():
    evidence_parser(__doc__.splitlines()[0], quick=False).parse_args()
    additive_compression_count_family()
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
