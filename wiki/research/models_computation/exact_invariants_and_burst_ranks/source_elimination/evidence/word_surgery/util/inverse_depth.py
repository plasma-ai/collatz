"""Exact bounded incoming clocks on unchanged original-rank fixtures.

Every native inverse word of at most the stated clock is visited. At each
vertex the full ternary valuation extracts a canonical odd-only head, whose
odd segment is not charged to the displayed inverse clock. That segment
need not be a complete forward odd run when the vertex is odd. This is a finite test, not a
bound on the complete inverse frontier.
"""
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

def search(y, R, depth):
    counts = [0] * (depth + 1)
    checks = [0] * (depth + 1)
    stack = [(y, 0, 0)]
    best = None
    first_hit = None
    while stack:
        z, d, code = stack.pop()
        counts[d] += 1
        if z % 2 or z % 3 == 2:
            k = vp(z + 1, 3)
            Q = (z + 1) // 3 ** k << k
            checks[d] += 1
            if best is None or Q < best['Q']:
                V = ''.join(('O' if code >> j & 1 else 'E' for j in range(d)))
                word = 'O' * k + V
                require(Q % 2 == 0 and Q % 3 != 0, 'canonical parity')
                require(rho(Q - 1) == Q, 'canonical normalization')
                require(replay(Q - 1, word)[-1] == y, 'inverse path replay')
                best = {'Q': Q, 'state': z, 'inverse_clock': d, 'initial_odds': k, 'word': word}
                if Q < R and first_hit is None:
                    first_hit = dict(best)
                    print(json.dumps({'first_hit': first_hit}), flush=True)
        if d == depth:
            continue
        stack.append((z << 1, d + 1, code << 1))
        if z % 3 == 2:
            stack.append(((2 * z - 1) // 3, d + 1, code << 1 | 1))
    return {'endpoint': y, 'original_rank': R, 'depth': depth, 'counts': counts, 'normalized_checks': checks, 'best': best, 'first_hit': first_hit}

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--i', type=int, default=11)
    parser.add_argument('--w', type=int, default=241274545)
    parser.add_argument('--clock', type=int, default=20)
    parser.add_argument('--depth', type=int, default=44)
    parser.add_argument('--output', required=True)
    args = parser.parse_args()
    start = time.monotonic()
    R = (1 << args.i) * args.w
    U = 3 ** args.i * args.w
    states, W = trace(U - 1, args.clock)
    result = search(states[-1], R, args.depth)
    result.update({'i': args.i, 'w': args.w, 'actual_clock': args.clock, 'actual_word': W, 'forward_paid': [(j, rho(z)) for j, z in enumerate(states) if rho(z) < R], 'seconds': time.monotonic() - start})
    Path(args.output).write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result, indent=2), flush=True)
if __name__ == '__main__':
    main()
