"""Exact positive-cone and bounded odd-index tests; all modes retain controls."""
from tools import evidence_parser
from util.common import CHECKER
from util import cone, unions

def main():
    evidence_parser(__doc__, quick=False).parse_args()
    cone.run()
    unions.run()
    return CHECKER.finish()

if __name__ == '__main__':
    raise SystemExit(main())
