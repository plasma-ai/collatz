"""Optional finite profile and support diagnostics; no uniform certificate.

Compiles the retained C profile source with outward binary64 rounding,
then runs the residue/terminal and mandatory-prefix comparisons. All
generated data and the binary stay in ignored output/. Single threaded,
below 1 GiB, with a C compiler and the repository Python environment.
The exact mathematical evidence is the separate main.py entry point.
"""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main():
    output = HERE / 'output'
    output.mkdir(exist_ok=True)
    executable = output / 'ball_profile'
    subprocess.run(
        [
            'cc',
            '-O2',
            '-std=c11',
            '-ffp-contract=off',
            str(HERE / 'assets' / 'ball_profile.c'),
            '-lm',
            '-o',
            str(executable),
        ],
        check=True,
    )
    with (output / 'profile.log').open('w') as log:
        subprocess.run(
            [str(executable), str(output)],
            check=True,
            stdout=log,
            stderr=subprocess.STDOUT,
        )
    for helper in ('check_panel', 'prefix_floor'):
        with (output / (helper + '.log')).open('w') as log:
            subprocess.run(
                [sys.executable, str(HERE / 'util' / (helper + '.py'))],
                check=True,
                stdout=log,
                stderr=subprocess.STDOUT,
            )
        print(helper + ': finite diagnostics reconstructed')
    return 0


if __name__ == '__main__':
    sys.exit(main())
