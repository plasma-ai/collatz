"""L559 leg C: the telescope/ledger/shallow algebra and mechanism existence.

Four attack surfaces:

1. The (L) endpoint decomposition R(x) - R(y) <= sum [b]+ nu2(u(x)) +
   sum [-b]+ nu2(u(y)) + osc(gamma) is checked as an UNCONDITIONAL exact
   inequality on seeded-random rational coefficient vectors and mixed-scale
   points (it must hold for every pair, certificate or not — that is what
   makes (1)+(3)+(4) => (L) sound).
2. The shallow pin (1,0,0,0,0) on x == 2 mod 4, exhaustively to 2^16 and at
   2^61 scale, WITH negative controls (x == 0 mod 4 and odd x must break it;
   dropping the +1 from 3x+1 must break its fifth coordinate).
3. Telescoping as an exact identity along hop chains found FORWARD from
   verifier-seeded starts (seeds differ from the author's), plus the (S)
   orientation on both-ends-shallow segments.
4. Mechanism existence WITHOUT the author's constructor: a verifier-owned
   randomized backtracking backward search (no mod-9 steering, no X4 bump
   schedule — plain DFS over {double, odd-backstep} with restart) builds
   its own both-ends-shallow hop chains for r in {1,2,3} above 2^60 from a
   DIFFERENT chain end than the author's fixture, forward-verified by the
   affine engine. This shows the exhibits are not artifacts of the author's
   specific stage machine.

Failing inputs exist: a broken decomposition sample, any residue class
violating (or negative control satisfying) the pin, a non-telescoping chain,
an (S) budget exceeding osc, or a DFS chain whose links fail.

Exact arithmetic: integers and Fractions; randomness is fixed-seed and picks
test points only, never verdicts.
"""

import random
import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import Check, hop_affine, k_horizon, nu2, u_reads

N0 = 1 << 60
RNG = random.Random(9157203)   # verifier's own seed


def r_eval(x, betas, gam, m):
    return (sum(b * d for b, d in zip(betas, u_reads(x)))
            + gam[x & ((1 << m) - 1)])


def main():
    c = Check("l559-C")

    # 1. Unconditional endpoint decomposition, 600 seeded samples.
    dec_ok = True
    for _ in range(600):
        m = RNG.choice((0, 2, 4))
        gam = [Fraction(RNG.randrange(-20, 21), RNG.randrange(1, 8))
               for _ in range(1 << m)]
        betas = [Fraction(RNG.randrange(-18, 19), RNG.randrange(1, 7))
                 for _ in range(5)]
        osc = max(gam) - min(gam)
        pool = [RNG.randrange(2, 1 << 14),
                (1 << 61) + RNG.randrange(0, 1 << 13),
                RNG.getrandbits(300) | (1 << 300) | 1,
                (1 << RNG.randrange(4, 90)) - 1]
        x, y = RNG.choice(pool), RNG.choice(pool)
        lhs = r_eval(x, betas, gam, m) - r_eval(y, betas, gam, m)
        rhs = (sum(max(b, 0) * d for b, d in zip(betas, u_reads(x)))
               + sum(max(-b, 0) * d for b, d in zip(betas, u_reads(y)))
               + osc)
        dec_ok &= lhs <= rhs
    c.ok("endpoint decomposition R(x)-R(y) <= [b]+ reads(x) + [-b]+ reads(y) "
         "+ osc holds on 600 seeded rational samples at mixed scales", dec_ok)

    # 2. Shallow pin and negative controls.
    c.ok("x == 2 mod 4 pins reads at (1,0,0,0,0): exhaustive x < 2^16 and "
         "500 points at 2^61 scale",
         all(u_reads(x) == (1, 0, 0, 0, 0) for x in range(6, 1 << 16, 4))
         and all(u_reads((1 << 61) + 2 + 4 * j) == (1, 0, 0, 0, 0)
                 for j in range(500)))
    c.ok("negative control: x == 0 mod 4 and odd x both break the pin",
         all(u_reads(x) != (1, 0, 0, 0, 0) for x in range(4, 4096, 4))
         and all(u_reads(x) != (1, 0, 0, 0, 0) for x in range(3, 4096, 2)))
    x = (1 << 61) + 2
    c.ok("negative control: dropping the +1 from the fifth form breaks the "
         "pin at its fifth coordinate",
         (u_reads(x)[:4] + (nu2(3 * x),)) == (1, 0, 0, 0, 1))

    # 3. Forward telescope identity + (S) orientation, verifier seeds.
    tel_ok, s_ok, s_seen = True, True, 0
    for _trial in range(6):
        u = RNG.getrandbits(198) | (1 << 198) | 1
        x = 2 * u
        pts = [x]
        while pts[-1] >= N0 and len(pts) <= 200:
            pts.append(hop_affine(pts[-1]))
        chain = pts
        # telescope identity on the full usable prefix
        m = 4
        gam = [Fraction((7 * i + 2) % 9 - 4, 3) for i in range(1 << m)]
        betas = [Fraction(2), Fraction(-3, 2), Fraction(1, 3),
                 Fraction(-5), Fraction(1)]
        per_hop = sum(r_eval(b, betas, gam, m) - r_eval(a, betas, gam, m)
                      for a, b in zip(chain, chain[1:]))
        tel_ok &= per_hop == (r_eval(chain[-1], betas, gam, m)
                              - r_eval(chain[0], betas, gam, m))
        # (S) on the longest both-ends-shallow sub-segment above N0
        idx = [i for i, p in enumerate(chain) if p % 4 == 2 and p >= N0]
        if len(idx) >= 2:
            seg = chain[idx[0]:idx[-1] + 1]
            s_seen += 1
            drop = r_eval(seg[0], betas, gam, m) - r_eval(seg[-1], betas, gam, m)
            gd = gam[seg[0] % 16] - gam[seg[-1] % 16]
            s_ok &= drop == gd <= max(gam) - min(gam)
    c.ok("telescoping is an exact identity on 6 forward chains from "
         "verifier-seeded 200-bit starts", tel_ok)
    c.ok(f"(S): on {s_seen} both-ends-shallow forward segments the exact drop "
         "equals gamma_start - gamma_end <= osc (beta terms cancel)",
         s_ok and s_seen >= 2)

    # 4. Verifier-owned backward DFS (no steering, no bump schedule).
    sys.setrecursionlimit(100000)

    def dfs_stage(head, n0, budget):
        """Find odd v >= n0 with bitlen(v) = steps + 1 and T^steps(v) = head
        (so hop(v) = head exactly). Plain randomized backtracking DFS over
        backward steps {double, odd-backstep}; bounded by a node budget;
        returns v or None. A popped node at d = 0 is always a backstep
        output, hence odd."""
        stack = [(head, 0)]
        seen = 0
        step_cap = 4 * head.bit_length()
        while stack and seen < budget:
            v, steps = stack.pop()
            seen += 1
            d = v.bit_length() - steps - 1
            if d == 0:
                if v & 1 and v >= n0:
                    return v
                continue
            if d < 0 or steps > step_cap:
                continue
            if v % 3 == 0:
                # absorbing dead class: doubling preserves 0 mod 3 and a
                # backstep needs 2 mod 3, so no landing is ever reachable
                continue
            children = [(2 * v, steps + 1)]
            u, rem = divmod(2 * v - 1, 3)
            if rem == 0:
                children.append((u, steps + 1))
            RNG.shuffle(children)
            stack.extend(children)
        return None

    dfs_ok = True
    built = 0
    for r in (1, 2, 3):
        chain = None
        for _attempt in range(60):
            # Own end, == 2 mod 4, drawn uniformly across [2^60, 2^61): the
            # deep/shallow itinerary of the backward descent is governed by
            # the end's TOP bits (doubling-invariance), so end diversity —
            # not retry count — is what escapes jams.
            z = (1 << 60) + 4 * RNG.randrange(0, 1 << 58) + 2
            if z % 3 == 0:
                continue
            cur = [z]
            good = True
            for s in range(r):
                v = dfs_stage(cur[0], N0, budget=20000)
                if v is None:
                    good = False
                    break
                cur.insert(0, 2 * v if s == r - 1 else v)
            if good and cur[0] % 4 == 2 and k_horizon(cur[0]) >= 1:
                chain = cur
                break
        if chain is None:
            dfs_ok = False
            continue
        built += 1
        dfs_ok &= all(hop_affine(a) == b for a, b in zip(chain, chain[1:]))
        dfs_ok &= (chain[0] % 4 == 2 and chain[-1] % 4 == 2
                   and all(p >= N0 for p in chain[:-1]))
        m, gam = 4, [Fraction((7 * i + 2) % 9 - 4, 3) for i in range(16)]
        betas = [Fraction(1), Fraction(-1), Fraction(2), Fraction(-2),
                 Fraction(3)]
        drop = r_eval(chain[0], betas, gam, m) - r_eval(chain[-1], betas, gam, m)
        dfs_ok &= drop == gam[chain[0] % 16] - gam[chain[-1] % 16]
    c.ok("verifier-owned DFS (no steering/bump machinery) built its own "
         f"both-ends-shallow chains for r in {{1,2,3}} ({built}/3) above 2^60 "
         "from non-fixture ends; every link affine-verified and (S) exact",
         dfs_ok and built == 3)

    # Wait-for-landing honesty note: the doubled start must still land.
    # (2v has bitlen+1 and steps+1, so d is preserved; checked implicitly by
    # the affine link verification above.)

    return c.finish()


if __name__ == "__main__":
    sys.exit(main())
