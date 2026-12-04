"""Generic growth of the canonical shortened-kernel height on random binary tapes.
Exact: f primitive in ker M_(r,r-1); det(M M^T) = g^2 ||f||_2^2 (Cauchy-Binet)."""
import math, random, sys, json
import flint
from pathlib import Path
OUT = Path(__file__).resolve().parents[1] / 'output'
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / 'evidence/util'))
from width_tools import matrix
L2C = math.log2(16384 / 243)
out = []
for seed in (1, 2, 3, 4):
    rng = random.Random(seed)
    eps = [rng.randrange(2) for _ in range(2 * 400)]
    for r in list(range(16, 257, 16)) + ([320, 384] if seed == 1 else []):
        M = matrix(eps, r, r - 1)
        if M.rank() != r - 1:
            out.append((seed, r, 'singular'))
            continue
        Z, k = M.nullspace()
        f = [int(Z[i, 0]) for i in range(r)]
        c = math.gcd(*f)
        f = [x // c for x in f]
        n2 = sum((x * x for x in f))
        G = M * M.transpose()
        det = int(G.det())
        g2, rem = divmod(det, n2)
        if not (rem == 0 and math.isqrt(g2) ** 2 == g2):
            raise AssertionError('Cauchy-Binet identity')
        g = math.isqrt(g2)
        H1 = sum((abs(x) for x in f))
        lf = math.lgamma(r + 1) / math.log(2)
        row = dict(seed=seed, r=r, g=g, log2H1=math.log2(H1), log2H2=0.5 * math.log2(n2), log2H2_minus_half_log2_rfact=0.5 * math.log2(n2) - 0.5 * lf, log2H1_per_r=math.log2(H1) / r, threshold_per_r=L2C)
        out.append(row)
        print(seed, r, g, round(row['log2H1_per_r'], 3), round(row['log2H2_minus_half_log2_rfact'] / r, 4), flush=True)
json.dump(out, open(OUT / 'generic_height.json', 'w'), indent=1)
