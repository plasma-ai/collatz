#!/usr/bin/env python3
"""Independent leg 2 for L335 (a)(iv), (c), (d), (e): exhaustive block censuses.

Subject: wiki/theory/g2_divergence/div/L335_circle_pinning_run_count_law/_index.md
(statement field), _proof.md and evidence/main.py in the same folder, as
frozen at 2026-11-11T00:28:46Z. Examined 2026-11-11 (UTC) by a fresh-context
refutation-charge reviewer. Self-contained: standard library only; imports
nothing from the subject.

Route (different from the subject's per-point forward iteration through the
shared tools): one successor table per block, with the valuation found by
repeated halving; dwell by memoized pointer chasing that fails loudly on an
in-block cycle; the circle map evaluated in scaled integers N / 2^e; and the
(c) proof's own mechanism tested arc by arc.

For every odd x in B_j, j = 2..J (exhaustive), the leg checks:

  1. L329(a) letter dichotomy, consumed by (a)(iv): v = 1 stays in B_j iff
     x <= b_j (else lands in B_{j+1}); v = 2 stays iff x > b_j (else lands in
     B_{j-1}); v >= 3 lands below 2^j.
  2. (a)(iv) interface at full continuing length: while the run continues,
     intrinsic v = region letter of f and Syr^k(x) = f^k(x) exactly;
     dwell_j(gamma_j) = 1 at even j.
  3. Internal words avoid 11 and 222 (L329(b), consumed by (c)).
  4. Lemma T consequence (consumed by (c)): all x with dwell >= L sharing an
     intrinsic word w of length L-1 are congruent mod 2^{E_w}.
  5. (c) arc by arc: for each L, each arc A of the complement of S_{L-1}
     (backward cut chain), every x in A with dwell >= L has intrinsic word =
     the arc itinerary w_A, and #{such x} <= |A| / 2^{E_{w_A}} + 1.
  6. (c) as stated: N(L) := #{odd x : dwell >= L} <= 2^{j - E_min(L)} + L for
     every L >= 2 (exact integers), and the multiplicative comparison law
     N(L) <= W(L-1) max(1, 2^{j - E_min(L)}) (supports "Both stand").
  7. (d): H_j = N(L*(j)) <= L*(j).
  8. (e): for 2 <= L_0 < L*(j): sum of dwell over L_0 <= dwell < L*(j),
     divided by 2^j, <= delta'(L_0) + Q_j(L_0) 2^{-j}, with tail(L_0) summed
     by a parity-split geometric series (not the statement's closed form) and
     Q_j(L_0) <= L_0^2 + L*(j)^2 / 2.
  9. Orbit corollary on reference orbits (odd seeds 3..3999 and a few large
     seeds): every j-run's dwell equals dwell_j(entry) and
     R_j(L) <= 2^{j - E_min(L)} + L.

It prints, per block, the largest dwell, H_j, and the tightest ratio
N(L) / (2^{j-E_min(L)} + L), as data.

Negative controls (each must find a violation, or the leg fails, so the
corresponding check is shown to have teeth on this data):
  NC1. dropping the per-arc "+ 1" in check 5 is violated by some arc;
  NC2. a main term four times smaller, N(L) <= 2^{j-E_min(L)} / 4, is
       violated at some (j, L);
  NC3. a (e) bound four times smaller is violated at some (j, L_0).

Run:  python3 leg2_block_census.py           (J = 24)
      python3 leg2_block_census.py --quick   (J = 16)
Runtime: about 35 s full, under 1 s quick.
"""

import sys
from bisect import bisect_right
from fractions import Fraction as Q

QUICK = "--quick" in sys.argv[1:]
J = 16 if QUICK else 24

failures = []

print("L335 independent leg 2 (%s); subject: "
      "wiki/theory/g2_divergence/div/L335_circle_pinning_run_count_law/"
      "{_index.md (statement field), _proof.md, evidence/main.py} "
      "as frozen at 2026-11-11T00:28:46Z; examined 2026-11-11 (UTC)" % ("quick" if QUICK else "full"))


def check(name, ok):
    print(f"  [{'ok' if ok else 'FAIL'}] {name}")
    if not ok:
        failures.append(name)


def e_min(length):
    m = length - 1
    return m + m // 2


def l_star(j):
    length = 1
    while e_min(length) < j + 1:
        length += 1
    return length


def w_count(m):
    # no-11 / no-222 words of length m, by automaton DP on (last letter, run of 2s)
    states = {"start": 1}
    for _ in range(m):
        new = {}
        for s, c in states.items():
            for a in (1, 2):
                if a == 1:
                    if s == "1":
                        continue
                    t = "1"
                else:
                    if s == "22":
                        continue
                    t = "22" if s == "2" else "2"
                new[t] = new.get(t, 0) + c
        states = new
    return sum(states.values())


def syr(x):
    y = 3 * x + 1
    v = 0
    while y % 2 == 0:
        y //= 2
        v += 1
    return y, v


def tail_exact(l0):
    # sum_{m >= l0} 2^{-floor(3m/2)}, split by parity of m
    me = l0 if l0 % 2 == 0 else l0 + 1           # first even m
    mo = l0 if l0 % 2 == 1 else l0 + 1           # first odd m
    even = Q(8, 7) / Q(8) ** (me // 2)            # sum_{t >= me/2} 8^{-t}
    odd = Q(1, 2) * Q(8, 7) / Q(8) ** ((mo - 1) // 2)
    return even + odd


def gamma(j):
    return Q(2 ** (j + 2) - 1, 3)


def f_real(j, y):
    return (3 * y + 1) / (2 if y < gamma(j) else 4)


def cut_chain(j, length):
    lo, hi, g = Q(2 ** j), Q(2 ** (j + 1)), gamma(j)
    pts = [g]
    while len(pts) < length:
        y = pts[-1]
        cands = [x for x in ((2 * y - 1) / 3,) if lo <= x < g]
        cands += [x for x in ((4 * y - 1) / 3,) if g <= x < hi]
        if not cands:
            break
        pts.append(cands[0])
    return pts


dich_ok = interface_ok = words_ok = residue_ok = True
arc_ok = law_ok = mult_ok = hover_ok = mass_ok = gamma_ok = True
cycle_free = True
nc1 = nc2 = nc3 = False
plus_l_needed = False
mass_tightest = Q(0)
dwell_tables = {}
rows = []
for j in range(2, J + 1):
    lo, hi = 2 ** j, 2 ** (j + 1)
    b = (2 ** (j + 2) - 2) // 3
    n = 2 ** (j - 1)
    xs = range(lo + 1, hi, 2)
    nxt = [0] * n
    val = [0] * n
    for i, x in enumerate(xs):
        y, v = syr(x)
        nxt[i], val[i] = y, v
        inside = lo <= y < hi
        if v == 1:
            dich_ok &= inside == (x <= b)
            dich_ok &= inside or hi <= y < 2 * hi
        elif v == 2:
            dich_ok &= inside == (x > b)
            dich_ok &= inside or lo // 2 <= y < lo
        else:
            dich_ok &= y < lo
    # dwell by memoized pointer chasing; 0 = unknown, -1 = on the stack
    dwell = [0] * n
    for i0 in range(n):
        if dwell[i0]:
            continue
        stack = [i0]
        while True:
            i = stack[-1]
            y = nxt[i]
            if lo <= y < hi:
                k = (y - lo - 1) // 2
                if dwell[k] == -1:
                    cycle_free = False
                    raise RuntimeError(f"in-block cycle at j={j}")
                if dwell[k] == 0:
                    dwell[i] = -1
                    stack.append(k)
                    continue
                dwell[i] = dwell[k] + 1
            else:
                dwell[i] = 1
            stack.pop()
            if not stack:
                break
            # unwind: the parent was marked -1 and now resolves on the next pass
            parent = stack[-1]
            dwell[parent] = 0
    dwell_tables[j] = dwell
    top = max(dwell)
    if j % 2 == 0:
        g_int = (2 ** (j + 2) - 1) // 3
        gamma_ok &= dwell[(g_int - lo - 1) // 2] == 1
    # intrinsic words, interface, word legality, residues
    words = [None] * n
    residues = {}
    for i, x in enumerate(xs):
        d = dwell[i]
        word = []
        point = x
        num, ex = x, 0                                  # f^k(x) = num / 2^ex
        for _ in range(d - 1):
            letter = 1 if 3 * num + 2 ** ex < 2 ** (j + 2 + ex) else 2
            num, ex = 3 * num + 2 ** ex, ex + letter
            point, v = syr(point)
            word.append(v)
            interface_ok &= v == letter and num == point << ex
        words[i] = tuple(word)
        text = "".join(map(str, word))
        words_ok &= "11" not in text and "222" not in text
        e_sum = 0
        for k in range(len(word)):
            e_sum += word[k]
            key = tuple(word[: k + 1])
            r = x % (2 ** e_sum)
            if residues.setdefault(key, r) != r:
                residue_ok = False
    # per-L checks
    tightest = Q(0)
    alive = list(range(n))
    for length in range(2, top + 2):
        alive = [i for i in alive if dwell[i] >= length]
        E = e_min(length)
        count = len(alive)
        law_ok &= count * 2 ** E <= 2 ** j + length * 2 ** E
        nc2 |= 4 * count * 2 ** E > 2 ** j
        plus_l_needed |= count * 2 ** E > 2 ** j
        mult_ok &= count <= w_count(length - 1) * max(Q(1), Q(2 ** j, 2 ** E))
        ratio = Q(count) / (Q(2 ** j, 2 ** E) + length)
        tightest = max(tightest, ratio)
        # arc by arc
        cuts = sorted({Q(lo)} | set(cut_chain(j, length - 1)))
        ends = cuts[1:] + [Q(hi)]
        arc_words = []
        for c in cuts:
            wd, y = [], c
            for _ in range(length - 1):
                wd.append(1 if y < gamma(j) else 2)
                y = f_real(j, y)
            arc_words.append(tuple(wd))
        per_arc = [0] * len(cuts)
        for i in alive:
            x = lo + 1 + 2 * i
            a = bisect_right(cuts, x) - 1
            per_arc[a] += 1
            arc_ok &= words[i][: length - 1] == arc_words[a]
        for a in range(len(cuts)):
            ew = sum(arc_words[a])
            arc_ok &= per_arc[a] * 2 ** ew <= (ends[a] - cuts[a]) + 2 ** ew
            nc1 |= per_arc[a] * 2 ** ew > (ends[a] - cuts[a])
    star = l_star(j)
    h = sum(1 for d in dwell if d >= star)
    hover_ok &= h <= star
    for l0 in range(2, star):
        mass = sum(d for d in dwell if l0 <= d < star)
        delta_p = Q(l0, 2 ** e_min(l0)) + tail_exact(l0)
        q_term = l0 ** 2 + sum(range(l0 + 1, star))
        mass_ok &= q_term <= Q(l0 ** 2) + Q(star ** 2, 2)
        bound = delta_p + Q(q_term, 2 ** j)
        mass_ok &= Q(mass, 2 ** j) <= bound
        nc3 |= 4 * Q(mass, 2 ** j) > bound
        mass_tightest = max(mass_tightest, Q(mass, 2 ** j) / bound)
    rows.append((j, top, star, h, tightest))

check(f"1. L329(a) letter dichotomy, every odd x in B_j, j = 2..{J}", dich_ok)
check("2. (a)(iv) interface at full continuing length; dwell_j(gamma_j) = 1",
      interface_ok and gamma_ok)
check("3. internal words avoid 11 and 222", words_ok)
check("4. same intrinsic word of length L-1 => same residue mod 2^{E_w}", residue_ok)
check("5. (c) arc by arc: arc word = intrinsic word; count <= |A|/2^E + 1", arc_ok)
check("6a. (c) N(L) <= 2^{j-E_min(L)} + L, all L >= 2 (exact)", law_ok)
check("6b. N(L) <= W(L-1) max(1, 2^{j-E_min(L)}) (multiplicative law)", mult_ok)
check("7. (d) H_j <= L*(j)", hover_ok)
check("8. (e) census-mass bound, every 2 <= L_0 < L*(j)", mass_ok)
check("   no in-block cycle met (dwell finite on every scanned block)", cycle_free)
check("NC1. negative control: per-arc bound without + 1 is violated somewhere", nc1)
check("NC2. negative control: N(L) <= 2^{j-E_min(L)}/4 is violated somewhere", nc2)
check("NC3. negative control: (e) bound / 4 is violated somewhere", nc3)
print(f"  datum: some (j, L) has N(L) > 2^(j-E_min(L)), i.e. the + L term is used: {plus_l_needed}")
print(f"  datum: tightest (e) ratio mass / bound over the census = {float(mass_tightest):.4f}")

print("  data per block: j, max dwell, L*(j), H_j, max_L N(L)/(2^{j-E_min(L)}+L)")
for j, top, star, h, t in rows:
    print(f"    j={j:2d}  max dwell={top:2d}  L*={star:2d}  H_j={h}  tightest={float(t):.4f} ({t})")

# ---------------------------------------------------------------- 9 orbits
def dwell_direct(j, x):
    lo, hi = 2 ** j, 2 ** (j + 1)
    d = 0
    while lo <= x < hi:
        d += 1
        x, _ = syr(x)
    return d


orbit_ok = True
seeds = list(range(3, 4000, 2)) + [2 ** 61 - 1, 3 ** 40 + 2, 10 ** 30 + 1, 2 ** 100 - 1]
for seed in seeds:
    x = seed
    pts = []
    while x != 1:
        pts.append(x)
        x, _ = syr(x)
    orbit_ok &= len(set(pts)) == len(pts)
    runs = {}
    k = 0
    while k < len(pts):
        j = pts[k].bit_length() - 1
        start = k
        while k < len(pts) and pts[k].bit_length() - 1 == j:
            k += 1
        if j >= 2:
            d = k - start
            orbit_ok &= d == dwell_direct(j, pts[start])
            runs.setdefault(j, []).append(d)
    for j, ds in runs.items():
        for length in range(2, max(ds) + 2):
            r = sum(1 for d in ds if d >= length)
            orbit_ok &= r * 2 ** e_min(length) <= 2 ** j + length * 2 ** e_min(length)
check(f"9. orbit corollary on {len(seeds)} reference orbits", orbit_ok)

print("FAILURES: " + ", ".join(failures) if failures else "ALL CHECKS PASS")
sys.exit(1 if failures else 0)
