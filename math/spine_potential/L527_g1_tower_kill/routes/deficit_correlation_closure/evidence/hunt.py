#!/usr/bin/env python3
"""Angle 01_no_hijack_control: computational legs A-E.

A: full no-hijack certification on Mersenne Corollary-C family members
   (q = 1183 + 4096 s, s = 0,1,2), exact integers, with closure lag.
B: exact affine bijection s -> z_s mod 2^t on the progression (t = 16).
C: exact hijack census within the counted zone (cylinder events), formula vs count.
D: dictionary-family conditional deficit: designed suffixes vs bulk (Poisson test),
   plus end-to-end small-witness assembly through the designed lens.
E: anatomy of the measured witnesses 655961 / 7429887: closure lags, post-window shape.
"""
import sys

def T(x): return (3*x+1)//2 if (x & 1) else x//2

def v2p1(x):
    # v_2(x+1)
    y = x + 1
    return (y & -y).bit_length() - 1

def letters(n, count):
    w = []
    x = n
    for _ in range(count):
        w.append(x & 1)
        x = T(x)
    return w

# ---------------------------------------------------------------- PART A
def part_A():
    print("=" * 72)
    print("PART A: Mersenne Corollary-C family, full no-hijack certification")
    D, m = 3, 3
    w = ([1]*D + [0]) * m           # (1^3 0)^3, H = 12
    H = len(w)
    for s in (0, 1, 2):
        q = 1183 + 4096 * s
        y = (9**q - 1) // 8
        lw = letters(y, H)
        assert lw == w, (q, lw)
        base = 2*q + 3               # absolute clock of A_1
        A_clocks = [base + i*(D+1) for i in range(m)]
        A_scores = [3*D - 2*c for c in A_clocks]
        # walk from z at clock base+H
        x = y
        for _ in range(H):
            x = T(x)
        clock = base + H
        z_bits = (x+1).bit_length()
        # competition target: lowest score that must stay unbeaten for A_1..A_{m-1} pd
        target = A_scores[m-2]
        hijacks = []
        steps = 0
        best_late = None
        while 3*((x+1).bit_length()) - 2*clock >= target:
            if x & 1:
                B = 3*v2p1(x) - 2*clock
                if best_late is None or B > best_late[1]:
                    best_late = (clock - base - H, B)
                if B > target:
                    hijacks.append((clock - base - H, v2p1(x), B))
            x = T(x)
            clock += 1
            steps += 1
        print(f"  q={q} (s={s}): log2(z+1)~{z_bits}, closure lag={steps}, "
              f"closure/log2z={steps/z_bits:.2f}")
        print(f"    A scores (rel target = B_A2): {[a - A_scores[m-2] for a in A_scores]}; "
              f"hijacks vs A_2: {len(hijacks)}; "
              f"best late (lag, B - B_A2): {(best_late[0], best_late[1]-target)}")
        if hijacks:
            print(f"    HIJACKS: {hijacks[:5]}")

# ---------------------------------------------------------------- PART B+C
def mers_z_mod(q, D, m, t):
    """z mod 2^t for the family member q, computed purely modularly."""
    H = m * (D + 1)
    M = t + H + 4
    y = (pow(9, q, 1 << (M + 3)) - 1) // 8 % (1 << M)
    x = y
    mod = M
    word = ([1]*D + [0]) * m
    for bit in word:
        assert (x & 1) == bit, "window letter mismatch in modular replay"
        x = (3*x + 1) // 2 % (1 << (mod - 1)) if bit else (x // 2) % (1 << (mod - 1))
        mod -= 1
    assert mod >= t
    return x % (1 << t)

def letters_from_residue(r, t):
    """First t' <= t letters determined by r mod 2^t (letter j needs mod 2^{j+1})."""
    out = []
    x = r
    mod = t
    while mod >= 1:
        b = x & 1
        out.append(b)
        x = (3*x + 1) // 2 % (1 << (mod - 1)) if b else (x // 2) % (1 << (mod - 1))
        mod -= 1
    return out

def part_BC():
    print("=" * 72)
    print("PART B: exact affine bijection s -> z_s mod 2^t (t=16) on q=1183+4096s")
    D, m, t = 3, 3, 16
    seen = {}
    hij_count = 0
    # hijack of A_2 by anchor at lag tau, depth a: 3a > 25 + 2*tau (see report)
    # cylinder: (tau==0 or letter[tau-1]==0) and letters[tau..tau+a_min-1]==1, tau+a_min <= t
    def amin(tau): return (26 + 2*tau + 2) // 3  # ceil((26+2tau)/3)
    events = []
    tau = 0
    while tau + amin(tau) <= t:
        events.append((tau, amin(tau)))
        tau += 1
    for s in range(1 << t):
        q = 1183 + 4096 * s
        z = mers_z_mod(q, D, m, t)
        if z in seen:
            print(f"  COLLISION at s={s} vs s={seen[z]}: bijection FAILS")
            return
        seen[z] = s
        ls = letters_from_residue(z, t)
        for (tau, a) in events:
            if (tau == 0 or ls[tau-1] == 0) and all(ls[tau+j] == 1 for j in range(a)):
                hij_count += 1
                break
    print(f"  bijection: {len(seen)} distinct residues out of {1<<t}  -> EXACT")
    # exact model count: over ALL 2^t residues, same census (bijection makes them equal;
    # compute the union measure by direct enumeration of residues for an independent check)
    direct = 0
    for r in range(1 << t):
        ls = letters_from_residue(r, t)
        for (tau, a) in events:
            if (tau == 0 or ls[tau-1] == 0) and all(ls[tau+j] == 1 for j in range(a)):
                direct += 1
                break
    frac = hij_count / (1 << t)
    print(f"PART C: in-zone hijack census (events {events}):")
    print(f"  family count = {hij_count}, direct residue count = {direct}  "
          f"(equal iff bijection); fraction = {frac:.6f} ~ 2^-D-ish bound 1.4*2^-9={1.4*2**-9:.6f}")

# ---------------------------------------------------------------- orbit profile
def orbit_profile(n, V, horizon=4000):
    """Exact pd-anchor table for seed n: (clock, depth, pd, Q). Runs to closure."""
    x = n
    B = []          # scores at every clock
    anchors = []    # (clock, depth)
    clock = 0
    prev_odd = False
    minB_watch = 10**9
    while True:
        odd = bool(x & 1)
        v = v2p1(x) if odd else 0
        B.append(3*v - 2*clock)
        if odd and not prev_odd:
            anchors.append((clock, v))
            minB_watch = min(minB_watch, 3*v - 2*clock)
        prev_odd = odd
        x = T(x)
        clock += 1
        if clock > 50 and 3*((x+1).bit_length()) - 2*clock < minB_watch - 10 and x <= 2:
            break
        if clock >= horizon and x <= 2:
            break
        if clock >= 20*horizon:
            break
    # suffix maxima of B
    sufmax = [0]*len(B)
    cur = -10**9
    for j in range(len(B)-1, -1, -1):
        cur = max(cur, B[j])
        sufmax[j] = cur
    rows = []
    for (r, d) in anchors:
        e = r + d
        if e >= len(B):
            continue
        pd = (B[r] == sufmax[r])
        Q = max(0, (sufmax[e] if e < len(B) else -10**9) + 2*e)
        rows.append((r, d, pd, Q))
    return rows

def witness_stats(n, V):
    rows = orbit_profile(n, V)
    bl = n.bit_length()
    pdrows = [(r, d, Q) for (r, d, pd, Q) in rows if pd]
    k = 0
    prefix_ok = True
    post = 0
    for (r, d, Q) in pdrows:
        if Q > V:
            if r >= bl:
                post += 1
        else:
            break
    return pdrows, post

# ---------------------------------------------------------------- PART D
def part_D():
    print("=" * 72)
    print("PART D: dictionary family - conditional deficit for designed suffixes")
    N0 = 20
    J = 14
    total = 0
    buckets = [0] * (1 << J)
    for n in range(1, 1 << N0, 2):
        ls = letters(n, N0 + J)
        idx = 0
        for j in range(J):
            idx |= ls[N0 + j] << j
        buckets[idx] += 1
        total += 1
    mean = total / (1 << J)
    import math
    var = sum((c - mean)**2 for c in buckets) / (1 << J)
    print(f"  N0={N0}, J={J}: seeds={total}, mean count={mean:.2f}, "
          f"empirical var={var:.2f} (Poisson => ~mean)")
    def widx(word):
        i = 0
        for j, b in enumerate(word):
            i |= b << j
        return i
    designed = {
        "(1^3 0)^3 0^2 (V=1 window + descent 2)": ([1,1,1,0]*3 + [0,0]),
        "(1^6 0)^2           (deep double)":      ([1]*6+[0])*2,
        "1^13 0              (max single run)":   [1]*13+[0],
        "(1 0)^7             (shallow)":          [1,0]*7,
        "0^14                (pure descent)":     [0]*14,
        "(1^4 0)^2 0^4       (window+descent)":   ([1]*4+[0])*2+[0]*4,
    }
    for name, word in designed.items():
        c = buckets[widx(word)]
        z = (c - mean) / (var ** 0.5 if var > 0 else 1)
        print(f"    {name}: count={c}  (z={z:+.2f})")
    # sanity: bulk histogram head
    from collections import Counter
    hist = Counter(buckets)
    print(f"    zero-count buckets: {hist.get(0,0)} of {1<<J} "
          f"(Poisson predicts {int((1<<J)*math.exp(-mean))})")

    # D-2: end-to-end assembly: realizers of designed suffix (1^3 0)^3 at clock N0
    print("  D-2: realizers of (1^3 0)^3 at clock N0=20; are they k>=2 witnesses at V=1?")
    wd = [1,1,1,0]*3
    found = []
    for n in range(1, 1 << N0, 2):
        ls = letters(n, N0 + 12)
        if ls[N0:N0+12] == wd:
            found.append(n)
    ok = 0
    details = []
    for n in found:
        pdrows, post = witness_stats(n, 1)
        if post >= 2:
            ok += 1
        details.append((n, post))
    print(f"    realizers: {len(found)}; with >=2 post-tape compliant pd anchors at V=1: {ok}")
    print(f"    sample (n, post-tape compliant count): {details[:8]}")

# ---------------------------------------------------------------- PART E
def part_E():
    print("=" * 72)
    print("PART E: measured witnesses through the closure lens")
    for (n, V) in ((655961, 10), (7429887, 12), (1853211, 1)):
        rows = orbit_profile(n, V)
        bl = n.bit_length()
        pdrows = [(r, d, Q) for (r, d, pd, Q) in rows if pd]
        comp = []
        for (r, d, Q) in pdrows:
            if Q > V:
                comp.append((r, d, Q, r >= bl))
            else:
                break
        post = sum(1 for c in comp if c[3])
        print(f"  n={n} (bits={bl}, V={V}): compliant prefix len={len(comp)}, post-tape={post}")
        print(f"    compliant rows (clock, depth, Q, post?): {comp}")
        # letters right after the last compliant post-tape anchor: descent structure?
        if comp:
            last = comp[-1][0]
            ls = letters(n, last + 60)[last:]
            print(f"    letters from clock {last}: {''.join(map(str, ls[:50]))}")

if __name__ == "__main__":
    part_A()
    part_BC()
    part_D()
    part_E()
