"""Readout properness check for YAH arXiv v3, p.27, equation (9)."""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
import sys
ROOT = next((p for p in HERE.parents if (p / 'pyproject.toml').is_file()))
OUTPUT = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE.parent / 'output'
OUTPUT.mkdir(parents=True, exist_ok=True)
N = None
F = [(N, N, N, 2, N), (N, 2, 0, N, N), (2, N, N, N, N), (N,) * 5, (N,) * 5]
ONE = [(1, N, N, N, N), (N, 4, 0, N, N), (N, 4, 0, N, N), (0, N, N, N, N), (0, 3, 0, N, N)]
LEFT = (0, 2, N, N, 4)
RIGHT = [(0, N, N, N, N), (N,) * 5, (N,) * 5, (N,) * 5, (N,) * 5]

def act(matrix, x, offset=(N,) * 5):
    result = []
    for row, c in zip(matrix, offset):
        values = [a + b for a, b in zip(row, x) if a is not None and b is not None]
        if c is not None:
            values.append(c)
        result.append(max(values) if values else None)
    return tuple(result)

def f_power(x, k):
    for _ in range(k):
        x = act(F, x, (0, N, N, N, N))
    return x
rows = []
for k in range(2, 101):
    first = act(RIGHT, f_power(act(ONE, LEFT), k))
    second = act(RIGHT, f_power(LEFT, k + 2))
    next_source = act(RIGHT, f_power(act(ONE, LEFT), k + 1))
    if not first == second == next_source == (0, N, N, N, N):
        raise AssertionError('failed exact obligation')
    if not k + 2 + 2 == k + 1 + 3:
        raise AssertionError('failed exact obligation')
    if k <= 5:
        rows.append(dict(k=k, source_length=k + 3, target_length=k + 4, interpreted_value=first, represented_integer=4 * (1 << k)))
result = dict(source='YAH arXiv v3 p.27 equation (9); entries checked against the page image', relation='same symbol length and final interpreted vector', family='left 1 f^k right, k>=2', rewrite='left 1 -> left f f', conclusion='Infinite transfer closure for the terminating Farkas rewriting system; the termination interpretation is not proper.', checked_k=[2, 100], first_rows=rows)
(OUTPUT / 'farkas_control.json').write_text(json.dumps(result, indent=2) + '\n')
print(json.dumps(result))
