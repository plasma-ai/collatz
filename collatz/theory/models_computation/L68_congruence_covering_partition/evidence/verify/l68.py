"""L68 independent verification pipeline.

Built from the L68 statement + PROOF prose ONLY (no author evidence code
read). Three independent routes of my own:
  - tree: alive-class expansion carrying exact (a, rho, v = T^j(rep)),
    parities derived from v (NOT from orbit re-simulation)
  - oracle: definitional first-dip per residue by direct orbit simulation
    of a fresh representative (no rho recurrence)
  - DP: pure (level, odd-count) lattice walk (no classes at all)

Legs:
  A  affine identity: numeric assertion T^j(c + 2^j) = T^j(c) + m^a on
     every alive class with rep <= 2^12 (against direct simulation)
  B  partition P1/P2: tree vs definitional oracle per residue (k <= 10,
     all rigs); exact P2 arithmetic at every level to the horizons
  C  staircase P3: g(j) > 0 exactly on Beatty levels (exact powers)
  D  DP: N3(k) to k = 40 diff vs recorded table; N5 to k = 12
  E  ND_k minimal sizes k <= 22 via MY Hopcroft on the alive trie
     (authors use suffix hash-consing); diff vs the 22-term sequence
  F  layer 2: full all-class sweep -- b=+1 rho >= 0 + folded threshold
     lo(c) <= 1 max exactly 1 (m=3 j<=18, m=5 j<=12); (3,-1) piece
     inventory j <= 12 (count, first witness, direct member checks)
  G  layer-1 identity across signs (k <= 12): counts/sizes/staircase
     AND the set-level partition map diff (the identity clause hunt)
  H  mutation probes: corrupted drift comparison; corrupted rho sign
"""

import json
import sys

from aut import DFA, hopcroft, moore, canon

RIGS = {"3+1": (3, 1), "3-1": (3, -1), "5+1": (5, 1)}
HORIZON = {"3+1": 22, "3-1": 12, "5+1": 12}

ND3_SIZES = [3, 4, 5, 7, 10, 11, 15, 24, 25, 39, 40, 74, 111, 112, 220,
             322, 323, 582, 583, 1117, 1581, 1582]  # m=3, k=1..22
N3_SPOT = {19: 14990, 20: 27328, 21: 46611, 22: 93222, 40: 6402835000}


def T(m, b, x):
    return x // 2 if x % 2 == 0 else (m * x + b) // 2


def ceil_div(a, b):
    return -((-a) // b)


# --- tree expansion --------------------------------------------------------

def expand(m, b, K, keep_dipped=False, mut_drift=False, mut_rho=False):
    """Level-by-level class expansion. Node = (c, a, rho, v) at level j
    with v = T^j(c) for the residue representative c (c = 0 allowed).
    Returns per-level dicts: alive[j] = {c: (a, rho, v)},
    g[j] = first-dip count, firstdip[j] = {c: (a, rho)} and, if
    keep_dipped, allcls[j] = every class's (a, rho)."""
    alive = {0: {0: (0, 0, 0)}}
    g = {}
    firstdip = {}
    allcls = {}
    cur = {0: (0, 0, 0)}          # classes alive so far (never dipped)
    allcur = {0: (0, 0, 0)}       # every class (only if keep_dipped)
    for j in range(1, K + 1):
        nxt = {}
        gj = 0
        fd = {}
        for c, (a, rho, v) in cur.items():
            for t in (0, 1):
                cc = c + t * (1 << (j - 1))
                vv = v + t * m ** a
                p = vv & 1
                aa = a + p
                rr = (m * rho + b * (1 << (j - 1))) if p else rho
                if mut_rho:
                    rr = (m * rho - b * (1 << (j - 1))) if p else rho
                nv = T(m, b, vv)
                # first mutation attempt used >= for >, which is vacuous
                # (2^j = m^a impossible, m odd); off-by-one in j is real
                dip = ((1 << (j + 1)) > m ** aa) if mut_drift \
                    else ((1 << j) > m ** aa)
                if dip:
                    gj += 1
                    fd[cc] = (aa, rr)
                else:
                    nxt[cc] = (aa, rr, nv)
        if keep_dipped:
            nall = {}
            for c, (a, rho, v) in allcur.items():
                for t in (0, 1):
                    cc = c + t * (1 << (j - 1))
                    vv = v + t * m ** a
                    p = vv & 1
                    aa = a + p
                    rr = (m * rho + b * (1 << (j - 1))) if p else rho
                    nv = T(m, b, vv)
                    nall[cc] = (aa, rr, nv)
            allcur = nall
            allcls[j] = {c: (a, rho) for c, (a, rho, v) in nall.items()}
        alive[j] = nxt
        g[j] = gj
        firstdip[j] = fd
        cur = nxt
    return alive, g, firstdip, allcls


# --- definitional oracle (no recurrence) -----------------------------------

def first_dip_oracle(m, b, r, k):
    """Least j <= k with class (r mod 2^j) drift-dipped, else None.
    a_j computed by direct orbit simulation of a fresh representative."""
    for j in range(1, k + 1):
        rep = (r % (1 << j)) + (1 << j)   # any member works; avoid 0
        n = rep
        a = 0
        for _ in range(j):
            a += n & 1
            n = T(m, b, n)
        if (1 << j) > m ** a:
            return j
    return None


# --- lattice DP -------------------------------------------------------------

def lattice_dp(m, K):
    """Pure (level, odd-count) walk; returns (N, g) per level."""
    cnt = {0: 1}
    N = {}
    g = {}
    for j in range(1, K + 1):
        nxt = {}
        gj = 0
        for a, c in cnt.items():
            for da in (0, 1):
                aa = a + da
                if (1 << j) > m ** aa:
                    gj += c
                else:
                    nxt[aa] = nxt.get(aa, 0) + c
        cnt = nxt
        N[j] = sum(cnt.values())
        g[j] = gj
    return N, g


# --- ND_k minimal automaton via my Hopcroft --------------------------------

def ndk_minimal_size(alive, k):
    """Minimal complete DFA size of ND_k as a fixed-length-k language,
    built from the alive trie and minimized with MY Hopcroft."""
    # trie nodes: (j, c) for alive class c mod 2^j, j = 0..k
    ids = {}
    order = []
    for j in range(0, k + 1):
        for c in alive[j]:
            ids[(j, c)] = len(order)
            order.append((j, c))
    dead = len(order)
    delta = []
    for (j, c) in order:
        row = {}
        for t in (0, 1):
            if j < k:
                cc = c + t * (1 << j)
                row[t] = ids.get((j + 1, cc), dead)
            else:
                row[t] = dead
        delta.append(row)
    delta.append({0: dead, 1: dead})
    accept = {ids[(k, c)] for c in alive[k]}
    d = DFA([0, 1], delta, ids[(0, 0)], accept)
    mm = hopcroft(d)
    return mm.n, mm


# --- staircase ---------------------------------------------------------------

def staircase(m, K):
    s = set()
    for j in range(1, K + 1):
        a = 0
        while m ** a < (1 << j):
            if (1 << (j - 1)) <= m ** a:
                s.add(j)
                break
            a += 1
    return s


# --- layer 2 -----------------------------------------------------------------

def layer2_sweep(m, b, J):
    """Full all-class sweep to level J. Returns ray stats (rho signs,
    folded thresholds) and the piece inventory."""
    _, _, _, allcls = expand(m, b, J, keep_dipped=True)
    neg_rho = 0
    lo_max = 0
    lo_hist = {}
    lo1_witness = None
    pieces = []
    for j in range(1, J + 1):
        mod = 1 << j
        for c, (a, rho) in allcls[j].items():
            d = mod - m ** a
            if b > 0 and rho < 0:
                neg_rho += 1
            if d > 0:
                # drift-dip: ray n >= floor(rho/d)+1 among members >= 1
                L = rho // d + 1
                rep = c if c >= 1 else mod
                lo = max(0, ceil_div(L - rep, mod))
                lo_hist[lo] = lo_hist.get(lo, 0) + 1
                if lo > lo_max:
                    lo_max = lo
                    lo1_witness = (j, c, rho, d, L)
            elif d < 0 and rho < 0:
                U = ceil_div(rho, d) - 1
                if U >= 1:
                    pieces.append((j, c, U))
    return {"neg_rho_b_pos": neg_rho, "lo_max": lo_max,
            "lo_hist": lo_hist, "lo1_witness": lo1_witness,
            "pieces": pieces}


def check_piece_semantics(m, b, entries, per_level_samples=3):
    """Direct member verification: for sampled piece entries (j, c, U),
    members n <= U dip at level j and the next few members do not."""
    bad = []
    seen_levels = {}
    for (j, c, U) in entries:
        if seen_levels.get(j, 0) >= per_level_samples:
            continue
        seen_levels[j] = seen_levels.get(j, 0) + 1
        mod = 1 << j
        n = c if c >= 1 else mod
        while n <= U + 6 * mod:
            want = n <= U
            x = n
            for _ in range(j):
                x = T(m, b, x)
            if (x < n) != want:
                bad.append((j, c, U, n, x))
            n += mod
    return bad


# --- campaign ----------------------------------------------------------------

def main():
    out = {}

    for rig in ("3+1", "3-1", "5+1"):
        m, b = RIGS[rig]
        K = HORIZON[rig]
        r = {}
        alive, g, firstdip, _ = expand(m, b, K)

        # Leg A: affine identity, numeric, every alive class rep <= 2^12
        bad = []
        for j in range(1, min(K, 14) + 1):
            for c, (a, rho, v) in alive[j].items():
                if c > (1 << 12):
                    continue
                n0 = c if c >= 1 else (1 << j)
                x0, x1 = n0, n0 + (1 << j)
                for _ in range(j):
                    x0, x1 = T(m, b, x0), T(m, b, x1)
                if x1 - x0 != m ** a:
                    bad.append((j, c))
                # affine presentation check: 2^j * T^j(n0) = m^a n0 + rho
                if (1 << j) * x0 != m ** a * n0 + rho:
                    bad.append((j, c, "rho"))
        r["A_ok"] = not bad
        r["A_bad"] = bad[:3]

        # Leg B: P1 via definitional oracle (k <= 10) + P2 arithmetic
        p1_bad = []
        for k in range(1, 11):
            fd_by_r = {}
            for rr in range(1 << k):
                fd_by_r[rr] = first_dip_oracle(m, b, rr, k)
            # tree's answer for each residue
            for rr in range(1 << k):
                mine = None
                for j in range(1, k + 1):
                    if (rr % (1 << j)) in firstdip[j]:
                        mine = j
                        break
                if mine != fd_by_r[rr]:
                    p1_bad.append((k, rr, mine, fd_by_r[rr]))
        r["B_p1_ok"] = not p1_bad
        r["B_p1_bad"] = p1_bad[:3]
        p2_ok = all(
            sum(g[j] * (1 << (k - j)) for j in range(1, k + 1))
            + len(alive[k]) == (1 << k)
            for k in range(1, K + 1))
        r["B_p2_ok"] = p2_ok

        # Leg C: staircase
        stair = staircase(m, K)
        r["C_ok"] = all((g[j] > 0) == (j in stair) for j in range(1, K + 1))
        r["C_g"] = [g[j] for j in range(1, K + 1)]
        r["C_N"] = [len(alive[j]) for j in range(1, K + 1)]

        out[rig] = r

    # Leg D: lattice DP, m = 3 to 40, m = 5 to 12
    N3, g3 = lattice_dp(3, 40)
    out["D_N3_spot"] = {k: (N3[k], N3[k] == v) for k, v in N3_SPOT.items()}
    out["D_dp_vs_tree_3+1"] = all(
        N3[j] == len(expand(3, 1, 22)[0][j]) for j in (6, 12, 22))
    N5, _ = lattice_dp(5, 12)
    out["D_N5_12"] = N5[12]

    # Leg E: ND_k minimal sizes, m = 3 both signs
    alive_p, _, _, _ = expand(3, 1, 22)
    sizes_p = []
    for k in range(1, 23):
        n, mdfa = ndk_minimal_size(alive_p, k)
        if k <= 8:   # Moore cross-check on small k
            assert canon(mdfa) == canon(moore(mdfa)), "hopcroft/moore differ"
        sizes_p.append(n)
    out["E_nd3_sizes"] = sizes_p
    out["E_match"] = sizes_p == ND3_SIZES
    alive_n, gn, fdn, _ = expand(3, -1, 12)
    sizes_n = [ndk_minimal_size(alive_n, k)[0] for k in range(1, 13)]
    out["E_nd3neg_sizes"] = sizes_n
    out["E_sign_sizes_match_k12"] = sizes_n == sizes_p[:12]

    # Leg G: layer-1 identity across signs, k <= 12: counts + partition map
    alive_p12, gp, fdp, _ = expand(3, 1, 12)
    out["G_counts_match"] = all(gp[j] == gn[j] for j in range(1, 13)) and \
        all(len(alive_p12[j]) == len(alive_n[j]) for j in range(1, 13))
    # set-level diff of the partition map (the identity-clause hunt)
    map_diffs = []
    for k in (2, 3, 12):
        for rr in range(1 << k):
            mp = next((j for j in range(1, k + 1)
                       if (rr % (1 << j)) in fdp[j]), None)
            mn = next((j for j in range(1, k + 1)
                       if (rr % (1 << j)) in fdn[j]), None)
            if mp != mn:
                map_diffs.append((k, rr, mp, mn))
    out["G_partition_map_equal"] = not map_diffs
    out["G_map_diff_count"] = len(map_diffs)
    out["G_first_diffs"] = map_diffs[:4]
    # ND languages equal as sets?
    out["G_nd12_language_equal"] = set(alive_p12[12]) == set(alive_n[12])

    print(json.dumps(out, indent=1, default=str))


def layer2():
    out = {}
    s31 = layer2_sweep(3, 1, 18)
    out["3+1"] = {"neg_rho": s31["neg_rho_b_pos"], "lo_max": s31["lo_max"],
                  "lo_hist": s31["lo_hist"], "lo1_witness": s31["lo1_witness"],
                  "n_pieces": len(s31["pieces"])}
    s51 = layer2_sweep(5, 1, 12)
    out["5+1"] = {"neg_rho": s51["neg_rho_b_pos"], "lo_max": s51["lo_max"],
                  "lo_hist": s51["lo_hist"], "n_pieces": len(s51["pieces"])}
    s3n = layer2_sweep(3, -1, 12)
    pieces = s3n["pieces"]
    out["3-1"] = {"n_pieces": len(pieces), "lo_max": s3n["lo_max"],
                  "first_witness": min(pieces),
                  "piece_semantics_bad":
                      check_piece_semantics(3, -1, pieces)[:3]}
    print(json.dumps(out, indent=1, default=str))


def mutation():
    # H1: corrupted drift comparison (>= for >) must break P1-vs-oracle
    m, b = 3, 1
    alive, g, firstdip, _ = expand(m, b, 8, mut_drift=True)
    bad = 0
    for rr in range(1 << 8):
        mine = next((j for j in range(1, 9)
                     if (rr % (1 << j)) in firstdip[j]), None)
        if mine != first_dip_oracle(m, b, rr, 8):
            bad += 1
    h1 = bad > 0
    # H2: corrupted rho sign must break the affine-presentation check
    alive2, _, _, _ = expand(m, b, 8, mut_rho=True)
    h2 = False
    for j in range(1, 9):
        for c, (a, rho, v) in alive2[j].items():
            n0 = c if c >= 1 else (1 << j)
            x0 = n0
            for _ in range(j):
                x0 = T(m, b, x0)
            if (1 << j) * x0 != m ** a * n0 + rho:
                h2 = True
                break
        if h2:
            break
    print(json.dumps({"H1_caught": h1, "H1_bad_residues": bad,
                      "H2_caught": h2}))


if __name__ == "__main__":
    {"main": main, "layer2": layer2, "mutation": mutation}[
        sys.argv[1] if len(sys.argv) > 1 else "main"]()
