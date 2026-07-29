#!/usr/bin/env python3
"""Evidence for L294 (the coast pin).

What this checks (exact integer arithmetic in every verdict path;
q = 3, T(x) = (3x+1)/2 for odd x, x/2 for even x; v(x) = v_2(x+1);
D3 = certified forward sup; pd iff D3 = 3v; coast = pd with D3 = 0
= even pd):

1.  CP0-a: pin arithmetic — {2k-2, 2k-1, 2k} contains exactly one
    multiple of 3 and it is 3 floor(2k/3); exhaustive k <= 3000
    plus the residue-case table (3v = 2k / 2k-2 / 2k-1 by k mod 3).
2.  CP0-b: the mirror-identity arithmetic floor(2 ceil(3a/2)/3) = a
    for a <= 2000 (CP3's prompt-exit return).
3.  CP1-a/b: the census pin — every windowed battery coast has
    v = 0, D3 = 0 (148 in full mode, the committed census figure)
    — and the FN-ii forward cone 3 v(x_{s+k}) <= 2k to the window
    end at every one.
4.  CP2: THE PIN in vivo — v(first pd) == floor(2k/3) EXACT at
    every realized coast point (orbit-deduped; horizon skips
    counted loud, realized zero).
5.  CP3-a/b/c + data: chain anatomy at every realized maximal chain
    (members consecutive halvings; the identity D3(2^i y) =
    max(0, D3(y) - 2i) at every member; exit depth == ceil(D3(y)/2)
    >= 2 exactly), exit parity (post-chain run even non-pd, first
    pd ODD), and the conversion k >= m, v == floor(2k/3),
    3v >= D3(y) - 2; one un-bracketed data line prints the chain
    census (exit depths, promptness histogram).
6.  CP4-a: engineered coast zones — zero storage D3(2^j y) = 0 at
    20 cells over 4 odd parts including y ~ 2^140 (member ~ 2^180);
    the coast/fd boundary exact at i0 = ceil(D3(y)/2); exit-depth
    independence checked as the TWO-SIDED CP2 identity (fd depths
    i < i0 positive and non-pd, coast depths i >= i0 zero and pd)
    — the one-sided v_2 reading is a tautology and is not the leg.
7.  CP4-b: planted-deep mirror exits — y = 2^a z - 1 with
    D3(y) = 3a for a in {5, 7, 12, 40}; prompt exit k = ceil(3a/2)
    and the pin returns the planted depth v = a exactly (top
    member ~ 2^186).
8.  CP5-a/b: the general cone CP0 both sides at every realized
    odd-pd first-arrival pair, and the NEGATIVE CONTROL — the same
    (D3, k) cell realizes MULTIPLE first-arrival depths off-coast
    (witness (D3, k) = (3, 2) with v in {1, 2}): determinism lives
    only on the coast.
9.  CP6: the CP4-(III) classification datum on the battery
    (convergent data, fence loud): realized chains with entry
    depth, exit depth, and odd-part storage caps.

Executed legs: 13 strict PASS + 1 data line, exit 0. (A superseded
earlier display counted "14 checks" by including the data
line; the executed-leg count is primary.)

Battery = the same convergent prefixes (27, 703, 26623, 9663) +
engineered climbs eng(8,3)/eng(40,1)/eng(40,123) + the escalating
cascade word + the DEEPTOP stretch as L293's census (re-derived
here from the committed conventions; self-contained, no
cross-claim imports). FENCES: the battery is finite
convergent-or-engineered data — it calibrates the lemmas' logic
per-datum and is never divergence evidence; forward scans are
horizon-fenced with skips counted; engineered families are finite
grids with caps stated per block. Full mode pins the committed
in-vivo author-battery figures exactly (148 windowed coasts / 128
realized pins, k_max 6, zero skips / 71 chains, exit depths
{2..6}, promptness 65-5-1 / 774 odd-pd pairs / 5 off-coast
multi-depth cells).

Runtime: --quick ~0.5 s (DEEPTOP truncated to 120 letters, count
guards as floors); full (default) ~0.8 s (committed counts exact).
"""

import sys

from tools import Checker, evidence_parser, t_step, v2

arguments = evidence_parser(
    'Verify L294 (coast pin): the CP0 cone, the CP1 pin, CP2 chain '
    'anatomy, CP3 conversion + mirror, the engineered zones and '
    'planted mirrors, the off-coast negative control, and the '
    'CP4-(III) classification datum.').parse_args()
checker = Checker()

DEEPTOP_CAP = 120 if arguments.quick else 240
FULL = not arguments.quick


# --- lane primitives, re-derived from the committed conventions ---

def v(x):
    """Germ(-1) depth v(x) = v_2(x + 1)."""
    return v2(x + 1)


def d3(x):
    """D3(x) = max_{k>=0} (3 v(T^k x) - 2k) under the certified
    stopping rule: the future sup past step k is dominated once
    2^(best + 2k) >= (x_k + 1)^3 (soundness constant 3^3 < 2^5)."""
    best = 3 * v(x)
    y = x
    k = 0
    while True:
        if (1 << (best + 2 * k)) >= (y + 1) ** 3:
            return best
        y = t_step(y)
        k += 1
        term = 3 * v(y) - 2 * k
        if term > best:
            best = term


def is_pd(x):
    """Present-dominated: D3(x) = 3 v(x)."""
    return d3(x) == 3 * v(x)


def orbit(x, n):
    xs = [x]
    for _ in range(n):
        xs.append(t_step(xs[-1]))
    return xs


def eng(t, w):
    """Engineered climb entry 2^t (2w + 1) - 1 (launch depth t)."""
    return (1 << t) * (2 * w + 1) - 1


def word_prefix_matches(x, w, length):
    if x == 0:
        return all(b == 0 for b in w[:length])
    for j in range(length):
        if (x & 1) != w[j]:
            return False
        x = t_step(x)
    return True


def realize_word(w):
    """Minimal positive residue mod 2^len realizing parity word w
    (bit-by-bit lift along the word bijection)."""
    r = 0
    for length in range(1, len(w) + 1):
        if word_prefix_matches(r, w, length):
            continue
        r = r + (1 << (length - 1))
        if not word_prefix_matches(r, w, length):
            raise RuntimeError('bijection lift failed')
    return r if r else 1 << len(w)


def cascade_word(t0, stages):
    """Escalating cascade word 1^{t_0} 0 1^{t_1} 0 ... with
    t_{i+1} = ceil((5 t_i + 2)/3)."""
    ts, t = [], t0
    for _ in range(stages):
        ts.append(t)
        t = -((-(5 * t + 2)) // 3)
    w = []
    for t_i in ts:
        w.extend([1] * t_i)
        w.append(0)
    return w


def deeptop_word(ncap):
    """DEEPTOP schedule word: blocks 1^j 0^3, j = 4, 8, 12, ...
    while total length < ncap."""
    wd, j = [], 4
    while len(wd) < ncap:
        wd += [1] * j + [0] * 3
        j += 4
    return wd


def pd_times(xs, lo, hi):
    return [k for k in range(lo, hi + 1) if is_pd(xs[k])]


def battery():
    """Convergent prefixes + engineered climbs + the escalating
    cascade (windows over the pre-tail stretch, floor 41)."""
    bats = []
    for x0 in (27, 703, 26623, 9663):
        xs = orbit(x0, 500)
        top = next((k for k, x in enumerate(xs) if x < 41),
                   len(xs) - 1) - 1
        for a0 in range(0, max(top - 60, 1), 40):
            bats.append((xs, a0, min(a0 + 120, top)))
    for t, wpar in ((8, 3), (40, 1), (40, 123)):
        xs = orbit(eng(t, wpar), 400)
        top = next((k for k, x in enumerate(xs) if x < 41),
                   len(xs) - 1) - 1
        bats.append((xs, 0, top))
    w_casc = cascade_word(4, 7)
    xs = orbit(realize_word(w_casc), len(w_casc) + 40)
    bats.append((xs, 0, len(w_casc)))
    return bats


# --- pin/chain machinery under test ---

def pin_v(k):
    """CP1's closed form: the unique v with 3v in
    {2k - 2, 2k - 1, 2k}."""
    return (2 * k) // 3


def first_pd_after(xs, s):
    """(k, p) for the first pd time p = s + k > s inside the orbit
    array, else None (horizon fence — callers count skips)."""
    for p in range(s + 1, len(xs)):
        if is_pd(xs[p]):
            return p - s, p
    return None


def coast_chains(xs, top):
    """Maximal chains of consecutive coast times in [0, top] as
    (first, last) index pairs."""
    chains = []
    for k in range(0, top + 1):
        if xs[k] % 2 == 0 and is_pd(xs[k]):
            if chains and k == chains[-1][1] + 1:
                chains[-1][1] = k
            else:
                chains.append([k, k])
    return [(a, b) for a, b in chains]


def dedup_orbits(bats):
    """(xs, top) per distinct orbit: top = last battery-window
    index seen for that orbit (the certified region)."""
    seen = {}
    for xs, _, hi in bats:
        key = id(xs)
        if key not in seen:
            seen[key] = [xs, hi]
        else:
            seen[key][1] = max(seen[key][1], hi)
    return [(xs, top) for xs, top in seen.values()]


# --- the battery and DEEPTOP, computed once ---

wd = deeptop_word(DEEPTOP_CAP)
n_dt = len(wd)
xs_dt = orbit(realize_word(wd), n_dt + 60)
bats = battery() + [(xs_dt, 0, n_dt)]
orbs = dedup_orbits(bats)

# --- CP0: pin + mirror arithmetic ---

ok_unique = ok_closed = True
for k in range(1, 3001):
    mults = [t for t in (2 * k - 2, 2 * k - 1, 2 * k) if t % 3 == 0]
    ok_unique &= len(mults) == 1
    ok_closed &= mults[0] == 3 * pin_v(k)
ok_cases = all({0: 2 * k, 1: 2 * k - 2, 2: 2 * k - 1}[k % 3]
               == 3 * pin_v(k) for k in range(1, 3001))
checker.check(
    'CP0-a pin arithmetic: {2k-2, 2k-1, 2k} contains exactly one '
    'multiple of 3 and it is 3 floor(2k/3); k <= 3000 exhaustive '
    'plus the residue-case table (2k / 2k-2 / 2k-1 by k mod 3)',
    ok_unique and ok_closed and ok_cases)

ok_mirror_ar = all(pin_v((3 * a + 1) // 2) == a
                   for a in range(1, 2001))
checker.check(
    'CP0-b mirror-identity arithmetic floor(2 ceil(3a/2)/3) = a, '
    'a <= 2000 (CP3 prompt-exit return)', ok_mirror_ar)

# --- CP1: census pin + forward cone at every windowed coast ---

n_coast_w = 0
ok_as0 = ok_cone = True
for xs, lo, hi in bats:
    for k in pd_times(xs, lo, hi):
        if xs[k] % 2 == 0:
            n_coast_w += 1
            ok_as0 &= v(xs[k]) == 0 and d3(xs[k]) == 0
            ok_cone &= all(3 * v(xs[k + j]) <= 2 * j
                           for j in range(min(len(xs) - k,
                                              hi - k + 1)))
checker.check(
    f'CP1-a census pin: {n_coast_w} windowed battery coast times, '
    f'every one v = 0, D3 = 0 (committed census figure 148 in '
    f'full mode)',
    ok_as0 and (n_coast_w == 148 if FULL else n_coast_w >= 60))
checker.check(
    'CP1-b FN-ii cone in vivo at every windowed coast '
    '(3 v(x_(s+k)) <= 2k to the window end)', ok_cone)

# --- CP2: THE PIN in vivo, orbit-deduped, skips loud ---

n_pin = n_skip = kmax = 0
ok_pin = True
for xs, top in orbs:
    for s in range(0, top + 1):
        if xs[s] % 2 == 0 and is_pd(xs[s]):
            hit = first_pd_after(xs, s)
            if hit is None:
                n_skip += 1
                continue
            k, p = hit
            n_pin += 1
            kmax = max(kmax, k)
            ok_pin &= 2 * (k - 1) <= 3 * v(xs[p]) <= 2 * k
            ok_pin &= v(xs[p]) == pin_v(k)
checker.check(
    f'CP2 THE PIN in vivo: v(first pd) == floor(2k/3) EXACT at '
    f'{n_pin} realized coast points (orbit-deduped; k_max = '
    f'{kmax}; horizon skips = {n_skip}, counted loud)',
    ok_pin and n_skip == 0
    and (n_pin == 128 if FULL else n_pin >= 50))

# --- CP3: chain anatomy + exit parity + conversion ---

n_chain = n_trunc = 0
ok_hal = ok_exit = ok_nonpd = ok_parity = ok_conv = True
promptness = {}
exit_depths = set()
for xs, top in orbs:
    for a, b in coast_chains(xs, top):
        # truncation fence: the chain must certifiably end at b
        if b + 1 >= len(xs) or (xs[b + 1] % 2 == 0
                                and is_pd(xs[b + 1])):
            n_trunc += 1
            continue
        n_chain += 1
        ok_hal &= all(xs[t + 1] * 2 == xs[t] for t in range(a, b))
        m_last = v2(xs[b])
        y = xs[b] >> m_last
        d_y = d3(y)
        ok_exit &= m_last == (d_y + 1) // 2 and m_last >= 2
        ok_exit &= all(d3(xs[t]) == max(0, d_y - 2 * v2(xs[t]))
                       for t in range(a, b + 1))
        ok_nonpd &= all(xs[b + j] % 2 == 0 and not is_pd(xs[b + j])
                        for j in range(1, min(m_last,
                                              len(xs) - b)))
        hit = first_pd_after(xs, b)
        if hit is None:
            n_trunc += 1
            continue
        k, p = hit
        ok_parity &= xs[p] % 2 == 1 and v(xs[p]) >= 1
        ok_conv &= k >= m_last and v(xs[p]) == pin_v(k)
        ok_conv &= 3 * v(xs[p]) >= d_y - 2
        promptness[k - m_last] = promptness.get(k - m_last, 0) + 1
        exit_depths.add(m_last)
checker.check(
    f'CP3-a chain anatomy at {n_chain} maximal chains (members = '
    f'consecutive halvings; D3(2^i y) = max(0, D3(y) - 2i) at '
    f'every member; exit depth == ceil(D3(y)/2) >= 2 exactly; '
    f'truncated chains skipped loud = {n_trunc})',
    ok_hal and ok_exit
    and (n_chain == 71 if FULL else n_chain >= 30))
checker.check(
    'CP3-b post-chain run even and non-pd; FIRST pd after every '
    'maximal chain is ODD (v >= 1) — exit parity',
    ok_nonpd and ok_parity)
checker.check(
    'CP3-c conversion in vivo: k >= exit depth m, v(first pd) == '
    'floor(2k/3), and 3v >= D3(y) - 2 at every realized chain '
    'exit',
    ok_conv and (promptness == {0: 65, 2: 5, 4: 1} if FULL
                 else bool(promptness))
    and (exit_depths == {2, 3, 4, 5, 6} if FULL
         else bool(exit_depths)))
print(f'  data CP3: chains = {n_chain}, truncated = {n_trunc}, '
      f'exit depths realized = {sorted(exit_depths)}, promptness '
      f'(k - m: count) = {sorted(promptness.items())}')

# --- CP4-a: engineered coast zones (two-sided identity check) ---

ys = (27, 703, 26623, (1 << 140) + 2 ** 77 + 2 ** 31 + 7)
ok_id = ok_indep = ok_bdry = True
n_cells = 0
for y in ys:
    d_y = d3(y)
    i0 = (d_y + 1) // 2
    ok_bdry &= d3((1 << i0) * y) == 0 and is_pd((1 << i0) * y)
    ok_bdry &= not is_pd((1 << (i0 - 1)) * y)
    for j in (i0, i0 + 8, i0 + 16, i0 + 32, i0 + 40):
        n_cells += 1
        ok_id &= d3((1 << j) * y) == 0 and is_pd((1 << j) * y)
    # exit-depth independence = the CP2 identity sampled on BOTH
    # sides of the boundary (fd depths positive and non-pd, coast
    # depths zero and pd); the one-sided v_2 read is a tautology
    for i in (1, max(1, i0 // 2), i0 - 1, i0, i0 + 1, i0 + 25):
        xi = (1 << i) * y
        ok_indep &= d3(xi) == max(0, d_y - 2 * i)
        ok_indep &= is_pd(xi) == (i >= i0)
big = (1 << 40) * ys[-1]
checker.check(
    f'CP4-a engineered coast zones: D3(2^j y) = 0 (zero storage) '
    f'at {n_cells} cells over 4 odd parts incl. y ~ 2^140 with '
    f'member 2^40 y (bitlen {big.bit_length()}); coast/fd '
    f'boundary exact at i0 = ceil(D3(y)/2); exit depth '
    f'INDEPENDENT of entry depth via the two-sided CP2 identity',
    ok_id and ok_indep and ok_bdry and n_cells == 20
    and big.bit_length() >= 180)

# --- CP4-b: planted-deep mirror exits ---

ok_mirror = True
n_planted = 0
top_bits = 0
for a in (5, 7, 12, 40):
    y = None
    for z in range(1, 400, 2):
        cand = (1 << a) * z - 1
        if d3(cand) == 3 * a:
            y = cand
            break
    if y is None:
        ok_mirror = False
        break
    n_planted += 1
    i0 = (3 * a + 1) // 2
    x = (1 << (i0 + 6)) * y          # enter above the exit
    xs = orbit(x, i0 + 6 + 4)
    hit = first_pd_after(xs, 6)      # last coast at index 6
    ok_mirror &= (v2(xs[6]) == i0 and is_pd(xs[6])
                  and d3(xs[6]) == 0)
    ok_mirror &= hit is not None and hit[0] == i0
    ok_mirror &= xs[6 + i0] == y and v(y) == a
    ok_mirror &= pin_v(i0) == a      # the pin returns the plant
    top_bits = max(top_bits, x.bit_length())
checker.check(
    f'CP4-b planted-deep mirror exits: y = 2^a z - 1 with '
    f'D3(y) = 3a found for a in (5, 7, 12, 40) ({n_planted}/4); '
    f'prompt exit k = ceil(3a/2) and the PIN RETURNS THE PLANTED '
    f'DEPTH v = a exactly (top member bitlen {top_bits})',
    ok_mirror and n_planted == 4
    and (top_bits == 106 if FULL else top_bits >= 100))

# --- CP5: general cone + the off-coast negative control ---

ok_width = True
seen_cells = {}
n_odd_pairs = 0
for xs, top in orbs:
    for s in range(0, top + 1):
        if xs[s] % 2 == 1 and is_pd(xs[s]):
            hit = first_pd_after(xs, s)
            if hit is None:
                continue
            k, p = hit
            n_odd_pairs += 1
            big_p = 3 * v(xs[s])     # = D3(x_s) at a pd time
            ok_width &= (2 * (k - 1) <= 3 * v(xs[p])
                         <= big_p + 2 * k)
            seen_cells.setdefault((big_p, k),
                                  set()).add(v(xs[p]))
multi = {pk: vs for pk, vs in seen_cells.items() if len(vs) >= 2}
checker.check(
    f'CP5-a general cone CP0 both sides at {n_odd_pairs} realized '
    f'odd-pd first-arrival pairs (window width D3 + 2)',
    ok_width and (n_odd_pairs == 774 if FULL
                  else n_odd_pairs >= 300))
witness = sorted(multi.items())[0] if multi else None
checker.check(
    f'CP5-b NEGATIVE CONTROL: the same (D3, k) cell realizes '
    f'MULTIPLE first-arrival depths at {len(multi)} off-coast '
    f'cells (witness {witness}) — determinism lives only on the '
    f'coast',
    (len(multi) == 5 and witness is not None
     and witness[0] == (3, 2) and witness[1] == {1, 2})
    if FULL else len(multi) >= 1)

# --- CP6: the CP4-(III) classification datum ---

rows = []
for xs, top in orbs:
    for a, b in coast_chains(xs, top):
        if b + 1 >= len(xs) or (xs[b + 1] % 2 == 0
                                and is_pd(xs[b + 1])):
            continue
        m_last = v2(xs[b])
        rows.append((v2(xs[a]), m_last, d3(xs[b] >> m_last)))
e_max = max(r[0] for r in rows)
m_max = max(r[1] for r in rows)
d_max = max(r[2] for r in rows)
checker.check(
    f'CP6 CP4-(III) classification datum on the battery: '
    f'{len(rows)} chains, entry depth <= {e_max}, exit depth <= '
    f'{m_max}, odd-part storage D3(y) <= {d_max} — CONVERGENT '
    f'data (calibrates the trichotomy objects; never divergence '
    f'evidence)',
    (len(rows), e_max, m_max, d_max) == (71, 7, 6, 12)
    if FULL else len(rows) >= 30)

sys.exit(checker.finish())
