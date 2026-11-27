"""Discover further constant-target polynomial sections.

Writes candidates to ignored output only. The main evidence checker validates
retained assets independently by exact coefficient expansion.
"""
import json
from pathlib import Path
import sys
from tools import evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'util'))
from polynomial_sections import section


def main():
    parser = evidence_parser(__doc__, quick=False)
    parser.add_argument('--max-level', type=int, default=10)
    args = parser.parse_args()
    if args.max_level < 3:
        parser.error('--max-level must be at least 3')
    rows = []
    for r in range(3, args.max_level+1):
        p = 4**r
        for target in ([9*p, 0], [9*(-pow(9, -1, p) % p), 2]):
            rows.append(section(r, target))
    output = HERE / 'output'
    output.mkdir(exist_ok=True)
    destination = output / 'candidate_sections.json'
    destination.write_text(json.dumps({'sections': rows}, indent=2, default=int)+'\n')
    print(f'Wrote {len(rows)} candidate polynomial sections to {destination}')


if __name__ == '__main__':
    main()
