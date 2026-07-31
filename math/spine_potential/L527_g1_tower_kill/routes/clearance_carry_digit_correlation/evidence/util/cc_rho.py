# Survey 03: forced-trailing-ones fraction rho and floor/height ratio on the
# L614 deep ray (word 1^{d0} 0 1^{d1} 0 ..., d_{i+1} = ceil(3 d_i/2), d0 = 18,
# g = 1 throughout — schedule read from ledger row L614). State = truncated
# endpoint alpha_N = (G_N R_N + C_N)/2^N with R_N = [-C_N G_N^{-1}] mod 2^N.
# rho_j = d_j / log2(alpha_{r_j} + 1); floor/height = (Q_j/5)/log2(alpha+1)
# with Q_j = 3 d_{j+1} - 2 (ledger row L614 clause (a)).
from math import log2

ds = [18]
while sum(d + 1 for d in ds) < 4000:
    ds.append(-(-3 * ds[-1] // 2))          # ceil(3d/2)
word = []
for d in ds:
    word += [1] * d + [0]

anchor_pos = []
pos = 0
for d in ds:
    anchor_pos.append(pos)
    pos += d + 1

G = 1; C = 0; N = 0; r_idx = 0
rows = []
for w in word:
    if r_idx < len(anchor_pos) and N == anchor_pos[r_idx]:
        if N > 0:
            R = (-C * pow(G, -1, 2**N)) % 2**N
            alpha = (G * R + C) // 2**N
            dj = ds[r_idx]
            Qj = 3 * ds[r_idx + 1] - 2 if r_idx + 1 < len(ds) else None
            rows.append((r_idx, dj, dj / log2(alpha + 1),
                         (Qj / 5) / log2(alpha + 1) if Qj else None))
        r_idx += 1
    if w == 1:
        C = 3 * C + 2**N
        G = 3 * G
    N += 1

for (j, dj, rho, fh) in rows[-6:]:
    line = f"block {j}: d_j={dj}, rho={rho:.4f}"
    if fh: line += f", floor/height={fh:.4f}"
    print(line)
