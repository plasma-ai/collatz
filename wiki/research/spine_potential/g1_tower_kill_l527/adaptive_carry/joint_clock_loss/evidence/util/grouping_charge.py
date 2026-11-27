"""Exact strengthening and localization of the ternary surplus charge."""

from checks import require
import json
import random
import sys
from math import gcd, prod
from pathlib import Path


from chain import chain, out, realizer, set_partitions, v2, v3, word_from_blocks


def check(ch, groups):
    ys = [sum(ch["terms"][i] for i in group) for group in groups]
    C = gcd(*ys)
    raw = (1 << v2(C)) * prod(out(y) for y in ys)
    bank = next(group for group in groups if 0 in group)
    b = max((i - 1 for i in bank if i), default=-1)
    other = [group for group in groups if 0 not in group]
    U = [min(group)-1 for group in other if min(group)-1 > b]
    first_tolls = prod(ch["A"][min(group)-1] for group in other)
    Gamma = 0
    potentially_excess = 0
    for group, y in zip(groups, ys):
        if group == [0]:
            continue
        last = max(i-1 for i in group if i)
        nu = v3(ch["A"][last])
        excess = v3(y) - ch["alpha"][last]
        Gamma += excess
        if nu < ch["Dl"][last] or len(group) == 1:
            require(excess == nu, 'grouping_charge: excess == nu')
        elif excess > nu:
            potentially_excess += 1
    coverage = ch["D"] - sum(ch["Dl"][i] for i in U)
    require(raw * 3**Gamma >= out(ch["banks"][0]) * 3**coverage * first_tolls, "grouping_charge: raw * 3 ** Gamma >= out(ch['banks'][0]) * 3 ** coverage * first_tolls")
    depth_coverage = ch["D"] - sum(ch["Dl"][i]-ch["o"][i] for i in U)
    require(raw * 3**Gamma >= out(ch["banks"][0]) * 3**depth_coverage, "grouping_charge: raw * 3 ** Gamma >= out(ch['banks'][0]) * 3 ** depth_coverage")
    for d, o, G, A in zip(ch["Dl"], ch["o"], ch["G"], ch["A"]):
        require(A >= 3**o, 'grouping_charge: A >= 3 ** o')
        require(A >= 1 << (G-1), 'grouping_charge: A >= 1 << G - 1')
        require(A < (3**o) * (1 << G), 'grouping_charge: A < 3 ** o * (1 << G)')
        require(A < (3**o) * (1 << (G-o)), 'grouping_charge: A < 3 ** o * (1 << G - o)')
        if v3(A) >= d:
            # Exact form of the stronger even-letter count bound.
            require((1 << (G-o)) > 3**(d-o), 'grouping_charge: 1 << G - o > 3 ** (d - o)')
    return potentially_excess


if __name__ == "__main__":
    rng = random.Random(3781)
    count = overflow = 0
    for trial in range(100):
        k = rng.randint(2, 6)
        ds = [rng.randint(1, 12) for _ in range(k+1)]
        sts = []
        for _ in range(k):
            G = rng.randint(1, 10)
            sts.append([0] if G == 1 else [0] + [rng.randrange(2) for _ in range(G-2)] + [0])
        M = (realizer(word_from_blocks(ds, sts + [[0]])) + 1) >> ds[0]
        ch = chain(ds, sts, M)
        for r in [2, 3]:
            for groups in set_partitions(list(range(k+1)), r):
                overflow += check(ch, groups)
                count += 1
    for t in [2, 4, 20]:
        ch = chain([1, 1, 1], [[0,0], [0]], 8*3**(t-1)-1)
        overflow += check(ch, [[0,1], [2]])
        count += 1
    burst = list(map(int, "0010011001001000000"))
    for t in [398, 910]:
        ch = chain([7,20,7], [burst, [0,0,0]], (3**t << 39)-1)
        overflow += check(ch, [[0,1], [2]])
        count += 1
    print(json.dumps(dict(partitions=count, excess_groups=overflow)), flush=True)
