"""Actual equal-length forward odd windows, with unequal weights retained.

For start i, B_i is its next L exponents' sum.  The candidate is
x_i/2^B_i - x_j/2^B_j.  Clearing by 2^max B_i is an S-unit,
so the norm is core_6(M_i-M_j)/D for M_i=2^(H-B_i)N_i.
This is the scaled pair left over by the dyadic-offset window identity.
"""
import json
from pathlib import Path
from paths import OUTPUT, EVIDENCE, require
from pairs import source, grid, core
HERE = OUTPUT

def test(word, L):
    n, bits, d = source(word)
    x = [v for v, bit in zip(n, bits) if bit]
    pos = [i for i, bit in enumerate(bits) if bit]
    k = len(x)
    B = [sum((word[(i + s) % k] for s in range(L))) for i in range(k)]
    h = max(B)
    M = [v * 2 ** (h - b) for v, b in zip(x, B)]
    require(len(set(M)) == len(M), 'len(set(M)) == len(M)')
    r, best = grid(M, d)
    val, i, j, a, b = best
    require(val > 5*d, "complete scaled family fails the constant-five window")
    S = []
    for start in [i, j]:
        ss, bb = (0, 0)
        for t in range(L):
            ss = 3 * ss + 2 ** bb
            bb += word[(start + t) % k]
        S.append(ss)
    require(2 ** B[i] * x[(i + L) % k] == 3 ** L * x[i] + S[0] * d, '2 ** B[i] * x[(i + L) % k] == 3 ** L * x[i] + S[0] * d')
    require(2 ** B[j] * x[(j + L) % k] == 3 ** L * x[j] + S[1] * d, '2 ** B[j] * x[(j + L) % k] == 3 ** L * x[j] + S[1] * d')
    hh = max(B[i], B[j])
    theta = 2 ** hh * (x[(i + L) % k] - x[(j + L) % k]) - (2 ** (hh - B[i]) * S[0] - 2 ** (hh - B[j]) * S[1]) * d
    require(theta == 3 ** L * (2 ** (hh - B[i]) * x[i] - 2 ** (hh - B[j]) * x[j]), 'theta == 3 ** L * (2 ** (hh - B[i]) * x[i] - 2 ** (hh - B[j]) * x[j])')
    rr, vp = core(theta)
    require(rr == val, 'rr == val')
    return {'L': L, 'norm': val / d, 'strict': val < d, 'window5': val < 5 * d and val != d, 'odd_pair': [i, j], 'shortcut_pair': [pos[i], pos[j]], 'weights': [B[i], B[j]], 'global_clearing': h, 'actual_clearing': hh, 'theta_vp': vp, 'offset_coefficient': str(2 ** (hh - B[i]) * S[0] - 2 ** (hh - B[j]) * S[1]), 'arity': 2, 'full_grid_maxv3': r['max_v3']}

def main():
    out = []
    for item in json.loads((HERE / 'pairs.json').read_text()):
        rows = []
        for L in [1, 2, 3]:
            r = test(item['word'], L)
            print('large', item['trial'], r, flush=True)
            rows.append(r)
        out.append({'trial': item['trial'], 'rows': rows})
        (HERE / 'scaled_windows.json').write_text(json.dumps(out, indent=1))
if __name__ == '__main__':
    main()
