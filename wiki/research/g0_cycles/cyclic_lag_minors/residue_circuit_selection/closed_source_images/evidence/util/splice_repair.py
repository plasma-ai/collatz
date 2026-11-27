"""Exact repeated-block splice determinant and its ordinary-source condition."""

from evidence_support import OUT, ASSETS, require
import json
import math
import sys
from fractions import Fraction as F
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import first_tests as ft


def block(w, mu=3, c=1):
    return mu ** len(w), 2 ** sum(w), ft.sum_word(w, mu=mu, c=c)


def splice(V, U, N):
    u, v, S = V
    s, t, C = U
    DV, DU = v - u, t - s
    require((DV), 'exact obligation at line 21')
    require(((v ** N - u ** N) % DV == 0), 'exact obligation at line 22')
    SN = s * S * ((v ** N - u ** N) // DV) + C * v ** N
    DN = t * v ** N - s * u ** N
    R = C * DV - DU * S
    require((DV * SN == S * DN + R * v ** N), 'exact obligation at line 26')
    require((math.gcd(DN, v) == 1), 'exact obligation at line 27')
    if SN % DN == 0:
        require((R % DN == 0), 'exact obligation at line 29')
    if R and abs(DN) > abs(R):
        require((SN % DN != 0), 'exact obligation at line 31')
    return {"D": str(DN), "S": str(SN), "R": str(R),
            "integral": SN % DN == 0, "strict_splice_exclusion": bool(R and abs(DN) > abs(R))}


rows = []
for w, mu, c in [([2], 3, 1), ([1, 2], 3, -1), ([1, 1, 1, 2, 1, 1, 4], 3, -1),
                  ([1, 1, 5], 5, 1), ([1, 3, 3], 5, 1), ([1, 1, 3], 3, 5)]:
    V = block(w, mu, c)
    for N in (1, 2, 4):
        repeated = splice(V, V, N)
        require((repeated["R"] == "0" and not repeated["strict_splice_exclusion"]), 'exact obligation at line 42')
        rows.append({"kind": "unchanged repetition", "word": w, "mu": mu, "c": c, "N": N,
                     **repeated})
        repaired = splice(V, (1, 2, 0), N)
        direct = w * N
        direct[-1] += 1
        require((int(repaired["S"]) == ft.sum_word(direct, mu=mu, c=c)), 'exact obligation at line 48')
        require((int(repaired["D"]) == 2 ** sum(direct) - mu ** len(direct)), 'exact obligation at line 49')
        require((int(repaired["R"]) == -V[2]), 'exact obligation at line 50')
        rows.append({"kind": "one extra terminal halving", "word": w, "mu": mu, "c": c,
                     "N": N, **repaired})

from interval_covers import native_controls
from parity_basis import from_bits

native_rows = []
source_data = json.loads(ft.old.ASSET.read_text())
for name, bits, mu, input_c in native_controls(source_data):
    xs, c = from_bits(bits, mu, input_c)
    S = 0
    for i, bit in enumerate(bits):
        if bit:
            S = mu * S + c * 2 ** i
    V = (mu ** sum(bits), 2 ** len(bits), S)
    require((F(S, V[1] - V[0]) == xs[0]), 'exact obligation at line 66')
    for N in (1, 2, 4):
        identical = splice(V, V, N)
        require((identical["R"] == "0" and identical["integral"]), 'exact obligation at line 69')
        extra_halving = splice(V, (1, 2, 0), N)
        native_rows.append({"name": name, "mu": mu, "actual_forcing": c, "N": N,
                            "identical_splice_preserves_cycle": True,
                            "extra_halving": extra_halving})
require((len(native_rows) == 93), 'exact obligation at line 74')

# The large mechanical counterfamily has 0<S_V<(4K/3)2^A<2^(2A)
# and D_N>2^(AN)>=2^(2A), for N>=2. No huge power is materialized.
model = json.loads((OUT / "shadow_cover_barrier.json").read_text())["symbolic_word"]
A, K, N = int(model["A_base"]), int(model["K_base"]), int(model["repetitions"])
require((N >= 2 and A > (4 * K).bit_length()), 'exact obligation at line 80')
# The bound A>log2(4K) is stronger than the needed 2^A>4K/3.
(OUT / "splice_repair.json").write_text(json.dumps({
    "finite_block_checks": rows,
    "all_31_native_controls": native_rows,
    "symbolic_counterfamily_repaired": {
        "R": "-S_V != 0", "S_V_upper": "(4K/3)*2^A < 2^(2A)",
        "D_N_lower": "2^(AN) >= 2^(2A)", "N_at_least": 2,
        "conclusion": "D_N cannot divide S_N"},
    "scope": "actual ordered affine blocks; both the splice determinant and its full source dependence are charged"
}, indent=2) + "\n")
print("PASS: 36 literal odd-block checks, 186 splice identities on all 31 native controls, and the symbolic counterfamily exclusion")
