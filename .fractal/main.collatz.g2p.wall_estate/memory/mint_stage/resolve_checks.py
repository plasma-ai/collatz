#!/usr/bin/env python3
"""RESOLVE 21.1 — stand-on verification + finishing attack (R1/R2/R3).

Parts (all exact integer/Fraction arithmetic; every loop bounded by CLI args):

  A. Stand-on checks for the claims this seat's own work builds on:
     A1 steering table derived from the legality rule alone;
     A2 ledger identity (3) + e-recurrence, independent implementation,
        checked on the head-137 exhibit (exact d path) and on fresh
        high-floor pairs;
     A3 Lemma B2 (negative control + adversarial sweep: slack>0 => same
        branch, and first-divergence => M <= W);
     A4 stage facts: deficit invariant, 3^n <= head, the exact telescoping
        bounds c' <= 2^steps*((3/2)^i - 1) and
        x_i >= (2^steps/3^i)(x_0 - (3/2)^i + 1), and (L) both sides.

  B. R1 — the unconditional window bound, verified exactly:
        r^y_j = |d_j|/y_j <= R_j := 4^l*((3/2)^j - 1)/(4^l*x_0 - ((3/2)^j-1))
        rho_j = |d_j|/(2^e_j x_j) <= R_j/(1 - R_j)
     on high-floor pairs, on an exhaustive small sweep containing both
     exhibits of record, and on the R3 engineered heads; at every first
     branch divergence, the event-width consequence
        |mu(x_j) - 3/2| <= rho_j * mu(x_j)  (B2 contrapositive)
     is asserted together with the R1 width.

  C. R3 — refutation of the universal one-sided gap-word cap E(i) <= D:
     3-adic digit-lift construction of odd unit heads whose stage word
     opens with r consecutive gap-0 epochs (E(r) = r), run through the
     real stage machinery; also measures rho*x_0 on such a head (kills a
     universal constant C as well).

  D. R2 — the exact event-center identity on both exhibits of record:
        |2^(S_j+j) x_0 - (c_j + 3^(j+1) 2^(beta-2))| = 3^j M(x_j)
     with c_j = 2^(S_j+j) x_0 - 3^j x_j, beta = bitlen(x_j); event
     inequality |...| <= 3^j W_j checked exactly.
"""

import argparse
import json
import sys
from fractions import Fraction

# --- primitives (independent implementations; STEER cross-checked in A1) ---

LEGAL_STEERED = {2, 8}  # derived in check_a1 from integrality + unit-child


def derive_steer_table():
    # legality: u=(2w-1)/3 integral <=> 2w=1 mod 3 <=> w=2 mod 3
    #   i.e. w mod 9 in {2,5,8}; unit child: u % 3 != 0 <=> w mod 9 != 5.
    derived_targets = sorted(
        w
        for w in range(9)
        if w % 3 and (2 * w - 1) % 3 == 0 and (((2 * w - 1) // 3) % 3 != 0)
    )
    table = {}
    for v in (1, 2, 4, 5, 7, 8):
        for a in range(4):
            if (v << a) % 9 in LEGAL_STEERED:
                table[v] = a
                break
    return derived_targets, table


def steer_gap(v):
    assert v % 3
    for a in range(4):
        if (v << a) % 9 in LEGAL_STEERED:
            return a
    raise AssertionError(v)


def backstep(v):
    """One steered odd backstep; returns (gap, steered, after, deep)."""
    a = steer_gap(v)
    w = v << a
    u, rem = divmod(2 * w - 1, 3)
    assert rem == 0 and u & 1 and u % 3
    drop = w.bit_length() - u.bit_length()
    assert drop in (0, 1)
    return a, w, u, bool(drop)


def deep_of(x):
    """Deep <=> x - 3*2^(b-2) <= 0 (doubling-invariant boundary sign)."""
    b = x.bit_length()
    return x <= 3 * (1 << (b - 2))


def margin(x):
    b = x.bit_length()
    return abs(x - 3 * (1 << (b - 2)))


def mu(x):
    return Fraction(x, 1 << (x.bit_length() - 1))


def stage_word(head, max_epochs=None):
    """Run the stage window (deficit d = bitlen - steps - 1 > 0), exactly
    as the committed constructor does; returns rows of (state, gap, deep)."""
    v, steps = head, 0
    d = v.bit_length() - 1
    rows = []
    deep_run = 0
    while d > 0:
        a, w, u, deep = backstep(v)
        rows.append({"state": v, "gap": a, "deep": deep})
        steps += a
        dec = 2 if deep else 1
        if d - dec < 0:
            break
        d -= dec
        v, steps = u, steps + 1
        deep_run = deep_run + 1 if deep else 0
        assert deep_run <= 2  # independent re-derivation: two deeps force mu >= 16/9 > 3/2
        assert d == v.bit_length() - steps - 1
        if max_epochs is not None and len(rows) >= max_epochs:
            break
    return rows


def pair_walk(x0, ell, max_epochs):
    """Walk base x and companion y = 4^l x jointly through their steered
    odd backsteps, checking ledger identity (3) + e-recurrence exactly at
    every same-branch epoch; stops at first branch divergence or after
    max_epochs. Returns per-epoch records and the divergence epoch (or None).
    """
    x, y = x0, (1 << (2 * ell)) * x0
    e = y.bit_length() - x.bit_length()
    assert e == 2 * ell
    d = y - (1 << e) * x
    assert d == 0
    rows = []
    div_epoch = None
    for j in range(max_epochs):
        bx = deep_of(x)
        by = deep_of(y)
        M = margin(x)
        W = Fraction(abs(d), 1 << e) if e >= 0 else abs(d) * (1 << (-e))
        rows.append(
            {
                "j": j,
                "x": x,
                "y": y,
                "e": e,
                "d": d,
                "margin": M,
                "window": W,
                "same_branch": bx == by,
            }
        )
        if bx != by:
            div_epoch = j
            break
        a, _, xu, xdeep = backstep(x)
        at, _, yu, ydeep = backstep(y)
        if xdeep != ydeep:
            # branch symbols at x,y agreed (bx == by) but backstep types must
            # agree too -- they are the same predicate; assert coherence.
            raise AssertionError("branch predicate vs drop mismatch", x, y)
        e_next = e + at - a
        if e_next >= 0:
            d_next, rem = divmod(2 * (1 << at) * d + (1 << e_next) - 1, 3)
            assert rem == 0
            assert yu - (1 << e_next) * xu == d_next, "identity (3) failed"
        else:
            # negative e_next: identity holds over exact rationals
            d_frac = (2 * (1 << at) * d + Fraction(1, 1 << (-e_next)) - 1) / 3
            assert Fraction(yu) - Fraction(xu, 1 << (-e_next)) == d_frac
            d_next = d_frac
        assert yu.bit_length() - xu.bit_length() == e_next, "e-recurrence failed"
        x, y, e, d = xu, yu, e_next, d_next
    return rows, div_epoch


def r1_bound(x0, ell, j):
    """R_j = 4^l ((3/2)^j - 1) / (4^l x0 - ((3/2)^j - 1)) as exact Fraction."""
    g = Fraction(3, 2) ** j - 1
    q = 1 << (2 * ell)
    den = q * x0 - g
    assert den > 0
    return q * g / den


# ------------------------------- part A -----------------------------------


def part_a(args, report):
    # A1 -- steering table from the legality rule alone.
    targets, table = derive_steer_table()
    assert targets == [2, 8], targets
    assert table == {1: 1, 2: 0, 4: 1, 5: 2, 7: 3, 8: 0}, table
    report["A1_steer_table"] = {"targets": targets, "table": table}

    # A2 -- exhibit d-path + fresh high-floor pairs.
    rows, div = pair_walk(137, 2, 8)
    dpath = [r["d"] for r in rows]
    assert dpath[:7] == [0, 21, 49, 43, 39, 293, 561], dpath
    assert div == 6, div
    assert rows[6]["margin"] == 1 and rows[6]["window"] == Fraction(561, 512)
    checked_pairs = 0
    diff_gap_epochs = 0
    base = (1 << 60) + 1
    heads = [h for h in range(base, base + args.hf_span, 2) if h % 3][: args.hf_heads]
    for h in heads:
        for ell in (1, 2):
            n_cap = 1
            while 3 ** (n_cap + 1) <= (1 << (2 * ell)) * h:
                n_cap += 1
            rows, div = pair_walk(h, ell, n_cap)
            checked_pairs += 1
            for j in range(1, len(rows)):
                if rows[j]["e"] != rows[j - 1]["e"]:
                    diff_gap_epochs += 1
    report["A2_identity3"] = {
        "exhibit_dpath": dpath,
        "high_floor_pairs": checked_pairs,
        "epochs_with_e_change": diff_gap_epochs,
    }
    assert diff_gap_epochs > 0

    # A3 -- B2 negative control + adversarial sweep.
    x, y = 23, 97
    e = y.bit_length() - x.bit_length()
    d = y - (1 << e) * x
    assert (1 << e) * margin(x) - abs(d) == -1
    assert deep_of(x) != deep_of(y)
    tested = 0
    for x0 in range(5, args.b2_sweep, 2):
        if x0 % 3 == 0:
            continue
        for ell in (1, 2):
            rows, div = pair_walk(x0, ell, 12)
            tested += 1
            for r in rows:
                if (1 << max(r["e"], 0)) * r["margin"] > abs(r["d"]) * (
                    1 if r["e"] >= 0 else 1 << (-r["e"])
                ):
                    assert r["same_branch"], ("B2 violated", x0, ell, r["j"])
            if div is not None:
                r = rows[div]
                assert r["margin"] <= r["window"], ("divergence outside window", x0, ell)
    report["A3_B2"] = {"neg_control": "(23,97) slack -1 opposite branches", "pairs": tested}

    # A4 -- stage facts.
    fams = []
    fams.append([h for h in range(base, base + 4 * args.hf_span, 2) if h % 3][: args.a4_heads])
    cut = 3 * (1 << 59)
    fams.append(
        [h for h in range(cut + 1, cut + 4 * args.hf_span, 2) if h % 3][: args.a4_heads]
    )
    fams.append([h for h in range((1 << 10) + 1, 1 << 13, 2) if h % 3][: 4 * args.a4_heads])
    stages = 0
    for fam in fams:
        for h in fam:
            rows = stage_word(h)
            n = len(rows)
            # every state x_i reached with deficit >= 0 has 3^i <= head
            # (x_i >= 2^steps_i from the deficit, x_i <= 2^steps_i*head/3^i);
            # the last recorded index is n-1
            assert 3 ** (n - 1) <= h, ("3^(n-1) <= head failed", h, n)
            S = 0
            cprime = 0
            three_i = 1
            b0 = h.bit_length()
            for i, r in enumerate(rows):
                steps_i = S + i
                x_i = r["state"]
                # exact telescoping: 3^i x_i = 2^steps_i * h - c'_i
                assert three_i * x_i == (1 << steps_i) * h - cprime
                assert 0 <= cprime
                assert Fraction(cprime) <= (1 << steps_i) * (Fraction(3, 2) ** i - 1)
                assert Fraction(x_i) >= Fraction(1 << steps_i, three_i) * (
                    h - Fraction(3, 2) ** i + 1
                )
                # (L): b0 - i + S_i <= bitlen(x_i) <= b0 + S_i
                assert b0 - i + S <= x_i.bit_length() <= b0 + S
                cprime = (1 << (r["gap"] + 1)) * cprime + three_i
                three_i *= 3
                S += r["gap"]
            stages += 1
    report["A4_stage_facts"] = {"stages": stages}


# ------------------------------- part B -----------------------------------


def check_r1_on_pair(x0, ell, max_epochs, stats):
    rows, div = pair_walk(x0, ell, max_epochs)
    for r in rows:
        j = r["j"]
        if j == 0:
            continue
        ry = Fraction(abs(r["d"])) / r["y"]
        R = r1_bound(x0, ell, j)
        assert ry <= R, ("R1 r^y bound violated", x0, ell, j)
        if R < 1:
            rho = Fraction(abs(r["d"])) / (r["y"] - r["d"])  # |d|/(2^e x)
            assert rho <= R / (1 - R), ("R1 rho bound violated", x0, ell, j)
            sat = float(ry / R)
            if sat > stats["max_saturation"]:
                stats["max_saturation"] = sat
                stats["max_saturation_at"] = [x0, ell, j]
            rx0 = rho * x0
            if rx0 > stats["max_rho_x0"]:
                stats["max_rho_x0"] = rx0
                stats["max_rho_x0_at"] = [x0, ell, j]
    if div is not None:
        r = rows[div]
        m = mu(r["x"])
        rho = Fraction(abs(r["d"])) / (r["y"] - r["d"])
        assert abs(m - Fraction(3, 2)) <= rho * m, ("event width failed", x0, ell, div)
        stats["events"] += 1
        stats["event_examples"].append([x0, ell, div, r["x"]])
    return div


def part_b(args, report, engineered):
    stats = {
        "max_saturation": 0.0,
        "max_saturation_at": None,
        "max_rho_x0": Fraction(0),
        "max_rho_x0_at": None,
        "events": 0,
        "event_examples": [],
    }
    base = (1 << 60) + 1
    heads = [h for h in range(base, base + args.hf_span, 2) if h % 3][: args.hf_heads]
    pairs = 0
    for h in heads:
        for ell in (1, 2):
            n_cap = 1
            while 3 ** (n_cap + 1) <= (1 << (2 * ell)) * h:
                n_cap += 1
            check_r1_on_pair(h, ell, n_cap, stats)
            pairs += 1
    # exhaustive small sweep (contains both exhibits of record)
    small_events = 0
    for x0 in range(5, 1 << args.small_bits, 1):
        if x0 % 3 == 0 or x0 % 2 == 0:
            continue
        for ell in (1, 2):
            n_cap = 1
            while 3 ** (n_cap + 1) <= (1 << (2 * ell)) * x0:
                n_cap += 1
            d = check_r1_on_pair(x0, ell, n_cap, stats)
            pairs += 1
            if d is not None:
                small_events += 1
    # even units too (11072 is even), same range as the recorded all-unit sweep
    for x0 in range(4, 1 << args.small_bits, 2):
        if x0 % 3 == 0:
            continue
        for ell in (1, 2):
            n_cap = 1
            while 3 ** (n_cap + 1) <= (1 << (2 * ell)) * x0:
                n_cap += 1
            d = check_r1_on_pair(x0, ell, n_cap, stats)
            pairs += 1
            if d is not None:
                small_events += 1
    for h, ell in engineered:
        n_cap = 1
        while 3 ** (n_cap + 1) <= (1 << (2 * ell)) * h:
            n_cap += 1
        check_r1_on_pair(h, ell, min(n_cap, args.eng_epochs), stats)
        pairs += 1
    exhibits = [e for e in stats["event_examples"] if e[0] in (137, 11072)]
    report["B_R1"] = {
        "pairs_checked": pairs,
        "events_seen": stats["events"],
        "small_sweep_events": small_events,
        "exhibits_recovered": exhibits,
        "max_saturation_of_R1_bound": stats["max_saturation"],
        "max_saturation_at_[x0,l,j]": stats["max_saturation_at"],
        "max_rho_times_x0": str(stats["max_rho_x0"]),
        "max_rho_times_x0_float": float(stats["max_rho_x0"]),
        "max_rho_times_x0_at_[x0,l,j]": stats["max_rho_x0_at"],
    }
    assert any(e[0] == 137 and e[2] == 6 for e in exhibits), "137 exhibit not recovered"
    assert any(e[0] == 11072 and e[2] == 10 for e in exhibits), "11072 exhibit not recovered"


# ------------------------------- part C -----------------------------------


def engineer_zero_run_head(r, target_bits):
    """Odd unit head whose stage word opens with r consecutive gap-0 epochs.

    3-adic digit lift: maintain residue R mod 3^m such that every head
    == R (mod 3^m) has its first k states steering with gap 0.  Verified
    afterwards by running the real stage machinery on the returned head.
    """
    R, m = 8, 2  # x == 8 (mod 9): gap 0 and the run can continue
    for k in range(1, r):
        mod = 3 ** (m + 1)
        for t in range(3):
            cand = R + t * (3**m)
            v = cand % mod
            ok = True
            # walk k steps tracking the residue mod 3^(m+1-i)
            depth = m + 1
            for i in range(k):
                if (v % 9) not in (2, 8):
                    # gap would not be 0
                    ok = False
                    break
                vv = 2 * v - 1
                if vv % 3:
                    ok = False
                    break
                v = (vv // 3) % (3 ** (depth - 1))
                depth -= 1
                if depth < 2:
                    ok = False
                    break
            if ok and (v % 9) == 8 if k < r - 1 else ok and (v % 9) in (2, 8):
                R, m = cand, m + 1
                break
        else:
            raise AssertionError("no lift found", k)
    mod = 3**m
    head = R % mod
    # place into [2^(b-1), 2^b), odd unit; adding odd `mod` flips parity, so
    # a valid candidate appears within a few steps, far inside the window
    lo = 1 << (target_bits - 1)
    head += ((lo - head + mod - 1) // mod) * mod
    while head % 2 == 0 or head % 3 == 0:
        head += mod
    assert head % 2 and head % 3 and head.bit_length() == target_bits
    return head


def part_c(args, report):
    results = []
    engineered = []
    for r, bits in ((15, 61), (20, 61), (25, 100)):
        head = engineer_zero_run_head(r, bits)
        rows = stage_word(head, max_epochs=r + 30)
        gaps = [row["gap"] for row in rows]
        assert gaps[:r] == [0] * r, (head, gaps[:r])
        E, Emax, S = 0, 0, 0
        for i, g in enumerate(gaps):
            E += 1 - g
            Emax = max(Emax, E)
        results.append(
            {
                "r": r,
                "bits": bits,
                "head_mod_hint": str(head)[:12] + "...",
                "head": str(head),
                "first_gaps": gaps[: r + 5],
                "max_E_prefix": Emax,
                "stage_rows_examined": len(rows),
            }
        )
        assert Emax >= r > 11
        engineered.append((head, 1))
    report["C_R3_cap_refutation"] = results
    return engineered


# ------------------------------- part D -----------------------------------


def part_d(args, report):
    out = []
    for x0, ell, j_event in ((137, 2, 6), (11072, 2, 10)):
        rows, div = pair_walk(x0, ell, j_event + 1)
        assert div == j_event
        r = rows[div]
        xj = r["x"]
        beta = xj.bit_length()
        # recover base word and S_j
        wrows = []
        v = x0
        for _ in range(j_event):
            a, _, u, _ = backstep(v)
            wrows.append(a)
            v = u
        assert v == xj
        S = sum(wrows)
        c_j = (1 << (S + j_event)) * x0 - 3**j_event * xj
        assert c_j >= 0
        center_num = c_j + 3 ** (j_event + 1) * (1 << (beta - 2))
        lhs = abs((1 << (S + j_event)) * x0 - center_num)
        rhs_exact = 3**j_event * margin(xj)
        assert lhs == rhs_exact, "event-center identity failed"
        w_scaled = 3**j_event * r["window"]
        assert Fraction(lhs) <= w_scaled, "event inequality failed"
        out.append(
            {
                "x0": x0,
                "l": ell,
                "epoch": j_event,
                "x_j": xj,
                "word": wrows,
                "S_j": S,
                "c_j": str(c_j),
                "center_numerator": str(center_num),
                "denominator_pow2": S + j_event,
                "|2^(S+j) x0 - center|": str(lhs),
                "3^j W_j": str(float(w_scaled)),
            }
        )
    report["D_R2_event_centers"] = out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--hf-heads", type=int, default=60)
    ap.add_argument("--hf-span", type=int, default=1200)
    ap.add_argument("--a4-heads", type=int, default=80)
    ap.add_argument("--b2-sweep", type=int, default=20001)
    ap.add_argument("--small-bits", type=int, default=14)
    ap.add_argument("--eng-epochs", type=int, default=30)
    ap.add_argument("--output", default="out/resolve_checks.json")
    args = ap.parse_args()

    report = {}
    part_a(args, report)
    print("[ok] part A: stand-on checks pass (steer table, identity (3), B2, stage facts)")
    engineered = part_c(args, report)
    for res in report["C_R3_cap_refutation"]:
        print(
            f"[ok] part C: engineered head bits={res['bits']} r={res['r']} "
            f"max_E={res['max_E_prefix']} > 11 (universal cap refuted)"
        )
    part_b(args, report, engineered)
    b = report["B_R1"]
    print(
        f"[ok] part B: R1 bound holds on {b['pairs_checked']} pairs "
        f"({b['events_seen']} first-divergence events, all inside the R1 width; "
        f"exhibits 137@6 and 11072@10 recovered); "
        f"max bound saturation {b['max_saturation_of_R1_bound']:.3f} at "
        f"{b['max_saturation_at_[x0,l,j]']}; "
        f"max rho*x0 = {b['max_rho_times_x0_float']:.2f} at {b['max_rho_times_x0_at_[x0,l,j]']}"
    )
    part_d(args, report)
    print("[ok] part D: exact event-center identity verified on both exhibits")
    with open(args.output, "w") as fh:
        json.dump(report, fh, indent=1, default=str)
    print(f"ALL RESOLVE CHECKS PASS -> {args.output}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
