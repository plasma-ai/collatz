"""Check cyclic trace identities at T=63,255; no truncated-contact partner.

Exact integers, with the retained short-space finite-field source constructor.
Both the default and --quick check every cyclic shift, the complete one-flip
correction, and two prescribed zero-sum vectors. Runtime is a few seconds.
Run this file with uv run --no-sync python -O from the repository root;
the adjacent index gives the complete command and domain.
"""

import importlib.util
from pathlib import Path

from tools import Checker, evidence_parser


def main():
    args = evidence_parser(__doc__).parse_args()
    if args.quick:
        print('--quick retains both periods, every shift and both vectors.')
    path = Path(__file__).resolve().parents[3] / 'evidence/main.py'
    spec = importlib.util.spec_from_file_location('trace_source', path)
    if spec is None or spec.loader is None:
        raise ImportError('retained trace source constructor is unavailable')
    source = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(source)
    checker = Checker(quiet=True)
    for k in (3, 4):
        s = list(source.signs(2*k, flip=False))
        epsilon = list(source.signs(2*k, flip=True))
        period = len(s)
        center = (period - 1) // 2
        checker.check('unflipped trace has sum minus one', sum(s) == -1)
        for shift in range(period):
            ordinary = sum(s[i]*s[(i+shift) % period] for i in range(period))
            flipped = sum(epsilon[i]*epsilon[(i+shift) % period] for i in range(period))
            checker.check('complete unflipped cyclic correlation',
                          ordinary == (period if shift == 0 else -1))
            correction = ordinary - 2*s[center]*(
                s[(center-shift) % period] + s[(center+shift) % period]
            ) + (4 if shift == 0 else 0)
            checker.check('full one-flip cyclic correction', flipped == correction)
        for q in ([1, -1] + [0]*(period-2), [1, 0, -3, 0, 2] + [0]*(period-5)):
            image = [sum(s[(i-j) % period]*value for j, value in enumerate(q))
                     for i in range(period)]
            checker.check('zero-sum cyclic norm identity',
                          sum(q) == 0 and sum(value*value for value in image)
                          == (period+1)*sum(value*value for value in q))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
