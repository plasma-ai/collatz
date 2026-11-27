"""Constructive close pairs for every no-AA word through length ten and the exact retained sources at characteristic lengths 12,41,53,306,665."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] /
    'L9541_exact_guarded_composition_certificates' / 'evidence' / 'util'))

from tools import Checker, evidence_parser
from hf_native import require, standard, trace, replay, passes, classes, least_through
from itertools import product
import json
from hf_pair import pair


def run(checker, name, function):
    try:
        function()
    except Exception as error:
        checker.check(name, False, repr(error))
    else:
        checker.check(name, True)


def pairs(limit):
    for k in range(1,limit+1):
        for letters in product('AB',repeat=k):
            word = ''.join(letters)
            if 'AA' not in word:
                row = pair(word)
                require(row['final_gap'] == 2)
    expected = json.loads((Path(__file__).parent/'assets'/'pairs.json').read_text())
    observed = [pair(standard()[n]) for n in range(2,9)]
    require(observed == expected)
    row = next(row for row in observed if row['k'] == 12)
    require((row['source'],row['other'],row['final']) == (122634,122636,120984))


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    limit = 6 if args.quick else 10
    run(checker, f'all no-AA words through {limit} and retained characteristic witnesses', lambda: pairs(limit))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
