"""Exact first test of an unpriced collision in the L7769 feature class."""
import json

from .checks import need


def scan(limit=200000, horizon=800):
    checked = collisions = 0
    best = None
    for m in range(1, limit + 1):
        x, odd = m, 0
        cores = {}
        for u in range(horizon + 1):
            if 3**odd < 2**u:
                break
            if u % 4 == 0:
                y = x + 1
                k = (y & -y).bit_length() - 1
                n = y >> k
                if n in cores:
                    for v, kv, ov in cores[n]:
                        collisions += 1
                        if k > kv:
                            lhs = 3**(odd - ov) * (v + 1)
                            rhs = 2**(u - v) * (u + 1)
                            row = dict(m=m, v=v, u=u, n=n, kv=kv, ku=k,
                                       ov=ov, ou=odd, lhs=lhs, rhs=rhs)
                            if lhs > rhs:
                                print(json.dumps(dict(kind="OBSTRUCTION", **row)))
                                need(False, "recorded collision-free domain")
                            best = row
                cores.setdefault(n, []).append((u, k, odd))
                checked += 1
            odd += x % 2
            x = (3*x + 1)//2 if x % 2 else x//2
    need(checked == 289876 and collisions == 0, "declared finite core scan")
    print(json.dumps(dict(limit=limit, horizon=horizon, checked=checked,
                          collisions=collisions, last_increasing_collision=best)))


def run():
    scan()
