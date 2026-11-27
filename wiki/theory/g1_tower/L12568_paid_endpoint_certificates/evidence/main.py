"""Exact finite paid-regeneration, affine-dual and endpoint certificates.

Run from the repository root:
uv run --no-sync python wiki/theory/g1_tower/L12568_paid_endpoint_certificates/evidence/main.py

Uses Python integers/Fraction and python-flint integer HNF. Expected runtime
under one minute. No optimizer, LLL output quality, float tolerance or private
input is trusted. Every mathematical check remains active under python -O.
The default and --quick both check the full declared finite domain. Infinite
scope comes only from the separately stated proofs, never from this replay.
"""

from flint import ctx
from util import corrections, duals, dyadic, endpoint_gain, seeds
from util.arithmetic import CHECK

from tools import evidence_parser


def main():
    evidence_parser(__doc__).parse_args()
    ctx.threads = 1
    seeds.main()
    duals.main()
    dyadic.main()
    endpoint_gain.main()
    corrections.main()
    return CHECK.finish()


if __name__ == "__main__":
    raise SystemExit(main())
