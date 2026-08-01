#!/usr/bin/env python3
"""The 3-adic finite-memory fence.

CLAIM (exact form). Let z_0, z_1, ... be any orbit of the unit-gap block
maps A_d(z) = (3^d z + 2^d)/2^(d+1) with all depths d_j >= 2 (the P5 family
d in {2,3} included). Then for every m >= 1 and every j with
D_j = d_0 + ... + d_{j-1} >= m:

    z_j mod 3^m  is a function of (d_i)_{i in the minimal suffix window
    with sum >= m} alone — independent of z_0.

Exactly: unrolling gives 2^{N_j} z_j = 3^{D_j} z_0 + B_j with B_j depending
only on the depth word, so z_j == B_j * 2^{-N_j} (mod 3^m) as soon as
D_j >= m; and B_j mod 3^m depends only on the last t depths where t is
minimal with d_{j-t} + ... + d_{j-1} >= m (each deposit 2^{p_i} enters B_j
with factor 3^{D_j - D_{i+1}}, dead mod 3^m once D_j - D_{i+1} >= m).
Since d >= 2, t <= ceil(m/2).

CONSEQUENCE (instrument fence). Any instrument whose only seed input is
z_j mod 3^m (fixed m, any j >= m/2 blocks in) is a WORD-function, not a
seed-function: it cannot separate two seeds following the same depth word
and so cannot force a nonzero cylinder lift anywhere. Fourth wall beside:
deficit-sign (RULING), 2-adic finite horizon (the steering-density
obstruction), measure/dimension (NW-H).

Driver: exact integers; bounded enumeration; mutation control included.
"""
import argparse, json, random, sys


def v2(n):
    return (n & -n).bit_length() - 1 if n else 10**9


def A(z, d):
    assert z % (1 << d) == 0 and (z >> d) % 2 == 1
    num = 3**d * (z >> d) + 1
    assert num % 2 == 0
    return num // 2


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--words", type=int, default=400)
    ap.add_argument("--length", type=int, default=24)
    ap.add_argument("--mmax", type=int, default=8)
    ap.add_argument("--seed", type=int, default=1352)
    ap.add_argument("--output", required=True)
    args = ap.parse_args()
    rng = random.Random(args.seed)
    checks = 0
    mismatches = 0
    mutation_detected = 0

    # For a random depth word, build MANY seeds realizing its prefix
    # (2-adic lifts of the least representative) and check that z_j mod 3^m
    # agrees across all seeds once D_j >= m, and depends only on the
    # minimal suffix window (window check: two DIFFERENT words agreeing on
    # that suffix give the same z_j mod 3^m).
    for w in range(args.words):
        word = [rng.choice((2, 3)) for _ in range(args.length)]
        # least representative via bit refinement (independent construction,
        # same as resolve_independent.py's but re-derived inline)
        N = sum(d + 1 for d in word)
        r, t = 0, 0
        for i, d in enumerate(word):
            consumed = sum(e + 1 for e in word[:i])
            while t - consumed < d + 1:
                cand_ok = False
                zi = r
                ok = True
                for e in word[:i]:
                    if zi % (1 << e) or (zi >> e) % 2 == 0:
                        ok = False
                        break
                    zi = A(zi, e)
                if ok:
                    bit_index = t - consumed
                    want = 1 if bit_index == d else 0
                    if ((zi >> bit_index) & 1) == want:
                        cand_ok = True
                if cand_ok:
                    t += 1
                else:
                    r += 1 << t
                    t += 1
        if r == 0:
            r = 1 << N
        # seeds: r + k*2^N for k = 0..3  (all realize the full word)
        seeds = [r + k * (1 << N) for k in range(4)]
        for m in range(1, args.mmax + 1):
            mod = 3**m
            # find first j with D_j >= m
            Dj, j0 = 0, None
            for j, d in enumerate(word):
                Dj += d
                if Dj >= m:
                    j0 = j + 1
                    break
            vals = set()
            for s in seeds:
                z = s
                for d in word[:j0]:
                    z = A(z, d)
                vals.add(z % mod)
            checks += 1
            if len(vals) != 1:
                mismatches += 1
        # suffix-window check at m = mmax: another word agreeing on the
        # minimal suffix window gives the same residue
        m = args.mmax
        mod = 3**m
        # minimal t with sum of last t depths >= m, scanning full word
        # (evaluate at j = len(word))
        tt, ssum = 0, 0
        while ssum < m:
            tt += 1
            ssum += word[-tt]
        other = [rng.choice((2, 3)) for _ in range(args.length - tt)] + word[-tt:]
        # build other's least rep
        N2 = sum(d + 1 for d in other)
        r2, t2 = 0, 0
        for i, d in enumerate(other):
            consumed = sum(e + 1 for e in other[:i])
            while t2 - consumed < d + 1:
                zi = r2
                ok = True
                for e in other[:i]:
                    if zi % (1 << e) or (zi >> e) % 2 == 0:
                        ok = False
                        break
                    zi = A(zi, e)
                good = False
                if ok:
                    bit_index = t2 - consumed
                    want = 1 if bit_index == d else 0
                    good = ((zi >> bit_index) & 1) == want
                if good:
                    t2 += 1
                else:
                    r2 += 1 << t2
                    t2 += 1
        if r2 == 0:
            r2 = 1 << N2
        za, zb = r, r2
        for d in word:
            za = A(za, d)
        for d in other:
            zb = A(zb, d)
        checks += 1
        if za % mod != zb % mod:
            mismatches += 1
        # MUTATION control: words DIFFERING inside the window must differ
        # mod 3^m for at least most samples (flip one depth inside the
        # suffix window; expect the residue to move).
        if tt >= 1:
            mut = list(word)
            mut[-1] = 5 - mut[-1]  # 2<->3
            Nm = sum(d + 1 for d in mut)
            rm, tm = 0, 0
            for i, d in enumerate(mut):
                consumed = sum(e + 1 for e in mut[:i])
                while tm - consumed < d + 1:
                    zi = rm
                    ok = True
                    for e in mut[:i]:
                        if zi % (1 << e) or (zi >> e) % 2 == 0:
                            ok = False
                            break
                        zi = A(zi, e)
                    good = False
                    if ok:
                        bit_index = tm - consumed
                        want = 1 if bit_index == d else 0
                        good = ((zi >> bit_index) & 1) == want
                    if good:
                        tm += 1
                    else:
                        rm += 1 << tm
                        tm += 1
            if rm == 0:
                rm = 1 << Nm
            zm = rm
            for d in mut:
                zm = A(zm, d)
            if zm % mod != za % mod:
                mutation_detected += 1

    out = {"stamp": "triadic-memory-fence-R10", "words": args.words,
           "length": args.length, "mmax": args.mmax,
           "checks": checks, "mismatches": mismatches,
           "mutation_detected": mutation_detected,
           "mutation_total": args.words}
    with open(args.output, "w") as f:
        json.dump(out, f, indent=1)
    print(f"R10 TRIADIC MEMORY: {checks} checks, {mismatches} mismatches; "
          f"mutation detected {mutation_detected}/{args.words}")
    if mismatches or mutation_detected < args.words * 0.9:
        print("R10 FAIL")
        sys.exit(1)
    print("R10 PASS")


if __name__ == "__main__":
    main()
