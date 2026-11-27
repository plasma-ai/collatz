"""Literal minimum-dip block twists with exact full-divisor charge repair."""

from storage import output_path
from math import gcd
from pathlib import Path
import json
from hard_fibers import carry, necklaces, minimum_source


def J(k):
    return 6**k + 3**k - 2 * 4**k


def baseline(w, k):
    if not tuple(w[-k:]) == (2,) * k:
        raise RuntimeError('Failed obligation: tuple(w[-k:]) == (2,) * k')
    rest = tuple(w[:-k])
    if not rest:
        raise RuntimeError('Failed obligation: rest')
    return (1,) * k + rest[:-1] + (rest[-1] + k,)


def charges(w):
    n = len(w)
    s = 0
    result = []
    for i, a in enumerate(w):
        s += a
        if i < n - 1 and a >= 2:
            result.append((i, 3 ** (n - i - 2) * 2 ** (s - 1)))
    return result


def subset_sums(ch, G):
    masks = {0: 0}
    for j, (_, delta) in enumerate(ch):
        for residue, mask in list(masks.items()):
            masks.setdefault((residue + delta) % G, mask | 1 << j)
    return masks


def change(w, ch, mask):
    w = list(w)
    for j, (i, _) in enumerate(ch):
        if mask >> j & 1:
            w[i] -= 1
            w[i + 1] += 1
    if not min(w) >= 1:
        raise RuntimeError('Failed obligation: min(w) >= 1')
    return tuple(w)


def verify_target(s, v):
    C = carry(v)
    n, A, G, D = (s[k] for k in ('N', 'A', 'G', 'D'))
    if not (len(v) == n and sum(v) == A and (0 < C < s['C']) and (C % G == 0)):
        raise RuntimeError(
            "Failed obligation: len(v) == n and sum(v) == A and (0 < C < s['C']) and (C % G == 0)"
        )
    y, d = (C // G, D // G)
    start = y
    states = []
    for a in v:
        if not (y > 0 and y % 2 == 1):
            raise RuntimeError('Failed obligation: y > 0 and y % 2 == 1')
        states.append(y)
        t = 3 * y + d
        if not (t & -t).bit_length() - 1 == a:
            raise RuntimeError('Failed obligation: (t & -t).bit_length() - 1 == a')
        y = t >> a
    if not y == start:
        raise RuntimeError('Failed obligation: y == start')
    lam = C // G * pow(s['Y'], -1, d) % d if d > 1 else 1
    if lam == 0:
        lam = d
    mu = (C // G - lam * s['Y']) // d
    if not lam * s['C'] + mu * D == C:
        raise RuntimeError("Failed obligation: lam * s['C'] + mu * D == C")
    return dict(word=v, C=C, Y=C // G, minimum_Y=min(states), d=d, affine=[lam, mu])


def attempt(s):
    w = tuple(s['word'])
    ell = 0
    for a in reversed(w):
        if a != 2:
            break
        ell += 1
    if not ell >= 2:
        raise RuntimeError('Failed obligation: ell >= 2')
    trials = []
    for k in range(2, ell + 1):
        v = baseline(w, k)
        c = carry(v)
        G = s['G']
        rest = w[:-k]
        rotated = (2,) * k + rest
        if not 2**k * c - carry(rotated) == 3 ** len(rest) * J(k):
            raise RuntimeError(
                'Failed obligation: 2 ** k * c - carry(rotated) == 3 ** len(rest) * J(k)'
            )
        if not c < s['C']:
            raise RuntimeError("Failed obligation: c < s['C']")
        if not (c % G == 0) == (J(k) % G == 0):
            raise RuntimeError('Failed obligation: (c % G == 0) == (J(k) % G == 0)')
        ch = charges(v)
        masks = subset_sums(ch, G)
        hit = masks.get(c % G)
        t = dict(
            k=k,
            J=J(k),
            baseline_C=c,
            baseline_word=v,
            charged_positions=len(ch),
            residues_reached=len(masks),
            single=c % G == 0,
            joint=hit is not None,
        )
        if hit is not None:
            target = change(v, ch, hit)
            if not carry(target) == c - sum(
                (delta for j, (_, delta) in enumerate(ch) if hit >> j & 1)
            ):
                raise RuntimeError(
                    'Failed obligation: carry(target) == c - sum((delta for j, (_, delta) in enumerate(ch) if hit >> j & 1))'
                )
            t['target'] = verify_target(s, target)
            t['mask'] = hit
        trials.append(t)
    return dict(
        source=s,
        trials=trials,
        single=any((t['single'] for t in trials)),
        joint=any((t['joint'] for t in trials)),
    )


def main():
    small = []
    for n in range(2, 17):
        for w in necklaces(n):
            if 2 ** sum(w) <= 3**n:
                continue
            small.append(attempt(minimum_source(w)))
    hard = json.loads(output_path('hard_fibers_28_1000000_1000.json').read_text())
    hard = [
        attempt(
            {k: v for k, v in s.items() if k not in ('targets', 'BC_counterexample')}
        )
        for s in hard['candidates']
    ]
    failed = [s for s in small if not s['joint']]
    singles = sum((s['single'] for s in small))
    result = dict(
        small_count=len(small),
        single_successes=singles,
        joint_successes=len(small) - len(failed),
        joint_failures=failed,
        hard=hard,
        first_repair=next((s for s in small if s['joint'] and (not s['single'])), None),
    )
    if not len(small) == 2205:
        raise RuntimeError('Failed obligation: len(small) == 2205')
    output_path('block_charge.json').write_text(json.dumps(result, indent=2) + '\n')
    print(
        'SMALL',
        len(small),
        'single',
        singles,
        'joint',
        len(small) - len(failed),
        'failures',
        len(failed),
    )
    if failed:
        print('FIRST_FAILURE', json.dumps(failed[0]))
    print('FIRST_REPAIR', json.dumps(result['first_repair']))
    print('HARD', [(s['source']['G'], s['single'], s['joint']) for s in hard])


if __name__ == '__main__':
    main()
