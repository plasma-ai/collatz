"""Search literal ordinary windows for equal-clock exchange of x-t and x+t.

This tests symmetric carry supply, not ordinary cyclic-source existence.
"""
from .attack_tests import carry, rotations, F, OUT
import json

def step(x):
    y = 3 * x + 1
    a = (y & -y).bit_length() - 1
    return (y >> a, a)

def search(limit=200001, maxsteps=128, shifts=(6, 12, 18, 24)):
    out = []
    for t in shifts:
        starts = steps = 0
        hits = []
        seen = set()
        for x in range(t + 1, limit, 2):
            if x % 3 == 0:
                continue
            starts += 1
            trip = [x - t, x, x + t]
            clocks = [0, 0, 0]
            ws = [[], [], []]
            for length in range(1, maxsteps + 1):
                steps += 1
                for j in range(3):
                    trip[j], a = step(trip[j])
                    clocks[j] += a
                    ws[j].append(a)
                if len(set(trip)) < 3:
                    break
                if trip[0] != trip[1] + t or trip[2] != trip[1] - t or len(set(clocks)) != 1:
                    continue
                a, w, b = (tuple(v) for v in ws)
                A = clocks[1]
                D = 2 ** A - 3 ** length
                E = 2 ** A + 3 ** length
                C = carry(w)
                if carry(a) != C + E * t or carry(b) != C - E * t:
                    raise AssertionError('literal match did not give carry identity')
                if (w, a, b) in seen:
                    continue
                seen.add((w, a, b))
                rec = {'start': x, 't': t, 'length': length, 'A': A, 'source': w, 'lower_word': a, 'upper_word': b, 'end_triplet': trip[:], 'D': D, 'E': E, 'Cw': C}
                if D > 0:
                    src = [F(carry(v), D) for v in rotations(w)]
                    tar = [F(carry(v), D * E) for v in rotations(a + b)]
                    rec.update(source_min=str(min(src)), source_max=str(max(src)), target_min=str(min(tar)), target_max=str(max(tar)), smaller_min=min(tar) < min(src), smaller_max=max(tar) < max(src))
                hits.append(rec)
                if len(hits) <= 3:
                    print('translation hit', json.dumps(rec), flush=True)
        row = {'t': t, 'upper_start_bound_exclusive': limit, 'maxsteps': maxsteps, 'starts': starts, 'triplet_steps': steps, 'matches': len(hits), 'hits': hits}
        print('translation panel', t, 'starts', starts, 'steps', steps, 'hits', len(hits), flush=True)
        out.append(row)
    return out
if __name__ == '__main__':
    data = search()
    (OUT / 'translation_triplets.json').write_text(json.dumps(data, indent=2) + '\n')
