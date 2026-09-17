#!/usr/bin/env python3
"""Evidence for L645's repaired transition law and the EVENT-PAIR LAW (Tier 0).

Staged for the tracked home
`collatz/theory/wall/wallb/d2_d3/L645_drift_threshold/evidence/event_pair_main.py`.

Self-contained (standard library only, no input files); every rule is
re-derived from its definition.  Exact int/Fraction arithmetic throughout;
runtime ~15 s; exits 0 only after printing the coverage it verified.

Legs, in the order the card states them:

  (T0)  the general transition law
        3 eta_{j+1} = 2^(a+1+sigma) eta_j + (2^(a+1+sigma) - 2^(a+1)) x_j
                      + 1 - 2^(-e_{j+1})
        at EVERY transition, together with the exponent/drop ledger
        e_{j+1} = e_j + b_j - a_j - sigma_j, drop in {0,1}, and
        drop = deep indicator; old T1 recovered exactly at sigma = 0 and
        failing at every sigma != 0 row.
  (C1)  a sigma = -1 row leaves 2 eta + x head-free.
  (C2)  a sigma = +1 row leaves eta - x head-free.
  (P3)  at a positive-arm event: eta_{J+1} < 0 and the companion is deep;
        mirrored (M1): after a sigma=+1 row the BASE is deep.  Hence a
        persisting mismatch must FLIP sign: alternation is proved.
  (P4)  the unified persistence criterion on the deep side's margin D_j
        (|m_j| if x_j is deep, |m(y_j)| 2^(-e_j) if y_j is deep):
          x_j deep :  2^(a_j+1) D_j + 1              < 3*2^(a_j+t_j-1)
          y_j deep :  2^(a_j+2) D_j + 2^(-e_{j+1})   < 3*2^(a_j+t_j)
        decides whether the mismatch persists at j+1, exactly.
  (P5)  the two-step composite is head-free (and the collision pair, whose
        one-step drifts differ, has equal head-free carrier PSI).
  (COST) eta_{J+2} = T1^2(eta_J) - 2^(a_{J+1}+1-e_{J+1})/9.
  (HF)  the corrected head-free recurrence eta~ agrees with eta at every epoch
        outside {J+1 : sigma_J != 0}, over traces walked past the horizon.
  (T5)  the word envelope holds at every epoch before the first sigma = +1 row
        (in particular through and past positive-arm pairs) and is refuted
        after one, with the recorded exact witness.
  (T4)  every event satisfies |eta| >= 1, strictly > 1 on the positive arm;
        the negative-arm strictness is an OPEN clause -- no witness with
        |eta| = 1 exists in this corpus and the observed minimum is 485.
  (Q)   T8'(iv)'s quarter-cut hypothesis -- zeta_j < B_j/4 and
        zeta'_j 2^(-e_j) < B_j/4 -- asserted at every run-opening mismatch
        row, with the implication to the pairing checked at the first-event
        openers (where L644(I) grounds the proof).
  (I)   L644(I)'s exact scope: eta_j = zeta_j - zeta'_j 2^(-e_j) holds at
        every epoch j >= 1 EXCEPT exactly the spike epochs (the successor of
        each pair-opening mismatch row), where it is asserted to FAIL --
        the exceptional set is exactly the corrected recurrence's.
"""

from __future__ import annotations

from fractions import Fraction

HEAD_BITS = 13
EXTRA = 12                       # epochs walked past the author horizon
COUNTEREXAMPLE = (137, 2, 6)     # the earlier batch's exact row: h, l, event epoch
COLLISION = ((77, 2, 8), (137, 1, 6))
T5_WITNESS = (911, 1, 27, Fraction(60219),
              Fraction(3785396261538073, 7625597484987))


def pow2f(n: int) -> Fraction:
    return Fraction(1 << n) if n >= 0 else Fraction(1, 1 << -n)


def steer(x: int) -> int:
    """Least a >= 0 with (x << a) % 9 in {2, 8}."""
    assert x > 0 and x % 3
    a = 0
    while (x << a) % 9 not in (2, 8):
        a += 1
    return a


def backstep(x: int) -> tuple[int, int]:
    """3 x' = 2^(a+1) x - 1 at the steered gap."""
    a = steer(x)
    u, rem = divmod((x << (a + 1)) - 1, 3)
    assert rem == 0 and u > 0 and u % 3
    return a, u


def margin(x: int) -> int:
    return x - 3 * (1 << (x.bit_length() - 2))


def is_deep(x: int) -> bool:
    return margin(x) <= 0


def drift(x: int, y: int) -> tuple[int, Fraction]:
    e = y.bit_length() - x.bit_length()
    return e, Fraction(y) / pow2f(e) - x


def transition(x: int, y: int) -> dict:
    """One row with every quantity re-derived from the definitions."""
    e, eta = drift(x, y)
    a, xn = backstep(x)
    b, yn = backstep(y)
    en, etan = drift(xn, yn)
    dx = x.bit_length() + a - xn.bit_length()
    dy = y.bit_length() + b - yn.bit_length()
    return {"x": x, "y": y, "xn": xn, "yn": yn, "a": a, "b": b, "e": e,
            "en": en, "eta": eta, "etan": etan, "dx": dx, "dy": dy,
            "sigma": dy - dx}


def general_rhs(r: dict) -> Fraction:
    s = r["sigma"]
    return (pow2f(r["a"] + 1 + s) * r["eta"]
            + (pow2f(r["a"] + 1 + s) - pow2f(r["a"] + 1)) * r["x"]
            + 1 - pow2f(-r["en"])) / 3


def t1_rhs(r: dict) -> Fraction:
    return (pow2f(r["a"] + 1) * r["eta"] + 1 - pow2f(-r["en"])) / 3


def psi_free(r: dict) -> Fraction:
    """(C1): the head-free value of 2 eta + x after a sigma = -1 row."""
    return (pow2f(r["a"] + 1) * r["eta"] + 1 - pow2f(1 - r["en"])) / 3


def chi_free(r: dict) -> Fraction:
    """(C2): the head-free value of eta - x after a sigma = +1 row."""
    return (pow2f(r["a"] + 2) * r["eta"] + 2 - pow2f(-r["en"])) / 3


def check_row(r: dict) -> None:
    """(T0) and the two structural facts it is read through."""
    assert r["dx"] in (0, 1) and r["dy"] in (0, 1)
    assert r["dx"] == int(is_deep(r["x"])) and r["dy"] == int(is_deep(r["y"]))
    assert r["en"] == r["e"] + r["b"] - r["a"] - r["sigma"]
    assert general_rhs(r) == r["etan"]
    if r["sigma"] == 0:
        assert t1_rhs(r) == r["etan"]                      # old T1 recovered
    else:
        assert t1_rhs(r) != r["etan"]                      # and it fails here
        if r["sigma"] == -1:
            assert 2 * r["etan"] + r["xn"] == psi_free(r)  # (C1)
        else:
            assert r["etan"] - r["xn"] == chi_free(r)      # (C2)


def event_criterion(x: int, y: int) -> bool:
    """T2/T3 at one epoch; returns whether a mismatch is present."""
    e, eta = drift(x, y)
    m = margin(x)
    assert Fraction(margin(y)) / pow2f(e) == m + eta                   # T2
    mismatch = is_deep(x) != is_deep(y)
    assert mismatch == ((-eta < m <= 0) if eta > 0 else (0 < m <= -eta))  # T3
    if mismatch:
        assert abs(eta) >= 1                                           # T4
        if eta > 0:
            assert eta > 1                                # strict, positive arm
    return mismatch


def trace(head: int, level: int, epochs: int) -> list[tuple[int, int]]:
    x, y = head, head << (2 * level)
    rows = [(x, y)]
    for _ in range(epochs):
        _, x = backstep(x)
        _, y = backstep(y)
        rows.append((x, y))
    return rows


def first_event(rows: list[tuple[int, int]]) -> int | None:
    return next((j for j, (x, y) in enumerate(rows)
                 if is_deep(x) != is_deep(y)), None)


def leg_witnesses() -> dict:
    """The earlier batch's counterexample and the head-free collision pair."""
    head, level, epoch = COUNTEREXAMPLE
    rows = trace(head, level, epoch + 1)
    assert first_event(rows) == epoch
    r = transition(*rows[epoch])
    assert (r["x"], r["y"], r["xn"], r["yn"]) == (47, 24625, 31, 32833)
    assert (r["e"], r["en"], r["eta"], r["sigma"]) == (9, 11, Fraction(561, 512), -1)
    assert r["etan"] == Fraction(-30655, 2048) == general_rhs(r)
    assert t1_rhs(r) == Fraction(6535, 6144) != r["etan"]
    check_row(r)

    carriers, drifts = [], []
    for head, level, epoch in COLLISION:
        rows = trace(head, level, epoch + 2)
        assert first_event(rows) == epoch          # a genuine FIRST event
        r0 = transition(*rows[epoch])
        r1 = transition(*rows[epoch + 1])
        check_row(r0)
        check_row(r1)
        assert (r0["a"], r0["e"], r0["en"], r0["eta"], r0["sigma"], r0["b"]) \
            == (0, 6, 8, Fraction(65, 64), -1, 1)
        carriers.append(psi_free(r0))
        drifts.append(r0["etan"])
    assert drifts[0] != drifts[1]                  # one-step: head-dependent
    assert carriers[0] == carriers[1] == Fraction(129, 128)   # carrier: not
    return {"counterexample_old_T1": str(Fraction(6535, 6144)),
            "counterexample_true": str(Fraction(-30655, 2048)),
            "collision_drifts": [str(d) for d in drifts],
            "collision_carrier": str(carriers[0])}


def leg_corpus() -> dict:
    """(T0), (C1)/(C2), (P3)-(P6), (COST), (HF) and (T5) over the corpus."""
    heads = traces = rows_checked = 0
    events = pos = neg = 0
    old_fail = 0
    hf_matched = hf_skipped = 0
    mism_rows = 0
    same_sign = 0
    cost_checked = 0
    p4_checked = 0
    pairs_opened = 0
    persist_rows = 0
    heal_rows = 0
    flips = 0
    env_pos_region = env_neg_region = env_viol = 0
    neg_arm_min_abs_eta = None
    openers = fe_openers = 0
    worst_q = Fraction(0)
    i_agreed = i_hold_post = i_fail = 0
    for bits in range(3, HEAD_BITS + 1):
        for head in range(1 << (bits - 1), 1 << bits):
            if head % 3 == 0:
                continue
            heads += 1
            for level in (1, 2):
                traces += 1
                horizon = 3 * bits + EXTRA
                x, y = head, head << (2 * level)
                zeta = Fraction(0)
                zeta_c = Fraction(0)
                pred: Fraction | None = Fraction(0)
                pending: tuple[Fraction, int] | None = None
                cost_state: tuple[Fraction, int, int, int] | None = None
                seen_event = False
                neg_seen = False
                prev_mismatch = False
                seen_mism_row = False
                for j in range(horizon + 1):
                    mismatch = event_criterion(x, y)
                    e_here, eta = drift(x, y)
                    if j:
                        # (I): L644's defect identity holds at every epoch
                        # except exactly the spike epochs, where it FAILS
                        i_holds = eta == zeta - zeta_c * pow2f(-e_here)
                        if pred is None:
                            assert not i_holds
                            i_fail += 1
                        else:
                            assert i_holds
                            if seen_mism_row:
                                i_hold_post += 1
                            else:
                                i_agreed += 1
                    is_opener = mismatch and not prev_mismatch
                    if is_opener:
                        # (Q): T8'(iv)'s hypothesis at a run-opening row
                        openers += 1
                        quarter = 3 * pow2f(x.bit_length() - 4)
                        assert zeta < quarter
                        assert zeta_c * pow2f(-e_here) < quarter
                        worst_q = max(worst_q, zeta / quarter)
                        if not seen_event:
                            fe_openers += 1
                    if j:
                        if neg_seen:
                            env_neg_region += 1
                            if not eta < zeta:
                                env_viol += 1
                        else:
                            env_pos_region += 1
                            assert eta < zeta                 # (T5) in scope
                    if mismatch and not seen_event:
                        seen_event = True
                        # the 243-event tally is the author gate's horizon;
                        # the extra epochs only widen the law's coverage
                        if j <= 3 * bits:
                            events += 1
                            if eta > 0:
                                pos += 1
                                assert zeta > 1               # positive-arm T5
                            else:
                                neg += 1
                                if neg_arm_min_abs_eta is None \
                                        or abs(eta) < neg_arm_min_abs_eta:
                                    neg_arm_min_abs_eta = abs(eta)
                    if pred is not None:
                        assert pred == eta                    # (HF)
                        hf_matched += 1
                    else:
                        hf_skipped += 1
                    r = transition(x, y)
                    check_row(r)
                    rows_checked += 1
                    s = r["sigma"]
                    if s:
                        mism_rows += 1
                        seen_mism_row = True
                        t = r["x"].bit_length() - 2
                        if s == -1:
                            # (P3): the spike is negative, companion forced deep
                            assert r["etan"] < 0 and is_deep(r["yn"])
                            D = Fraction(abs(margin(r["x"])))
                            crit = (pow2f(r["a"] + 1) * D + 1
                                    < 3 * pow2f(r["a"] + t - 1))
                            p4_checked += 1
                        else:
                            # (M1): the base is forced deep
                            assert is_deep(r["xn"])
                            D = abs(r["eta"]) - margin(r["x"])
                            assert D == Fraction(abs(margin(r["y"]))) \
                                / pow2f(r["e"])          # T2 reading of D
                            crit = (pow2f(r["a"] + 2) * D + pow2f(-r["en"])
                                    < 3 * pow2f(r["a"] + t))
                        nxt = is_deep(r["xn"]) != is_deep(r["yn"])
                        assert crit == nxt               # (P4) unified, exact
                        if is_opener:
                            assert nxt                   # (Q): the pairing
                        if nxt:
                            persist_rows += 1
                            assert (int(is_deep(r["yn"]))
                                    - int(is_deep(r["xn"]))) == -s   # flip
                            flips += 1
                        else:
                            heal_rows += 1
                    if cost_state is not None:
                        etaJ, aJ, eJ1, sJ = cost_state
                        if sJ == -1 and s == 1:
                            step1 = (pow2f(aJ + 1) * etaJ + 1 - pow2f(-eJ1)) / 3
                            step2 = (pow2f(r["a"] + 1) * step1 + 1
                                     - pow2f(-r["en"])) / 3
                            assert r["etan"] == step2 \
                                - pow2f(r["a"] + 1 - eJ1) / 9        # (COST)
                            cost_checked += 1
                        cost_state = None
                    elif s:
                        cost_state = (r["eta"], r["a"], r["en"], s)
                    if pending is not None:
                        carrier, prev_sigma = pending
                        if s != -prev_sigma:
                            same_sign += 1
                            pred, pending = None, None
                        else:
                            pairs_opened += 1
                            coeff = pow2f(r["a"] + 1) if s == 1 else pow2f(r["a"])
                            pred = (coeff * carrier + 1 - pow2f(-r["en"])) / 3
                            pending = None
                    elif pred is None:
                        pass
                    elif s == 0:
                        pred = t1_rhs(r)
                    elif s == -1:
                        pending, pred = (psi_free(r), s), None
                    else:
                        pending, pred = (chi_free(r), s), None
                    if s == 1:
                        neg_seen = True
                    zeta = (pow2f(r["a"] + 1) * zeta + 1) / 3
                    zeta_c = (pow2f(r["b"] + 1) * zeta_c + 1) / 3
                    prev_mismatch = mismatch
                    x, y = r["xn"], r["yn"]
    assert events == 243 and pos == 237 and neg == 6
    assert same_sign == 0
    assert neg_arm_min_abs_eta == 485          # the open negative-arm margin
    assert openers == 481 and fe_openers == 303          # (Q) coverage
    assert worst_q < 1 and float(worst_q) > 0.97         # sharp, not slack
    assert i_fail == hf_skipped == 472                   # (I) fails = spikes
    assert i_agreed == 518524 and i_hold_post == 5236    # (I) scope counts
    # the recorded T5 witness, re-derived here
    head, level, epoch, eta_w, zeta_w = T5_WITNESS
    rows = trace(head, level, epoch)
    z = Fraction(0)
    for j in range(epoch):
        a, _ = backstep(rows[j][0])
        z = (pow2f(a + 1) * z + 1) / 3
    _, eta_at = drift(*rows[epoch])
    assert (eta_at, z) == (eta_w, zeta_w) and not eta_at < z
    old_fail = mism_rows
    return {"heads": heads, "traces": traces, "rows": rows_checked,
            "events": events, "pos": pos, "neg": neg,
            "mismatch_rows": mism_rows, "old_T1_failures": old_fail,
            "hf_matched": hf_matched, "hf_skipped": hf_skipped,
            "cost_pairs": cost_checked, "p4_rows": p4_checked,
            "pairs_opened": pairs_opened, "persist_rows": persist_rows,
            "heal_rows": heal_rows, "flips": flips,
            "env_pos_region": env_pos_region, "env_neg_region": env_neg_region,
            "env_violations": env_viol,
            "neg_arm_min_abs_eta": str(neg_arm_min_abs_eta),
            "openers": openers, "fe_openers": fe_openers,
            "worst_q": f"{float(worst_q):.4f}",
            "i_agreed": i_agreed, "i_hold_post": i_hold_post,
            "i_fail": i_fail}


def main() -> int:
    w = leg_witnesses()
    c = leg_corpus()
    print("L645 REPAIRED LAW + EVENT-PAIR LAW CHECK PASSED")
    print(f"(T0) general law and ledger asserted at {c['rows']} transitions "
          f"over {c['heads']} unit heads through {HEAD_BITS} bits "
          f"(including even units), both bump levels, horizon "
          f"3*bitlen+{EXTRA}; {c['traces']} dual traces")
    print(f"     old T1 recovered at every sigma=0 row and refuted at every "
          f"one of the {c['old_T1_failures']} sigma!=0 rows")
    print(f"(T3/T4) {c['events']} first events: {c['pos']} positive arm "
          f"(strict eta>1 and zeta>1 asserted), {c['neg']} negative arm; "
          f"min |eta| on the negative arm = {c['neg_arm_min_abs_eta']} "
          f"(the strictness clause there is OPEN, not claimed)")
    print(f"(C1)/(C2) carrier identities asserted at every mismatch row; "
          f"(P3) at the {c['p4_rows']} sigma=-1 rows and (M1) at the "
          f"{c['mismatch_rows'] - c['p4_rows']} sigma=+1 rows")
    print(f"(P4) the unified deep-side persistence criterion decided every one "
          f"of the {c['mismatch_rows']} mismatch rows correctly: "
          f"{c['persist_rows']} persisted (sign flipped at all {c['flips']}), "
          f"{c['heal_rows']} healed")
    print(f"(COST) eta_(J+2) = T1^2(eta_J) - 2^(a'+1-e')/9 asserted on "
          f"{c['cost_pairs']} positive-arm pairs")
    print(f"(HF) corrected head-free recurrence matched eta at "
          f"{c['hf_matched']} epochs, skipping {c['hf_skipped']} spike epochs; "
          f"each of the {c['pairs_opened']} pair-opening mismatch rows (of "
          f"{c['mismatch_rows']} mismatch rows in all) was followed by a "
          f"mismatch row of the OPPOSITE sign, with no exception")
    print(f"(T5) envelope eta<zeta asserted at {c['env_pos_region']} epochs "
          f"before any negative-arm row; {c['env_violations']} violations at "
          f"the {c['env_neg_region']} epochs after one (witness "
          f"head={T5_WITNESS[0]} l={T5_WITNESS[1]} epoch={T5_WITNESS[2]}: "
          f"eta={T5_WITNESS[3]} > zeta={T5_WITNESS[4]})")
    print(f"(Q) T8'(iv) quarter-cut hypothesis asserted at all {c['openers']} "
          f"run-opening mismatch rows (worst base ratio zeta/(B/4) = "
          f"{c['worst_q']}), the pairing asserted at every one, grounded by "
          f"L644(I) at the {c['fe_openers']} first-event openers")
    print(f"(I) L644's defect identity asserted at {c['i_agreed']} "
          f"agreed-prefix epochs, held at {c['i_hold_post']} post-mismatch "
          f"epochs, and asserted to FAIL at exactly the {c['i_fail']} spike "
          f"epochs -- the exceptional set is exactly the corrected "
          f"recurrence's")
    print(f"earlier-batch row h=137,l=2,epoch 6: true eta_7 = {w['counterexample_true']}, "
          f"old T1 gave {w['counterexample_old_T1']}")
    print(f"collision (77,2,8)/(137,1,6): one-step drifts "
          f"{w['collision_drifts'][0]} vs {w['collision_drifts'][1]}, "
          f"identical head-free carrier PSI = {w['collision_carrier']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
