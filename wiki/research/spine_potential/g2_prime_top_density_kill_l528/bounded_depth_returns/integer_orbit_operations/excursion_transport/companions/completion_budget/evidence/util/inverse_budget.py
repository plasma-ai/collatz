"""First test: pay local controlled endpoints with varying inverse sources."""
from fractions import Fraction as F
from pathlib import Path
import json
from projective_windows import need, orbit, step

HERE = Path(__file__).resolve().parent.parent


def inverse_best(y, horizon):
    # Each row is an actual positive predecessor and its exact forward word.
    frontier = [(y, 0, '')]
    best = (F(1), y, '', 0)
    counts = [1]
    for length in range(1, horizon+1):
        following = []
        for x, odd, word in frontier:
            following.append((2*x, odd, '0'+word))
            if x % 3 == 2:
                following.append(((2*x-1)//3, odd+1, '1'+word))
        frontier = following
        counts.append(len(frontier))
        need(len(frontier) <= 500000, 'finite inverse first-test cap exceeded')
        for x, odd, word in frontier:
            p = F(3**odd, 2**length)
            if p > best[0]:
                best = (p, x, word, odd)
    p, source, word, odd = best
    x = source
    for b in word:
        need(x % 2 == int(b), 'inverse word is not literal')
        x = step(x)
    need(x == y and p == F(3**odd, 2**len(word)), 'inverse payment mismatch')
    return dict(source=source, word=word, length=len(word), odd_count=odd,
                multiplier=str(p), nodes=sum(counts), frontier_counts=counts)


def main(config, output):
    data = json.loads((output/'projective_windows.json').read_text())
    n, original = data['sources']
    xs, _ = orbit(n)
    ys, _ = orbit(original)
    results = []
    for row in data['windows']:
        t, r = row['t'], row['r']
        x, px = xs[t]
        y, py = ys[r]
        best = inverse_best(y, config["inverse_horizon"])
        p = F(best['multiplier'])
        old = row['source_cap_9_10']
        need(old is not None, 'input window has no capped witness')
        a = F(old['slope'])
        C = a*px/p
        budget = F(y+1)/p
        available = F(9, 10)*(x+1)/px
        # A new predecessor need not improve the retained long original path;
        # the first test records that distinction instead of assuming success.
        accepted = C <= F(9, 10)
        if accepted:
            need(best['source']+1 <= budget <= available,
                 'accepted inverse source escaped the uniform sublevel')
        result = dict(t=t, old_r=r, endpoint=y, inverse=best,
                      normalized_C=str(C), completion_budget=str(budget),
                      input_budget=str(available), accepted=accepted,
                      cheaper_than_original=p>py,
                      unchanged_local_gap_ratio=old['ratio'])
        results.append(result)
        print(json.dumps({k: v for k, v in result.items() if k != 'inverse'}
                         | {'source': best['source'], 'length': best['length'],
                            'nodes': best['nodes']}), flush=True)
    (output/'inverse_budget_first_test.json').write_text(json.dumps(dict(
        original_sources=[n, original], maximum_inverse_length=32,
        results=results,
        scope='Complete inverse enumeration only through length 32 at eight fixed ordinary endpoints; no cofinal or arbitrary-source assertion'),
        indent=2)+'\n')
