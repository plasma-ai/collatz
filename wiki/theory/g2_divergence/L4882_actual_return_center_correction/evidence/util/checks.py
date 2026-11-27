"""Direct ordinary replay and exhaustive local parity guards, without searches."""

from fractions import Fraction as F

A = '010000000111'
SMALL = 4680482815
LARGE = 89699160430410405692244999537038304068810181899900037155124969315064776392963046055


def need(condition, label):
    if not condition:
        raise ValueError(label)


def T(x):
    return x // 2 if x % 2 == 0 else (3 * x + 1) // 2


def constant(word, plus=False):
    c = 0
    for i, f in enumerate(map(int, word)):
        c = 3 * c + (0 if plus else 2**i) if f else c + (2**i if plus else 0)
    return c


def guards():
    residue = (-constant(A) * pow(3**4, -1, 4096)) % 4096
    centers, reference = set(), []
    count = 0
    for c in range(4096):
        X = residue + 4096 * 100
        while (X + 1 - c) % 3:
            X += 4096
        Y = (X + 1 - c) // 3 - 1
        need(Y > 0 and X + 1 - 3 * (Y + 1) == c, 'positive local pair')
        u, v = [], []
        for _ in range(12):
            u.append(str(X % 2))
            v.append(str(Y % 2))
            X, Y = T(X), T(Y)
        u, v = ''.join(u), ''.join(v)
        need(u == A, 'actual input residue')
        if v == '000111010000':
            reference.append(c)
        if v.count('1') == 4:
            E = constant(u, plus=True) - 3 * constant(v, plus=True)
            need(4096 * (X + 1 - 3 * (Y + 1)) == 81 * c + E, 'local affine return')
            centers.add(F(E, 4015))
            count += 1
    need(reference == [0], 'zero-defect residue guard')
    need(count == len(centers) == 495, 'complete weight-four class count')
    need(min(centers) == F(-48168, 4015) and max(centers) == F(1557, 4015), 'exact center extrema')
    return 'all 4096 local carry residues, with actual positive local pairs'


def direct(n, start, repetitions):
    X, Y, a, low = T(n), (n - 1) // 2, 1, n
    rows, words, ux, vy = [], [], [], []
    for t in range(start + 12 * repetitions + 1):
        low = min(low, X)
        if t >= start and (t - start) % 12 == 0:
            rows.append((a, 3 ** max(-a, 0) * (X + 1) - 3 ** max(a, 0) * (Y + 1)))
            if ux:
                words.append((''.join(ux), ''.join(vy)))
                ux, vy = [], []
        if t == start + 12 * repetitions:
            break
        f, e = X % 2, Y % 2
        if t >= start:
            ux.append(str(f))
            vy.append(str(e))
        a += f - e
        X, Y = T(X), T(Y)
    need(low == n, 'entire displayed original floor')
    centers = []
    for i, (u, v) in enumerate(words):
        need(u == A and v.count('1') == 4, 'actual equal-weight word')
        E = constant(u, plus=True) - 3 * constant(v, plus=True)
        need(4096 * rows[i + 1][1] == 81 * rows[i][1] + E, 'actual original return')
        centers.append(F(E, 4015))
    return rows, words, centers


def actual_witnesses():
    rows, words, centers = direct(SMALL, 18, 1)
    need(rows == [(1, -4), (1, 0)] and centers == [F(324, 4015)], 'small guard counterexample')
    need(words == [(A, '001011010000')], 'small companion word')
    x, original_word = SMALL, ''
    for _ in range(31):
        original_word += str(x % 2)
        x = T(x)
    need(original_word == '1111111111111110110010000000111', 'small complete displayed word')
    rows, words, centers = direct(LARGE, 250, 2)
    need(rows == [(1, -727117344), (1, -14379030), (1, -284352)], 'large original carries')
    need(words == [(A, '000110010100'), (A, '010000110010')], 'different actual companion words')
    need(centers == [F(-2016, 4015), F(-4362, 4015)], 'actual signed centers')
    lam = F(81, 4096)
    joined = (lam * centers[0] + centers[1]) / (1 + lam)
    difference = joined - centers[0]
    need(joined == F(-18030048, 16770655), 'two-window center')
    need(difference == F(-9609216, 16770655), 'nonzero same-source residual')
    need(difference.numerator % 3 == 0 and difference.numerator % 9 != 0
         and difference.denominator % 3 != 0, 'residual valuation exactly one')
    values, x = [], LARGE
    for _ in range(100000):
        values.append(x)
        if x == 1:
            break
        x = T(x)
    else:
        raise ValueError('full ordinary control exceeded cap')
    D = [3] * len(values)
    for t in range(len(values) - 2, -1, -1):
        z = values[t] + 1
        D[t] = max(3 * ((z & -z).bit_length() - 1), D[t + 1] - 2)
    need(len(values) - 1 == 1558 and [D[t] for t in (251, 263, 275)] == [1, 1, 1], 'complete quiet cuts')
    return 'two exact ordinary originals; complete 1558-step future for large quiet cuts'
