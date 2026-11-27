"""Two-letter source splices from negative native entry to the -5 cycle."""
from pathlib import Path
OUT = Path(__file__).resolve().parents[1] / 'output'
OUT.mkdir(exist_ok=True)
import json
import sys
import time
from pathlib import Path
sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
from three_runs import replay, rho, vp, require
from arithmetic import affine

def to_five(z, cap=1000):
    seen = set()
    word = ''
    while z != 5 and len(word) < cap:
        if z in seen:
            return (None, 'other_cycle')
        seen.add(z)
        if z % 2:
            word += 'O'
            z = (3 * z - 1) // 2
        else:
            word += 'E'
            z //= 2
    return (word, 'five' if z == 5 else 'cap')

def lift(i, h, B):
    s = len(B)
    r = B.count('O')
    K = i + r
    t0 = max(1, 9 * h // 2 ** s + 1)
    guard = 5 * pow(3 ** K, -1, 32) % 32
    t = t0 + (guard - t0) % 32
    for _ in range(3):
        w = 2 ** s * t - h
        if w % 3 and (w - 8 * h) % 3:
            break
        t += 32
    else:
        raise RuntimeError('no unit lift')
    R = 2 ** i * w
    Q = 2 ** (i - 2) * (w - 8 * h)
    U = 3 ** i * w
    Us = 3 ** (i - 2) * (w - 8 * h)
    W = B + 'EEEEE'
    V = B + 'EEEOO'
    path = replay(U - 1, W)
    other = replay(Us - 1, V)
    require(path[-1] == other[-1], 'two-flip merger failure')
    require(0 < Q < R // 4 and rho(Q - 1) == Q, 'wrong two-flip price')
    require(path[s] == 3 ** K * t - 5, 'negative template lift failure')
    a, c, D = affine(B + 'EEE')
    require(c - a + 5 * (D // 8) == a * (3 ** i * h), 'wrong two-flip carry')
    uniform = None
    z = 3 ** i * h + 1
    rj = 0
    for j, char in enumerate(B):
        b = vp(z, 2)
        zo = z // 2 ** b
        if s - j > b:
            K0 = i + rj
            u = K0 if zo == 1 else min(K0, vp(zo - 1, 3))
            coef = 3 ** u * 2 ** (i + s) - 2 ** u * 3 ** K0 * 2 ** (s - j - b)
            const = 2 ** u * (zo - 1) - 3 ** u * 2 ** i * h
            if coef >= 0 and coef * t + const > 0:
                uniform = {'clock': j, 'negative_state': z, 'binary_order': b, 'ternary_lower_bound': u, 'coefficient': coef, 'constant': const, 'minimum_t': t}
                break
        if char == 'O':
            rj += 1
            z = (3 * z - 1) // 2
        else:
            z //= 2
    if uniform is None:
        coef = 2 ** (i + s + 5) - 3 ** K
        const = -2 ** (i + 5) * h - 27
        if coef >= 0 and coef * t + const > 0:
            uniform = {'clock': s, 'kind': 'five_even_tail_height', 'coefficient': coef, 'constant': const, 'minimum_t': t}
    forward = next((j for j, n in enumerate(path) if rho(n) < R), None)
    odd_only = None
    for j, n in enumerate(path):
        v = vp(n + 1, 3)
        q = 2 ** v * ((n + 1) // 3 ** v)
        if q % 2 == 0 and q % 3 and (q < R):
            odd_only = {'clock': j, 'Q': q}
            break
    return {'i': i, 'h': h, 'negative_start': 3 ** i * h + 1, 's': s, 'r': r, 't': t, 'w': w, 'R': R, 'Q': Q, 'B': B, 'W': W, 'V': V, 'meeting': path[-1], 'forward': forward, 'odd_only': odd_only, 'uniform_forward_certificate': uniform, 'new_vs_forward_and_odd_only': forward is None and odd_only is None}

def main():
    start = time.monotonic()
    stats = {}
    hits = []
    examples = []
    uncertified = []
    for i in range(3, 13):
        row = {'five': 0, 'other_cycle': 0, 'cap': 0, 'new_vs_forward_and_odd_only': 0, 'uniform_forward_paid_families': 0}
        for h in range(1, 4000, 2):
            B, status = to_five(3 ** i * h + 1)
            row[status] += 1
            if status != 'five':
                continue
            result = lift(i, h, B)
            if result['uniform_forward_certificate'] is not None:
                row['uniform_forward_paid_families'] += 1
            else:
                uncertified.append(result)
            if result['new_vs_forward_and_odd_only']:
                row['new_vs_forward_and_odd_only'] += 1
                hits.append(result)
            elif len(examples) < 4:
                examples.append(result)
        stats[i] = row
        print(json.dumps({'i': i, **row}), flush=True)
    result = {'scope': {'i': [3, 12], 'positive_odd_h_below': 4000, 'negative_step_cap': 1000}, 'stats': stats, 'hits': hits, 'examples': examples, 'uncertified_families': uncertified, 'seconds': time.monotonic() - start}
    (OUT / (Path(__file__).stem + '.json')).write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({'hits': len(hits), 'seconds': result['seconds']}), flush=True)
if __name__ == '__main__':
    main()
