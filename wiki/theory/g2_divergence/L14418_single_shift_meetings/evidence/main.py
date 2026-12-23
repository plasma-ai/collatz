"""Check the finite cutoff for single-shift meetings.

From the repository root run
uv run --no-sync python wiki/theory/g2_divergence/L14418_single_shift_meetings/evidence/main.py
Allow a few seconds in the repository environment. Both modes use exact
integers and the shared shortcut map. They check entry into the pair
by step 128 on starts 1 through 172. No data files are needed. This
does not test the projection, the equivalences or the sampling law.
"""

from __future__ import annotations

from tools import Checker, evidence_parser, t_step


def main() -> int:
    """Check the projected range and every image at the cutoff."""
    evidence_parser('Check entry through 172 at shortcut date 128.').parse_args()
    checker = Checker()
    checker.check('Upper limit at allowance ten', 172 * 2**10 < 3**11 < 173 * 2**10)
    images = []
    for start in range(1, 173):
        x = start
        for _ in range(128):
            x = t_step(x)
        images.append(x)
    checker.check(
        'Images of all starts through 172 lie in the pair',
        len(images) == 172 and set(images) == {1, 2},
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
