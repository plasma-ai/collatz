#!/usr/bin/env python3
"""Order-coupling law: all executable legs, run from this folder.

Exact integer arithmetic, standard library only.  Runs the four decisive
legs from util/ into a temporary directory (no outputs are committed):

1. the law-compliance check on every local-prime row exposed by the
   factor-aware calibration transcript held under assets/ (the sibling
   route's calibration.py reproduces it; never regenerated here);
2. the relation-lattice composition check on the four committed off-line
   relation witnesses;
3. the out-of-sample p=37 block at (1054,665);
4. the exact spine battery (22 prime-power blocks, 8 whole conductors),
   carrying the two support-table corrections;
5. the independent 100-block product certificate for ord_D(2) > 10^7 at
   (1054,665).

Exits 0 only if every leg passes with the recorded figures.
"""

from __future__ import annotations

import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
UTIL = HERE / 'util'
CALIBRATION = HERE / 'assets' / 'calibration_out.txt'


def run(cmd: list[str], *, stdout_path: Path) -> None:
    """Run a local utility command and capture combined output to ``stdout_path``."""
    with stdout_path.open('w', encoding='utf-8') as out:
        proc = subprocess.run(  # noqa: S603 -- trusted local utility script
            cmd,
            cwd=UTIL,
            stdout=out,
            stderr=subprocess.STDOUT,
            check=False,
        )
    if proc.returncode != 0:
        raise SystemExit(f'command failed ({proc.returncode}): {" ".join(cmd)}')


def main() -> None:
    """Run all order-coupling evidence legs and verify recorded invariants."""
    py = sys.executable
    with tempfile.TemporaryDirectory() as scratch:
        check = Path(scratch)
        run(
            [
                py,
                'check_committed_class_objects.py',
                '--input',
                str(CALIBRATION),
                '--output',
                str(check / 'committed_class_checks.json'),
            ],
            stdout_path=check / 'committed_class_checks_stdout.txt',
        )
        run(
            [
                py,
                'probe_relation_witnesses.py',
                '--output',
                str(check / 'relation_witnesses.json'),
            ],
            stdout_path=check / 'relation_witnesses_stdout.txt',
        )
        run(
            [py, 'probe_37.py', '--output', str(check / 'deepen_37_result.json')],
            stdout_path=check / 'deepen_37_stdout.txt',
        )
        run([py, 'probe04.py'], stdout_path=check / 'probe04_stdout.txt')
        run(
            [
                py,
                'verify_product.py',
                '--limit',
                '10000000',
                '--blocks',
                '100',
                '--output',
                str(check / 'verify_product_result.json'),
            ],
            stdout_path=check / 'verify_product_stdout.txt',
        )

        class_rows = json.loads((check / 'committed_class_checks.json').read_text())
        relations = json.loads((check / 'relation_witnesses.json').read_text())
        p37 = json.loads((check / 'deepen_37_result.json').read_text())
        product = json.loads((check / 'verify_product_result.json').read_text())
        spine_text = (check / 'probe04_stdout.txt').read_text()

    block_lines = [line for line in spine_text.splitlines() if 'p^e=' in line]
    rung_lines = [
        line
        for line in spine_text.splitlines()
        if re.match(r'^\(\d+,\d+\) bits\(D\)=', line)
    ]
    if len(block_lines) != 22:
        raise AssertionError(f'expected 22 block lines, got {len(block_lines)}')
    if len(rung_lines) != 8:
        raise AssertionError(f'expected 8 rung lines, got {len(rung_lines)}')
    if not all('|A:True' in line and '|K:True' in line for line in block_lines):
        raise AssertionError('not all spine block lines report |A:True and |K:True')
    if "p^e=13^1: ord2=12 ord3=3 p'=4|A:True r'=1|K:True" not in spine_text:
        raise AssertionError('missing expected p^e=13^1 support-table line')
    if class_rows['objects_checked'] != 20:
        raise AssertionError(
            f'expected 20 class rows checked, got {class_rows["objects_checked"]}'
        )
    if relations['rows_checked'] != 4:
        raise AssertionError(
            f'expected 4 relation witnesses checked, got {relations["rows_checked"]}'
        )
    if not p37['all_pass']:
        raise AssertionError('p=37 out-of-sample check did not report all_pass')
    if product['blocks'] != 100:
        raise AssertionError(f'expected 100 product blocks, got {product["blocks"]}')
    if not product['all_block_gcds_one']:
        raise AssertionError('product certificate reported non-unit block gcd')

    print(
        'PASS: 20 exposed class rows, 22 spine blocks / 8 conductors, '
        '4 relation witnesses, p=37 out-of-sample, 100-block product certificate'
    )


if __name__ == '__main__':
    main()
