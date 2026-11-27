"""Produce exploratory relative-basis and carry candidates; not a proof check.

Run with --width 8, 16, 32 or 48. The output is disposable and does not
replace the exact retained certificates consumed by main.py.
"""
import argparse
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'util'))
from basis_selection import lift
from boundary_selection import analyze
from codewords import codes


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--width', type=int, choices=(8, 16, 32, 48), default=16)
    args = parser.parse_args()
    w = args.width
    result = {name: {'relative': lift(bits, w, 2*w), 'carry': analyze(bits, w, 2*w)}
              for name,bits in codes(max(640, 6*w)).items()}
    out = HERE / 'output'
    out.mkdir(exist_ok=True)
    (out / f'candidates_{w}.json').write_text(json.dumps(result, indent=2)+'\n')
    print(f'Four finite width-{w} candidate sets written; no uniform rate asserted.')


if __name__ == '__main__':
    main()
