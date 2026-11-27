"""A primitive rational family defeats an ordinary-blind core-cover supplier.

The large word is given by exact mechanical prefixes and repetition, not
materialized. Its numerator is nonzero modulo 5 while its denominator is zero
modulo 5. It is NOT an ordinary cycle. All geometric heights and one-run real
floors hold, including a minimum above the published verified range.
"""

from evidence_support import OUT, ASSETS, require
from fractions import Fraction as F
from pathlib import Path
import json
import math
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import first_tests as ft


def mechanical_sum_mod5(A, K):
    total = 0
    table = []
    for r in range(4):
        n = max(0, (K - 1 - r) // 4 + 1)
        counts = []
        for t in range(4):
            count = (ft.floor_sum(n, 4 * K, 4 * A, A * r + (4 - t) * K)
                     - ft.floor_sum(n, 4 * K, 4 * A, A * r + (3 - t) * K))
            require((count >= 0), 'exact obligation at line 28')
            counts.append(count)
            total += count * pow(3, (K - 1 - r) % 4, 5) * pow(2, t, 5)
        require((sum(counts) == n), 'exact obligation at line 31')
        table.append(counts)
    return total % 5, table


def phase(A, K, residue):
    d = (pow(2, A, 5) - pow(3, K, 5)) % 5
    for j in range(32):
        before = (A * j) // K - (A * (j - 1)) // K
        if before == 2 and residue:
            return j, residue
        a = (A * (j + 1)) // K - (A * j) // K
        residue = (3 * residue + d) * pow(pow(2, a, 5), -1, 5) % 5
    raise AssertionError("No selected phase among the explicitly tested 32 phases")


for A, K in ((13, 8), (27, 17), (1585, 1000)):
    w = [(A * (j + 1)) // K - (A * j) // K for j in range(K)]
    residue, table = mechanical_sum_mod5(A, K)
    require((residue == ft.sum_word(w, 5)), 'exact obligation at line 50')

# A finite literal replay of all family identities, including prime mismatch.
A0, K0 = 1585, 1000
w0 = [(A0 * (j + 1)) // K0 - (A0 * j) // K0 for j in range(K0)]
j0, residue0 = phase(A0, K0, mechanical_sum_mod5(A0, K0)[0])
w0 = w0[j0:] + w0[:j0]
D0, labels0 = ft.old.source(w0)
require((w0[-1] == 2 and all(w0[i] != 1 or w0[(i + 1) % K0] != 1 for i in range(K0))), 'exact obligation at line 58')
lam0 = F(3 ** K0, 2 ** A0)
N0 = 31
require((lam0 ** N0 < F(1, 2) and N0 % 4 == 3), 'exact obligation at line 61')
w = w0 * N0
w[-1] += 1
D, labels = ft.old.source(w)
root = F(labels[0], D)
base_root = F(labels0[0], D0)
require((root == (1 - lam0 ** N0) * base_root / (2 - lam0 ** N0)), 'exact obligation at line 67')
require((F(min(labels), D) >= F(min(labels0), 3 * D0) > 33), 'exact obligation at line 68')
require((F(max(labels), D) <= F(max(labels0), D0)), 'exact obligation at line 69')
require((D % 5 == 0 and labels[0] % 5 == (-3 * residue0) % 5 != 0), 'exact obligation at line 70')
require((w.count(3) == 1), 'exact obligation at line 71')
finite = {"A_base": A0, "K_base": K0, "rotation": j0, "repetitions": N0,
          "A_word": sum(w), "K_word": len(w), "D_mod5": D % 5,
          "S_mod5": labels[0] % 5, "minimum_above_33": True,
          "base_S_mod5": residue0}

# Large exact symbolic base. This total pair is a finite numerical input,
# not an imported asymptotic logarithm or current verification statement.
A = 325919355854421968365
K = 205632218873398596256
log_data = json.loads((OUT / "macro_first_test.json").read_text())
p = int(log_data["log2_3_outward_numerator"])
Q = 2 ** log_data["denominator_power"]
glo, ghi = F(A) - K * F(p + 1, Q), F(A) - K * F(p, Q)
require((0 < glo < ghi < 1 and 3 * K < 2 * A < 4 * K), 'exact obligation at line 85')
require((A % 4 == 1 and K % 4 == 0), 'exact obligation at line 86')
u, v = F(K, 18) / ghi, 2 * K / glo
X = 2 ** 71
require((u > X and v < 2 ** 1000), 'exact obligation at line 89')
require((3 * v < 2 ** 18433), 'exact obligation at line 90')  # H(K_word) is larger still.
F0 = F(43289, 1909)
Fbar = F0 + 1
c = (u - F0) / (v - F0)
require((0 < c < 1), 'exact obligation at line 94')
T = math.ceil(4 / (c * glo))
require((2 / (1 + T * glo / 2) < c), 'exact obligation at line 96')
B = T * K - 1
CB = 1 + 40 * B
threshold = max(2 / glo, CB * (X + 1) / (Fbar * K))
N = math.floor(threshold) + 1
N += (3 - N) % 4
require((N > threshold and N % 4 == 3), 'exact obligation at line 102')
require((K * N * Fbar > CB * (X + 1)), 'exact obligation at line 103')
residue, counts = mechanical_sum_mod5(A, K)
j, residue = phase(A, K, residue)
require((pow(2, (A * N + 1) % 4, 5) == pow(3, (K * N) % 4, 5)), 'exact obligation at line 106')
new_residue = (-3 * residue) % 5
require((new_residue), 'exact obligation at line 108')
out = {
    "finite_literal_check": finite,
    "symbolic_word": {
        "A_base": str(A), "K_base": str(K), "rotation": j,
        "exponents": "floor(A*(i+1)/K)-floor(A*i/K), cyclically rotated by rotation",
        "repetitions": str(N), "modification": "increase the unique final exponent from 2 to 3",
        "gap_lower": str(glo), "gap_upper": str(ghi),
        "all_labels_lower": str(u), "all_labels_upper": str(v),
        "min_exceeds_published_range": True, "numerical_H_condition_holds": True,
        "base_sum_mod5": residue, "closed_D_mod5": 0, "closed_S_mod5": new_residue,
        "eligible_core_length_upper": str(B), "K_per_run_upper": str(CB),
        "every_core_parse_run_lower": str(F(K * N, CB)),
        "every_macro_height_envelope_exceeds_X": True,
        "mechanical_mod5_count_table": [[str(x) for x in row] for row in counts],
    },
    "scope": "rational positive unit source; not ordinary, because 5 divides D and does not divide S",
}
(OUT / "shadow_cover_barrier.json").write_text(json.dumps(out, indent=2) + "\n")
print("PASS finite repetition", finite, flush=True)
print("PASS symbolic high-minimum rational counterfamily: rotation", j,
      "D mod 5 = 0, S mod 5 =", new_residue,
      "; all core parses fail the displayed height envelope", flush=True)
