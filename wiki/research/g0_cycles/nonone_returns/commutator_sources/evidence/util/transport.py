"""Complete monotone block accounting, including changing multiplicities."""

from itertools import product
from pathlib import Path
from random import Random
import json

from .arithmetic import need, rho, word

HERE = Path(__file__).resolve().parents[1] / 'output'
COST = {(0, 1): 126, (0, 2): 378, (1, 1): 252, (1, 2): 756}


def dominated(a, b):
    if len(a) != len(b) or sum(a) != sum(b):
        return False
    d = 0
    for x, y in zip(a, b):
        d += y - x
        if d < 0:
            return False
    return True


def transport(a, b, pre=(), suf=()):
    need(dominated(a, b), 'comparable same-count paired words')
    cur = list(a)
    initial = rho(word(pre) + word(cur) + word(suf))
    total = steps = 0
    while cur != list(b):
        difference = 0
        selected = None
        for j in range(len(cur) - 1):
            difference += b[j] - cur[j]
            if difference > 0 and cur[j] < 2 and cur[j + 1] > 0:
                selected = j
                break
        need(selected is not None, 'a deficit admits an adjacent unit transfer')
        j = selected
        left, right = cur[j], cur[j + 1]
        prefix = word(pre) + word(cur[:j])
        suffix = word(cur[j + 2 :]) + word(suf)
        charge = COST[left, right] * (1 << sum(prefix)) * 3 ** len(suffix)
        need(charge > 0, 'no signed cancellation on a monotone path')
        total += charge
        cur[j] += 1
        cur[j + 1] -= 1
        need(dominated(cur, b), 'the transfer does not pass the target')
        steps += 1
    need(
        initial - rho(word(pre) + word(cur) + word(suf)) == total,
        'actual contextual charges telescope',
    )
    return steps


def main():
    local = []
    for (a, b), c in COST.items():
        need(
            rho(word([a, b])) - rho(word([a + 1, b - 1])) == c,
            'local unit-transfer constant',
        )
        local.append(dict(before=[a, b], after=[a + 1, b - 1], charge=c))
    comparisons = steps = 0
    for n in range(1, 6):
        groups = {}
        for a in product(range(3), repeat=n):
            groups.setdefault(sum(a), []).append(a)
        for group in groups.values():
            for a in group:
                for b in group:
                    if not dominated(a, b):
                        continue
                    x, y = word(a), word(b)
                    height = 0
                    for e, f in zip(x, y):
                        height += e - f
                        need(
                            height >= 0,
                            'label dominance gives exponent-prefix dominance',
                        )
                    steps += transport(a, b)
                    comparisons += 1
    rng = Random(20261032)
    random_checks = 0
    for _ in range(600):
        n = rng.randrange(2, 42)
        b = [rng.randrange(3) for _ in range(n)]
        S = sum(b)
        # The minimal cumulative-label word dominates every expanded word.
        a = [0] * (n - (S + 1) // 2) + ([1] if S % 2 else []) + [2] * (S // 2)
        need(
            dominated(a, b), 'the extreme zero/one/two word is an upper numerator bound'
        )
        pre = [rng.randrange(3) for _ in range(rng.randrange(8))]
        suf = [rng.randrange(3) for _ in range(rng.randrange(8))]
        steps += transport(a, b, pre, suf)
        # Reversal turns the lower extremum into another monotone comparison.
        bottom = list(reversed(a))
        need(dominated(b, bottom), 'the reverse extreme is a lower numerator bound')
        steps += transport(b, bottom, pre, suf)
        random_checks += 2
    out = dict(
        local_moves=local,
        exhaustive_comparisons=comparisons,
        arbitrary_context_comparisons=random_checks,
        actual_transfers=steps,
    )
    (HERE / 'transport.json').write_text(json.dumps(out, indent=2) + '\n')
    print(json.dumps(out))


if __name__ == '__main__':
    main()
