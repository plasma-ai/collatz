"""Heuristic extrapolation (not a theorem): log2 N_J(h) ~ (h-1) + log2 a1 - I*h*J + sum_{j<J} log2 kappa_j."""
import math
I = 0.050044472811
a1 = 0.2
obs = [0.41, 0.51, 0.54, 0.57, 0.59, 0.62, 0.65]
for kinf in (0.6, 0.7, 0.8, 0.9):
    kap = obs + [kinf] * 60

    def l2N(J, h):
        return h - 1 + math.log2(a1) - I * h * J + sum((math.log2(k) for k in kap[:J - 1]))
    res = []
    for J in (12, 13, 14, 15, 16, 17, 18, 19):
        h = next((h for h in range(1, 200000) if l2N(J, h) >= 0), None)
        res.append(f'D{J}:{h}')
    tot20 = sum((2 ** l2N(21, h) for h in range(1, 200000)))
    tot19 = sum((2 ** l2N(20, h) for h in range(1, 20000)))
    print(f"kappa_inf={kinf}: first height with E[N_J]>=1 (unit model mean; no native conclusion): {' '.join(res)}; sum of model E[N_21], h<200000={tot20:.3g}; sum of model E[N_20], h<20000={tot19:.3g}")
