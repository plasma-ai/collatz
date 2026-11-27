"""Search exact predecessors for failure of the endpoint-only payment rule.

Q_c uses the last point of the original shifted window if X_c(n)>0.
The optional floating score is only a beam choice, never a test of Q or P.
"""
from functools import cache
import json
import math
import sys
from pathlib import Path
import argparse

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from util.checks import require
from util.horizon import horizon, local, rank_jump, step

def search(seed, c, width, depth, mode='margin'):

    @cache
    def lam(n):
        return local(n, c)[0]

    @cache
    def rank(n):
        return n ** 10 << lam(n)

    @cache
    def endpoint(n):
        h = horizon(n, c)
        x, A, t = (n, 0, 0)
        while True:
            y, a = step(x)
            if A + a > h:
                return (x, t, A)
            x, A, t = (y, A + a, t + 1)
    beam = [seed]
    best, tested, events, irrelevant_failures = (None, 0, 0, 0)
    largest_gain_rate = None
    for j in range(1, depth + 1):
        candidates = []
        for n in beam:
            if n % 3 == 0:
                continue
            end, length, budget = endpoint(n)
            re = rank(end)
            for a in range(1, 7):
                p, r = divmod((n << a) - 1, 3)
                if r or p == 1:
                    continue
                require(step(p) == (n, a), 'step(p) == (n, a)')
                rp = rank(p)
                X = max(0, 19 - 10 * a + lam(n) - lam(p))
                tested += 1
                events += int(X > 0)
                margin = math.log2(rp) - math.log2(re)
                relative_margin = margin / math.log2(p)
                score = p if mode == 'size' else relative_margin
                row = dict(n=str(p), child=str(n), generation=j, endpoint=str(end), length=1 + length, X=X, margin_bits=margin, score=relative_margin, initial_rank_bits=rp.bit_length(), endpoint_rank_bits=re.bit_length())
                gain = 19 * (1 + length) - 10 * (a + budget) + lam(end) - lam(p)
                if mode == 'growth':
                    score = -gain / (1 + length)
                if X > 0 and (largest_gain_rate is None or gain * largest_gain_rate['T'] > largest_gain_rate['gain'] * (1 + length)):
                    largest_gain_rate = dict(n=str(p), endpoint=str(end), T=1 + length, gain=gain, X=X)
                if X > 0 and (best is None or relative_margin < best['score']):
                    best = row
                if rp <= re:
                    if X > 0:
                        row['P_test'] = rank_jump(p, c)
                        return dict(seed=str(seed), c=c, mode=mode, tested=tested, events=events, Q_failure=row, largest_gain_rate=largest_gain_rate, irrelevant_failures=irrelevant_failures)
                    irrelevant_failures += 1
                if p % 3:
                    candidates.append((score, p, X))
        if mode in ('hybrid', 'growth'):
            selected = {p for _, p, _ in sorted(candidates, key=lambda row: row[1])[:width // 2]}
            for _, p, _ in sorted(candidates, key=lambda row: (row[2] == 0, row[0])):
                selected.add(p)
                if len(selected) >= width:
                    break
            beam = sorted(selected)
        else:
            candidates.sort()
            beam = [p for _, p, _ in candidates[:width]]
        if not beam:
            break
    return dict(seed=str(seed), c=c, mode=mode, tested=tested, events=events, Q_failure=None, best=best, depth=j, irrelevant_failures=irrelevant_failures, largest_gain_rate=largest_gain_rate, rank_cache=rank.cache_info().currsize)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--seed', type=int, default=270271)
    parser.add_argument('--c', type=int, default=8)
    parser.add_argument('--width', type=int, default=128)
    parser.add_argument('--depth', type=int, default=500)
    parser.add_argument('--mode', choices=['margin', 'size', 'hybrid', 'growth'], default='growth')
    parser.add_argument('--outdir', type=Path, default=HERE/'output')
    args = parser.parse_args()
    if args.seed < 3 or args.seed % 2 == 0 or min(args.c, args.width, args.depth) < 1:
        parser.error('use an odd seed >=3 and positive c, width and depth')
    result = search(args.seed, args.c, args.width, args.depth, args.mode)
    args.outdir.mkdir(parents=True, exist_ok=True)
    output = args.outdir/('inverse_'+args.mode+'.json')
    output.write_text(json.dumps(result, indent=2)+'\n')
    print('Finite search result written to', output)
    print('Candidates:', result['tested'], 'positive defects:', result['events'])
    print('Endpoint counterexample found:', result['Q_failure'] is not None)
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
