"""Compare complete C++ sets with the arbitrary-precision Python cylinders."""

import json
import sys

from locations import OUTPUT, REPO

sys.path.insert(
    0,
    str(
        REPO
        / 'wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/affine_translation_energy/evidence/util'
    ),
)
from arithmetic import future_set, past_set


def need(ok, message):
    if not ok:
        raise RuntimeError(message)


future_words = {k: 1 for k in range(-3, 1)}
past_words = {k: 1 for k in range(-2, 1)}
for k in range(1, 93):
    future_words[k] = future_words[k - 3] + future_words[k - 4]
for k in range(1, 60):
    past_words[k] = past_words[k - 2] + past_words[k - 3]
need(3**58 <= 2**92 < 3**59, 'largest odd first-crossing target')
need(future_words[92] == 122382762 < 2**32, 'histogram counter bound')
need(
    past_words[59] == 20330163 and future_words[92] * past_words[59] < 2**64,
    'all raw pair-counter bounds',
)
need(
    20 * 3**72 + 8 < 2**128 and 432 * 2**100 < 2**128 and 3**79 < 2**128,
    'bounded affine intermediate arithmetic',
)

for b in (40, 60):
    row = json.loads((OUTPUT / f'aggregate_{b}.json').read_text())
    f, p = set(future_set(b)[0]), set(past_set(b)[0])
    need(sorted(f) == row['F'], 'independent complete future set and uniqueness')
    need(sorted(p) == row['P'], 'independent complete past set and uniqueness')
    need(
        len(p) == row['past_raw'] - row['past_terminal_twins'],
        'terminal-twin subtraction',
    )
    print(b, len(f), len(p), flush=True)
