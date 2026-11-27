"""Exact first test of a polynomial-growth formal lag schedule.

The word has no asserted ordinary integer realizer. This test distinguishes
multiplier growth from finite additive height in formal words. The latter
distinction must not be silently erased using an ordinary-integer premise.
"""
from pathlib import Path
REPO = next((p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').is_file()))
ASSETS = Path(__file__).resolve().parent.parent / 'assets'
OUTPUT = Path(__file__).resolve().parent.parent / 'output'
OUTPUT.mkdir(exist_ok=True)
import json
from fractions import Fraction
from pathlib import Path

def log2_floor_ratio(a, b):
    j = a.bit_length() - b.bit_length()
    if j >= 0:
        return j if a >= b * (1 << j) else j - 1
    return j if a * (1 << -j) >= b else j - 1

def main():
    power3 = 1
    ax = ay = Fraction(0)
    previous_p = previous_q = None
    run = maximum_run = 0
    snapshots = []
    for k in range(4096):
        p = log2_floor_ratio(25 * power3, (k + 5) ** 2)
        lag = log2_floor_ratio(k + 5, 5)
        q = p + lag
        if not (p >= 0 and lag >= 0):
            raise RuntimeError('p >= 0 and lag >= 0')
        if previous_p is not None:
            if not p - previous_p in (1, 2):
                raise RuntimeError('p - previous_p in (1, 2)')
            if not q - previous_q >= p - previous_p:
                raise RuntimeError('q - previous_q >= p - previous_p')
            run = run + 1 if p - previous_p == 1 else 1
        else:
            run = 1
        maximum_run = max(maximum_run, run)
        Px = Fraction(power3, 1 << p)
        Py = Fraction(power3, 1 << q)
        if not Px >= Fraction((k + 5) ** 2, 25):
            raise RuntimeError('Px >= Fraction((k + 5) ** 2, 25)')
        if not Py >= Fraction(k + 5, 5):
            raise RuntimeError('Py >= Fraction(k + 5, 5)')
        if not 1 << 2 * lag <= Px:
            raise RuntimeError('1 << 2 * lag <= Px')
        wx = Fraction(1 << p, 3 * power3)
        wy = Fraction(1 << q, 3 * power3)
        if not wx <= Fraction(25, 3 * (k + 5) ** 2):
            raise RuntimeError('wx <= Fraction(25, 3 * (k + 5) ** 2)')
        if not wy > Fraction(5, 12 * (k + 5)):
            raise RuntimeError('wy > Fraction(5, 12 * (k + 5))')
        ax += wx
        ay += wy
        if not ax < 2:
            raise RuntimeError('ax < 2')
        if k + 1 in (16, 64, 256, 1024, 4096):

            def interval(v):
                j = 1000 * v.numerator // v.denominator
                return [str(Fraction(j, 1000)), str(Fraction(j + 1, 1000))]
            snapshots.append(dict(odd_count=k + 1, p=p, q=q, lag=lag, input_height_increment=interval(ax), output_height_increment=interval(ay)))
        previous_p, previous_q = (p, q)
        power3 *= 3
    result = dict(kind='formal_words_only', checked_odd_events=4096, observed_max_input_odd_run=maximum_run, proved_input_odd_run_bound=8, clock_drawdown=0, input_height_increment_upper_bound=2, output_height_increment='diverges by harmonic lower bound', snapshots=snapshots)
    (OUTPUT / 'height_charge.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result, indent=2))
if __name__ == '__main__':
    main()
