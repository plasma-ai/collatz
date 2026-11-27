"""L2116 exact constants and finite controls; scope in evidence/_index.md."""

from itertools import product
from math import gcd

from tools import Checker, evidence_parser


CHECKER = Checker(quiet=True)
P, Q, S, R, K = 3**12, 2**17, 3**10, 2**16, 111031013


def need(condition, label):
    if not CHECKER.check(label, bool(condition)):
        raise ValueError(label)


def after(f, g):
    p, c, q = f
    s, b, r = g
    return s*p, s*c+q*b, r*q


def affine(word, centered=True):
    maps = {'A': (P, K if centered else 607537, Q),
            'B': (S, 0 if centered else 70025, R)}
    out = (1, 0, 1)
    for letter in word:
        out = after(out, maps[letter])
    return out


def weight(word):
    return 12*word.count('A')+10*word.count('B')


def orbit(word, start, forcing):
    value = start
    for letter in word:
        p, c, q = affine(letter)
        numerator = p*value+forcing*c
        need(numerator % q == 0, 'changed-forcing ordinary boundary')
        value = numerator//q
        need(value > 0, 'changed-forcing positive boundary')
    need(value == start, 'changed-forcing cycle closes')


def coordinated_swaps():
    """Research repair test: ordinary closure supplies no proper zero subset."""
    word = ''.join('A'+'B'*run for run in (12, 13, 14, 17))
    p, c, q = affine(word)
    conductor = q-p
    need(conductor > 0 and gcd(conductor, c) == 7, 'four-return control denominator')
    forcing = conductor//7
    orbit(word, c//7, forcing)
    positions, weights = [], []
    prefix_u = prefix_v = 0
    total_v = weight(word)
    for index, letter in enumerate(word):
        if letter == 'A':
            positions.append(index)
            weights.append(2**prefix_u*3**(total_v-prefix_v-22))
        prefix_u += 17 if letter == 'A' else 16
        prefix_v += 12 if letter == 'A' else 10
    need([w % 7 for w in weights] == [4, 2, 4, 4], 'minimal zero-sum residue control')
    need(conductor//gcd(conductor, forcing*K*(R-S)) == 7,
         'exact reduced swap modulus')
    passing = []
    for mask in range(1, 16):
        changed = list(word)
        selected = 0
        for j, position in enumerate(positions):
            if mask >> j & 1:
                changed[position:position+2] = ['B', 'A']
                selected += weights[j]
        changed = ''.join(changed)
        pp, cc, qq = affine(changed)
        need((pp, qq) == (p, q) and cc-c == K*(R-S)*selected,
             'coordinated disjoint-swap numerator identity')
        if forcing*cc % conductor == 0:
            passing.append(mask)
            orbit(changed, forcing*cc//conductor, forcing)
    need(passing == [15], 'only the full nonempty swap set preserves ordinary closure')
    need(''.join('BA'+'B'*(run-1) for run in (12, 13, 14, 17)) == 'B'+word[:-1],
         'the full swap set is only a cyclic rotation')


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    need(3**5 < 2**8 and 3**125 > 2**198, 'coefficient exponent bounds')
    need(4**160 > 184320*(125*161)**15, 'rigidity tail base')
    need(4*161**15 > 162**15, 'rigidity tail induction')
    need(K < 256*P and 607537 < 256*P and 70025 < 256*R,
         'both literal coordinate forcing bounds')
    need(K % 2 == 1, 'centered A input is odd')
    need((-607537*pow(P, -1, Q)) % Q == 703, 'Y A input class')
    need((-70025*pow(S, -1, R)) % R == 31, 'Y B input class')
    need(703 % R != 31, 'disjoint Y input classes')

    word_count = pair_count = 0
    for centered in (False, True):
        for length in range(1, 9):
            classes = {}
            for letters in product('AB', repeat=length):
                word = ''.join(letters)
                p, c, q = affine(word, centered)
                a, b = word.count('A'), word.count('B')
                need(c < 256*length*P**a*R**b, 'finite numerator bound')
                seen = classes.setdefault(a, set())
                need(c not in seen, 'distinct same-count word offsets')
                seen.add(c)
                word_count += 1
        windows = [''.join(letters) for letters in product('AB', repeat=6)]
        prefix, suffix = 'BAB', 'ABBB'
        pf, sf = affine(prefix, centered), affine(suffix, centered)
        for i, left in enumerate(windows):
            lf = affine(left, centered)
            for right in windows[i+1:]:
                if left.count('A') != right.count('A'):
                    continue
                rf = affine(right, centered)
                old = after(after(pf, lf), sf)
                new = after(after(pf, rf), sf)
                need(old[0] == new[0] and old[2] == new[2], 'same full conductor')
                need(new[1]-old[1] == pf[2]*sf[0]*(rf[1]-lf[1]),
                     'exact local replacement identity')
                pair_count += 1
    need(word_count == 1020 and pair_count == 860, 'complete declared finite domains')

    # Clearing the whole conductor changes the forcing. Both words then
    # close ordinarily, so omitting the fixed coefficient premise is false.
    runs = ([12+j.bit_count()%2 for j in range(100)] + [17]
            + [14+j.bit_count()%2 for j in range(90)])
    word = ''.join('A'+'B'*run for run in runs)
    changed = 'BA'+word[2:]
    p, c, q = affine(word)
    pp, cc, qq = affine(changed)
    conductor = q-p
    need(weight(word) == 28012 and conductor > 0, 'long positive finite control')
    need((p, q) == (pp, qq) and c != cc, 'distinct adjacent-swap closure')
    need(50*22 <= 49*weight(word), 'edit is inside the rigidity size range')
    need(abs(affine('AB')[1]-affine('BA')[1]) < conductor,
         'unit local defect is below the full conductor')
    orbit(word, c, conductor)
    orbit(changed, cc, conductor)
    need(conductor*K > 256*P, 'scaled forcing explicitly fails the premise')
    coordinated_swaps()
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
