"""Recompute finite negative-band preparations, complete ordinary futures and carry controls."""
import json
from pathlib import Path
from tools import Checker, evidence_parser
from util import preparations, verification

def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    assets = Path(__file__).parent / 'assets'
    def compare(label, observed, filenames):
        expected = [json.loads((assets / name).read_text()) for name in filenames]
        if len(filenames) == 1:
            expected = expected[0]
        checker.check(label, json.loads(json.dumps(observed)) == expected)
    try:
        compare('complete finite preparation searches', preparations.run(),
                ['one_sign_search.json', 'one_sign_repair.json'])
    except Exception as error:
        checker.check('complete finite preparation searches', False, str(error))
    try:
        ordinary = verification.ordinary_extension()
        compare('one ordinary source and all original lifts', ordinary, ['one_sign_ordinary.json'])
        compare('actual fixed-source continuation', verification.actual_continuation(ordinary),
                ['one_sign_actual_continuation.json'])
        compare('run ledger, exact products and native controls', verification.run(ordinary),
                ['attack_checks.json'])
    except Exception as error:
        checker.check('ordinary replay and carry controls', False, str(error))
    return checker.finish()

if __name__ == '__main__':
    raise SystemExit(main())
