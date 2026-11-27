"""Optional complete finite-band census; exploratory floating output only.

Defaults to bands 0..16 and 1500 time slots. --bands 28 reproduces the
larger exploratory domain and is substantially slower. Not a theorem
check, not a replacement for main.py, and not a uniform Green estimate.
Every unfinished plus orbit, overflow, or missing comparison band fails.
"""
import argparse
import math
from pathlib import Path
import shutil
import subprocess
import sys

HERE = Path(__file__).resolve().parent


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--bands', type=int, default=16, choices=range(8, 29))
    args = parser.parse_args()
    out = HERE / 'output'
    out.mkdir(exist_ok=True)
    compiler = shutil.which('clang') or shutil.which('cc')
    if compiler is None:
        raise RuntimeError('a C compiler is required')
    binary = out / 'band_moments'
    subprocess.run([compiler, '-O3', str(HERE / 'util' / 'band_moments.c'),
                    '-lm', '-o', str(binary)], check=True)
    raw = out / f'census{args.bands}.txt'
    subprocess.run([str(binary), str(args.bands), '1500', '0', str(raw)], check=True)
    kff = int((args.bands-1)/math.log2(3))
    subprocess.run([sys.executable, str(HERE / 'util' / 'census_analysis.py'),
                    str(raw), str(kff), str(out / f'census{args.bands}.json')], check=True)
    print('Exploratory floating census complete; no infinite estimate certified.')


if __name__ == '__main__':
    main()
