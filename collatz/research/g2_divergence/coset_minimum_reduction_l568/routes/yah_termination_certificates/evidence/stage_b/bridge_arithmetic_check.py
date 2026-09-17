#!/usr/bin/env python3
"""Exact sign check for p* - 1419/2000; no floating point in verdict."""
import json
from pathlib import Path

# (2-mu)/(mu-1) > 1419/2000 iff mu < 5419/3419,
# for mu=log_2(3), iff 3^3419 < 2^5419.
lhs = pow(3, 3419)
rhs = 1 << 5419
assert lhs < rhs
# Neighboring rational comparison gives an exact, reproducible sign certificate.
out = {
    "comparison": "3^3419 < 2^5419",
    "lhs_bits": lhs.bit_length(),
    "rhs_bits": rhs.bit_length(),
    "positive_difference": str(rhs - lhs),
    "equivalent_conclusion": "(2-log2(3))/(log2(3)-1) > 1419/2000",
    "quota_identity": "581*k2-1419*(n-k2)=2000*k2-1419*n",
    "verdict": "STRICT-QUOTA-GAP-CERTIFIED",
}
target = Path(__file__).with_name("output") / "bridge_arithmetic_verdict.json"
target.parent.mkdir(parents=True, exist_ok=True)
target.write_text(
    json.dumps(out, indent=2, sort_keys=True) + "\n"
)
print(json.dumps(out, sort_keys=True))
