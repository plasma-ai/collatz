"""Independent CONVERGE verification of 109.2's D1-D6, built from the stated
arithmetic rule only.

Nothing here imports or reads the attack's driver, tables, or JSON outputs
(a separate comparator does the artifact diff).  The only inputs are:

  * the canonical AFS digit recursion stated in the carrier's A1:
        a = 2N mod 3,  F(N) = (2N - a)/3 = floor(2N/3)
  * the shortcut Collatz map:  odd x -> (3x+1)/2,  even x -> x/2

Every predicate prints its own computed booleans and counts.
"""

from fractions import Fraction
import math
import sys

# ---------------------------------------------------------------- canonical AFS

def digits(n):
    """Canonical AFS word of n, least-significant digit first (carrier A1)."""
    out = []
    while n > 0:
        a = (2 * n) % 3
        out.append(a)
        n = (2 * n - a) // 3
    return out


def word(n):
    return "".join(str(d) for d in digits(n))


def ell_recursion(n):
    """len <n> by the digit recursion."""
    k = 0
    while n > 0:
        n = (2 * n) // 3
        k += 1
    return k


# ------------------------------------------- length classes: the ceil(3x/2) orbit

def class_boundaries(limit):
    """n_1 = 1, n_{k+1} = ceil(3 n_k / 2).  Returns [n_1, n_2, ...] up to > limit."""
    bs = [1]
    while bs[-1] <= limit:
        bs.append(-((-3 * bs[-1]) // 2))          # ceil(3m/2), exact ints
    return bs


def ell_class(n, bs):
    """len <n> read off the boundary sequence: the unique k with n_k <= n < n_{k+1}.
    Extends bs on demand -- a table shorter than the argument would silently
    saturate and return a wrong length."""
    while bs[-1] <= n:
        bs.append(-((-3 * bs[-1]) // 2))
    lo, hi = 0, len(bs) - 1
    while lo < hi:                                 # rightmost index with bs[idx] <= n
        mid = (lo + hi + 1) // 2
        if bs[mid] <= n:
            lo = mid
        else:
            hi = mid - 1
    return lo + 1


# ------------------------------------------------------------------ orbit walker

def shortcut_orbit(x, max_steps=10**7):
    """Yield (x, kind) for each source, kind in {'odd','even'}, stopping at 1."""
    steps = 0
    while x != 1 and steps < max_steps:
        if x % 2 == 0:
            yield x, "even"
            x = x // 2
        else:
            yield x, "odd"
            x = (3 * x + 1) // 2
        steps += 1


# ================================================================== V1  lengths

def v1_length_agreement(limit=200000):
    """len by digit recursion == len by ceil(3x/2) class boundaries, and the
    boundary recursion is the ceil(3x/2) orbit of 1."""
    bs = class_boundaries(limit + 10)
    bad = []
    for n in range(1, limit + 1):
        if ell_recursion(n) != ell_class(n, bs):
            bad.append(n)
            if len(bad) > 5:
                break
    # independent check that bs really is the ceil-orbit and matches min-of-class
    first_of_class = {}
    for n in range(1, limit + 1):
        k = ell_recursion(n)
        first_of_class.setdefault(k, n)
    boundaries_from_scan = [first_of_class[k] for k in sorted(first_of_class) if k > 0]
    prefix_ok = boundaries_from_scan == bs[: len(boundaries_from_scan)]
    ok = (not bad) and prefix_ok
    print(
        f"V1_LENGTH_CLASSES={'PASS' if ok else 'FAIL'} "
        f"limit={limit} mismatches={bad[:5]} boundary_prefix_match={prefix_ok} "
        f"n_k[:12]={bs[:12]}"
    )
    return ok, bs


# ============================================================= V2  D1 growth law

def v2_growth_law(seeds, bs):
    """ell(x_t) = ell(x_0) + O(t) - sum delta_i, checked step by step, and the
    per-step laws: odd step +1 exactly; even step -delta with delta in {1,2}."""
    odd_violations = even_violations = 0
    telescope_violations = 0
    census = {1: 0, 2: 0}
    rows = 0
    for s in seeds:
        ell0 = ell_class(s, bs)
        odds = 0
        spend = 0
        x = s
        for src, kind in shortcut_orbit(s):
            x = src
            lx = ell_class(x, bs)
            if kind == "odd":
                nxt = (3 * x + 1) // 2
                if ell_class(nxt, bs) != lx + 1:
                    odd_violations += 1
                odds += 1
            else:
                nxt = x // 2
                d = lx - ell_class(nxt, bs)
                if d not in (1, 2):
                    even_violations += 1
                else:
                    census[d] += 1
                spend += d
            rows += 1
            if ell_class(nxt, bs) != ell0 + odds - spend:
                telescope_violations += 1
            x = nxt
    ok = odd_violations == even_violations == telescope_violations == 0
    print(
        f"V2_GROWTH_LAW={'PASS' if ok else 'FAIL'} rows={rows} "
        f"odd_step_plus1_violations={odd_violations} "
        f"even_step_offset_violations={even_violations} "
        f"telescope_violations={telescope_violations} offset_census={census}"
    )
    return ok


# ============================================================ V3  D2 scale bounds

def v3_scale_bounds(limit, bs):
    """C1(10): r^(m-1) <= n <= 2 r^m - 2, and D2: log_r n - log_r 2 <= m <= log_r n + 1.
    Checked with exact rational/integer arithmetic (no floats in the decision)."""
    bad10 = []
    badD2 = []
    for n in range(1, limit + 1):
        m = ell_class(n, bs)
        # r^(m-1) <= n  <=>  3^(m-1) <= n * 2^(m-1)
        if not (3 ** (m - 1) <= n * 2 ** (m - 1)):
            bad10.append(("lower10", n, m))
        # n <= 2 r^m - 2  <=>  (n + 2) * 2^m <= 2 * 3^m
        if not ((n + 2) * 2 ** m <= 2 * 3 ** m):
            bad10.append(("upper10", n, m))
        # D2 upper: m <= log_r n + 1  <=>  r^(m-1) <= n  (same as lower10)
        # D2 lower: m >= log_r n - log_r 2  <=>  r^m >= n/2  <=>  2*3^m >= n*2^m
        if not (2 * 3 ** m >= n * 2 ** m):
            badD2.append(("lowerD2", n, m))
        if len(bad10) + len(badD2) > 5:
            break
    ok = not bad10 and not badD2
    print(
        f"V3_SCALE_BOUNDS={'PASS' if ok else 'FAIL'} limit={limit} "
        f"C1_10_violations={bad10[:5]} D2_violations={badD2[:5]} "
        f"alpha=-log_r(2)={-math.log(2)/math.log(1.5):.6f} beta=1"
    )
    return ok


# ============================== V4  the exact offset criterion (new, elementary)

def v4_offset_criterion(limit, bs):
    """CLAIM (this seat): for even x with k = len<x>, delta = 1 iff x >= 2*n_{k-1},
    delta = 2 otherwise.  n_{k-1} = bs[k-2] (bs is 0-indexed with bs[0] = n_1)."""
    bad = []
    checked = 0
    for x in range(2, limit + 1, 2):
        k = ell_class(x, bs)
        d = k - ell_class(x // 2, bs)
        pred = 1 if x >= 2 * bs[k - 2] else 2
        checked += 1
        if d != pred:
            bad.append((x, k, d, pred))
            if len(bad) > 5:
                break
    ok = not bad
    print(
        f"V4_OFFSET_CRITERION={'PASS' if ok else 'FAIL'} even_x_checked={checked} "
        f"violations={bad[:5]}"
    )
    return ok


# ===================== V5  the `11` ban on realized orbits (consecutive passes)

def v5_eleven_ban(seeds, bs, min_out_len=4):
    """D5's realized-orbit conclusion: no two CONSECUTIVE even passes (odd steps
    may intervene) both have offset 1, once the output length is >= 4.
    Exhaustive counterexample hunt; also records every occurrence at any height."""
    all_occurrences = []
    high_occurrences = []
    pairs = 0
    for s in seeds:
        prev = None                                 # (offset, out_len, source)
        for src, kind in shortcut_orbit(s):
            if kind != "even":
                continue
            k = ell_class(src, bs)
            out = src // 2
            d = k - ell_class(out, bs)
            outlen = ell_class(out, bs)
            if prev is not None:
                pairs += 1
                if prev[0] == 1 and d == 1:
                    all_occurrences.append((s, prev[2], src, prev[1], outlen))
                    if prev[1] >= min_out_len and outlen >= min_out_len:
                        high_occurrences.append((s, prev[2], src, prev[1], outlen))
            prev = (d, outlen, src)
    ok = not high_occurrences
    print(
        f"V5_ELEVEN_BAN={'PASS' if ok else 'FAIL'} consecutive_pass_pairs={pairs} "
        f"occurrences_any_height={len(all_occurrences)} "
        f"examples_any_height={all_occurrences[:5]} "
        f"occurrences_with_both_out_len_ge_{min_out_len}={len(high_occurrences)} "
        f"high_examples={high_occurrences[:5]}"
    )
    return ok


# =============== V6  the k=8 language claims on realized orbits (falsification)

def v6_forbidden_words_realized(seeds, bs, patterns=("11", "121", "12121"), k=8):
    """L_8 forbids `11` and `121` (Q5: 7_vs_8 loses `121`; 6_vs_7 loses `12121`).
    By D4 soundness, a realized offset factor whose whole span sits at output
    length >= k must be an NFA path.  Hunt for violations."""
    found = {p: [] for p in patterns}
    total_even = 0
    for s in seeds:
        seq = []                                    # (offset, out_len)
        for src, kind in shortcut_orbit(s):
            if kind != "even":
                continue
            out = src // 2
            seq.append((ell_class(src, bs) - ell_class(out, bs), ell_class(out, bs)))
        total_even += len(seq)
        labels = "".join(str(d) for d, _ in seq)
        for p in patterns:
            start = 0
            while True:
                i = labels.find(p, start)
                if i < 0:
                    break
                span = seq[i : i + len(p)]
                if all(outlen >= k for _, outlen in span):
                    found[p].append((s, i, [ol for _, ol in span]))
                start = i + 1
    ok = all(not v for v in found.values())
    print(
        f"V6_K8_FORBIDDEN_REALIZED={'PASS' if ok else 'FAIL'} k={k} "
        f"even_passes_scanned={total_even} "
        + " ".join(
            f"{p}_high_occurrences={len(found[p])}:{found[p][:3]}" for p in patterns
        )
    )
    return ok


# ============================ V7  the realized mean offset (D3 band, sharpened)

def v7_mean_offset(seeds, bs):
    """For every orbit with E even passes, sum(delta) = O - ell_t + ell_0 exactly
    (V2), so mean delta -> log_r(2) = 1.70951...  Report the realized means and
    whether they sit inside D3's claimed band [5/3, 7/4]."""
    target = math.log(2) / math.log(1.5)
    rows = []
    for s in seeds:
        odds = evens = spend = 0
        for src, kind in shortcut_orbit(s):
            if kind == "odd":
                odds += 1
            else:
                evens += 1
                spend += ell_class(src, bs) - ell_class(src // 2, bs)
        if evens:
            rows.append((s, evens, Fraction(spend, evens)))
    means = [float(m) for _, _, m in rows]
    inside = [m for _, _, m in rows if Fraction(5, 3) <= m <= Fraction(7, 4)]
    long_rows = [(s, e, float(m)) for s, e, m in rows if e >= 40]
    dev = [abs(m - target) for _, _, m in long_rows]
    print(
        f"V7_MEAN_OFFSET=INFO target_log_r_2={target:.6f} orbits={len(rows)} "
        f"mean_range=[{min(means):.6f},{max(means):.6f}] "
        f"inside_D3_band_5/3..7/4={len(inside)}/{len(rows)} "
        f"long_orbits(E>=40)={len(long_rows)} "
        f"max_dev_from_target_long={max(dev):.6f} "
        f"mean_of_long_means={sum(m for _, _, m in long_rows)/len(long_rows):.6f}"
    )
    return True


# =================== V8  independent rebuild of W_k and the realized k-window map

def v8_window_states_and_edges(bs, kmax=8, seed_limit=60000):
    """W_k = {canonical words of length exactly k} rebuilt from the recursion,
    plus the REALIZED window transition relation at each k (a subset of the
    attack's freed-carry NFA).  Prints |W_k| and the realized edge sets."""
    Wk = {}
    for k in range(3, kmax + 1):
        lo, hi = bs[k - 1], bs[k] - 1              # n_k .. n_{k+1}-1
        Wk[k] = [word(n) for n in range(lo, hi + 1)]
    def topk(m, k):
        """Top-k window of <m>: the canonical word of the (len-k)-th remainder."""
        r = m
        for _ in range(ell_class(m, bs) - k):
            r = (2 * r) // 3
        return word(r)

    realized = {k: set() for k in range(3, kmax + 1)}
    shape_errors = 0
    for s in range(3, seed_limit + 1, 2):
        for src, kind in shortcut_orbit(s):
            if kind == "odd":
                continue
            out = src // 2
            d = ell_class(src, bs) - ell_class(out, bs)
            for k in range(3, kmax + 1):
                if ell_class(out, bs) < k:
                    continue
                wi, wo = topk(src, k), topk(out, k)
                if len(wi) != k or len(wo) != k or d not in (1, 2):
                    shape_errors += 1
                    continue
                realized[k].add((wi, d, wo))
    sizes = {k: len(Wk[k]) for k in Wk}
    print(f"V8_WINDOW_STATES=INFO |W_k|={sizes} W_4={sorted(Wk[4])} "
          f"shape_errors={shape_errors}")
    for k in range(3, kmax + 1):
        edges = sorted(realized[k])
        states_used = sorted({e[0] for e in edges} | {e[2] for e in edges})
        inside = all(w in Wk[k] for w in states_used)
        print(f"V8_REALIZED_EDGES k={k} realized_edges={len(edges)} "
              f"states_used={len(states_used)} all_states_in_W_k={inside}"
              + (f" edges={edges}" if k <= 5 else ""))
    return Wk, realized


def main():
    limit = int(sys.argv[1]) if len(sys.argv) > 1 else 200000
    seeds = [27, 703, 26623] + list(range(3, 4001, 2)) + [10 ** 6 + 3, 2 ** 40 + 1]
    print(f"# independent CONVERGE check, limit={limit}, seeds={len(seeds)}")
    ok1, bs = v1_length_agreement(min(limit, 200000))
    results = [ok1]
    results.append(v2_growth_law(seeds, bs))
    results.append(v3_scale_bounds(min(limit, 20000), bs))
    results.append(v4_offset_criterion(min(limit, 200000), bs))
    results.append(v5_eleven_ban(seeds, bs))
    results.append(v6_forbidden_words_realized(seeds, bs))
    results.append(v7_mean_offset(seeds, bs))
    v8_window_states_and_edges(bs)
    print(f"INDEPENDENT_STATUS={'ALL_PASS' if all(results) else 'SOME_FAIL'}")


if __name__ == "__main__":
    main()
