"""Replay complete primitive output reduction after the symbolic-content test."""

from __future__ import annotations

import sys

sys.set_int_max_str_digits(1000000)
from util.reverse_pade import run


def require(condition, message):
    if not condition:
        raise ValueError(message)


def replay():
    results = []
    for q, expected in [(32, (18215, 25459, -7244)), (40, (27736, 42464, -14728))]:
        record = run(5 * q, q, profile=True)
        require(
            (record['V'], record['H'], record['margin']) == expected,
            "(record['V'], record['H'], record['margin']) == expected",
        )
        require(record['K'] == record['V'], "record['K'] == record['V']")
        record.pop('den')
        record.pop('num')
        results.append(record)
    return results
