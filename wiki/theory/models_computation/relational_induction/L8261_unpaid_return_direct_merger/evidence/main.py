"""Exact author evidence for L8261, with no convergence inference from samples.

From the repository root:
uv run --no-sync python wiki/theory/models_computation/relational_induction/L8261_unpaid_return_direct_merger/evidence/main.py

Uses standard-library exact arithmetic, tools.Checker and the retained
paired-refill words.json. Checks the local affine identities and guards for
s=2..32,100, a finite prefix template supporting the proof's monotonicity
argument, forty original-price native mergers, five complementary returns,
and disjoint control cycles. Runtime below a minute, one CPU, below 1 GiB.
--quick has identical coverage. No output cache is read or written.
Infinite quantifiers are carried by the proof, not these finite replays.
Failed obligations remain nonzero under python -O.
"""

import json
from fractions import Fraction
from pathlib import Path

from tools import Checker, evidence_parser

CHECK = Checker(quiet=True)
ROOT = Path(__file__).resolve().parents[6]
ASSET = ROOT / 'wiki/research/models_computation/relational_induction/paired_refill/evidence/assets/words.json'
V = 'OOOOEOOOEEE'
B = 'EO' + V * 5
P = 'OOEOOEEEOOEOEEEO'
Q = 'OOOOOOOOEOEEEEEOEE'


def require(ok, label):
    if not CHECK.check(label, bool(ok)):
        raise ValueError(label)


def affine(word):
    a, c, d = 1, 0, 1
    for bit in word:
        if bit == 'O':
            a, c = 3 * a, 3 * c + d
        d *= 2
    return a, c, d


def native(n, word):
    require(n > 0, 'positive start')
    for bit in word:
        require((n % 2 == 1) == (bit == 'O'), 'actual native letter')
        n = (3 * n + 1) // 2 if bit == 'O' else n // 2
    return n


def source(word):
    a, c, d = affine(word)
    residue = -c * pow(a, -1, d) % d
    return residue + d * (-residue * pow(d, -1, 9) % 9)


def local():
    for s in (*range(2, 33), 100):
        left = 'O' * s + 'EE'
        right = 'EE' + 'O' * (s - 2) + 'EO'
        a, c, d = affine(left)
        b, e, f = affine(right)
        require(d == f == 2 ** (s + 2), 'local equal clocks')
        require(a == 3 * b and c == e - b, 'identical endpoint affine maps')
        residue = 2 ** s * (3 ** s % 4) - 1
        require((-c * pow(a, -1, d)) % d == residue, 'complete source guard')
        require((b - e) * pow(3 * b, -1, f) % f == residue, 'complete head guard')
        for j in (0, 1, 7):
            k = residue + j * d
            w = (k + 1) // 2 ** s
            endpoint = (3 ** s * w - 1) // 4
            require(native(k, left) == native(3 * k - 1, right) == endpoint,
                    'local positive merger')


def prefix_margins():
    template = 'OOE' + V * 38 + B * 7 + P + 'OOEE'
    for i in range(1, len(template) + 1):
        a, c, d = affine(template[:i])
        require(a > d and c > 0, 'template prefix strictly expands every positive source')
    for i in range(1, len(V) + 1):
        a, _, d = affine(V[:i])
        require(a > d, 'inserted V prefix coefficient exceeds one')
    a, _, d = affine(B)
    require(a > d, 'inserted B full coefficient exceeds one')
    require(3 ** 521 > 2 ** 825, 'native unpaid parameter exceeds source')
    # The entire finite set of B-prefix coefficients is explicitly evaluated.
    require(min(Fraction(affine(B[:i])[0], 2 ** i)
                for i in range(1, len(B) + 1)) == Fraction(1, 2),
            'B prefix minimum used in insertion comparison')


def full_mergers(bank):
    total = 0
    for r in (37, 38, 80, 150):
        for t in (1, 2):
            lower = 'OOE' + V * r + B * (7 * t) + P
            upper = 'OOEO' + V * r + bank * t + Q
            require(len(lower) == 11 * r + 399 * t + 19, 'full source length')
            require(lower.count('O') == 7 * r + 252 * t + 10, 'full source odd count')
            require(len(upper) == len(lower) + 3, 'native unequal-clock provenance')
            for s in (2, 3, 5, 10, 100):
                lp = 'O' * s + 'EE'
                up = 'EE' + 'O' * (s - 2) + 'EO'
                n = source(lower + lp)
                h = (8 * n + 27) // 9
                require(9 * h == 8 * n + 27 and 0 < h < n, 'original smaller head')
                k = native(n, lower)
                require(k > n and native(h, upper) == 3 * k - 1, 'unpaid return with actual head')
                require(native(n, lower + lp) == native(h, upper + up), 'complete original-price merger')
                aa, _, dd = affine(lower)
                shifted = native(n + 9 * dd, lower)
                require(shifted - k == 9 * aa and (shifted - k) % 2 == 1,
                        'odd parameter increment on full progression')
                total += 1
    require(total == 40, 'full replay domain')


def complements(bank):
    cases = ((37, 2, 1, False), (37, 2, 5, True), (80, 2, 20, True),
             (150, 10, 40, False), (150, 10, 50, True))
    for r, s, j, pays in cases:
        lower = 'OOE' + V * r + B * 7 + P
        upper = 'OOEO' + V * r + bank + Q
        lp = 'O' * s + 'EO' + 'EO' * j
        up = 'EE' + 'O' * (s - 2) + 'EE' + 'EE' * j
        n = source(lower + lp)
        h = (8 * n + 27) // 9
        k = native(n, lower)
        require(native(h, upper) == 3 * k - 1 and 0 < h < n < k, 'complement original provenance')
        w = (k + 1) // 2 ** s
        require(k + 1 == 2 ** s * w and w % 2 == 1, 'exact complementary odd run')
        u, rem = divmod(3 ** (s - 1) * w - 1, 4)
        v, rem2 = divmod(u, 4 ** j)
        require(rem == rem2 == 0 and v > 0, 'complementary full contraction guard')
        z = 3 ** (j + 2) * v + 2
        require(native(n, lower + lp) == z and native(h, upper + up) == v,
                'opposite mixed orientation after native contractions')
        require((z < n) == pays, 'original-price comparison is retained')
        donor = 2 * 3 ** (j + 1) * v + 1
        require(native(donor, 'O') == z, 'one-odd incoming head')
        if (r, s, j) == (37, 2, 1):
            require(donor > n, 'finite contraction run need not pay even the odd donor')
        if (r, s, j) == (150, 10, 40):
            require(donor < n < z, 'incoming head can pay before source descent')


def cycle(n, a, c):
    seen, path = {}, []
    while n not in seen:
        require(len(path) < 200, 'control cycle search limit')
        seen[n] = len(path)
        path.append(n)
        n = (a * n + c) // 2 if n % 2 else n // 2
    return set(path[seen[n]:])


def main():
    evidence_parser(__doc__).parse_args()
    data = json.loads(ASSET.read_text())
    bank = ''.join(data['first_blocks'])
    require(len(bank) == 399, 'retained complete seven-block head word')
    local()
    prefix_margins()
    full_mergers(bank)
    complements(bank)
    for a, c, upper in ((3, -1, 7), (5, 1, 13)):
        require(cycle(3, a, c).isdisjoint(cycle(upper, a, c)), 'native control remains unresolved')
    return CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
