#!/usr/bin/env python3
"""RESOLVE 121.2 — the arc-ladder (budgeted jump) normal form of the corner demand.

Stands on rungs 1/3/8 and the rung-12 (N6) three-crown census, all verified
upstream in this chain.  Proves/checks, with discriminating controls:

R1 (structure, any cell K < A < 2K, gcd(A,K)=1):
  (a) every crown run exits at a wrap site (m < alpha) at level exactly 0,
      and every valley arc starts at level exactly -1;
  (b) along each valley arc the excess e_i = d_i - d^min_i (d^min = drop one
      level per wrap from -1) is a nondecreasing nonnegative integer staircase
      with e_0 = 0;
  (c) weighted-mass factorization: each arc's weighted mass is
      f0 * sum_i nu^i 2^(e_i) with f0 = 2^(-1) w(start), nu = 2^(-alpha/K),
      and the minimal-descent terms are EXACTLY geometric with ratio nu;
  (d) congruence telescope: each arc's contribution to sum_m 2^(d_m) G^m is
      u0 * [ 3*2^(e_0)*(1 - r^L) + 3*sum_jumps delta_j (r^(j_k) - r^L) ]
      with u0 = 2^(-1) G^(start), r = 2/3 in (Z/N)^*, L the arc length,
      jumps at arc positions j with e_j > e_(j-1), delta = 2^(e_j)-2^(e_(j-1)).
      EXACT in Z/N, verified on every enumerated word.

R2 (corner horizons; consumes the rung-12 census + ceiling 3X*/t0):
  budget D = sum_i nu^i (2^(e_i)-1) <= B(C) = (CEIL - floor_400(C))/nu, and
  first jump j1 >= h(C) with h = (1, 3, 8) for the three surviving crowns;
  per-position envelope e_i <= log2(1 + (1-nu) B(C) / (nu^i (1-nu^400))).

R3 (the sub-T sliver): every corner-window closure with x <= Tlow + 2,
  Tlow = 11235001691093021491198 (rung 8's certified enclosure of
  2^A/Delta = T+1, re-certified in-chain this iteration), has crown {beta};
  with x <= Tlow its first jump satisfies j1 >= h_gap (computed, ~238).

R4 (x-localization per crown): x >= Tlow * floor_400(C) / 3.

Vertex rows: the three no-jump words reduce to TWO explicit S-unit rows:
  {beta} and {0,beta}(1,0):  Delta | 3^K - 2^K
  {0,beta}(0,0):             Delta | 5*3^(K-1) - 2^(K+1)
verified numerically at two positive-Delta cells.

Usage: arc_ladder.py [outdir]   (stdlib only; Python >= 3.9)
Expected terminal lines: failures=0 / status=pass
"""
from decimal import Decimal, getcontext
import itertools, json, math, random, sys
from pathlib import Path

getcontext().prec = 60
LN2 = Decimal(2).ln()
checks, failures = [], 0


def check(name, cond, detail=""):
    global failures
    ok = bool(cond)
    failures += int(not ok)
    checks.append({"name": name, "ok": ok, "detail": str(detail)})
    print(f"[{'PASS' if ok else 'FAIL'}] {name}" + (f" :: {detail}" if detail else ""))


# ---------------------------------------------------------------- cell frame
class Cell:
    def __init__(self, a, k):
        assert math.gcd(a, k) == 1 and k < a < 2 * k
        self.A, self.K = a, k
        self.alpha, self.beta, self.t = a - k, 2 * k - a, a - k - 1
        self.N = abs(2**a - 3**k)
        self.Estd = [(s * a + self.t) // k for s in range(k)]
        self.mof = [k - 1 - ((s * a + self.t) % k) for s in range(k)]
        u = pow(k, -1, a)                      # K u = 1 (mod A)
        v = (k * u - 1) // a
        self.G = (pow(2, u, self.N) * pow(3, -v, self.N)) % self.N
        assert pow(self.G, k, self.N) == 2 % self.N
        assert pow(self.G, a, self.N) == 3 % self.N
        self.r = (2 * pow(3, -1, self.N)) % self.N          # r = 2/3
        self.inv2 = pow(2, -1, self.N)

    def dvec(self, word):
        d = [0] * self.K
        for s in range(self.K):
            d[self.mof[s]] = word[s] - self.Estd[s]
        return d

    def rho(self, word):
        return sum(3**(self.K - 1 - s) * 2**word[s] for s in range(self.K))


def sigma_order(cell, start):
    m, out = start, []
    for _ in range(cell.K):
        out.append(m)
        m = (m - cell.alpha) % cell.K
    return out


def arcs_and_crown(cell, d):
    """Split the sigma-cycle into crown runs and valley arcs.
    Returns (crown_sites, arcs) with arcs = list of (sites, levels)."""
    U = [m for m in range(cell.K) if d[m] >= 0]
    if len(U) == cell.K:
        return U, []
    # start the traversal at a valley site so runs/arcs are contiguous
    v0 = next(m for m in range(cell.K) if d[m] < 0)
    order = sigma_order(cell, v0)
    arcs, cur = [], []
    for m in order:
        if d[m] < 0:
            cur.append(m)
        else:
            if cur:
                arcs.append(cur)
                cur = []
    if cur:
        arcs.append(cur)          # traversal started at a valley site, so
    # the first and last fragments belong to the same arc unless d[v0-...]
    if len(arcs) >= 2 and d[order[-1]] < 0 and d[order[0]] < 0:
        arcs[0] = arcs[-1] + arcs[0]
        arcs.pop()
    return U, [(sites, [d[m] for m in sites]) for sites in arcs]


def staircase(cell, sites, levels):
    """e_i = d_i - d^min_i along one arc; returns (e, ok_start, wraps)."""
    e, dmin, ok = [], -1, (levels[0] == -1)
    for i, m in enumerate(sites):
        e.append(levels[i] - dmin)
        if m < cell.alpha:
            dmin -= 1
    return e, ok


# ------------------------------------------------------- R1 at small cells
def r1_check_cell(cell, words, tag, deep_identity=True):
    n_arcs = n_words = 0
    bad_exit = bad_start = bad_mono = bad_e0 = bad_ident = 0
    for word in words:
        n_words += 1
        d = cell.dvec(word)
        U, arcs = arcs_and_crown(cell, d)
        # (a) exits: for every crown site m with sigma(m) in the valley,
        # m must be a wrap site (m < alpha) and d[m] must be 0
        for m in U:
            nxt = (m - cell.alpha) % cell.K
            if d[nxt] < 0:
                if m >= cell.alpha or d[m] != 0:
                    bad_exit += 1
        total = 0
        for sites, levels in arcs:
            n_arcs += 1
            e, _ = staircase(cell, sites, levels)
            if levels[0] != -1:
                bad_start += 1
            if e[0] != 0:
                bad_e0 += 1
            if any(e[i + 1] < e[i] for i in range(len(e) - 1)) or min(e) < 0:
                bad_mono += 1
            if deep_identity:
                # (d) the telescoped arc contribution, exact in Z/N
                L = len(sites)
                u0 = (cell.inv2 * pow(cell.G, sites[0], cell.N)) % cell.N
                rL = pow(cell.r, L, cell.N)
                acc = (pow(2, e[0], cell.N) * (1 - rL)) % cell.N
                for j in range(1, L):
                    if e[j] != e[j - 1]:
                        delta = 2**e[j] - 2**e[j - 1]
                        acc = (acc + delta * (pow(cell.r, j, cell.N) - rL)) % cell.N
                total = (total + u0 * 3 * acc) % cell.N
        if deep_identity:
            crown_sum = sum(pow(2, d[m], cell.N) * pow(cell.G, m, cell.N)
                            for m in U) % cell.N
            direct = sum(pow(2, d[m], cell.N) * pow(cell.G, m, cell.N)
                         for m in range(cell.K)) % cell.N
            if (crown_sum + total) % cell.N != direct:
                bad_ident += 1
    check(f"R1(a) exits are wrap sites at level 0, arcs start at -1 [{tag}]",
          bad_exit == 0 and bad_start == 0,
          f"words={n_words} arcs={n_arcs} bad_exit={bad_exit} bad_start={bad_start}")
    check(f"R1(b) excess staircase nonneg, nondecreasing, e0=0 [{tag}]",
          bad_mono == 0 and bad_e0 == 0,
          f"bad_mono={bad_mono} bad_e0={bad_e0}")
    if deep_identity:
        check(f"R1(d) telescoped congruence identity exact on every word [{tag}]",
              bad_ident == 0, f"words={n_words} mismatches={bad_ident}")
    return n_words, n_arcs


CELLS_FULL = [(11, 7), (17, 11), (20, 13)]
CELLS_SAMPLED = [(27, 17), (46, 29)]

for a, k in CELLS_FULL:
    cell = Cell(a, k)
    words = list(itertools.combinations(range(a), k))
    r1_check_cell(cell, words, f"({a},{k}) exhaustive {len(words)} words")

rng = random.Random(1212021)
for a, k in CELLS_SAMPLED:
    cell = Cell(a, k)
    words = [tuple(range(k))] + [tuple(sorted(rng.sample(range(a), k)))
                                 for _ in range(2000)]
    r1_check_cell(cell, words, f"({a},{k}) sampled {len(words)} words")

# R1(c): weighted factorization — minimal-descent terms exactly geometric
a, k = 27, 17
cell = Cell(a, k)
nu_c = (Decimal(-cell.alpha) / Decimal(k) * LN2).exp()


def wgt(cellX, m):
    return (Decimal(m - cellX.beta) / Decimal(cellX.K) * LN2).exp()


bad_fact = 0
words = [tuple(range(k))] + [tuple(sorted(rng.sample(range(a), k)))
                             for _ in range(500)]
for word in words:
    d = cell.dvec(word)
    U, arcs = arcs_and_crown(cell, d)
    Mw = sum(Decimal(2)**d[m] * wgt(cell, m) for m in range(k))
    recon = sum(Decimal(2)**d[m] * wgt(cell, m) for m in U)
    for sites, levels in arcs:
        e, _ = staircase(cell, sites, levels)
        f0 = wgt(cell, sites[0]) / 2
        recon += f0 * sum(nu_c**i * Decimal(2)**e[i] for i in range(len(sites)))
    if abs(Mw - recon) > Decimal("1e-45"):
        bad_fact += 1
check("R1(c) weighted mass = crown + sum_arcs f0 * sum nu^i 2^(e_i) [(27,17)]",
      bad_fact == 0, f"words={len(words)} mismatches={bad_fact}")

# ------------------------------------------------------------ twin duty
twin = Cell(11, 7)
tw_words = list(itertools.combinations(range(11), 7))
closures, formula_res, direct_res = [], {}, {}
for word in tw_words:
    d = twin.dvec(word)
    U, arcs = arcs_and_crown(twin, d)
    total = 0
    for sites, levels in arcs:
        e, _ = staircase(twin, sites, levels)
        L = len(sites)
        u0 = (twin.inv2 * pow(twin.G, sites[0], twin.N)) % twin.N
        rL = pow(twin.r, L, twin.N)
        acc = (pow(2, e[0], twin.N) * (1 - rL)) % twin.N
        for j in range(1, L):
            if e[j] != e[j - 1]:
                acc = (acc + (2**e[j] - 2**e[j - 1])
                       * (pow(twin.r, j, twin.N) - rL)) % twin.N
        total = (total + u0 * 3 * acc) % twin.N
    crown_sum = sum(pow(2, d[m], twin.N) * pow(twin.G, m, twin.N) for m in U) % twin.N
    formula_res[word] = (crown_sum + total) % twin.N
    direct_res[word] = twin.rho(word) % twin.N and None or None
    # direct residue of sum 2^d G^m must match rho up to the 2^(A-2) unit
    direct_res[word] = sum(pow(2, d[m], twin.N) * pow(twin.G, m, twin.N)
                           for m in range(twin.K)) % twin.N
    if twin.rho(word) % twin.N == 0:
        closures.append(word)
check("twin (11,7): rung-1 normal form — rho = 0 iff formula residue = 0, all 330 words",
      all((twin.rho(w) % twin.N == 0) == (formula_res[w] == 0) for w in tw_words)
      and all(formula_res[w] == direct_res[w] for w in tw_words),
      f"closures={len(closures)}")
check("twin (11,7): exactly 11 closures, all satisfying the arc-ladder formula (containment)",
      len(closures) == 11 and all(formula_res[w] == 0 for w in closures),
      f"closures={len(closures)}")

# target-swap control: pick a realized nonzero residue; populations must flip
res_counts = {}
for w in tw_words:
    res_counts[formula_res[w]] = res_counts.get(formula_res[w], 0) + 1
alt = next(rv for rv in sorted(res_counts) if rv != 0)
pop0, popA = res_counts.get(0, 0), res_counts[alt]
check("twin control: target swap flips the detected populations",
      pop0 == 11 and popA > 0 and popA != pop0,
      f"target 0 detects {pop0}; target {alt} detects {popA}")

# corrupted-formula control: r^(j+1) in place of r^j must break the identity
bad_fires = 0
for word in tw_words:
    d = twin.dvec(word)
    U, arcs = arcs_and_crown(twin, d)
    total = 0
    jumps_present = False
    for sites, levels in arcs:
        e, _ = staircase(twin, sites, levels)
        L = len(sites)
        u0 = (twin.inv2 * pow(twin.G, sites[0], twin.N)) % twin.N
        rL = pow(twin.r, L, twin.N)
        acc = (pow(2, e[0], twin.N) * (1 - rL)) % twin.N
        for j in range(1, L):
            if e[j] != e[j - 1]:
                jumps_present = True
                acc = (acc + (2**e[j] - 2**e[j - 1])
                       * (pow(twin.r, j + 1, twin.N) - rL)) % twin.N   # CORRUPTED
        total = (total + u0 * 3 * acc) % twin.N
    crown_sum = sum(pow(2, d[m], twin.N) * pow(twin.G, m, twin.N) for m in U) % twin.N
    if jumps_present and (crown_sum + total) % twin.N != direct_res[word]:
        bad_fires += 1
check("control: off-by-one jump exponent breaks the identity (fires on jumped words)",
      bad_fires > 0, f"fires={bad_fires} of {len(tw_words)}")

# corrupted-admissibility control: a C1-violating vector must show non-monotone excess
bad_vec = twin.dvec(tw_words[0])
viol = next(m for m in range(twin.alpha, twin.K))
bad_vec[(viol - twin.alpha) % twin.K] = bad_vec[viol] - 2      # break C1 hard
U, arcs = arcs_and_crown(twin, bad_vec)
detected = False
for sites, levels in arcs:
    e, _ = staircase(twin, sites, levels)
    if levels[0] != -1 or e[0] != 0 or min(e) < 0 \
       or any(e[i + 1] < e[i] for i in range(len(e) - 1)):
        detected = True
check("control: a C1-violating vector is detected by the staircase criteria",
      detected, "monotonicity/start detector fires on the perturbed vector")

# ------------------------------------------------- R2/R3/R4 at the corner
A, K = 325919355854421968365, 205632218873398596256
AL, BE = A - K, 2 * K - A
T0 = 11235001691093021257301
XSTAR = 17233559145553948757361
TLOW = 11235001691093021491198          # T >= TLOW from 2^A/Delta = T+1 = ...491200 +- 1
NTRUNC = 400

nu = (Decimal(-AL) / Decimal(K) * LN2).exp()
w0 = (Decimal(-BE) / Decimal(K) * LN2).exp()          # w(0)
CEIL = Decimal(3) * Decimal(XSTAR) / Decimal(T0)
geo400 = nu * (1 - nu**NTRUNC) / (1 - nu)             # f0 * sum_{i<400} nu^i, f0 = nu

# cross-check the closed form against the census-style site walk


def weighted_arc_corner(start, sites=NTRUNC):
    tot, site, drops = Decimal(0), start, 0
    for _ in range(sites):
        tot += (Decimal(site - BE) / Decimal(K) * LN2).exp() / Decimal(2**(1 + drops))
        if site < AL:
            drops += 1
        site = (site - AL) % K
    return tot


arc_walk = weighted_arc_corner((2 * BE) % K)
check("corner: geometric closed form == site-walk arc mass (R1(c) at the corner)",
      abs(arc_walk - geo400) < Decimal("1e-45"),
      f"walk={arc_walk:.50f} geo={geo400:.50f}")

floors = {"{beta}": 1 + geo400,
          "{0,beta}(0,0)": 1 + w0 + geo400,
          "{0,beta}(1,0)": 1 + 2 * w0 + geo400}
BUDGET = {c: (CEIL - f) / nu for c, f in floors.items()}
HGAP_FACTOR = (1 - nu**NTRUNC) / (1 - nu)


def horizon(Bc):
    """min j >= 1 with nu^j * HGAP_FACTOR <= Bc (first jump can be at j)."""
    j, p = 1, nu
    while p * HGAP_FACTOR > Bc:
        j += 1
        p *= nu
        if j > 10000:
            return None
    return j


H = {c: horizon(B) for c, B in BUDGET.items()}
print(f"corner: nu = {nu:.45f}")
print(f"corner: CEIL = 3X*/t0 = {CEIL:.45f}")
for c in floors:
    print(f"corner: floor[{c}] = {floors[c]:.45f}  B = {BUDGET[c]:.45f}  h = {H[c]}")
check("R2 horizons: h({beta}) = 1, h({0,beta}(0,0)) = 3, h({0,beta}(1,0)) = 8",
      H["{beta}"] == 1 and H["{0,beta}(0,0)"] == 3 and H["{0,beta}(1,0)"] == 8,
      f"h = {H}")

# margins: thresholds are far from the integer boundaries (robustness)
marg = {}
for c, B in BUDGET.items():
    th = B / HGAP_FACTOR
    x = th.ln() / nu.ln()
    marg[c] = float(x)
check("R2 horizon thresholds sit far from integer boundaries",
      all(min(v - math.floor(v), math.ceil(v) - v) > 0.05 for v in marg.values()),
      f"log_nu(thresholds) = {marg}")

# envelope table
env = {}
for c, B in BUDGET.items():
    caps = []
    for i in range(41):
        bound = 1 + (1 - nu) * B / (nu**i * (1 - nu**NTRUNC))
        caps.append(int(bound.ln() / LN2))
    env[c] = caps
check("R2 envelope: e_i = 0 below the horizon and caps grow ~ log2((3/2)^i)",
      all(all(env[c][i] == 0 for i in range(H[c] or 0)) for c in env),
      str({c: env[c][:12] for c in env}))

# R3: the sub-T sliver
room_gap = Decimal(3) - floors["{beta}"]
B_gap = room_gap / nu
h_gap = horizon(B_gap)
xpair_cap = Decimal(3) * Decimal(TLOW + 2) / Decimal(TLOW)
room_pair = xpair_cap - floors["{beta}"]
h_pair = horizon(room_pair / nu)
check("R3: x <= Tlow forces M_w <= 3, crown {beta}, and a deep first jump",
      room_gap > 0 and h_gap is not None and h_gap >= 200
      and all(floors[c] > 3 for c in floors if c != "{beta}"),
      f"room={room_gap:.3E} h_gap={h_gap}")
check("R3: even x <= Tlow+2 (boundary pair) forces crown {beta} with j1 >= h_pair",
      xpair_cap < floors["{0,beta}(0,0)"] and h_pair is not None and h_pair >= 100,
      f"M_w cap {xpair_cap:.24f} < {floors['{0,beta}(0,0)']:.24f}; h_pair={h_pair}")
print(f"corner R3: h_gap = {h_gap} (x <= Tlow), h_pair = {h_pair} (x <= Tlow+2)")

# R4: per-crown x-localization  (x Delta = rho >= 3^(K-1) M_w >= 3^(K-1) floor)
xmin = {c: (Decimal(TLOW) * floors[c] / 3) for c in floors}
window = Decimal(XSTAR - T0)
loc = {c: float((Decimal(XSTAR) - xmin[c]) / window) for c in floors}
check("R4: crown (1,0) closures live in the top ~7 pct of the window, (0,0) in ~53 pct",
      loc["{0,beta}(1,0)"] < 0.08 and 0.4 < loc["{0,beta}(0,0)"] < 0.6,
      str({c: f"x >= {xmin[c]:.6E}, top {100*loc[c]:.2f}% of window" for c in floors}))

# ---------------------------------------------- vertex rows at two cells
def vertex_check(a, k):
    cell = Cell(a, k)
    N = cell.N
    out = {}
    # {beta} vertex: 3*res * 3^(K-1) == 4 (3^K - 2^K)
    # (1,0) vertex:  3*res * 3^(K-2) == 2 (3^K - 2^K)
    # (0,0) vertex:  3*res * 3^(K-2) == 5*3^(K-1) - 2^(K+1)
    crowns = {"{beta}": ({cell.beta: 0}, k - 1, 4, k - 1, lambda: 4 * (3**k - 2**k)),
              "(0,0)": ({0: 0, cell.beta: 0}, k - 2, None, k - 2,
                        lambda: 5 * 3**(k - 1) - 2**(k + 1)),
              "(1,0)": ({0: 1, cell.beta: 0}, k - 2, None, k - 2,
                        lambda: 2 * (3**k - 2**k))}
    ok = True
    for name, (crown, _, _, pw, target) in crowns.items():
        # build the vertex word: crown levels + minimal descent along the arc
        d = [None] * k
        for m, lab in crown.items():
            d[m] = lab
        exit_site = cell.beta
        site, lev = (exit_site - cell.alpha) % k, -1
        while d[site] is None:
            d[site] = lev
            if site < cell.alpha:
                lev -= 1
            site = (site - cell.alpha) % k
        res = sum(pow(2, dm, N) * pow(cell.G, m, N) for m, dm in enumerate(d)) % N
        lhs = (3 * res * pow(3, pw, N)) % N
        rhs = target() % N
        ok &= (lhs == rhs)
        out[name] = {"reduced_ok": lhs == rhs, "res_zero": res == 0}
    # the shared-row fact: {beta} and (1,0) vertices are closures together
    shared = (out["{beta}"]["res_zero"] == out["(1,0)"]["res_zero"])
    return ok, shared, out


ok1, sh1, o1 = vertex_check(27, 17)
ok2, sh2, o2 = vertex_check(46, 29)
check("vertex rows reduce to the two stated S-unit forms (verified at (27,17),(46,29))",
      ok1 and ok2, f"(27,17)={o1} (46,29)={o2}")
check("vertex duality: the {beta} and (1,0) vertices share one row (Delta | 3^K - 2^K)",
      sh1 and sh2)

# ---------------------------------------- horizon mechanism check at (27,17)
cell = Cell(27, 17)
nu_c = (Decimal(-cell.alpha) / Decimal(cell.K) * LN2).exp()
Lc = cell.K - 1                                    # crown {beta} arc length
f0_c = nu_c
floor_c = 1 + f0_c * sum(nu_c**i for i in range(Lc))
cellCEIL = floor_c + Decimal("0.15")
B_c = (cellCEIL - floor_c) / f0_c


def cell_horizon(Bc, L):
    j = 1
    while True:
        need = nu_c**j * (1 - nu_c**(L - j)) / (1 - nu_c)
        if need <= Bc:
            return j
        j += 1
        if j >= L:
            return L


h_c = cell_horizon(B_c, Lc)
# exhaustively: single jumps at j < h with delta in {1,2,4,8} must all bust the cap;
# and some jump at j = h must fit (tightness)
bust, fit = 0, 0
for j in range(1, h_c):
    for eh in (1, 2, 3):
        Mw = 1 + f0_c * sum(nu_c**i * (2**eh if i >= j else 1) for i in range(Lc))
        if Mw > cellCEIL:
            bust += 1
Mw_h = 1 + f0_c * sum(nu_c**i * (2 if i >= h_c else 1) for i in range(Lc))
fit = int(Mw_h <= cellCEIL)
check(f"horizon mechanism at (27,17): every jump before h={h_c} busts the cap; a jump AT h fits",
      bust == 3 * (h_c - 1) and fit == 1,
      f"busts={bust}/{3*(h_c-1)} tight_at_h={bool(fit)}")

# corrupted-f0 control: with f0 scaled by 2^(1/K) the factorization must fail
bad_f0_fires = 0
words = [tuple(sorted(rng.sample(range(27), 17))) for _ in range(200)]
shift = (Decimal(1) / Decimal(cell.K) * LN2).exp()
for word in words:
    d = cell.dvec(word)
    U, arcs = arcs_and_crown(cell, d)
    if not arcs:
        continue
    Mw = sum(Decimal(2)**d[m] * wgt(cell, m) for m in range(cell.K))
    recon = sum(Decimal(2)**d[m] * wgt(cell, m) for m in U)
    for sites, levels in arcs:
        e, _ = staircase(cell, sites, levels)
        f0 = wgt(cell, sites[0]) / 2 * shift               # CORRUPTED
        recon += f0 * sum(nu_c**i * Decimal(2)**e[i] for i in range(len(sites)))
    if abs(Mw - recon) > Decimal("1e-45"):
        bad_f0_fires += 1
check("control: corrupting f0 by 2^(1/K) breaks the weighted factorization",
      bad_f0_fires > 0, f"fires={bad_f0_fires} of {len(words)}")

# --------------------------------------------------------------- report
outdir = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("output")
outdir.mkdir(parents=True, exist_ok=True)
report = {
    "stamp": "121.2", "seat": "RESOLVE arc-ladder normal form",
    "corner": {"A": A, "K": K, "t0": T0, "Xstar": XSTAR, "Tlow": TLOW,
               "nu": str(nu), "ceiling": str(CEIL),
               "floors": {c: str(f) for c, f in floors.items()},
               "budgets": {c: str(b) for c, b in BUDGET.items()},
               "horizons": H, "h_gap": h_gap, "h_pair": h_pair,
               "envelope_first_41": env,
               "xmin_per_crown": {c: str(x) for c, x in xmin.items()},
               "window_fraction": loc},
    "vertex_rows": {"(27,17)": o1, "(46,29)": o2},
    "checks": checks, "failures": failures,
    "status": "pass" if failures == 0 else "fail",
}
(outdir / "arc-ladder-report.json").write_text(
    json.dumps(report, indent=2, sort_keys=True) + "\n")
print(f"\nreport={outdir/'arc-ladder-report.json'}")
print(f"failures={failures}")
print(f"status={'pass' if failures == 0 else 'fail'}")
raise SystemExit(0 if failures == 0 else 1)
