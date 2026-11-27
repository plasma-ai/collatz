"""Normalized auxiliary polynomials on retained COMPLETE pd-word controls."""
from checks import OUT, ROOT, require
from pathlib import Path
import json, math
from normalized_hankel import det, interpolate, value, uniform_valuation, v2int
INPUT = ROOT / 'wiki/research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/packet_trees/evidence/assets/words.json'

def replay(word):
    x = int(word['original_integer'])
    d0 = v2int(x + 1)
    M = x + 1 >> d0
    A = [1]
    T = [0]
    S = [0]
    N = [0]
    banks = [M]
    letters = []
    for edge in word['edges']:
        d = v2int(x + 1)
        m = x + 1 >> d
        require(m == banks[-1] and d == edge['d'], "complete_controls: m == banks[-1] and d == edge['d']")
        for k in range(d):
            require(x & 1, 'complete_controls: x & 1')
            x = (3 * x + 1) // 2
        bits = []
        C = 0
        o = 0
        for k in range(edge['G']):
            bit = x & 1
            bits.append(bit)
            if bit:
                C *= 3
                o += 1
                x = (3 * x + 1) // 2
            else:
                C += 1 << k
                x //= 2
        dp = v2int(x + 1)
        mp = x + 1 >> dp
        K = edge['G'] + dp
        D = d + o
        require(bits[0] == bits[-1] == 0 and mp << K == 3 ** D * m + C, 'complete_controls: bits[0] == bits[-1] == 0 and mp << K == 3 ** D * m + C')
        T.append(3 ** D * T[-1] + (C << N[-1]))
        S.append(S[-1] + D)
        N.append(N[-1] + K)
        A.append(3 ** S[-1])
        banks.append(mp)
        letters.append('1' * d + ''.join(map(str, bits)))
        require(mp << N[-1] == A[-1] * M + T[-1], 'complete_controls: mp << N[-1] == A[-1] * M + T[-1]')
    return (M, A, T, S, N, letters, banks)

def certificate(data, n):
    M, A, B, S, N, letters, banks = data
    idx = list(range(n))
    end = 2 * n - 2
    if end >= len(A):
        return None
    aa = [[A[i + j] << S[i + n - 1] - S[i + j] for j in idx] for i in idx]
    bb = [[B[i + j] << S[i + n - 1] - S[i + j] for j in idx] for i in idx]
    pp = interpolate([det([[aa[i][j] * x + bb[i][j] for j in idx] for i in idx]) for x in range(n + 1)])
    g = math.gcd(*pp)
    if not g:
        return {'n': n, 'identically_zero': True}
    P = [x // g for x in pp]
    while len(P) > 1 and P[-1] == 0:
        P.pop()
    degree = len(P) - 1
    H = sum(map(abs, P))
    K = N[end] + 1
    mod = 1 << K
    r = ((1 << N[end]) - B[end]) * pow(A[end], -1, mod) % mod
    require((M - r) % mod == 0, 'complete_controls: (M - r) % mod == 0')
    nu, _ = uniform_valuation(P, r, K)
    z = value(P, M)
    if z:
        require(v2int(z) >= nu, 'complete_controls: v2int(z) >= nu')
        require(1 << nu <= H * M ** degree, 'complete_controls: 1 << nu <= H * M ** degree')
    return {'n': n, 'degree': degree, 'v2_fixed_divisor': nu, 'log2_L1_height': round(math.log2(H), 6), 'margin_per_degree': round((nu - math.log2(H)) / max(1, degree), 6), 'actual_value_zero': z == 0, 'source_bits': M.bit_length(), 'source_modulus_bits': K, 'original_source_bank': str(M), 'coefficients': [str(p) for p in P]}

def main():
    out = []
    for word in json.loads(INPUT.read_text()):
        data = replay(word)
        for n in (2, 3, 4, 5, 6):
            row = certificate(data, n)
            if row is not None:
                row['word'] = word['name']
                out.append(row)
                print(word['name'], n, row.get('margin_per_degree'), row.get('actual_value_zero'), flush=True)
    (OUT / 'complete_controls.json').write_text(json.dumps(out, indent=1))
if __name__ == '__main__':
    main()
