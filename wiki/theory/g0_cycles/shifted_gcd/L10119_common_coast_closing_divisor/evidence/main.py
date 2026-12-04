"""Exact author checks. Run from the repository root:

uv run --no-sync python wiki/theory/g0_cycles/shifted_gcd/L10119_common_coast_closing_divisor/evidence/main.py

Full coverage is used in both modes. Standard-library arithmetic
and the repository Checker are required. No files are written.
This is author evidence, not an independent examination.
"""
from tools import Checker, evidence_parser

evidence_parser("Check L10119 exact obligations.").parse_args()
CHECKER = Checker(quiet=True)

import json
from math import log
from pathlib import Path

HERE = Path(__file__).resolve().parent
N = 11839660693375499763094865902530833059878748532867040171455559530
K = 50005*3**82+2**17*N


def require(ok, why):
    if not CHECKER.check(why, bool(ok)):
        raise ValueError(why)


require(0 < K < 2**230, 'constant bound')
require(3**266 < 2**422 and 3**267 > 2**423, 'one-block threshold')
require(8*3**266 < 7*2**422, 'one-block gap exceeds one eighth')
require(3**533 < 2**845 and 3**534 > 2**846, 'two-block threshold')
require(8*3**533 < 7*2**845, 'two-block gap exceeds one eighth')

# Independently test exact fixed-point divisibility for all positive
# one- and two-block real closing words; no arbitrary coast cutoff is used.
one = 0
two = 0
for t in range(160):
    P,Q = 3**(107+t),2**(263+t)
    C = 50005*2**(246+t)+N*3**(25+t)
    require(C % (Q-P) != 0, 'no positive ordinary one-block fixed point')
    one += 1
for s in range(320):
    for t in range(320-s):
        P,Q = 3**(107+s),2**(263+s)
        R,S = 3**(107+t),2**(263+t)
        C = 50005*2**(246+s)+N*3**(25+s)
        E = 50005*2**(246+t)+N*3**(25+t)
        D = Q*S-P*R
        require(D > 0 and (R*C+E*Q) % D != 0, 'no positive ordinary two-block cycle')
        two += 1
print('exact closures excluded:', one, 'one-block and', two, 'two-block words')

# For a positive ordinary m-block cycle, its total coast T must satisfy
# product A < 1. Let T_m be the greatest such T. The rotated closing
# divisor argument in the adjacent proof gives
# (1 - 3**(107*m+T)/2**(263*m+T))*2**263 <= K*m.
# Test its negation at the worst T_m. Floating point seeds the search only;
# exact inequalities establish every threshold and every conclusion.
estimate = (263*log(2)-107*log(3))/log(1.5)
rows = []
for m in range(1,1001):
    T = int(m*estimate)
    P,Q = 3**(107*m+T),2**(263*m+T)
    while P >= Q:
        T -= 1
        P //= 3
        Q //= 2
    while 3*P < 2*Q:
        T += 1
        P *= 3
        Q *= 2
    require(P < Q and 3*P > 2*Q, 'exact maximum contracting total coast')
    D = Q-P
    require(D*2**263 > K*m*Q, 'closing divisor obstruction')
    rows.append([m,T])
require(rows == json.loads((HERE/'assets/thresholds.json').read_text()), 'all retained exact thresholds')
print('PASS: every coast-family cycle with 1 <= block count <= 1000 is excluded')
print('No exclusion of longer words or of other return families is inferred.')

raise SystemExit(CHECKER.finish())
