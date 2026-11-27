"""Replay full rational R-entry transients and their first primitive cycles."""

from __future__ import annotations

import json
from fractions import Fraction as F
from pathlib import Path

from .closed_arithmetic import T_word, primitive, rho, src_counts, src_cycle_w
from .extension_support import require

ASSETS = Path(__file__).resolve().parents[1] / 'assets'


def run():
    """Replay every transient, test first repetition, and compare original ranks."""
    records = json.loads((ASSETS / 'r_return_words.json').read_text())
    require(
        [(r['c'], r['r']) for r in records] == [(2, 5), (4, 8), (5, 11)],
        'complete residual family inputs',
    )
    expected = [
        ((30, 48), (2133, 4194), 7),
        ((46, 74), (7121, 14155), 15),
        ((60, 96), (690, 1388), 24),
    ]
    for rec, (counts, pre_counts, blocks) in zip(records, expected):
        c, r = rec['c'], rec['r']
        labels = [0] * c + [2] * r + [1, 1]
        original = [e for s in labels for e in [1] * s + [2, 2]]
        require(
            primitive(original) == original,
            'rational supplier has primitive original word',
        )
        k, a = src_counts(labels)
        require((k, a) == counts, 'original source counts')
        ws = src_cycle_w(labels)
        start = (17 * ws[c] + 13556) / 2187
        require(
            str(ws[c]) == rec['source_w'] and str(start) == rec['target_start'],
            'actual specified R-entry source cut',
        )
        pre, period = rec['preperiod'], rec['period']
        require((len(pre), sum(pre)) == pre_counts, 'complete preperiod counts')
        require((len(period), sum(period)) == counts, 'one-lap period counts')
        require(
            primitive(period) == period and sum(e > 1 for e in period) == blocks,
            'primitive target period and blocks',
        )
        y = start
        seen = {}
        for i, e in enumerate(pre + period):
            require(y not in seen, 'no earlier target repetition')
            seen[y] = i
            y, actual = T_word(y, 1)
            require(
                actual == [e],
                'every native exponent in the retained transient and period',
            )
        require(
            y in seen and seen[y] == len(pre),
            'first repeated value is exactly the period entry',
        )
        require(str(y) == rec['period_entry'], 'retained period entry')
        delta = 2**a - 3**k
        require(y == F(rho(period), delta), 'complete target fixed point')
        require(
            ws[c].denominator % y.denominator == 0,
            'target uses the full source denominator',
        )
        require(
            rho(period) % (delta // ws[c].denominator) == 0,
            'full cancellation divisor admission',
        )
        require(blocks < 2 * len(labels), 'strict original primitive block rank')
