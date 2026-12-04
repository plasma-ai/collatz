"""Author evidence for L9711--L9715 and the scoped rational limitations.

Run from the repository root with uv run --no-sync python <this path>.
The default also reconstructs bounded rational class minima by a finite graph
and a finite unit-transfer census using SymPy (minutes, under 1 GiB).
--quick omits only these graph enumerations and the unit-transfer census;
all constructor and compressed-witness checks remain, normally under a minute.
No cached success records are read and no files are written.
All checks remain active under python -O. Unbounded parameters are justified
by the prose proofs; finite rational fixtures do not assert integer cycles.
"""

from util import (
    design_limits,
    high_resonant,
    long_runs,
    mixed,
    pairing,
    pairing_gate,
    polynomial,
    resonance,
    scope,
    short_states,
    sparse,
    sparse_witness,
)
from util.checks import CHECK

from tools import evidence_parser


def main():
    parser = evidence_parser(__doc__)
    args = parser.parse_args()
    for module in (
        sparse,
        sparse_witness,
        resonance,
        pairing,
        pairing_gate,
        long_runs,
        mixed,
        high_resonant,
        polynomial,
        scope,
        design_limits,
        short_states,
    ):
        module.run()
        print(f'{module.__name__}: verified')
    if not args.quick:
        from util import near_mechanical, roots

        roots.main()
        scope.root_extensions()
        near_mechanical.run()
        print('bounded rational minima: verified')
    return CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
