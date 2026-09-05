"""Independent block census: rebuilt from the corpus definitions only.

Definitions used (collatz/theory/spine_potential/L527_g1_tower_kill/_index.md,
collatz/theory/g1_tower/L379_break_rewrite_dissolved/_proof.md THEOREM U):

  T(x) = (3x+1)/2 for x odd, x/2 for x even.
  An ANCHOR is a time k with x_k odd and (k = 0 or x_{k-1} even);
  depth d = v2(x_k + 1), mantissa m = (x_k+1)/2^d (odd),
  even exit e = k + d, gap g = v2(3^d m - 1), next anchor at e + g.
  THEOREM U: m' 2^{d'+g} = 3^d m + (2^g - 1).
  Door regime hop: g = 1 and m' <= m.  Every other hop is a generalized exit.
  A nonempty block = maximal nonempty run of regime hops + the first exit hop.

Nothing is imported from the attack's driver.
"""
from __future__ import annotations

import json
import sys
from collections import Counter


def v2(n: int) -> int:
    return (n & -n).bit_length() - 1


def v3(n: int) -> int:
    c = 0
    while n % 3 == 0:
        n //= 3
        c += 1
    return c


def anchors(seed: int, step_cap: int = 500000):
    """Yield (d, m, g, d_next, m_next) hop tuples along the orbit to the first 1."""
    x = seed
    if x % 2 == 0:                     # walk down to the first odd point
        while x % 2 == 0:
            x //= 2
    steps = 0
    d = v2(x + 1)
    m = (x + 1) >> d
    while x != 1 and steps < step_cap:
        g = v2(3 ** d * m - 1)
        xn = (3 ** d * m - 1) >> g
        dn = v2(xn + 1)
        mn = (xn + 1) >> dn
        assert mn * 2 ** (dn + g) == 3 ** d * m + (2 ** g - 1), (seed, d, m, g)
        yield (d, m, g, dn, mn)
        steps += d + g
        x, d, m = xn, dn, mn


def orbit_states(seed: int) -> int:
    x, n = seed, 1
    while x != 1:
        x = (3 * x + 1) // 2 if x & 1 else x // 2
        n += 1
    return n


FIXED = [27, 703, 26623, 1048571, 1048573, 1048575, 16777211, 16777213,
         670617279, 908577341, 2147483647, 46856990301342269,
         2305843009213693951, 618970019642690137449562111,
         2535301200456458802993406410751,
         170141183460469231731687303715884105727]


def domain():
    seen = set()
    for n in range(1, 100000):
        seen.add(n)
    for n in FIXED:
        seen.add(n)
    for N in range(2, 201):
        for off in (1, 3, 5):
            v = 2 ** N - off
            if v > 0 and v % 2 == 1:
                seen.add(v)
    return sorted(seen)


def main() -> int:
    seeds = domain()
    hop_count = 0
    exits = 0
    zero_prelude = 0
    blocks = Counter()          # stretch length -> count
    typeA = Counter()
    typeB = Counter()
    faces = Counter()           # (face, advertised_ok) -> count
    even_gap_exits = 0
    adv_fail = 0
    adv_match = 0
    witness = None
    for seed in seeds:
        run = 0                 # current regime-hop run length
        for (d, m, g, dn, mn) in anchors(seed):
            hop_count += 1
            regime = (g == 1 and mn <= m)
            if regime:
                run += 1
                continue
            # generalized exit
            exits += 1
            if run == 0:
                zero_prelude += 1
            else:
                blocks[run] += 1
                if g >= 2:
                    typeA[run] += 1
                else:
                    typeB[run] += 1
            # the 3-adic dictionary at this exit
            a = v3(2 ** g - 1) if g % 2 == 0 else 0
            b = d + v3(m)
            w = v3(mn)
            if g % 2 == 0 and run >= 1:
                even_gap_exits += 1
                advertised = 1 + v3(g // 2)
                ok = (w == advertised)
                face = "b>a" if b > a else ("b=a" if b == a else "b<a")
                faces[(face, ok)] += 1
                if ok:
                    adv_match += 1
                else:
                    adv_fail += 1
                    if witness is None and run >= 1 and seed < 1000:
                        witness = (seed, d, m, g, dn, mn, a, b, w, advertised)
            elif g % 2 == 1 and run >= 1:
                adv_match += 1 if w == 0 else 0
                if w != 0:
                    print("ODD-GAP v3 VIOLATION", seed, d, m, g, w)
                    return 1
            run = 0
    out = {
        "anchor_hops": hop_count,
        "generalized_exits": exits,
        "zero_prelude_exits": zero_prelude,
        "nonempty_blocks_raw": sum(blocks.values()),
        "stretch_lengths": dict(sorted(blocks.items())),
        "typeA": dict(sorted(typeA.items())),
        "typeB": dict(sorted(typeB.items())),
        "even_gap_exits": even_gap_exits,
        "v3_advertised_failures": adv_fail,
        "v3_advertised_matches": adv_match,
        "faces": {f"{k[0]}|{'ok' if k[1] else 'FAIL'}": v for k, v in sorted(faces.items())},
        "first_small_witness": witness,
        "seeds": len(seeds),
    }
    print(json.dumps(out, indent=1))
    for L in sorted(blocks):
        share = typeA[L] / blocks[L]
        print(f"  length {L}: A={typeA[L]} B={typeB[L]} A-share={share:.6f}")
    return 0


sys.exit(main())
