"""Full OOE clock deletion after a negative-five native entry.

This changes three letters of clock and the canonical reserve by two.
It tests an explicit family, not a selector for arbitrary originals.
"""
from pathlib import Path
OUT = Path(__file__).resolve().parents[1] / 'output'
OUT.mkdir(exist_ok=True)
import json
import sys
import time
from pathlib import Path
sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
from three_runs import replay, require, rho, vp
from negative_five_templates import to_five

def lift(i, h, B):
    s = len(B)
    r = B.count('O')
    K = i + r
    t = max(1, 10 * h // 2 ** (s + 3) + 1)
    while t % 3 == 0 or (2 ** s * t - h) % 3 == 0:
        t += 1
    w = 2 ** (s + 3) * t - 9 * h
    R = 2 ** i * w
    Q = 2 ** (i - 1) * (w + h)
    U = 3 ** i * w
    Us = 3 ** (i + 2) * (2 ** s * t - h)
    W = B + 'OOE'
    V = B
    path = replay(U - 1, W)
    incoming = replay(Us - 1, V)
    require(path[-1] == incoming[-1], 'cycle deletion merger')
    require(path[s] == 8 * 3 ** K * t - 5, 'cycle entry formula')
    require(incoming[-1] == 9 * 3 ** K * t - 5, 'cycle exit formula')
    require(0 < Q < R and rho(Q - 1) == Q, 'cycle deletion price')
    require(replay(Q - 1, 'O' * (i + 2) + V)[-1] == path[-1], 'canonical cycle deletion merger')
    forward = next((j for j, z in enumerate(path) if rho(z) < R), None)
    odd = None
    for j, z in enumerate(path):
        k = vp(z + 1, 3)
        q = (z + 1) // 3 ** k << k
        if q % 2 == 0 and q < R:
            odd = {'clock': j, 'Q': q}
            break
    cert = None
    z = 3 ** (i + 2) * h + 1
    rj = 0
    for j, ch in enumerate(B):
        b = vp(z, 2)
        zo = z >> b
        if s + 3 - j > b:
            u = i + rj if zo == 1 else min(i + rj, vp(zo - 1, 3))
            C = 3 ** u * 2 ** (i + s + 3) - 2 ** u * 3 ** (i + rj) * 2 ** (s + 3 - j - b)
            D = 2 ** u * (zo - 1) - 3 ** u * 2 ** i * 9 * h
            if C >= 0 and C * t + D > 0:
                cert = {'clock': j, 'negative_state': z, 'C': C, 'D': D, 'minimum_t': t, 'binary_order': b, 'ternary_bound': u}
                break
        if ch == 'O':
            rj += 1
            z = (3 * z - 1) // 2
        else:
            z //= 2
    return {'i': i, 'h': h, 'B': B, 's': s, 'r': r, 'w': w, 't': t, 'R': R, 'Q': Q, 'U': U, 'Us': Us, 'meeting': path[-1], 'forward': forward, 'odd_only': odd, 'uniform_certificate': cert, 'new_coverage': forward is None and odd is None}

def main():
    start = time.monotonic()
    stats = {}
    examples = []
    hits = []
    uncertified = []
    for i in range(2, 13):
        row = {'five': 0, 'other_cycle': 0, 'cap': 0, 'new_coverage': 0, 'uniformly_forward_paid': 0}
        for h in range(1, 4000, 2):
            B, status = to_five(3 ** (i + 2) * h + 1)
            row[status] += 1
            if status != 'five':
                continue
            result = lift(i, h, B)
            if result['new_coverage']:
                hits.append(result)
                row['new_coverage'] += 1
            if result['uniform_certificate'] is not None:
                row['uniformly_forward_paid'] += 1
            else:
                uncertified.append(result)
            if len(examples) < 3:
                examples.append(result)
        stats[i] = row
        print(json.dumps({'i': i, **row}), flush=True)
    result = {'scope': {'i': [2, 12], 'odd_h_below': 4000, 'negative_steps': 1000}, 'stats': stats, 'examples': examples, 'hits': hits, 'uncertified': uncertified, 'seconds': time.monotonic() - start}
    (OUT / (Path(__file__).stem + '.json')).write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({'hits': len(hits), 'uncertified': len(uncertified), 'seconds': result['seconds']}), flush=True)
if __name__ == '__main__':
    main()
