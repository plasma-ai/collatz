"""Exact finite evidence for native overlap filters.

Checks all retained families and modular minors, ordinary integer guards,
affine-root fixtures, source placements, repetition comparisons, U/V lattice,
binary Hankel determinant and controls. Uses Fraction, python-flint, SymPy
and tools.Checker. Default is the full set; no search or output writes.
Expected runtime: under a minute, single thread, below 4 GiB. Finite evidence
proves neither the universal supplier nor E9 or Collatz boundedness.
"""

from fractions import Fraction as F
from pathlib import Path
import json

from tools import Checker, evidence_parser
from util import core, families, pairs

BASE = Path(__file__).parent / 'assets'


def calibration():
    for name in ('uv_compare.json', 'uv_compare_varied.json'):
        data = json.loads((BASE / name).read_text())
        word = list(map(int, data['word']))
        original = data['original']
        states = core.path(original, word)
        core.need(len(word) == 122, 'complete comparison prefix')
        prices = []
        for row in data['records']:
            if row['pair_found']:
                core.need(
                    word[: len(row['word'])] == list(map(int, row['word'])),
                    'same prefix',
                )
                prices.append(pairs.check_pair(row, states, 0))
        best = F(-1)
        window = None
        for u in range(len(word)):
            for v in range(u + 1, len(word)):
                length = 0
                while v + length < len(word) and word[u + length] == word[v + length]:
                    length += 1
                if length:
                    bill = F(8**length - 2) / (core.R**v - core.R**u) - 1
                    if bill > best:
                        best = bill
                        window = [u, v, length]
        core.need(
            best == F(data['raw_repetition_bound']), 'complete repetition maximum'
        )
        core.need(window == data['raw_repetition_window'], 'exact maximizing window')
        core.need(
            max(prices, default=F(-1)) == F(data['paired_best']),
            'fixed-source paired maximum',
        )
        core.need(best < original, 'ordinary source price')
        if name == 'uv_compare_varied.json':
            core.need(
                pairs.exact_log_floor(best) == 109, 'ordinary repetition comparison'
            )
            core.need(
                pairs.exact_log_floor(max(prices)) == 164, 'strict paired comparison'
            )
    triples = json.loads((BASE / 'three_filters.json').read_text())
    core.need(len(triples) == 9, 'nine triples')
    for label in ('random', 'UV'):
        rows = [r for r in triples if r['label'].startswith(label)]
        core.need(len({r['original'] for r in rows}) == 1, 'unchanged triple source')
        longest = max(rows, key=lambda r: len(r['word']))
        core.need(
            all(longest['word'].startswith(r['word']) for r in rows), 'nested prefixes'
        )
    uv_rows = [r for r in triples if r['label'] == 'UV']
    blocks = ([0, 0, 1, 1] * 3, [0, 0, 1, 0, 1, 1] * 2)
    uv_word = sum(
        (blocks[int(b)] for b in '01001110110001011010010110101100101010'), []
    )
    core.path(uv_rows[0]['original'], uv_word)
    core.need(
        all(uv_word[: len(r['word'])] == list(map(int, r['word'])) for r in uv_rows),
        'one complete U/V source word',
    )
    root = json.loads((BASE / 'common_root_witness.json').read_text())
    core.need(
        root['g'] == 434769975929407 and root['m'] == 6, 'named common-root source'
    )
    core.need(
        root['word'] == list(map(int, '11010011111011011100100')),
        'named common-root word',
    )


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    check = Checker()
    for name, fn in [
        ('native pairs, placements and controls', pairs.main),
        ('overlap families, roots and minors', families.main),
        ('same-source repetition and triple coverage', calibration),
    ]:
        try:
            fn()
        except Exception as exc:
            check.check(name, False, str(exc))
        else:
            check.check(name, True)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
