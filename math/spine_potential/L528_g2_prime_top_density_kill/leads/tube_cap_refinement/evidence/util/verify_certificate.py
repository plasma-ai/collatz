#!/usr/bin/env python3
"""Read back and verify the exact L=155 tube certificate."""
from __future__ import annotations
import argparse
import json
from decimal import Decimal, getcontext
from pathlib import Path

p = argparse.ArgumentParser()
p.add_argument('--input', type=Path, required=True)
p.add_argument('--max-length', type=int, required=True)
p.add_argument('--max-seconds', type=float, required=True)  # uniform bounded-command contract
args = p.parse_args()
if args.max_length < 155 or args.max_seconds <= 0:
    raise SystemExit('declared bounds do not cover certificate')
data = json.loads(args.input.read_text())
cert = data['certificate']
L = cert['length']
A = cert['legal_words']
assert data['status'] == 'pass'
assert data['width'] == [101, 50]
assert data['brute_verified_through'] >= 18
assert L == 155
assert A == 20124560854871099915942051379054768249
assert A**5 < 2**(4*L)
# Exact rational-power comparison proving log_2(3)<66/41, hence
# gamma=(2-lambda)/(lambda-1)>16/25 and (4/5)/(2+gamma)<1/(33/10).
assert 3**41 < 2**66
assert 2 < 3 < 4
getcontext().prec = 60
lam = Decimal(3).ln()/Decimal(2).ln()
gamma = (Decimal(2)-lam)/(lam-Decimal(1))
anchor_rate = Decimal(A).ln()/Decimal(2).ln()/Decimal(L)
parity_rate = Decimal(4)/Decimal(5)/(Decimal(2)+gamma)
corner = (Decimal(2)+gamma)/(Decimal(4)/Decimal(5))
out = {
    'status': 'pass',
    'L': L,
    'A_L': str(A),
    'exact_A_power_inequality': f'A_L^5 < 2^{4*L}',
    'exact_lambda_bound': '3^41 < 2^66, so log2(3) < 66/41',
    'computed_log2_A_over_L': str(anchor_rate),
    'certified_anchor_entropy_upper_bound': '4/5',
    'certified_parity_entropy_upper_bound_decimal': str(parity_rate),
    'certified_corner_lower_bound_decimal': str(corner),
    'strict_corner_statement': 'corner > 3.3 (exact consequence gamma > 16/25)',
}
print(json.dumps(out, indent=2))
