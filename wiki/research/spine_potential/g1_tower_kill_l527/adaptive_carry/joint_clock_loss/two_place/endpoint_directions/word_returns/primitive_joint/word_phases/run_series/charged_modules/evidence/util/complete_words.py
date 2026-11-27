"""Full-prefix structural module test on a ramp and a shallow burst.

The original finite integer is unchanged. Every raw letter is replayed by
the existing exact reader; the general costs are N_j-S_j, with no toll-one
substitution. These fixtures test finite certificates, not an infinite orbit.
"""
from checks import OUT, ROOT, require
from pathlib import Path
import itertools
import json
import math
import sys
from flint import fmpz_mat
HERE = Path(__file__).resolve().parent
from moving_charge import WORDS, replay
from adapted_operators import interpolate, uniform_valuation, value
from module_scale import v2
from structural_module import reduction
from endpoint_comparison import linear
sys.set_int_max_str_digits(0)

def min_assignment(cost, labels, target, n):
    dp = {0: 0}
    for i in range(n):
        nxt = {}
        for mask, c in dp.items():
            for j in range(n):
                if mask >> j & 1 or (target is not None and labels[i + j] != target[i]):
                    continue
                new = mask | 1 << j
                z = c + cost[i + j]
                if new not in nxt or z < nxt[new]:
                    nxt[new] = z
        dp = nxt
    return dp.get((1 << n) - 1)

def run(word, n, adaptive=False):
    d0, M, edges = replay(word)
    S = N = T = 0
    aa = []
    bb = []
    ss = []
    nn = []
    for K, D, A, m, mp in edges:
        require(3 ** S * M + T == (1 << N) * m, 'complete_words: 3 ** S * M + T == (1 << N) * m')
        T = 3 ** D * T + (1 << N) * A
        S += D
        N += K
        require(3 ** S * M + T == (1 << N) * mp, 'complete_words: 3 ** S * M + T == (1 << N) * mp')
        aa.append(3 ** S)
        bb.append(T)
        ss.append(S)
        nn.append(N)
    require(len(aa) >= 2 * n - 1, 'complete_words: len(aa) >= 2 * n - 1')
    h = 2 * n - 2
    K = nn[h] + 1
    rho = ((1 << nn[h]) - bb[h]) * pow(aa[h], -1, 1 << K) % (1 << K)
    require((M - rho) % (1 << K) == 0, 'complete_words: (M - rho) % (1 << K) == 0')
    for j in range(h + 1):
        require(v2(aa[j] * rho + bb[j]) == nn[j], 'complete_words: v2(aa[j] * rho + bb[j]) == nn[j]')
    phases = [(2, [e[1] % 2 for e in edges])]
    if adaptive:
        phases += [(q, [(N - S) % q for N, S in zip(nn, ss)]) for q in (2, 3, 4)]
    exps = [ss[i + n - 1] for i in range(n)]
    rows = []
    masks = [(labels, target) for q, labels in phases for target in itertools.product(range(q), repeat=n)]
    masks.append((phases[0][1], None))
    for labels, target in masks:

        def det(x):
            mat = [[aa[i + j] * x + bb[i + j] << exps[i] - ss[i + j] if target is None or labels[i + j] == target[i] else 0 for j in range(n)] for i in range(n)]
            return int(fmpz_mat(mat).det())
        pp = interpolate([det(x) for x in range(n + 1)])
        g = math.gcd(*pp)
        if not g:
            continue
        P = [z // g for z in pp]
        z = min_assignment([N - S for N, S in zip(nn, ss)], labels, target, n)
        require(z is not None, 'complete_words: z is not None')
        lower = max(0, sum(exps) + z - v2(g))
        nu, _ = uniform_valuation(P, rho, K)
        require(nu >= lower, 'complete_words: nu >= lower')
        require(value(P, M) * g == det(M), 'complete_words: value(P, M) * g == det(M)')
        rows.append(dict(P=P, lower=lower, nu=nu, content=str(g)))
    V = max((p['lower'] for p in rows))
    H = fmpz_mat([[c << V - p['lower'] for c in p['P']] for p in rows]).hnf()
    basis = [[int(H[i, j]) for j in range(n + 1)] for i in range(H.nrows())]
    B = fmpz_mat([r for r in basis if any(r)])
    result = reduction(B, V, rho, K, M, True)
    endpoint = linear(rho, K, M)
    good = result['best']
    gcd = result['gcd_family']
    selected = [0]
    E = ss[-1]

    def coeffmat(seq, idx):
        return fmpz_mat([[seq[i + j] << E - ss[i + j] for j in idx] for i in idx])
    for k in range(1, (len(aa) + 1) // 2):
        trial = selected + [k]
        if coeffmat(aa, trial).det() > 0 and coeffmat(bb, trial).det() > 0:
            selected = trial
    summary = dict(word=word['name'], n=n, K=K, adaptive_clock_masks=adaptive, original_M_bits=M.bit_length(), full_prefix_edges=h + 1, has_shallow_tolls=any((e[2] != 1 for e in edges)), V=V, rank=B.nrows(), paid_margin=None if good is None else good['margin_per_degree'], gcd_bound=None if gcd is None else gcd['margin'], endpoint_bound=None if endpoint['best'] is None else endpoint['best']['margin_per_degree'], positive_sparse_indices=selected)
    print(summary, flush=True)
    return dict(summary=summary, original_M=str(M), source_residue=str(rho), complete_edges=[[K, D, str(A), str(m), str(mp)] for K, D, A, m, mp in edges], result=result, endpoint=endpoint)

def main():
    words = json.loads(WORDS.read_text())
    output = []
    for name, n, adaptive in (('regular_ramp', 6, False), ('shallow_burst', 4, False), ('shallow_burst', 4, True)):
        word = next((w for w in words if w['name'] == name))
        output.append(run(word, n, adaptive))
        (OUT / 'complete_words.json').write_text(json.dumps(output, indent=1))
if __name__ == '__main__':
    main()
