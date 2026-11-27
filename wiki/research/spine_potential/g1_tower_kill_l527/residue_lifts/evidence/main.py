"""Exact author checks for residue lifts and their tested repairs.

Checks one-bank lift identities on seeds 7 and 27 and formal words; the
3x-1 and 5x+1 cycle controls including the latter state congruence; all proper
subsets of three eleven-term packet rows; exact grouping optimization;
terminating pd/D3 windows; positional toll sharpness examples; four-phase
Thue-Morse identities; shifted theta recursion; operator products; and
primitive-height comparisons. Integer and Fraction arithmetic carries every
check. Floating logarithms occur only in diagnostic output. The universal
claims rest on the written proofs, not these finite tests.

No network or external inputs. Full coverage is the default and only mode;
typical runtime is under a minute. From the repository root run:
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/residue_lifts/evidence/main.py
"""

import json
from pathlib import Path

from tools import evidence_parser
from util import core, packets, theta, windows


def main():
    parser = evidence_parser(__doc__, quick=False)
    parser.add_argument('--outdir', type=Path, default=Path(__file__).parent/'output')
    args = parser.parse_args()
    result = dict(lifts=core.lift_checks(), packets=packets.run(),
                  windows=windows.run(), theta=theta.run())
    args.outdir.mkdir(parents=True, exist_ok=True)
    (args.outdir/'diagnostics.json').write_text(json.dumps(result,indent=2)+'\n')
    return core.checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
