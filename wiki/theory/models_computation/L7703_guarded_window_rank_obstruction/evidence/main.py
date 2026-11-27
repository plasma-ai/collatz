"""Check the four exact guarded-window cores and both dynamic witnesses."""

from pathlib import Path
import sys

from tools import Checker, evidence_parser


def main():
    evidence_parser(__doc__).parse_args()
    root = next(
        p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').is_file()
    )
    evidence = (
        root / 'wiki/research/models_computation/automatic_order_compatibility/evidence'
    )
    sys.path.insert(0, str(evidence))
    from util.certificates import verify

    checker = Checker()
    for k, initial, core in (
        (2, 55, 54),
        (3, 239, 237),
        (4, 991, 988),
        (5, 4031, 4017),
    ):
        try:
            record = verify(evidence / 'assets' / f'rank_guarded_{k}_peel.json')
            ids = {term['rule_id'] for term in record['certificate']['terms']}
            good = (
                record['label'] == f'rank_guarded_{k}_peel'
                and record['initial_rows'] == initial
                and record['remaining_rows'] == core
                and {9, 10} <= ids
            )
        except (ValueError, OSError, KeyError, TypeError) as error:
            checker.check(
                f'width {k}: exact core and both dynamic kinds', False, str(error)
            )
        else:
            checker.check(f'width {k}: exact core and both dynamic kinds', good)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
