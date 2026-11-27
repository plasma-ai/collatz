"""Moving rational negative centers for whole-cycle clock deletion.

For C=O^p E^(L-p), d=3^p-2^L>0, c=3^p-2^p, the center is -c/d.
The integer numerator dynamics is z->z/2 or (3z-d)/2. A finite native
entrance to c constructs a literal canonical merger with a shorter clock.
No arbitrary-original occurrence statement is inferred from these families.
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
from arithmetic import affine, controlled_replay

def entrance(z, d, c, cap=2000):
    seen = set()
    word = ''
    while z != c and len(word) < cap:
        if z <= 0:
            return (None, 'nonpositive')
        if z in seen:
            return (None, 'other_cycle')
        seen.add(z)
        if z % 2:
            word += 'O'
            z = (3 * z - d) // 2
        else:
            word += 'E'
            z //= 2
    return (word, 'center' if z == c else 'cap')

def lift(i, H, B, p, L):
    s = len(B)
    r = B.count('O')
    Cword = 'O' * p + 'E' * (L - p)
    d = 3 ** p - 2 ** L
    c = 3 ** p - 2 ** p
    minimum = max(1, (3 ** p - 2 ** p) * H // (2 ** s * (2 ** L - 2 ** p)) + 1)
    residue = H * pow(2 ** s, -1, d) % d
    T = minimum + (residue - minimum) % d
    for _ in range(3):
        if T % 3 and (2 ** s * T - H) % 3:
            break
        T += d
    else:
        raise ValueError('no unit CRT lift')
    require((2 ** (s + L) * T - 3 ** p * H) % d == 0, 'original cofactor')
    require((2 ** s * T - H) % d == 0, 'incoming cofactor')
    w = (2 ** (s + L) * T - 3 ** p * H) // d
    v = (2 ** s * T - H) // d
    require(w > 0 and v > 0 and w % 2 and v % 2 and w % 3 and v % 3, 'canonical unit guards')
    R = 2 ** i * w
    Q = 2 ** (i + p) * v
    U = 3 ** i * w
    Us = 3 ** (i + p) * v
    W = B + Cword
    V = B
    path = replay(U - 1, W)
    incoming = replay(Us - 1, V)
    require(path[-1] == incoming[-1], 'rational-cycle literal merger')
    require(0 < Q < R and rho(Q - 1) == Q, 'rational-cycle price')
    require(replay(Q - 1, 'O' * (i + p) + V)[-1] == path[-1], 'canonical merger')
    require((w + H) % 2 ** L == 0 and (w + H) // 2 ** L == v, 'full source unit formula')
    aB, cB, DB = affine(B)
    require(d * (cB - aB) + c * DB == 3 ** (i + p + r) * H, 'rational anchor identity')
    forward = next((j for j, z in enumerate(path) if rho(z) < R), None)
    odd = None
    for j, z in enumerate(path):
        k = vp(z + 1, 3)
        q = (z + 1) // 3 ** k << k
        if q % 2 == 0 and q < R:
            odd = {'clock': j, 'Q': q}
            break
    cert = None
    z = 3 ** (i + p) * H + d
    rj = 0
    for j, ch in enumerate(W):
        b = vp(z, 2)
        zo = z >> b
        if s + L - j > b:
            u = i + rj if zo == d else min(i + rj, vp(abs(zo - d), 3))
            cc = 3 ** u * 2 ** (i + s + L) - 2 ** u * 3 ** (i + rj) * 2 ** (s + L - j - b)
            dd = 2 ** u * (zo - d) - 3 ** u * 2 ** (i + p) * H
            if cc >= 0 and cc * T + dd > 0:
                cert = {'clock': j, 'negative_numerator': z, 'C': cc, 'D': dd, 'minimum_T': T, 'binary_order': b, 'ternary_bound': u}
                break
        if ch == 'O':
            rj += 1
            z = (3 * z - d) // 2
        else:
            z //= 2
    return {'i': i, 'H': H, 'p': p, 'L': L, 'c': c, 'd': d, 'B': B, 's': s, 'r': r, 'T': T, 'w': w, 'v': v, 'R': R, 'Q': Q, 'U': U, 'Us': Us, 'meeting': path[-1], 'forward': forward, 'odd_only': odd, 'new_coverage': forward is None and odd is None, 'uniform_certificate': cert}

def main():
    started = time.monotonic()
    stats = []
    examples = []
    hits = []
    unc = []
    for p, L in [(3, 4), (7, 11), (12, 19)]:
        d = 3 ** p - 2 ** L
        c = 3 ** p - 2 ** p
        row = {'p': p, 'L': L, 'c': c, 'd': d, 'center': 0, 'other_cycle': 0, 'nonpositive': 0, 'cap': 0, 'new_coverage': 0, 'uniformly_forward_paid': 0}
        for i in range(2, 11):
            for H in range(1, 1000, 2):
                B, status = entrance(3 ** (i + p) * H + d, d, c)
                row[status] += 1
                if status != 'center':
                    continue
                result = lift(i, H, B, p, L)
                if result['new_coverage']:
                    row['new_coverage'] += 1
                    hits.append(result)
                if result['uniform_certificate'] is not None:
                    row['uniformly_forward_paid'] += 1
                else:
                    unc.append(result)
                if not any((x['p'] == p for x in examples)):
                    examples.append(result)
        stats.append(row)
        print(json.dumps(row), flush=True)
    result = {'scope': {'i': [2, 10], 'odd_H_below': 1000, 'entrance_cap': 2000}, 'stats': stats, 'examples': examples, 'hits': hits, 'uncertified': unc, 'seconds': time.monotonic() - started}
    (OUT / (Path(__file__).stem + '.json')).write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({'hits': len(hits), 'uncertified': len(unc), 'seconds': result['seconds']}), flush=True)
if __name__ == '__main__':
    main()
