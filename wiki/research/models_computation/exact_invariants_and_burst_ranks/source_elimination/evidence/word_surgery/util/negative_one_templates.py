"""Exact single-flip source templates from native negative paths to -1.

This is a bounded first test, not a claim that all negative inputs terminate.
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
from three_runs import vp, replay, rho, require
from arithmetic import affine

def negative_trace(z, cap=1000):
    seen = set()
    states = [z]
    word = ''
    while z != 1 and len(word) < cap:
        if z in seen:
            return (None, 'cycle')
        seen.add(z)
        letter = 'O' if z % 2 else 'E'
        word += letter
        z = (3 * z - 1) // 2 if z % 2 else z // 2
        states.append(z)
    return ((states, word), 'one' if z == 1 else 'cap')

def positive_lift(i, h, word):
    s = len(word)
    r = word.count('O')
    modulus = 2 ** s
    t0 = max(1, 3 * h // modulus + 1)
    wanted = pow(3, i + r, 4)
    t = t0 + (wanted - t0) % 4
    for _ in range(3):
        w = modulus * t - h
        if w % 3 and (w - 2 * h) % 3:
            break
        t += 4
    else:
        raise RuntimeError('missing coprime lift')
    require(w > 2 * h and w % 2 == 1, 'invalid lift')
    R = 2 ** i * w
    Q = 2 ** (i - 1) * (w - 2 * h)
    U = 3 ** i * w
    Us = 3 ** (i - 1) * (w - 2 * h)
    W = word + 'EE'
    V = word + 'EO'
    path = replay(U - 1, W)
    other = replay(Us - 1, V)
    require(path[-1] == other[-1], 'source paths did not merge')
    require(0 < Q < R and rho(Q - 1) == Q, 'wrong original price')
    first = next((j for j, n in enumerate(path) if rho(n) < R), None)
    a, c, D = affine(word + 'E')
    H = c - a + D // 2
    require(H == 3 ** (i + r) * h, 'negative template carry mismatch')
    return {'i': i, 'h': h, 'z': 3 ** i * h + 1, 's': s, 'r': r, 't': t, 'w': w, 'R': R, 'Q': Q, 'W': W, 'V': V, 'meeting': path[-1], 'first_forward': first, 'meeting_clock': s + 2, 'pre_forward': first is None or first > s + 2}

def main():
    start = time.monotonic()
    stats = {}
    examples = []
    hits = []
    for i in range(2, 13):
        row = {'one': 0, 'cycle': 0, 'cap': 0, 'pre_forward': 0, 'max_depth': 0}
        for h in range(1, 4000, 2):
            z = 3 ** i * h + 1
            result, status = negative_trace(z)
            row[status] += 1
            if status != 'one':
                continue
            states, word = result
            test = positive_lift(i, h, word)
            row['max_depth'] = max(row['max_depth'], len(word))
            if test['pre_forward']:
                row['pre_forward'] += 1
                hits.append(test)
            elif len(examples) < 8 or word.count('O') > max((x['r'] for x in examples)):
                examples.append(test)
        stats[i] = row
        print(json.dumps({'i': i, **row}), flush=True)
    result = {'stats': stats, 'hits': hits, 'examples': examples, 'seconds': time.monotonic() - start, 'scope': {'i': [2, 12], 'positive_odd_h_below': 4000, 'negative_step_cap': 1000}}
    (OUT / (Path(__file__).stem + '.json')).write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({'hits': len(hits), 'seconds': result['seconds']}), flush=True)
if __name__ == '__main__':
    main()
