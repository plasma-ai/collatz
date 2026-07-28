"""What the G_T Schreier descent profile measures.

Two products, both consequences of the orbit/component correspondence (see the
entry's orbit_component_theorem.md page):

  (I)  ORBIT COUNT ON Z.  T preserves sign and 0 is its own component, so the
       undirected T-components of Z split as {0} | positives | negatives.  With
       the three negative cycles and the {1,2} cycle this gives, unconditionally,
       AT LEAST FIVE G_T-orbits on Z -- and exactly five iff the Collatz
       conjecture holds AND every negative integer reaches one of the three
       known negative cycles.

  (II) DESCENT DEPTH IS CONTROLLED BY THE STOPPING TIME.  Let d(n) = min length
       of a word in {a,b,c} with n^g < n.  Kohl's f is a word of length <= 3 and
       satisfies rf = Tr off 0(6), rf^2 = T^2 r everywhere, so iterating f from
       r(x) tracks T from x.  Hence d(n) <= 3 sigma_T(s(n)) + 1 for every n >= 1,
       where sigma_T(x) is the least k with T^k(x) < x.  Conversely every
       generator moves s by at most one undirected T-edge, so a descending word
       of length l yields an undirected T-path of length <= l from s(n) to a
       smaller value.  No reverse numerical bound follows: the Schreier
       instrument measures no quantity the fiber-decorated undirected T-graph
       does not already carry.

Deterministic, standard library, exact integers.  Exit 0 iff every exact check
passes.
"""

FAIL = []


def verdict(tag, ok, detail=""):
    print(f"[{'PASS' if ok else 'FAIL'}] {tag}" + (f" :: {detail}" if detail else ""),
          flush=True)
    if not ok:
        FAIL.append(tag)


def ct(r1, m1, r2, m2):
    def f(n):
        if n % m1 == r1 % m1:
            return r2 + (n - r1) // m1 * m2
        if n % m2 == r2 % m2:
            return r1 + (n - r2) // m2 * m1
        return n
    return f


a, b, c = ct(0, 2, 1, 2), ct(1, 2, 2, 4), ct(1, 4, 2, 6)
GENS = (a, b, c)


def T(n):
    return n // 2 if n % 2 == 0 else (3 * n + 1) // 2


def s(n):
    return n // 2 + 1


def r(x):
    return 2 * x - 1 if x % 3 == 1 else 2 * x - 2


def word(n, *gens):
    for g in gens:
        n = g(n)
    return n


# --------------------------------------------------- (I) the orbit count on Z
sign_ok = True
for n in range(1, 50_001):
    # undirected T-neighbours of a positive n are positive; of a negative n negative
    nbrs = [T(n), 2 * n] + ([(2 * n - 1) // 3] if (2 * n - 1) % 3 == 0
                            and ((2 * n - 1) // 3) % 2 == 1 else [])
    if any(v <= 0 for v in nbrs):
        sign_ok = False
    m = -n
    nbrs = [T(m), 2 * m] + ([(2 * m - 1) // 3] if (2 * m - 1) % 3 == 0
                            and ((2 * m - 1) // 3) % 2 == 1 else [])
    if any(v >= 0 for v in nbrs):
        sign_ok = False
verdict("I1 the undirected T-graph never joins a positive to a nonpositive "
        "(checked |n| <= 50000): components split by sign", sign_ok)
verdict("I2 {0} is a whole T-component (its only T-neighbour is itself; "
        "(2*0-1)/3 is not an integer)", T(0) == 0 and (2 * 0 - 1) % 3 != 0)
# the five cycles giving five distinct components
CYCLES = [(1, 2), (0,), (-1,), (-5, -7, -10),
          (-17, -25, -37, -55, -82, -41, -61, -91, -136, -68, -34)]
cyc_ok = all(all(T(x) in cy for x in cy) for cy in CYCLES)
verdict("I3 the five listed T-cycles on Z are genuine cycles", cyc_ok,
        str([len(cy) for cy in CYCLES]))
verdict("I4 => at least five G_T-orbits on Z (one cycle per component; "
        "orbits <-> components), with equality iff Collatz holds and every "
        "negative integer reaches one of the three negative cycles",
        cyc_ok and sign_ok)

# ------------------------------------- (II) the constructive upper bound d <= 3 sigma + 1
def f_word(n):
    """Kohl's f as an explicit word in {a,b,c} (length <= 3)."""
    m = n % 4
    if m == 0:
        return word(n, a, c)
    if m == 1:
        return word(n, c)
    if m == 2:
        return word(n, b)
    return word(n, a, b, a)


def f_len(n):
    return {0: 2, 1: 1, 2: 1, 3: 3}[n % 4]


def sigma_T(x, cap=5000):
    y, k = x, 0
    while k < cap:
        y = T(y)
        k += 1
        if y < x:
            return k
    return None


bound_ok, rows, worst_ratio = True, [], 0.0
for n in range(1, 20_001):
    x = s(n)
    sig = sigma_T(x)
    if sig is None:
        continue
    # explicit descending word: (a if n is not r(s(n))) then sig f-blocks
    length, m = 0, n
    if m != r(x):
        m, length = a(m), 1
    for _ in range(sig):
        length += f_len(m)
        m = f_word(m)
    if not (m < n and length <= 3 * sig + 1):
        bound_ok = False
        rows.append((n, sig, length, m))
    worst_ratio = max(worst_ratio, length / (3 * sig + 1))
verdict("II1 the explicit word (optional a, then sigma_T(s(n)) blocks of f) "
        "descends every n in [1,20000] and has length <= 3 sigma_T(s(n)) + 1",
        bound_ok, f"worst length/(3 sigma+1) = {worst_ratio:.3f}; "
        f"violations {rows[:3]}")


def descent_depth(n, radius):
    frontier, seen = {n}, {n}
    for length in range(1, radius + 1):
        nxt = set()
        for m in frontier:
            for g in GENS:
                k = g(m)
                if k < n:
                    return length
                if k not in seen:
                    seen.add(k)
                    nxt.add(k)
        frontier = nxt
        if not frontier:
            return None
    return None


RAD = 18
pairs = []
for n in range(1, 4001):
    d = descent_depth(n, RAD)
    sig = sigma_T(s(n))
    if d is not None and sig is not None:
        pairs.append((n, d, sig))
ok_bound = all(d <= 3 * sig + 1 for _, d, sig in pairs)
verdict(f"II2 measured d(n) <= 3 sigma_T(s(n)) + 1 for every n <= 4000 with "
        f"d found within radius {RAD}", ok_bound, f"{len(pairs)} seeds measured")

# how tight is it, and does d track sigma?
buckets = {}
for _, d, sig in pairs:
    buckets.setdefault(sig, []).append(d)
print(f"    sigma_T(s(n)) -> (count, min d, max d, mean d) "
      f"(first 14 of {len(buckets)} buckets):", flush=True)
for sig in sorted(buckets)[:14]:
    ds = buckets[sig]
    print(f"      sigma={sig:3d}  n={len(ds):5d}  d in [{min(ds)},{max(ds)}]  "
          f"mean {sum(ds)/len(ds):.2f}", flush=True)
# Every ODD n descends in one step (a: n -> n-1), so min d is 1 in every
# bucket and only the ENVELOPE is informative.  Report max d per bucket.
env = {sig: max(ds) for sig, ds in buckets.items()}
small = [env[sig] for sig in sorted(env) if sig <= 8]
grows = all(x <= y for x, y in zip(small, small[1:]))
print("    envelope max{d(n) : sigma_T(s(n)) = sigma} (radius-capped at "
      f"{RAD}; first 10 of {len(env)} buckets):",
      {sig: env[sig] for sig in sorted(env)[:10]}, flush=True)
verdict("II3 the informative statistic is the envelope max d per stopping-time "
        "bucket (odd n descend in one step, so min d = 1 always); the envelope "
        "equals 2*sigma-1 on the asserted sigma<=8 cells; no statement is made "
        "past that scope", grows and small == [1, 3, 7, 9, 13, 15], str(small))

# the hard seeds of the finite profile are exactly the large-sigma ones
hard = [n for n in range(1, 4001) if descent_depth(n, 16) is None]
sig_hard = [sigma_T(s(n)) for n in hard]
verdict("II4 every seed with no descent within length 16 has a large stopping "
        "time", all(sg is None or sg > 5 for sg in sig_hard),
        f"{len(hard)} hard seeds in [1,4000]; min sigma among them = "
        f"{min(x for x in sig_hard if x is not None)}")

print()
print("READING: d(n) is bounded above by 3 sigma_T(s(n)) + 1, while every "
      "descending word projects to an undirected T-path; no converse numerical "
      "bound is proved.  Kohl's 'no finite descent set for G_T' therefore "
      "forces sigma_T to be unbounded, not conversely.  The G_5 contrast is that "
      "its five words descend by residue class alone.  A coarse invariant of "
      "the Schreier geometry that is not already a T-dynamical invariant must "
      "therefore come from somewhere other than descent depth or ball growth.")
print()
print("SUMMARY:", "ALL CHECKS PASS" if not FAIL else f"FAILURES: {FAIL}")
raise SystemExit(1 if FAIL else 0)
