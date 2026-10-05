#!/usr/bin/env python3
"""Evidence for L170 (size-forced concentration).

What this checks
----------------
1. Pointwise (a) + the demo certificate, fresh: the 41-odd-step
   Syracuse orbit of 27 at j = 12 -- every record equals its
   integer 3 n_k + 1 (peak odd value 3077, 9232 < 3^12),
   confinement mass exactly 1, and the exact empirical TV to
   Haar-on-coset obeys BOTH the recorded display bound
   TV >= 1 - 42/3^11 (support <= #samples) and the claim's (b)
   bound TV >= 1 - (B+1)/3^11 at B = 3077.
2. Window concentration (b) on a fresh 5x+1 window: first 30
   odd-step indices of the orbit of 7, B = the window max, j
   minimal with 5^j > 5B + 1; support inside
   {5n + 1 : n odd, n <= B}, support size <= ceil(B/2), and the
   exact TV lower bound 1 - (B+1)/5^{j-1}.
3. Wedge corollary (c) arithmetic on a real orbit: 5x+1 orbit of
   9, K = [0, k_max] (k_max = 100 quick / 200 full), exponent
   sigma = 2/5. The minimal integer C with n_k^5 <= C^5 2^{2k} on
   K is computed exactly; the threshold depth j (minimal with
   5^{5j} >= (10 C)^5 2^{2 k_max}, the exact form of
   j >= (sigma k_max + log2(2qC))/log2 5) then gives
   5^j > 5 n_k + 1 for EVERY k in K -- the corollary's
   implication verified end to end in exact integers.
4. Displayed constants by integer power comparison: the wedge
   slope theta* = 1 - log_5 4 lies in (138646/10^6, 138648/10^6)
   (display 0.138647) and the drift sigma = log2 5 - 2 lies in
   (321928/10^6, 321929/10^6) (display 0.321928). Quick mode
   certifies 4 decimal places (10^4 scale), full mode 6 (10^6
   scale).

Exact integer/Fraction arithmetic in every verdict path; no
floats. Deterministic. Exit 0 = green.

Runtime: ~0.05 s (--quick), ~0.6 s (full; the cost is the
10^6-scale power comparisons 5^861354 and 5^10^6).
"""

import sys
from fractions import Fraction

from tools import Checker, evidence_parser

arguments = evidence_parser(
    "Verify L170: pointwise record = integer, window concentration "
    "with the exact TV floor, the wedge threshold arithmetic, and "
    "the displayed theta*/sigma brackets."
).parse_args()
checker = Checker()


def orbit(q, d, n0, steps):
    """Odd points of the odd-step map from odd n0 (steps letters)."""
    points = [n0]
    n = n0
    for _ in range(steps):
        value = q * n + d
        n = value >> ((value & -value).bit_length() - 1)
        points.append(n)
        if n == 1 and d == 1 and q == 3:
            break
    return points


def empirical_tv_to_haar(values, coset_size, modulus):
    """Exact TV between the empirical law of `values` (as residues
    mod `modulus` on a coset of `coset_size` atoms) and Haar."""
    counts = {}
    for v in values:
        counts[v % modulus] = counts.get(v % modulus, 0) + 1
    total = len(values)
    haar = Fraction(1, coset_size)
    spread = sum(abs(Fraction(c, total) - haar) for c in counts.values())
    spread += (coset_size - len(counts)) * haar
    return spread / 2


# --- 1. pointwise (a) + demo certificate --------------------------
points27 = orbit(3, 1, 27, 10**6)
window27 = points27  # all 42 odd points, the final 1 included
j12 = 3**12
pointwise_ok = all(0 < 3 * n + 1 < j12 for n in window27)
records27 = [(3 * n + 1) % j12 for n in window27]
pointwise_ok = pointwise_ok and all(
    r == 3 * n + 1 for r, n in zip(records27, window27)
)
checker.check(
    "orbit of 27 at j = 12: 42 window indices, peak 3077, every "
    "record equals its integer (confinement mass 1)",
    len(window27) == 42 and max(window27) == 3077 and pointwise_ok,
)
tv27 = empirical_tv_to_haar(records27, 3**11, j12)
checker.check(
    "demo TV floor: exact TV >= 1 - 42/3^11 and >= 1 - (B+1)/3^11",
    tv27 >= 1 - Fraction(42, 3**11)
    and tv27 >= 1 - Fraction(3077 + 1, 3**11),
)

# --- 2. window concentration (b), fresh 5x+1 window ---------------
points7 = orbit(5, 1, 7, 29)
B = max(points7)
j = 1
while 5**j <= 5 * B + 1:
    j += 1
modulus = 5**j
records7 = [(5 * n + 1) % modulus for n in points7]
support = set(records7)
allowed = {5 * n + 1 for n in range(1, B + 1, 2)}
tv7 = empirical_tv_to_haar(records7, 5 ** (j - 1), modulus)
checker.check(
    "fresh 5x+1 window: support inside {5n+1 : n odd <= B}, size "
    "<= ceil(B/2), TV >= 1 - (B+1)/5^(j-1)",
    support <= allowed
    and len(support) <= (B + 1) // 2
    and tv7 >= 1 - Fraction(B + 1, 5 ** (j - 1)),
)

# --- 3. wedge corollary (c) threshold arithmetic ------------------
k_max = 100 if arguments.quick else 200
points9 = orbit(5, 1, 9, k_max)
# Minimal integer C with n_k <= C 2^{(2/5) k}, i.e. n_k^5 <= C^5 2^{2k}.
C = 1
for k, n in enumerate(points9):
    while n**5 > C**5 << (2 * k):
        C += 1
# Threshold depth: minimal j with 5^{5j} >= (10 C)^5 2^{2 k_max}
# (the exact-integer form of j >= (sigma k_max + log2(2qC))/log2 5
# at q = 5, sigma = 2/5).
target = (10 * C) ** 5 << (2 * k_max)
j_wedge = 1
while 5 ** (5 * j_wedge) < target:
    j_wedge += 1
checker.check(
    "wedge threshold: 5^j > 5 n_k + 1 for every k in the window",
    all(5**j_wedge > 5 * n + 1 for n in points9),
)

# --- 4. displayed constants by integer power comparison -----------
scale = 10**4 if arguments.quick else 10**6
# theta* = 1 - log_5 4: bracket log_5 4 in (lo, hi)/scale.
theta_lo = 8613 if arguments.quick else 861352
theta_hi = 8614 if arguments.quick else 861354
four = 1 << (2 * scale)  # 4^scale
checker.check(
    "theta* = 1 - log_5 4 bracketed at the displayed precision",
    5**theta_lo < four < 5**theta_hi,
)
# sigma = log2 5 - 2: bracket log2 5 in (lo, hi)/scale.
sigma_lo = 23219 if arguments.quick else 2321928
sigma_hi = 23220 if arguments.quick else 2321929
five = 5**scale
checker.check(
    "sigma = log2 5 - 2 bracketed at the displayed precision",
    (1 << sigma_lo) < five < (1 << sigma_hi),
)

sys.exit(checker.finish())
