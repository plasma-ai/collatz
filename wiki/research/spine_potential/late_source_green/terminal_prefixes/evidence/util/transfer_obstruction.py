"""Exact finite witnesses for the capped upper-price transfer obstruction."""
from __future__ import annotations

import json
from fractions import Fraction as F
from pathlib import Path

from exact_box_obstruction import S, T, al, au, bu, check, green, groups, root

OUT = Path(__file__).resolve().parents[1] / 'output'
OUT.mkdir(exist_ok=True)
rho = F(29, 10)
rows = []
for M in range(1, 42, 2):
    x = 2**M - 1
    y = (3**M - 1) // 2
    endpoint = x
    for _ in range(M + 1):
        endpoint = T(endpoint)
    check(endpoint == y and y % 2 == 1, 'actual residual all-odd block')
    K = x.bit_length() - 1
    J = y.bit_length() - 1
    Dx = K // 3
    Dy = J // 3
    Px = F(2**K) / rho**Dx
    Py = F(2**J) / rho**Dy
    wl, wu = root(F(3**M, 2 ** (M + 1)))
    lower = F(wl, S) * Py / Px
    gy = green(y)
    rows.append(
        {
            'M': M,
            'x': x,
            'y': y,
            'source_band': K,
            'terminal_band': J,
            'source_depth': Dx,
            'terminal_depth': Dy,
            'ratio_lower': str(lower),
            'decimal_lower': float(lower),
            'green_interval_scaled': [str(v) for v in gy],
        }
    )
check(lower > 10000, 'mathematical obligation')
sel = groups(F(615))[1][0]
words = {}
for y in sel:
    word = y & 1 | (T(y) & 1) << 1
    words[word] = words.get(word, 0) + 1
check(sorted(words.values()) == [38, 39], 'mathematical obligation')
check(
    T(2) == 1 and T(5) == 8 and ((5 - 2) % 3 == 0) and ((T(5) - T(2)) % 3 != 0),
    'mathematical obligation',
)
controls = {
    str(x): [str(v) for v in green(x)]
    for x in (13, 20, 27, 31, 63728127, 81809, 319804831)
}
minus = 5
for _ in range(3):
    minus = (3 * minus - 1) // 2 if minus & 1 else minus // 2
check(minus == 5 and F(9, 8) > 1, 'native minus expanding cycle')
check(au + bu < 2 * S, 'native plus free quarter-moment contraction')
check(al + root(F(5, 2))[0] > 2 * S, 'native five loses quarter-moment contraction')
result = {
    'rho': str(rho),
    'cap': 'floor(K/3)',
    'capped_transfer': rows,
    'CRT_example': {'N': 615, 'M': 1, 'length_2_parity_word_counts': words},
    'global_3adic_contraction_counterexample': {'inputs': [2, 5], 'outputs': [1, 8]},
    'scope': 'Artificial earlier-time upper-price cone; not a counterexample to actual Green bounds.',
}
result['retained_green_controls_scaled'] = controls
result['minus_cycle_multiplier'] = '9/8'
(OUT / 'transfer_obstruction.json').write_text(json.dumps(result, indent=2) + '\n')
print(json.dumps(result, indent=2))
