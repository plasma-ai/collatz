#!/usr/bin/env python3
"""Exact verifier for the cascade tower w* (RESOLVE 1.19).

Builds the tower word from its construction, then verifies every claim FROM
THE WORD ITSELF (depths, scores, pd classification by suffix maxima), never
trusting the construction's bookkeeping.  All arithmetic is exact (Python
integers; no floats anywhere).

Checks:
  1. per-block score maxima equal M_i = 3L_i - 2t_i, attained uniquely at
     t_i, and M_i is strictly decreasing (the finite shadow of the tail
     bound the pd classification relies on);
  2. the pd inventory for all positions p < n_B: pd times are EXACTLY the
     anchors t_i and the anchor-run tail positions of depth
     f >= ceil((u_r^{(i+1)} - 2)/5);
  3. the named predicate Q ("every pd time at position >= n_2 has depth
     >= 3") HOLDS on w*;
  4. mutation control: the same tower rebuilt with kappa_i = 8 FAILS Q,
     with an explicit witness (a pd time of depth <= 2);
  5. window tightness: 3 L_i - 2 q_i = u_r^{(i)} + 2 r_i exactly, and
     q_i/L_i increases toward 3/2;
  6. lock vacuity: the lock margin floor(log2 xhat_{t_i}) - L_i is strictly
     increasing, positive from block 2 on, and exceeds L_i by the last
     block, so the localized virtual-lock demand (2^{L_i}-1)/xhat_{t_i}
     tends to 0 (it is < 2^{1-margin_i});
  7. DIV* shadow: floor(log2 P_N(1+S_N)) at block ends strictly increasing;
  8. least prefix-realizers m0(N_i) at block ends: parity-word audit by
     running T forward from m0 (exact), and the top-bit index beta(N)/N.

Bounded up front: BLOCKS blocks, L_i = 2^(i+4), kappa_i = 25(i+1).
Usage: python3 tower_driver.py <report.json>
"""

import json
import sys

BLOCKS = 9          # blocks built; pd classification is exact for p < n_BLOCKS
L1_EXP = 5          # L_i = 2**(i+4), i = 1..BLOCKS  (L_1 = 32)


def build_window(L, kappa):
    """Greedy strict cascade window for anchor depth L, slack kappa >= 8.

    Returns (pattern, q, r, u_r): pattern is the window's 0/1 list
    [0, 1^{D_r}, 0, ..., 1^{D_1}, 0] ending just before the anchor run.
    """
    assert kappa >= 8 and 3 * L > kappa
    depths = []           # D_1, D_2, ... (D_1 nearest the anchor)
    u = 3 * L             # u_0 = 3L - 2*tau_0, tau_0 = 0 (at the anchor)
    while u > kappa:
        D = (u - 3) // 5
        assert D >= 1
        depths.append(D)
        u = u - 2 * D - 2
    r = len(depths)
    q = sum(depths)
    assert 3 * L - 2 * q == u + 2 * r          # telescoping identity
    pattern = [0]                              # the window start n (a zero)
    for D in reversed(depths):                 # runs D_r ... D_1, each + zero
        pattern.extend([1] * D)
        pattern.append(0)
    return pattern, q, r, u


def build_tower(blocks, kappas):
    """Word list + per-block records [(n_i, t_i, L_i, q_i, r_i, u_i)]."""
    w = []
    recs = []
    for i in range(1, blocks + 1):
        L = 2 ** (i + L1_EXP - 1)
        n = len(w)
        pattern, q, r, u = build_window(L, kappas[i - 1])
        w.extend(pattern)
        t = len(w)
        w.extend([1] * L)                      # the anchor run
        recs.append({"i": i, "n": n, "t": t, "L": L, "q": q, "r": r, "u": u})
    return w, recs


def depths_scores(w):
    """d_k (run of ones starting at k) and a_k = 3 d_k - 2k, from the word."""
    N = len(w)
    d = [0] * N
    run = 0
    for k in range(N - 1, -1, -1):
        run = run + 1 if w[k] == 1 else 0
        d[k] = run
    a = [3 * d[k] - 2 * k for k in range(N)]
    return d, a


def classify_pd(a, horizon, tailbound):
    """pd status for p < horizon: a_p >= max(suffix max after p, tailbound).

    Exact under the tower's tail bound (every score at or beyond the last
    built block start is <= its block score M_B = tailbound's source); the
    finite shadow of that bound is check 1.
    """
    N = len(a)
    suf = [tailbound] * (N + 1)                # max over j > p, incl. beyond
    for p in range(N - 1, -1, -1):
        suf[p] = max(suf[p + 1], a[p])
    return [a[p] >= suf[p + 1] for p in range(horizon)]


def check_tower(w, recs, label, checks, failures):
    d, a = depths_scores(w)
    M = [3 * rec["L"] - 2 * rec["t"] for rec in recs]

    # -- check 1: block maxima and strict decrease -------------------------
    ok1 = True
    for idx, rec in enumerate(recs):
        lo = rec["n"]
        hi = recs[idx + 1]["n"] if idx + 1 < len(recs) else len(w)
        blockmax = max(a[lo:hi])
        argmax = [p for p in range(lo, hi) if a[p] == blockmax]
        if blockmax != M[idx] or argmax != [rec["t"]]:
            ok1 = False
    ok1 = ok1 and all(M[j] > M[j + 1] for j in range(len(M) - 1))
    checks.append((label + ":block_maxima_unique_decreasing", ok1))
    if not ok1:
        failures.append(label + ":block_maxima")

    # -- check 2: exact pd inventory for p < n_B ---------------------------
    horizon = recs[-1]["n"]
    pd = classify_pd(a, horizon, M[-1])
    inventory_ok = True
    floors = []
    for idx in range(len(recs) - 1):
        rec, nxt = recs[idx], recs[idx + 1]
        fmin = -(-(nxt["u"] - 2) // 5)          # ceil((u^{(i+1)} - 2)/5)
        floors.append(fmin)
        expected = {rec["t"]}                   # the anchor
        for f in range(max(1, fmin), rec["L"]):
            expected.add(rec["t"] + rec["L"] - f)   # tail position, depth f
        got = {p for p in range(rec["n"], nxt["n"]) if pd[p]}
        if got != expected:
            inventory_ok = False
    checks.append((label + ":pd_inventory_exact", inventory_ok))
    if not inventory_ok:
        failures.append(label + ":pd_inventory")

    # -- predicate Q: every pd time at position >= n_2 has depth >= 3 ------
    n2 = recs[1]["n"]
    q_viol = [(p, d[p]) for p in range(n2, horizon) if pd[p] and d[p] < 3]
    return d, a, M, pd, floors, q_viol


def main(outpath):
    checks = []
    failures = []

    # ------------------------- the tower w* ------------------------------
    kappas = [25 * (i + 1) for i in range(1, BLOCKS + 1)]
    w, recs = build_tower(BLOCKS, kappas)
    _, _, _, _, floors, q_viol = check_tower(w, recs, "tower", checks, failures)
    checks.append(("tower:predicate_Q_holds", not q_viol))
    if q_viol:
        failures.append("tower:predicate_Q")

    # -- check 5: tightness table ------------------------------------------
    tight_ok = True
    table = []
    prev_ratio = None
    for rec in recs:
        gap = 3 * rec["L"] - 2 * rec["q"]
        if gap != rec["u"] + 2 * rec["r"]:
            tight_ok = False
        ratio = (rec["q"], rec["L"])            # exact rational q/L
        if prev_ratio is not None:
            # q/L strictly increasing: q1*L2 < q2*L1
            if not prev_ratio[0] * ratio[1] < ratio[0] * prev_ratio[1]:
                tight_ok = False
        prev_ratio = ratio
        table.append({"i": rec["i"], "L": rec["L"], "q": rec["q"],
                      "r": rec["r"], "u": rec["u"], "gap3L2q": gap})
    checks.append(("tower:tightness_identity_and_monotone", tight_ok))
    if not tight_ok:
        failures.append("tower:tightness")

    # -- checks 6-8: cylinder ledger quantities at block ends --------------
    O = 0
    C = 0
    pow3 = 1                                    # 3^O
    ledger = {}                                 # position -> (O, C, 3^O)
    marks = set()
    for rec in recs:
        marks.add(rec["t"])
        marks.add(rec["t"] + rec["L"])
    for j in range(len(w)):
        if j in marks:
            ledger[j] = (O, C, pow3)
        if w[j] == 1:
            C = 3 * C + (1 << j)
            O += 1
            pow3 *= 3
    ledger[len(w)] = (O, C, pow3)

    lock_ok = True
    div_ok = True
    lock_rows = []
    prev_div = None
    prev_margin = None
    for rec in recs:
        t, L = rec["t"], rec["L"]
        _, Ct, p3 = ledger[t]
        # floor(log2 xhat_t) = bitlen(3^O + C) - 1 - t
        fl_xhat = (p3 + Ct).bit_length() - 1 - t
        margin = fl_xhat - L
        lock_rows.append({"i": rec["i"], "L": L,
                          "floor_log2_xhat_t": fl_xhat, "margin": margin})
        if prev_margin is not None and margin <= prev_margin:
            lock_ok = False
        if rec["i"] >= 2 and margin <= 0:
            lock_ok = False
        prev_margin = margin
        Ne = t + L
        _, Ce, p3e = ledger[Ne]
        fl_div = (p3e + Ce).bit_length() - 1 - Ne  # floor log2 P_N(1+S_N)
        if prev_div is not None and fl_div <= prev_div:
            div_ok = False
        prev_div = fl_div
    lock_ok = lock_ok and lock_rows[-1]["margin"] >= lock_rows[-1]["L"]
    checks.append(("tower:lock_margin_increasing_positive_exceeds_L", lock_ok))
    if not lock_ok:
        failures.append("tower:lock_vacuity")
    checks.append(("tower:divstar_shadow_increasing", div_ok))
    if not div_ok:
        failures.append("tower:divstar")

    # -- least prefix-realizers at block ends ------------------------------
    lr_rows = []
    lr_ok = True
    for rec in recs:
        Ne = rec["t"] + rec["L"]
        Oe, Ce, _ = ledger[Ne]
        mod = 1 << Ne
        inv3 = pow(3, -1, mod)
        m0 = (-Ce * pow(inv3, Oe, mod)) % mod
        # forward audit: parity word of m0 equals the prefix
        x = m0
        okrow = True
        for j in range(Ne):
            b = x & 1
            if b != w[j]:
                okrow = False
                break
            x = (3 * x + 1) >> 1 if b else x >> 1
        beta = m0.bit_length() - 1
        lr_rows.append({"i": rec["i"], "N": Ne, "beta_top_bit": beta,
                        "beta_over_N_num": beta, "beta_over_N_den": Ne,
                        "audit": okrow})
        lr_ok = lr_ok and okrow
    checks.append(("tower:least_realizer_parity_audit", lr_ok))
    if not lr_ok:
        failures.append("tower:least_realizer_audit")

    # ------------------------- the kappa mutation ------------------------
    kap_mut = [8] * BLOCKS
    wm, recsm = build_tower(BLOCKS, kap_mut)
    q_viol_m = check_tower(wm, recsm, "mutant", checks, failures)[5]
    mut_ok = bool(q_viol_m)                     # Q must FAIL on the mutant
    checks.append(("mutant:predicate_Q_fails", mut_ok))
    if not mut_ok:
        failures.append("mutant:predicate_Q_did_not_fail")
    witness = q_viol_m[0] if q_viol_m else None

    # ------------------------- report ------------------------------------
    n_checks = len(checks)
    n_fail = len(failures)
    report = {
        "driver": "tower_driver",
        "blocks": BLOCKS,
        "kappas": kappas,
        "word_length": len(w),
        "block_table": table,
        "pd_floors_next_window_u": floors,
        "lock_rows": lock_rows,
        "least_realizer_rows": lr_rows,
        "mutant_kappa": 8,
        "mutant_Q_witness": witness,
        "checks": [{"name": n, "ok": ok} for n, ok in checks],
        "n_checks": n_checks,
        "failures": failures,
    }
    with open(outpath, "w") as fh:
        json.dump(report, fh, indent=1, sort_keys=True)
        fh.write("\n")

    status = "PASS" if not failures else "FAIL"
    print(f"{status} tower_driver blocks={BLOCKS} word_length={len(w)} "
          f"CHECKS={n_checks} FAILURES={n_fail}")
    hdr = f"{'i':>3} {'L':>6} {'q':>7} {'r':>3} {'u':>4} {'3L-2q':>6} " \
          f"{'flog2 xhat_t':>13} {'margin':>7} {'beta':>7} {'N':>7}"
    print(hdr)
    for rec, lk, lr in zip(table, lock_rows, lr_rows):
        print(f"{rec['i']:>3} {rec['L']:>6} {rec['q']:>7} {rec['r']:>3} "
              f"{rec['u']:>4} {rec['gap3L2q']:>6} "
              f"{lk['floor_log2_xhat_t']:>13} {lk['margin']:>7} "
              f"{lr['beta_top_bit']:>7} {lr['N']:>7}")
    print(f"mutant(kappa=8) Q witness: {witness}")
    return 0 if not failures else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
