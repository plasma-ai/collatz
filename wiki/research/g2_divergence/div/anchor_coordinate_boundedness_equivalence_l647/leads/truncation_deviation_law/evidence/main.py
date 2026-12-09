#!/usr/bin/env python3
"""Replay the exact min-Phi census through all 2^24 bounded-run codes.

Default is the full check: a quick j<=14 calibration followed by the exhaustive
j<=24 tree (2^25-2 nonempty prefixes).  Expected runtime about five minutes
and O(24^2) retained state.  Exit 0 iff both runs reproduce
the adopted exact minima, the Phi<=1024 cutoff, and the twin control.  Courtesy
transcripts and a regenerated full JSON are rewritten under output/.
"""

from __future__ import annotations

import json
import subprocess
import sys
from fractions import Fraction
from pathlib import Path

from flint import arb, ctx

E = Path(__file__).resolve().parent
U = E / 'util/min_phi_census.py'
A = E / 'assets/deep_results24.json'
OUT_DIR = E / 'output'
OUT_DIR.mkdir(exist_ok=True)


def run(args: list[str], out: str) -> None:
    """Run the census helper and write its transcript under output/."""
    proc = subprocess.run(  # noqa: S603 -- local census script, no shell
        [sys.executable, str(U), *args],
        capture_output=True,
        text=True,
    )
    (OUT_DIR / out).write_text(proc.stdout + proc.stderr)
    if proc.returncode:
        print((OUT_DIR / out).read_text(), file=sys.stderr)
        raise SystemExit(proc.returncode)
    print(proc.stdout.strip())


def main() -> None:
    """Replay the j<=14 and j<=24 exact min-Phi census and verify growth."""
    ctx.prec = 256
    run(['--max-j', '14', '--asset', str(A)], 'truncation_breadth.txt')
    regen = OUT_DIR / 'full_replay.json'
    run(
        ['--max-j', '24', '--asset', str(A), '--write', str(regen)],
        'truncation_full.txt',
    )
    ref = json.loads(A.read_text())
    got = json.loads(regen.read_text())
    if len(got['rows']) != 24 or got['scope']['nodes'] != 2**25 - 2:
        raise AssertionError(
            f'unexpected census scope: rows={len(got["rows"])}, scope={got["scope"]}'
        )
    for j in (20, 24):
        for key in ('code', 'D', 'N', 'n_min', 'phi_num', 'phi_den'):
            if got['rows'][j - 1][key] != ref['rows'][j - 1][key]:
                raise AssertionError(
                    f'mismatch at j={j}, key={key}: '
                    f'{got["rows"][j - 1][key]!r} != {ref["rows"][j - 1][key]!r}'
                )
    phi_20 = Fraction(int(got['rows'][19]['phi_num']), int(got['rows'][19]['phi_den']))
    phi_24 = Fraction(int(got['rows'][23]['phi_num']), int(got['rows'][23]['phi_den']))
    ratio = phi_24 / phi_20
    if ref['counter_signal'] is not False or ratio <= 1024:
        raise AssertionError(
            f'growth bound failed: counter_signal={ref["counter_signal"]!r}, '
            f'ratio={ratio}'
        )
    growth_arb = (arb(ratio.numerator).log() - arb(ratio.denominator).log()) / arb(
        2
    ).log()
    ref_growth = arb(str(ref['growth_20_to_24']))
    if not bool(abs(growth_arb - ref_growth) < arb('1e-12')):
        raise AssertionError(
            f'certified growth mismatch: arb={growth_arb} vs ref={ref_growth}'
        )
    got_growth = arb(str(got['rows'][23]['log2_min_phi'])) - arb(
        str(got['rows'][19]['log2_min_phi'])
    )
    if not bool(abs(got_growth - growth_arb) < arb('1e-12')):
        raise AssertionError(
            f'recorded log2_min_phi mismatch: got={got_growth} vs arb={growth_arb}'
        )
    print(
        f'PASS exact endpoints imply recorded j=20..24 growth '
        f'{float(growth_arb.mid()):.12f} bits'
    )
    print('ALL EVIDENCE LEGS PASS')


if __name__ == '__main__':
    main()
