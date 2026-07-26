"""L68 supplementary legs (freeze before opening author evidence).

D+ : DP-vs-tree FULL-level diff, N and g both (statement P4 says
     "N(k) and g(j) equal the output of an independent lattice DP"):
     m = 3 to k = 22, m = 5 to k = 12.
X  : sign-extension attack past the certified k <= 12: m = 3 both
     signs to k = 16 -- per-level g/N counts, set-level partition-map
     diff at k = 16, and minimal ND_k sizes (my Hopcroft) k = 13..16.
     The statement certifies identity only to 12; a divergence at
     13..16 would not refute it but would kill the 'sign enters
     exactly and only at layer 2' reading at large.
"""

import json

from l68 import expand, lattice_dp, ndk_minimal_size

out = {}

# --- D+ : full-level DP vs tree ---------------------------------------------
alive3, g3t, fd3, _ = expand(3, 1, 22)
N3, g3 = lattice_dp(3, 40)
out["Dp_m3_N_all"] = all(N3[j] == len(alive3[j]) for j in range(1, 23))
out["Dp_m3_g_all"] = all(g3[j] == g3t[j] for j in range(1, 23))
alive5, g5t, fd5, _ = expand(5, 1, 12)
N5, g5 = lattice_dp(5, 12)
out["Dp_m5_N_all"] = all(N5[j] == len(alive5[j]) for j in range(1, 13))
out["Dp_m5_g_all"] = all(g5[j] == g5t[j] for j in range(1, 13))
out["Dp_N5_table"] = [len(alive5[j]) for j in range(1, 13)]

# --- X : sign extension m = 3 to k = 16 -------------------------------------
K = 16
ap, gp, fdp, _ = expand(3, 1, K)
an, gn, fdn, _ = expand(3, -1, K)
out["X_counts_equal_k16"] = all(
    gp[j] == gn[j] and len(ap[j]) == len(an[j]) for j in range(1, K + 1))
diffs = []
for rr in range(1 << K):
    mp = next((j for j in range(1, K + 1)
               if (rr % (1 << j)) in fdp[j]), None)
    mn = next((j for j in range(1, K + 1)
               if (rr % (1 << j)) in fdn[j]), None)
    if mp != mn:
        diffs.append((rr, mp, mn))
out["X_map_equal_k16"] = not diffs
out["X_first_diffs"] = diffs[:4]
sp = [ndk_minimal_size(ap, k)[0] for k in range(13, K + 1)]
sn = [ndk_minimal_size(an, k)[0] for k in range(13, K + 1)]
out["X_sizes_13_16_pos"] = sp
out["X_sizes_equal"] = sp == sn

print(json.dumps(out, indent=1, default=str))
