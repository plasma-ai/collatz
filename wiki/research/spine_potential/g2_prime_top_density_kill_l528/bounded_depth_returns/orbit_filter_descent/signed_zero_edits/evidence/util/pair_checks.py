"""Exact finite checks of the comparison statements in the current sketch.

All sources here are ordinary positive integers. This is a discovery check,
not an independent verification or a test of infinite divergence.
"""
from pathlib import Path
REPO = next((p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').is_file()))
ASSETS = Path(__file__).resolve().parent.parent / 'assets'
OUTPUT = Path(__file__).resolve().parent.parent / 'output'
OUTPUT.mkdir(exist_ok=True)
import json
from fractions import Fraction
from pathlib import Path

def step(x, a=3, c=1):
    return (a * x + c) // 2 if x % 2 else x // 2

def power(a, i):
    return Fraction(a ** i) if i >= 0 else Fraction(1, a ** (-i))

def parity(x):
    if not x.denominator % 2:
        raise RuntimeError('x.denominator % 2')
    return x.numerator % 2

def update(i, s, y, a=3, c=1):
    p = power(a, i)
    if not parity(s):
        return (i, (a * s + c * (1 - p)) / 2) if y % 2 else (i, s / 2)
    if not y % 2:
        return (i + 1, (a * s + c) / 2)
    return (i - 1, (a * s - c * p) / (2 * a))

def main():
    checks = 0
    for a, c in ((3, 1), (3, -1), (5, 1)):
        for x in range(1, 41):
            for y in range(1, 41):
                for i in range(-2, 3):
                    s = Fraction(x) - power(a, i) * y
                    j, r = update(i, s, y, a, c)
                    if not step(x, a, c) == power(a, j) * step(y, a, c) + r:
                        raise RuntimeError('step(x, a, c) == power(a, j) * step(y, a, c) + r')
                    if not j - i == x % 2 - y % 2:
                        raise RuntimeError('j - i == x % 2 - y % 2')
                    checks += 1
    x, y, i, s = (464, 51, 0, Fraction(413))
    trace = [dict(x=x, y=y, i=i, s=str(s))]
    for _ in range(2):
        i, s = update(i, s, y)
        x, y = (step(x), step(y))
        if not x == power(3, i) * y + s:
            raise RuntimeError('x == power(3, i) * y + s')
        trace.append(dict(x=x, y=y, i=i, s=str(s)))
    if not (x == y == 116 and i == -2 and (s == Fraction(928, 9))):
        raise RuntimeError('x == y == 116 and i == -2 and (s == Fraction(928, 9))')
    x, y = (26, 8)
    aligned = []
    for t in range(10):
        aligned.append([x, y])
        if not x != y:
            raise RuntimeError('x != y')
        x, y = (step(x), step(y))
    if not aligned[8:] == [[1, 2], [2, 1]]:
        raise RuntimeError('aligned[8:] == [[1, 2], [2, 1]]')
    native_control = [7]
    for _ in range(3):
        native_control.append(step(native_control[-1], 5))
    if not native_control == [7, 18, 9, 23]:
        raise RuntimeError('native_control == [7, 18, 9, 23]')
    if not native_control[-1] != 5 ** 3 - 1:
        raise RuntimeError('native_control[-1] != 5 ** 3 - 1')
    result = dict(pair_identity_checks=checks, nonzero_state_join=trace, mersenne_asynchronous_join=dict(source_x=7, source_y=3, clock_x=7, clock_y=1, value=5, fixed_alignment=aligned), quinary_seven=native_control, ordinary_vs_psi=dict(n=19, y=13, psi_n=[5, 2], psi_y=[7, 1]))
    (OUTPUT / 'pair_checks.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result, indent=2))
if __name__ == '__main__':
    main()
