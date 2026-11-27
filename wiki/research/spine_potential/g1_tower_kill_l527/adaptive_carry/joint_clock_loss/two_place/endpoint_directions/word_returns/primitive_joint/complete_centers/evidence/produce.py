"""Explore bounded generalized paths with an exact original-source envelope.

This optional beam search is not part of the claimed finite center minima.
Its finite failure does not exclude an infinite path or establish actual-word
realizability. Proposed paths are written only to ignored output/.
"""
import sys
from pathlib import Path
from tools import evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent.parent / 'packet_trees/evidence/util'))
sys.path.insert(0, str(HERE / 'util'))
from paths import OUT
from series_controls import chain_search

if __name__ == '__main__':
    evidence_parser(__doc__, quick=False).parse_args()
    sys.set_int_max_str_digits(1000000)
    OUT.mkdir(exist_ok=True)
    chain_search()
