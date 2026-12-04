"""Retained literal one-drop inputs and the common exact canonical arithmetic."""
import json
from pathlib import Path
import sys

import gmpy2 as g
from gmpy2 import mpz
from obligations import require

EVIDENCE = Path(__file__).resolve().parents[1]
PS_EVIDENCE = EVIDENCE.parents[1] / 'evidence'
sys.path.insert(0, str(PS_EVIDENCE / 'util'))
from forms import canonical, strip, val, log2
from structural import literal


def uod_word(seed, K=15601, E=24727):
    data = json.loads((EVIDENCE / 'assets' / f'word_{seed}.json').read_text())
    require((data['K'], data['E']) == (K, E), 'retained period and exponent sum')
    word = []
    for place in data['block_positions']:
        require(place in range(4), 'literal climb-block position')
        block = [1, 1, 1, 1]
        block[place] = 3
        word.extend(block)
    word.extend(data['terminal'])
    require(len(word) == K and sum(word) == E, 'literal word length and sum')
    return word, len(data['block_positions']), data['terminal'][-1]
