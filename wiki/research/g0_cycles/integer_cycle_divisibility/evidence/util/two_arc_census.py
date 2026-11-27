"""Complete finite remainder of L1094: all coprime positive near cells through K=511 and far cells through K=23."""
import json
import math
from pathlib import Path
from shell_reconstruction import cell, word

def census(A, K):
    D = 2 ** A - 3 ** K
    if not (D > 1 and math.gcd(A, K) == 1 and (K < A < 2 * K)):
        raise ValueError('Failed exact obligation: D > 1 and math.gcd(A, K) == 1 and (K < A < 2 * K)')
    C, rs, tau = cell(A, K)
    tt = [int(2 * t) % D for t in tau]
    target_nonwrap = -3 ** (K - 1) % D
    target_wrap = 2 * 3 ** (K - 1) % D
    pairs = {}
    modular_hits = 0
    invalid = []
    legal = []
    pair_count = 0
    for c in range(2, K):
        b = c - 1
        for a in range(b):
            pairs.setdefault((tt[a] - tt[b]) % D, []).append((a, b))
        for d in range(c + 1, K + 1):
            pair_count += 1
            cur = (tt[c] - tt[d]) % D
            for wrap, target in ((False, target_nonwrap), (True, target_wrap)):
                if wrap and d == K:
                    continue
                for a, b in pairs.get((target - cur) % D, []):
                    if wrap and a == 0:
                        continue
                    if not wrap and a == 0 and (d == K):
                        continue
                    modular_hits += 1
                    if wrap:
                        S = set(range(a)) | set(range(b, c)) | set(range(d, K))
                        I = 3 ** (K - 1) - tau[a] + tau[b] - tau[c] + tau[d]
                    else:
                        S = set(range(a, b)) | set(range(c, d))
                        I = 3 ** (K - 1) + 2 * (tau[a] - tau[b] + tau[c] - tau[d])
                    if not I % D == 0:
                        raise ValueError('Failed exact obligation: I % D == 0')
                    qs, ok, raw = word(A, K, S, C, rs)
                    if not (raw.denominator == 1 and raw.numerator % D == 0):
                        raise ValueError('Failed exact obligation: raw.denominator == 1 and raw.numerator % D == 0')
                    row = dict(wrap=wrap, endpoints=[a, b, c, d], Q=int(I // D), qs=qs)
                    (legal if ok else invalid).append(row)
    if not not legal:
        raise ValueError((A, K, legal))
    return dict(A=A, K=K, Delta=str(D), pairs=pair_count, modular_hits=modular_hits, invalid_hits=invalid)

def main():
    if not 3 ** 511 > 64 * 13 ** 4 * 2 ** 700:
        raise ValueError('Failed exact obligation: 3 ** 511 > 64 * 13 ** 4 * 2 ** 700')
    if not 3 * 442 > 512:
        raise ValueError('Failed exact obligation: 3 * 442 > 512')
    rows = []
    near = far = 0
    for K in range(2, 512):
        A0 = (3 ** K).bit_length()
        if K < A0 < 2 * K and math.gcd(A0, K) == 1:
            rows.append(census(A0, K))
            near += 1
        if K <= 23:
            for A in range(A0 + 1, 2 * K):
                if math.gcd(A, K) == 1:
                    rows.append(census(A, K))
                    far += 1
        if K % 50 == 0:
            print(json.dumps(dict(K=K, cells=len(rows), hits=sum((r['modular_hits'] for r in rows)))), flush=True)
    out = dict(near_cells=near, far_cells=far, pairs=sum((r['pairs'] for r in rows)), modular_hits=sum((r['modular_hits'] for r in rows)), legal_hits=0, rows=rows)
    output_path('two_arc_exact.json').write_text(json.dumps(out, indent=2) + '\n')
    print(json.dumps({k: v for k, v in out.items() if k != 'rows'}), flush=True)
    print(json.dumps([r for r in rows if r['modular_hits']]), flush=True)
    return out

def output_path(name):
    path = Path(__file__).resolve().parents[1] / 'output' / name
    path.parent.mkdir(parents=True, exist_ok=True)
    return path
