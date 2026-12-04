"""Exact author evidence for L9707--L9710 and scoped failed repairs.

From the repository root: uv run --no-sync python <this path>.
Default and --quick perform the same checks; expected runtime under a minute.
Dependencies are the standard library and the repository tools harness.
All checks remain active under python -O. No cached output is read.
The prose supplies the reductions for unbounded parameters and integrality;
rational and finite ordinary path fixtures are not ordinary closed cycles.
"""

from tools import evidence_parser
from util import anchors, grouped, limitations, transients
from util.checks import CHECK


def main():
    evidence_parser(__doc__).parse_args()
    for module in (grouped, transients, anchors, limitations):
        module.run()
        print(f'{module.__name__}: verified')
    return CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
