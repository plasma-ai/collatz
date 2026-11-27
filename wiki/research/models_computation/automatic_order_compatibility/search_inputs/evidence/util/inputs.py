"""Literal finite constraints shared by discovery and input replay."""
import json
from pathlib import Path


def require(ok, message):
    if not ok:
        raise ValueError(message)


def shortcut(n):
    return (3 * n + 1) // 2 if n % 2 else n // 2


def positive_pairs(root):
    positives = {(n, shortcut(n)) for n in range(2, 33)}
    owner = root / 'wiki/research/models_computation/automatic_order_compatibility'
    fixtures = json.loads((owner / 'ternary_evidence/assets/block_witnesses.json').read_text())
    require(len(fixtures['calibrations']) == 7, 'Seven distinct-block calibration paths')
    for row in fixtures['calibrations']:
        x = row['n']
        path = [x]
        for letter in row['word']:
            require(x > 1 and letter in ('O', 'E'), 'Literal halted word')
            require((x % 2 == 1) == (letter == 'O'), 'Literal parity guard')
            x = shortcut(x)
            path.append(x)
        require(x == row['end'], 'Literal calibration endpoint')
        positives.update((x, y) for i, x in enumerate(path) for y in path[i + 1:])
    for k in (2, 3, 4, 6):
        path = [9**j * 8**(k - j) - 10 for j in range(k + 1)]
        for x, y in zip(path, path[1:]):
            require(x > 1 and x % 2 == 0, 'Q even input')
            first = shortcut(x)
            second = shortcut(first)
            require(first > 1 and first % 2 and second > 1 and second % 2,
                    'Q two odd inputs')
            require(shortcut(second) == y and 8 * y == 9 * x + 10, 'Exact Q budget')
        positives.update((x, y) for i, x in enumerate(path) for y in path[i + 1:])
    return positives


def root_path():
    return next(p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').is_file())
