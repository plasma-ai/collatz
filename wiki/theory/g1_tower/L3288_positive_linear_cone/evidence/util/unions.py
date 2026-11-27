"""First test of the bounded odd-index union lemma, including rational controls."""
import json
from math import gcd
from flint import fmpz_mat
from util.common import C, verify

def contains(basis, row):
    a, b, c, d = map(int, basis.entries())
    det = a * d - b * c
    return (row[0] * d - row[1] * c) % det == 0 and (-row[0] * b + row[1] * a) % det == 0

def run():
    for label, source in (('one', lambda u: 1), ('positive rational', lambda u: pow(3, -1, 1 << u)), ('negative rational', lambda u: -pow(3, -1, 1 << u) % (1 << u)), ('three phase', lambda u: C.seed(u)), ('multiplier five', lambda u: C.seed(u, 5, 1))):
        forms = []
        for j in range(9):
            v = 2 + j * j
            b = 2 * j + 1
            c = (1 << v) - b * source(v + 1)
            content = gcd(b, c)
            forms.append(([c // content, b // content], v))
        first, second = (forms[0][0], forms[1][0])
        fixed_det = abs(first[0] * second[1] - first[1] * second[0])
        fixed_odd = fixed_det >> C.v2(fixed_det)
        for count in range(2, len(forms) + 1):
            selected = forms[:count]
            V = selected[-1][1]
            N = source(V + 8)
            generators = fmpz_mat([[c << V - v for c in row] for row, v in selected])
            h, t = generators.hnf(transform=True)
            verify(t * generators == h and abs(t.det()) == 1, 't * generators == h and abs(t.det()) == 1')
            basis = fmpz_mat([[int(h[i, j]) for j in range(2)] for i in range(h.nrows()) if any((h[i, j] for j in range(2)))])
            verify(basis.nrows() == 2, 'basis.nrows() == 2')
            det = abs(int(basis.det()))
            verify(C.v2(det) == V, 'C.v2(det) == V')
            odd = det >> V
            verify(fixed_odd % odd == 0, 'fixed_odd % odd == 0')
            for row, v in selected:
                verify(gcd(*row) == 1 and row[1] % 2, 'gcd(*row) == 1 and row[1] % 2')
                value = (row[0] + row[1] * N) % (1 << V + 8)
                verify(value and C.v2(value) == v, 'value and C.v2(value) == v')
            verify(contains(basis, [fixed_odd << V, 0]), 'contains(basis, [fixed_odd << V, 0])')
            verify(contains(basis, [-fixed_odd * N, fixed_odd]), 'contains(basis, [-fixed_odd * N, fixed_odd])')
            if label == 'one':
                verify(odd == 1, 'odd == 1')
                verify(contains(basis, [(1 << V) - 1, 1]), 'contains(basis, [(1 << V) - 1, 1])')
            print(json.dumps(dict(label=label, number_forms=count, V=V, fixed_odd=fixed_odd, odd_index=odd)), flush=True)
    print('bounded odd-index union tests passed')
