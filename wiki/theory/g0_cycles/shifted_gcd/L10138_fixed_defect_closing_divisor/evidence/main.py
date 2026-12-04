"""Full fixed-defect identities and five fixed-word tests for L10138."""
from tools import evidence_parser
import commutator
import coverage


def main():
    evidence_parser(__doc__).parse_args()
    results=[commutator.run(),coverage.main()]
    return int(any(results))


if __name__ == '__main__':
    raise SystemExit(main())
