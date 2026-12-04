"""Exact reconstruction and compressed closed controls for L10137."""
from tools import evidence_parser
import reconstruction
import fixed_floors
import minimum_phase


def main():
    evidence_parser(__doc__).parse_args()
    results=[reconstruction.run(),fixed_floors.main(),minimum_phase.main()]
    return int(any(results))


if __name__ == '__main__':
    raise SystemExit(main())
