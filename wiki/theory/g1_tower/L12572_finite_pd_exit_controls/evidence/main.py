"""Exhaustive finite present-dominated exit and transition controls.

Command: uv run --no-sync python wiki/theory/g1_tower/L12572_finite_pd_exit_controls/evidence/main.py
Domain: all ordinary shortcut starts 1 <= x < 2**24, followed to the 1--2
cycle. Uses a C++17 compiler (c++), exact checked uint64/uint128 arithmetic,
and Python integers for final rankings and direct witness replay. Expected
runtime under one minute and memory under 1 GiB. Default and --quick both
check the full domain. No finite horizon replaces the future maximum.
No asymptotic estimate, independence claim, or H1 example is inferred.
"""
from __future__ import annotations

import json
import shutil
import subprocess
import tempfile
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
CHECK = Checker(quiet=True)


def need(value, message):
    if not CHECK.check(message, bool(value)):
        raise ArithmeticError(message)


def first_pd(start, threshold):
    states = []
    x = start
    while x != 1:
        states.append(x)
        x = (3 * x + 1) // 2 if x % 2 else x // 2
        need(len(states) < 1000000, 'direct witness reaches the cycle')
    states.append(1)
    depths = [((x + 1) & (-x - 1)).bit_length() - 1 for x in states]
    best, pd = -(10**9), []
    for k in range(len(states) - 1, -1, -1):
        value = 3 * depths[k] - 2 * k
        if value >= best:
            pd.append(k)
        best = max(best, value)
    return min(k for k in pd if depths[k] <= threshold)


def main():
    evidence_parser(__doc__).parse_args()
    expected = json.loads((HERE / 'assets/census.json').read_text())
    summary = json.loads((HERE / 'assets/summary.json').read_text())
    compiler = shutil.which('c++')
    need(compiler is not None, 'required C++17 compiler is available')
    output = HERE / 'output'
    output.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(dir=output) as work:
        binary = Path(work) / 'census'
        subprocess.run(
            [
                compiler,
                '-std=c++17',
                '-O2',
                str(HERE / 'util/census.cpp'),
                '-o',
                str(binary),
            ],
            check=True,
        )
        process = subprocess.run(
            [str(binary), '24'], check=True, capture_output=True, text=True
        )
        observed = json.loads(process.stdout)
    need(observed == expected, 'complete exhaustive census, with all exact counts')
    need(observed['limit'] == 2**24, 'full declared input domain')
    maxima = []
    for threshold, candidates, bitmax in zip(
        (2, 4, 8), observed['logarithmic_candidates'], observed['exit_maxima']
    ):
        winner = (2, 0)
        for x, h in candidates:
            y, k = winner
            if pow(y, h) > pow(x, k):
                winner = (x, h)
        x, h = winner
        need(first_pd(x, threshold) == h, 'true logarithmic maximum witness')
        need(
            first_pd(bitmax['start'], threshold) == bitmax['first_pd_time'],
            'true bit-length maximum witness',
        )
        maxima.append((threshold, x, h, len(candidates)))
    need(
        maxima == [(2, 16147297, 59, 3), (4, 378043, 37, 13), (8, 459759, 33, 5)],
        'exact integer-power logarithmic ranking',
    )
    need(
        maxima
        == [
            (r['V'], r['start'], r['first_pd_time'], r['candidates'])
            for r in summary['logarithmic_maxima']
        ],
        'summary witness fidelity',
    )
    need(
        sum(observed['next_depth_counts'].values())
        == observed['deduplicated_deep_pd_events'],
        'depth census partitions events',
    )
    need(
        sum(row[2] for row in observed['gap_depth_counts'])
        == observed['deduplicated_deep_pd_events'],
        'joint census partitions events',
    )
    return CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
