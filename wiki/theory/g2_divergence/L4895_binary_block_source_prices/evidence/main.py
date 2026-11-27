"""Enumerate all binary block cylinders through fourteen levels and replay each minimum."""
import json
from pathlib import Path
from tools import Checker, evidence_parser
from util.cylinders import ge_bin

def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    try:
        expected = json.loads((Path(__file__).parent / 'assets/ge_bin.json').read_text())
        checker.check('all cylinders and minimizing sources through fourteen blocks', ge_bin() == expected)
    except Exception as error:
        checker.check('all cylinders and minimizing sources through fourteen blocks', False, str(error))
    return checker.finish()

if __name__ == '__main__':
    raise SystemExit(main())
