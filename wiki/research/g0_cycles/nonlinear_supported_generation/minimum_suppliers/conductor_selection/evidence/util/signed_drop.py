"""Allow prefix rises, charging their exact carry against the source dip."""

from storage import output_path
from pathlib import Path
import json
from block_charge import baseline, verify_target
from hard_fibers import carry


def search(v, G, radius, rise, cap):
    n = len(v)
    prefix = [0]
    for a in v:
        prefix.append(prefix[-1] + a)
    best = {}
    visits = 0

    def visit(i, previous, c, w, losses):
        nonlocal visits
        remaining = n - i
        s = prefix[i] - previous
        if prefix[-1] - s < remaining:
            return None
        lower = 3**remaining * c + 2**s * (3**remaining - 2**remaining)
        if lower >= cap:
            return None
        key = (i, previous, c % G)
        if key in best and best[key] <= c:
            return None
        best[key] = c
        visits += 1
        cnew = 3 * c + 2**s
        if i == n - 1:
            if v[i] + previous >= 1 and cnew % G == 0 and (cnew < cap):
                return (tuple(w + [v[i] + previous]), losses + [0])
            return None
        for loss in range(min(radius, v[i] + previous - 1), -rise - 1, -1):
            hit = visit(
                i + 1, loss, cnew, w + [v[i] + previous - loss], losses + [loss]
            )
            if hit is not None:
                return hit
        return None

    hit = visit(0, 0, 0, [], [])
    if hit is not None:
        w, losses = hit
        if not (len(w) == len(v) and min(w) >= 1 and (sum(w) == sum(v))):
            raise RuntimeError(
                'Failed obligation: len(w) == len(v) and min(w) >= 1 and (sum(w) == sum(v))'
            )
        if not (carry(w) < cap and carry(w) % G == 0):
            raise RuntimeError(
                'Failed obligation: carry(w) < cap and carry(w) % G == 0'
            )
        old_prefix = new_prefix = 0
        for a, b, loss in zip(v, w, losses):
            old_prefix += a
            new_prefix += b
            if not -rise <= old_prefix - new_prefix == loss <= radius:
                raise RuntimeError(
                    'Failed obligation: -rise <= old_prefix - new_prefix == loss <= radius'
                )
    return (hit, visits, len(best))


def main():
    data = json.loads(output_path('hard_fibers_28_1000000_1000.json').read_text())
    s = next((s for s in data['candidates'] if s['G'] == 91595))
    v = baseline(tuple(s['word']), 2)
    hit, visits, states = search(v, s['G'], 4, 1, s['C'])
    if not hit is not None:
        raise RuntimeError('Failed obligation: hit is not None')
    target, losses = hit
    result = dict(
        source=s,
        k=2,
        radius=4,
        rise=1,
        visits=visits,
        states=states,
        target=verify_target(s, target),
        losses=losses,
    )
    output_path('signed_drop.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({k: v for k, v in result.items() if k != 'source'}, indent=2))


if __name__ == '__main__':
    main()
