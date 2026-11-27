"""Literal family, finite budget, control, and calibration checks on ordinary positive integers."""
from fractions import Fraction as F
from pathlib import Path
import json
ROOT = next((p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').is_file()))
OUT = Path(__file__).resolve().parents[1] / 'output'
OUT.mkdir(parents=True, exist_ok=True)


def require(ok, message):
    if not ok:
        raise ValueError(message)


def t(n, a=3, b=1):
    return (a * n + b) // 2 if n % 2 else n // 2

def affine(word, a=3, b=1):
    A, B, C = (1, 1, 0)
    for p in word:
        if p:
            A, C = (a * A, a * C + b * B)
        B *= 2
    return (A, B, C)

def v2(x):
    require(x, 'x')
    n, s = (abs(x), 0)
    while n % 2 == 0:
        n //= 2
        s += 1
    return s

def main():
    rows = []
    for o, r, j, h in [(1, 1, 3, 3), (2, 1, 17, 6), (4, 1, 80, 8), (5, 2, 120, 9)]:
        word = [1] * o + [0] * r + [1] * j + [0] * h
        A, B, C = affine(word)
        residue = -C * pow(A, -1, B) % B
        n0 = residue + B * 3 ** (2 * len(word))
        while n0 % 3 == 0:
            n0 += B
        n = n0
        for p in word:
            require(n > 1 and n % 2 == p, 'n > 1 and n % 2 == p')
            n = t(n)
        require(n == (A * n0 + C) // B, 'n == (A * n0 + C) // B')
        require((n + pow(2, -h, 3 ** j)) % 3 ** j == 0, '(n + pow(2, -h, 3 ** j)) % 3 ** j == 0')
        point = F(2 ** o * (1 - 2 ** r), 3 ** o) - 1
        require(v2(n0 * point.denominator - point.numerator) >= o + r + j, 'v2(n0 * point.denominator - point.numerator) >= o + r + j')
        rows.append({'o': o, 'r': r, 'j': j, 'h': h, 'source': n0, 'target': n, 'hidden_point': str(point), 'initial_budgets': [v2(n0 + a) for a in (0, 1, 10)]})
    fixture = json.loads((ROOT / 'wiki/research/models_computation/automatic_order_compatibility/ternary_evidence/assets/block_witnesses.json').read_text())
    paths = []
    for row in fixture['calibrations']:
        n = row['n']
        for p in row['word']:
            require(n > 1 and n % 2 == (p == 'O'), "n > 1 and n % 2 == (p == 'O')")
            n = t(n)
        require(n == row['end'], "n == row['end']")
        paths.append({'source': row['n'], 'length': len(row['word']), 'target': n})
    controls = []
    for a, b, cycles in [(3, -1, [[5, 7, 10], [17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34]]), (5, 1, [[13, 33, 83, 208, 104, 52, 26], [17, 43, 108, 54, 27, 68, 34]])]:
        for cycle in cycles:
            require([t(n, a, b) for n in cycle] == cycle[1:] + cycle[:1], '[t(n, a, b) for n in cycle] == cycle[1:] + cycle[:1]')
            A, B, C = affine([n % 2 for n in cycle], a, b)
            require(A * cycle[0] + C == B * cycle[0], 'A * cycle[0] + C == B * cycle[0]')
            controls.append({'a': a, 'b': b, 'cycle': cycle, 'affine': [A, B, C]})
    chains = []
    for k in (2, 3, 4, 8):
        xs = [9 ** j * 8 ** (k - j) - 10 for j in range(k + 1)]
        for j, (x, y) in enumerate(zip(xs, xs[1:])):
            require(8 * y == 9 * x + 10, '8 * y == 9 * x + 10')
            require(v2(x + 10) - v2(y + 10) == 3, 'v2(x + 10) - v2(y + 10) == 3')
            n = x
            for p in (0, 1, 1):
                require(n > 1 and n % 2 == p, 'n > 1 and n % 2 == p')
                n = t(n)
            require(n == y, 'n == y')
        chains.append({'k': k, 'values': xs})
    result = {'two_run_families': rows, 'outside_paths': paths, 'controls': controls, 'Q_chains': chains}
    (OUT / 'literal_families.json').write_text(json.dumps(result, indent=2) + '\n')
    print('Four two-run families; seven outside paths (118 edges); four control cycles; four Q chains: all exact guards passed.')
if __name__ == '__main__':
    main()
