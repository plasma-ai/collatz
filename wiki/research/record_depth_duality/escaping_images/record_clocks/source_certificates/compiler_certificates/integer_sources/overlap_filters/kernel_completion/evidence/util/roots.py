"""All-kernel affine-root test, all binary words at the stated finite widths."""
from pathlib import Path
from fractions import Fraction as F
from itertools import product
import json, time
from flint import fmpz_mat
HERE = Path(__file__).resolve().parent
from util.helpers import need

def analyze(word, m, n):
    q = fmpz_mat([[word[i + j + 1] - word[i + j] for j in range(n)] for i in range(m)])
    ker, d = q.nullspace()
    basis = [[int(ker[i, j]) for i in range(n)] for j in range(d)]
    lam = [9 ** j * 8 ** (n - 1 - j) for j in range(n)]
    off = []
    p = 0
    for j, e in enumerate(word[:n]):
        off.append((p + e * 8 ** j) * 8 ** (n - 1 - j))
        p = 9 * p + e * 8 ** j
    pairs = [(sum((a * b for a, b in zip(c, lam))), sum((a * b for a, b in zip(c, off)))) for c in basis]
    if not any((a for a, b in pairs)):
        return ('degenerate', None)
    a, b = next(((a, b) for a, b in pairs if a))
    root = F(-b, a)
    if any((x * root + y for x, y in pairs)):
        return ('no_common_root', None)
    if root <= 0:
        return ('nonpositive', root)
    if root.denominator > 1:
        return ('positive_rational', root)
    g = root.numerator
    vals = [g]
    for e in word:
        if (9 * g + e) % 8:
            return ('positive_integer_outside', root)
        g = (9 * g + e) // 8
        vals.append(g)
    return ('actual_positive_root', root)

def run():
    expected = json.loads((HERE.parent / 'assets/binary_roots.json').read_text())
    expected += json.loads((HERE.parent / 'assets/binary_roots_extended.json').read_text())
    need([row['m'] for row in expected] == list(range(1, 8)), 'complete m=1,...,7 scope')
    for row in expected:
        m = row['m']
        n = 2 * m
        counts = {}
        need(row['n'] == n, 'exact width2m')
        for word in product((0, 1), repeat=m + n):
            case, root = analyze(word, m, n)
            counts[case] = counts.get(case, 0) + 1
        need(sum(counts.values()) == 2 ** (m + n), 'all words checked')
        need(counts == row['counts'], f'exact complete-word census at m={m}')
        need(not counts.get('actual_positive_root', 0) and (not counts.get('positive_integer_outside', 0)), 'no positive integral whole-kernel root in this finite scope')
    return expected
