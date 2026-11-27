"""Delete an arbitrary actual block while retaining the same actual prefix.

Every admitted pair replays literally from the same fixed original rank.
The complete valuation is used; no coefficient alignment is imposed.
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
from arithmetic import replay, require, rho, trace, vp
from two_substitutions import elementary
from arithmetic import affine

def sources(i, w, clocks=80, stop_elementary=True):
    R = 2 ** i * w
    U = 3 ** i * w
    path, W = trace(U - 1, clocks)
    affine_prefixes = [(1, -1, 1)]
    ap, cp, denominator = (1, 0, 1)
    for char in W:
        if char == 'O':
            ap *= 3
            cp = 3 * cp + denominator
        denominator *= 2
        affine_prefixes.append((ap, cp - ap, denominator))
    hits = []
    checked = 0
    canonical = 0
    stop = None
    for k, y in enumerate(path):
        if stop_elementary and (elementary(y, R) or (k >= 2 and W[:2] == 'EE')):
            stop = k
            break
        for s in range(1, k):
            a, D, denom = affine_prefixes[s]
            N = denom * y - D
            checked += 1
            if N <= 0 or N % a:
                continue
            Us = N // a
            if Us % 2 == 0 or Us % 3:
                continue
            canonical += 1
            j = vp(Us, 3)
            Q = Us // 3 ** j << j
            if Q >= R:
                continue
            V = W[:s]
            C = W[s:k]
            require(replay(Us - 1, V)[-1] == y, 'block deletion guard')
            require(replay(Q - 1, 'O' * j + V)[-1] == y, 'canonical block deletion')
            ac, cc, dc = affine(C)
            d = ac - dc
            require((d * D + denom * cc) % a == 0, 'anchor integrality')
            anchor = (d * D + denom * cc) // a
            require(Us * dc == ac * U + anchor, 'clock deletion identity')
            hits.append({'R': R, 'i': i, 'w': w, 'U': U, 'Q': Q, 'Us': Us, 'j': j, 'actual_clock': k, 'incoming_clock': s, 'meeting': y, 'A': V, 'C': C, 'p': C.count('O'), 'L': len(C), 'block_defect': d, 'block_carry': cc, 'anchor': anchor})
    return {'R': R, 'i': i, 'w': w, 'U': U, 'clocks': clocks, 'stopped_at': stop, 'checked': checked, 'canonical': canonical, 'hits': hits}

def main():
    start = time.monotonic()
    totals = {'originals': 0, 'checked': 0, 'canonical': 0, 'hits': 0}
    examples = []
    families = {}
    for R in range(4, 500001, 2):
        if R % 3:
            i = vp(R, 2)
            if i < 2:
                continue
            result = sources(i, R >> i)
            totals['originals'] += 1
            for key in ['checked', 'canonical']:
                totals[key] += result[key]
            totals['hits'] += len(result['hits'])
            for hit in result['hits']:
                key = hit['A'] + ' / ' + hit['C']
                families[key] = families.get(key, 0) + 1
                if len(examples) < 30:
                    examples.append(hit)
    calibrations = []
    for i, w, clocks in [(10, 186952723, 28), (11, 241274545, 36), (14, 50912252195, 120), (7, 257, 80)]:
        calibrations.append(sources(i, w, clocks))
    require(any((h['Q'] == 129367632896 for h in calibrations[0]['hits'])), 'known early incoming donor not recovered')
    result = {'scope': {'rank_bound': 500000, 'actual_clock': 80}, 'totals': totals, 'examples': examples, 'families': families, 'fixed_originals': calibrations, 'seconds': time.monotonic() - start}
    (OUT / (Path(__file__).stem + '.json')).write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({'totals': totals, 'families': families, 'examples': examples[:4], 'fixed_originals': calibrations, 'seconds': result['seconds']}, indent=2), flush=True)
if __name__ == '__main__':
    main()
