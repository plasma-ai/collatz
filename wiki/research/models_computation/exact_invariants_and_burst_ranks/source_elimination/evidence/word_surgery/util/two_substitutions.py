"""Look for a coordinated two-letter payment before elementary payments."""
from pathlib import Path
OUT = Path(__file__).resolve().parents[1] / 'output'
OUT.mkdir(exist_ok=True)
import argparse
import json
import sys
import time
from pathlib import Path
sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
from arithmetic import replay, require, rho, trace, vp
from arithmetic import affine

def elementary(n, R):
    k = vp(n + 1, 3)
    Q = (n + 1) // 3 ** k << k
    return rho(n) < R or (Q % 2 == 0 and Q < R)

def scan(limit, max_clock):
    stats = {'originals': 0, 'unpaid_clocks': 0, 'mutations': 0, 'native_canonical_pairs': 0, 'paying_pairs': 0}
    hits = []
    for R in range(4, limit + 1, 2):
        if R % 3 == 0:
            continue
        i = vp(R, 2)
        if i < 2:
            continue
        w = R >> i
        U = 3 ** i * w
        states, full = trace(U - 1, max_clock)
        stats['originals'] += 1
        for clock, y in enumerate(states):
            if elementary(y, R) or (clock >= 2 and full[:2] == 'EE'):
                break
            stats['unpaid_clocks'] += 1
            if clock < 3:
                continue
            W = full[:clock]
            for j in range(1, clock - 1):
                V = list(W)
                for pos in (j, clock - 1):
                    V[pos] = 'O' if V[pos] == 'E' else 'E'
                V = ''.join(V)
                stats['mutations'] += 1
                a, c, D = affine(V)
                N = D * y - c + a
                if N <= 0 or N % 2 == 0 or N % (3 * a):
                    continue
                Us = N // a
                v = vp(Us, 3)
                Q = Us // 3 ** v << v
                stats['native_canonical_pairs'] += 1
                if Q >= R:
                    continue
                require(replay(Us - 1, V)[-1] == y, 'native splice')
                require(replay(Q - 1, 'O' * v + V)[-1] == y, 'canonical literal merger')
                require(rho(Q - 1) == Q, 'canonical rank')
                stats['paying_pairs'] += 1
                hit = {'R': R, 'i': i, 'w': w, 'U': U, 'Q': Q, 'Us': Us, 'clock': clock, 'meeting': y, 'W': W, 'V': V, 'changed_positions': [j, clock - 1], 'changes': [W[j] + V[j], W[-1] + V[-1]], 'actual_states': states[:clock + 1]}
                if len(hits) < 40:
                    hits.append(hit)
                    print(json.dumps(hit), flush=True)
    return {'rank_limit': limit, 'max_actual_clock': max_clock, 'stats': stats, 'examples': hits}

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--limit', type=int, default=200000)
    parser.add_argument('--clock', type=int, default=64)
    args = parser.parse_args()
    start = time.monotonic()
    result = scan(args.limit, args.clock)
    result['seconds'] = time.monotonic() - start
    (OUT / (Path(__file__).stem + '.json')).write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({'stats': result['stats'], 'seconds': result['seconds']}), flush=True)
if __name__ == '__main__':
    main()
