"""Repair block-charge failures with bounded prefix loss and literal letters."""

from storage import output_path
from pathlib import Path
import json
from hard_fibers import carry
from block_charge import baseline, verify_target


def search(v, G, radius):
    n = len(v)
    prefix = [0]
    for a in v:
        prefix.append(prefix[-1] + a)
    failed = set()
    visits = 0

    def visit(i, previous, c, w, losses):
        nonlocal visits
        key = (i, previous, c % G)
        if key in failed:
            return None
        visits += 1
        cnew = 3 * c + 2 ** (prefix[i] - previous)
        if i == n - 1:
            if cnew % G == 0:
                return (tuple(w + [v[i] + previous]), losses + [0])
        else:
            for loss in range(min(radius, v[i] + previous - 1), -1, -1):
                hit = visit(
                    i + 1, loss, cnew, w + [v[i] + previous - loss], losses + [loss]
                )
                if hit is not None:
                    return hit
        failed.add(key)
        return None

    hit = visit(0, 0, 0, [], [])
    if hit is not None:
        w, losses = hit
        if not (len(w) == len(v) and min(w) >= 1 and (sum(w) == sum(v))):
            raise RuntimeError(
                'Failed obligation: len(w) == len(v) and min(w) >= 1 and (sum(w) == sum(v))'
            )
        if not (carry(w) <= carry(v) and carry(w) % G == 0):
            raise RuntimeError(
                'Failed obligation: carry(w) <= carry(v) and carry(w) % G == 0'
            )
        old_prefix = new_prefix = 0
        for a, b, loss in zip(v, w, losses):
            old_prefix += a
            new_prefix += b
            if not 0 <= old_prefix - new_prefix == loss <= radius:
                raise RuntimeError(
                    'Failed obligation: 0 <= old_prefix - new_prefix == loss <= radius'
                )
    return (hit, visits, len(failed))


def main():
    data = json.loads(output_path('block_charge.json').read_text())
    sources = [r['source'] for r in data['joint_failures'] + data['hard']]
    reports = []
    for s in sources:
        w = tuple(s['word'])
        ell = 0
        for a in reversed(w):
            if a != 2:
                break
            ell += 1
        trials = []
        accepted = None
        for radius in (1, 2, 3):
            for k in range(2, ell + 1):
                v = baseline(w, k)
                hit, visits, dead = search(v, s['G'], radius)
                t = dict(
                    radius=radius,
                    k=k,
                    visits=visits,
                    failed_states=dead,
                    success=hit is not None,
                )
                if hit is not None:
                    target, losses = hit
                    t['target'] = verify_target(s, target)
                    t['losses'] = losses
                    accepted = t
                trials.append(t)
                if accepted is not None:
                    break
            if accepted is not None:
                break
        report = dict(source=s, trials=trials, accepted=accepted)
        reports.append(report)
        print(
            'REPAIR',
            s['N'],
            s['A'],
            s['G'],
            {k: accepted[k] for k in ('radius', 'k', 'visits')} if accepted else None,
            flush=True,
        )
    output_path('bounded_drop.json').write_text(json.dumps(reports, indent=2) + '\n')


if __name__ == '__main__':
    main()
