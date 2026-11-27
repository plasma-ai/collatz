"""Exact author evidence for L8242--L8249.

Run from the repository root:
uv run --no-sync python wiki/research/models_computation/relational_induction/paired_refill/evidence/main.py

The retained words are checked by rational affine composition, reconstructed
native binary guards, original integer price inequalities, and literal CRT
calibrations. The bounded one-even-block exclusion checks all 2048 even lengths
through 4096. The long inverse clause uses 273 exact ternary lifting steps;
its enormous final word is certified symbolically in the proof, not replayed.
Only standard Python exact integers and fractions plus the repository Checker
are used. Expected runtime: a few seconds on one CPU. --quick runs the same
coverage. No run proves complete exit coverage, the Collatz conjecture, or an
independent verification tier. There are no generated output dependencies.
"""

import json
from pathlib import Path

from tools import evidence_parser
from util import bank, exits, paired
from util.common import CHECK


def main():
    evidence_parser(__doc__).parse_args()
    data = json.loads((Path(__file__).parent / 'assets' / 'words.json').read_text())
    paired.run(data)
    paired.early(data)
    bank.run(data)
    exits.separation(data)
    exits.detours(data)
    exits.ranks_and_controls()
    return CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
