from math import gcd

def seeds(seed_max=100_000):
    s = set(range(1, seed_max))
    s |= {27, 703, 26_623, 908_577_341, 670_617_279, 2**20-1, 2**20-3, 2**20-5,
          2**24-3, 2**24-5, 2**31-1, 2**61-1, 2**89-1, 2**101-1, 2**127-1,
          46_856_990_301_342_269}
    s |= {2**n - off for n in range(2, 201) for off in (1, 3, 5)
          if 2**n - off >= 1 and (2**n - off) & 1}
    return sorted(s)

def strip2(n):
    while n % 2 == 0:
        n //= 2
    return n

def hops_of(seed):
    """Yield (m, g, m') for every T-anchor hop from seed until the anchor at 1."""
    x = seed
    while x % 2 == 0:
        x //= 2
    m = strip2(x + 1)
    if x == 1:
        return
    while True:
        y = 3 * x + 1
        h = 0
        while y % 2 == 0:
            y //= 2
            h += 1
        x = y
        if h >= 2:            # T-anchor: preceded by an even T-value
            mp = strip2(x + 1)
            yield m, h - 1, mp
            m = mp
            if x == 1:
                return

def main():
    hops = cof_fail = exits = plus_control = gcd_gt1 = 0
    cls = {"g_ge_2_only": 0, "joint": 0, "bank_increase_g1": 0}
    for seed in seeds():
        for m, g, mp in hops_of(seed):
            hops += 1
            carry = 2**g - 1
            s = gcd(m, mp)
            if carry % s or (g == 1 and s != 1):
                cof_fail += 1
            if g == 1 and mp <= m:
                continue
            exits += 1
            if g >= 2 and mp > m:
                cls["joint"] += 1
            elif g >= 2:
                cls["g_ge_2_only"] += 1
            else:
                cls["bank_increase_g1"] += 1
            if s > 1:
                gcd_gt1 += 1
                if (2**g + 1) % s:
                    plus_control += 1
    print("anchor_hops", hops, "failures", cof_fail, "exits", exits, cls,
          "gcd>1 exits", gcd_gt1, "plus-control fires", plus_control)
    print("MATCH_PINNED", hops == 1_888_645 and cof_fail == 0
          and exits == 1_354_874 and cls == {"g_ge_2_only": 790_842,
          "joint": 197_827, "bank_increase_g1": 366_205} and plus_control > 0)

main()
