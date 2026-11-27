"""Replay exact composition counts and finite entropy diagnostics.

From the repository root:
uv run --no-sync python wiki/research/models_computation/tao_power_rate/evidence/entropy/main.py

Full coverage: every positive composition count at 1<=n<=14 and n<=h<=80;
independent word enumeration at n<=4,h<=12; seven tilted mixtures;
posterior variance at n=6,9,12 with m=2,3,4 and head heights <=30;
packet projections at k=6,8,10,12 in three stated bands; artificial Haar
packets at k=64,128,256 with m=1,2,4. Exact split and nonmonotone-height
witnesses are included. NumPy is the only nonstandard numerical dependency.
Expected runtime under one minute on one thread; peak memory below 6 GiB.
--quick keeps composition n<=8,h<=40, posterior n=6, projections k=6,8,
and packets k=64,m=1,2.

Counts, residue maps and the split witness are exact. Entropies, energies,
Fourier sums and Gram solves are float64 diagnostics, not interval proofs.
The height and letter truncation tails are stated on the evidence page.
No positive asymptotic rate or universal spectral gap is certified.
Failure paths remain active under python -O. Disposable output is written
under this evidence directory's ignored output/ folder.
"""

from __future__ import annotations

import json
import math
from pathlib import Path

from util import composition, packet, posterior, projection

from tools import Checker, evidence_parser


def main() -> int:
    """Run the declared full or reduced mathematical domains."""
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    levels, cap = (8, 40) if args.quick else (14, 80)
    fibers = composition.compute(levels, cap)
    checker.check(
        "exact composition domains, binomial totals and direct enumeration",
        [row["n"] for row in fibers] == list(range(1, levels + 1))
        and sum(len(row["profiles"]) for row in fibers)
        == levels * (cap + 1) - levels * (levels + 1) // 2,
    )
    two = {row["h"]: row["digit_kl"] for row in fibers[1]["profiles"]}
    checker.check(
        "height monotonicity counterexample",
        abs(two[7]) < 1e-14 and abs(two[8] - 2 * math.log(9 / 8) / 7) < 1e-14,
    )
    nmax = 8 if args.quick else 12
    laws = posterior.make_laws(nmax)
    metrics = []
    for n, law in enumerate(laws[1:], 1):
        _, _, kl, osc, energy = posterior.digit(law)
        metrics.append({"n": n, "digit_kl": kl, "oscillation": osc, "energy": energy})
    checker.check(
        "ternary KL and normalized energy bounds on the actual finite laws",
        all(
            row["energy"] / 3 <= row["digit_kl"] + 1e-12
            and row["digit_kl"] <= 2 * row["energy"] + 1e-12
            for row in metrics
        ),
    )
    mixtures = [
        posterior.mixture(m, n, laws, full_context_pairs=(n == 12))
        for n in ((6,) if args.quick else (6, 9, 12))
        for m in (2, 3, 4)
    ]
    checker.check(
        "posterior pair variance and complete retained head domains",
        all(
            row["words"] == math.comb(30, row["m"])
            and row["retained_pair_variance"] >= -1e-10
            and -1e-9
            <= row["actual_variance"] - row["retained_pair_variance"]
            <= 4 * row["omitted_head_mass"] + 1e-9
            for row in mixtures
        ),
    )
    projections = []
    for k in (6, 8) if args.quick else (6, 8, 10, 12):
        bands = {
            "low": range(k // 4, k // 2),
            "peak": range(k, math.floor(1.4 * k) + 1),
            "broad": range(2 * k + 1),
        }
        projections.append(
            {
                "k": k,
                "bands": {
                    key: projection.projection(laws[k], list(band))
                    for key, band in bands.items()
                },
            }
        )
    checker.check(
        "actual-field Gram solves and projection energy bounds",
        all(
            band["solve_residual"] < 1e-10
            and -1e-10
            <= band["coherent_packet_fraction"]
            <= band["dyadic_span_fraction"] + 1e-9
            <= 1 + 1e-8
            for row in projections
            for band in row["bands"].values()
        ),
    )
    packets = [
        packet.packet(m, k)
        for m in ((1, 2) if args.quick else (1, 2, 4))
        for k in ((64,) if args.quick else (64, 128, 256))
    ]
    checker.check(
        "finite positive packets have the stated head mass and energy range",
        all(
            abs(row["retained_head_mass"] + row["omitted_head_probability"] - 1) < 1e-12
            and 0 <= row["energy_output_over_input"] <= 1 + 1e-12
            for row in packets
        ),
    )
    n = 6
    h = 2 * 3 ** (n - 2) + 2
    difference = 2 ** (h - 1) - 2
    reduced, valuation = difference, 0
    while reduced % 3 == 0:
        reduced //= 3
        valuation += 1
    checker.check("exact equal-multiplier split witness", valuation == n - 1)
    output = Path(__file__).resolve().parent / "output"
    output.mkdir(exist_ok=True)
    (output / "diagnostics.json").write_text(
        json.dumps(
            {
                "scope": "finite exact counts and floating diagnostics",
                "composition_fibers": fibers,
                "actual_metrics": metrics,
                "posterior_mixtures": mixtures,
                "actual_projections": projections,
                "positive_packets": packets,
                "split_witness": {
                    "n": n,
                    "words": [[1, h - 1], [h - 1, 1]],
                    "v3": valuation,
                },
            },
            indent=2,
        )
        + "\n"
    )
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
