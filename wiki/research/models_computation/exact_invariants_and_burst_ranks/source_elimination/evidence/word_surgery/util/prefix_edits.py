"""Exact changed-word decoder at selected original meeting windows."""
from pathlib import Path
OUT = Path(__file__).resolve().parents[1] / 'output'
OUT.mkdir(exist_ok=True)
import itertools, json, sys, time
from pathlib import Path
sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
from three_runs import trace, vp, replay, rho, require
from arithmetic import affine, controlled_replay

def decode(y, R, V):
    a, c, D = affine(V)
    q = V.count('O')
    N = D * y - c + a
    if N <= 0 or N % 2 == 0:
        return None
    v = vp(N, 3)
    if v <= q:
        return None
    U = N // a
    Q = 2 ** (v - q) * (N // 3 ** v)
    if Q >= R:
        return None
    require(replay(U - 1, V)[-1] == y, 'native endpoint failure')
    require(Q > 0 and Q % 2 == 0 and Q % 3 and (rho(Q - 1) == Q), 'canonical failure')
    j = vp(Q, 2)
    require(3 ** j * (Q // 2 ** j) == U, 'head-to-endpoint failure')
    require(replay(Q - 1, 'O' * j + V)[-1] == y, 'literal source failure')
    return {'Q': Q, 'U_source': U, 'initial_odds': j, 'word': V, 'head_word': 'O' * j + V, 'carry_difference_valuation': v, 'word_odds': q}

def variants(W):
    if not W:
        return
    for k in (1, 2, 3):
        for positions in itertools.combinations(range(1, len(W)), k):
            a = list(W)
            for j in positions:
                a[j] = 'O' if a[j] == 'E' else 'E'
            yield (''.join(a), {'kind': 'flips', 'positions': positions})
    raw = {}
    for j in range(1, len(W) + 1):
        for letter in 'EO':
            V = W[:j] + letter + W[j:]
            raw.setdefault(V, {'kind': 'insertion', 'position': j, 'letter': letter})
    for j in range(1, len(W)):
        V = W[:j] + W[j + 1:]
        raw.setdefault(V, {'kind': 'deletion', 'position': j})
    for V, description in raw.items():
        yield (V, description)
        for j in range(1, len(V)):
            other = V[:j] + ('E' if V[j] == 'O' else 'O') + V[j + 1:]
            yield (other, {'kind': 'edit_and_flip', 'edit': description, 'flip': j})

def main():
    calibration = decode(425, 224, 'EO')
    require(calibration is not None and calibration['Q'] == 112, 'single-flip calibration')
    require(all((rho(n) >= 224 for n in [1700, 850, 425])), 'calibration already forward-paid')
    originals = [(11, 241274545, 36), (14, 50912252195, 40), (10, 186952723, 28), (7, 257, 20)]
    results = []
    started = time.monotonic()
    for i, w, window in originals:
        R = 2 ** i * w
        U = 3 ** i * w
        states, W = trace(U - 1, window)
        first_forward = next((j for j, y in enumerate(states) if rho(y) < R), None)
        rows = []
        for clock in range(1, window + 1):
            seen = set()
            hits = []
            for V, description in variants(W[:clock]):
                if V in seen:
                    continue
                seen.add(V)
                hit = decode(states[clock], R, V)
                if hit:
                    hit['operation'] = description
                    hits.append(hit)
            if hits:
                best = min(hits, key=lambda z: z['Q'])
                rows.append({'clock': clock, 'y': states[clock], 'tested_words': len(seen), 'hit_count': len(hits), 'best': best, 'before_forward': first_forward is None or clock < first_forward})
            print(json.dumps({'R': R, 'clock': clock, 'tested_words': len(seen), 'hits': len(hits)}), flush=True)
        results.append({'i': i, 'w': w, 'R': R, 'U': U, 'window': window, 'actual_word': W, 'first_forward': first_forward, 'rows': rows})
    output = {'calibration': calibration, 'results': results, 'seconds': time.monotonic() - started}
    (OUT / (Path(__file__).stem + '.json')).write_text(json.dumps(output, indent=2) + '\n')
    print(json.dumps(output, indent=2), flush=True)
if __name__ == '__main__':
    main()
