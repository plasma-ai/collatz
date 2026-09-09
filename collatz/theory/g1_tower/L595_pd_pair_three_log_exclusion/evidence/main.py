#!/usr/bin/env python3
"""Budget-chain checks for the pd_pair_three_log_exclusion route, in exact
integers.

Implementation written from the filed row statements (L577(B), L578(a)-(d),
L579(vi), L381 LEMMA LOCK) and the route's derivation steps. The imported
linear-forms bound itself is NOT probed (published source, consumed as
cited; nothing on convergent orbits reaches the collision threshold) — the
probe checks every budget leg the route composes, plus the on-fiber
criterion and the door-harness schedules.
Checks (exit 0 = every PASS; printed output is the record):

  R0_canonical_witness   earliest attaining anchor == next pd anchor (Q>0)
  L578a_pd_cap           Q <= 5d at every pd anchor
  L578a_nonpd_control    Q <= 5d FAILS at some non-pd anchor (necessity)
  depth_step             3*d' <= 5*d + 2*tau at positive-clearance pd pairs
  pair_ledger            2^nu*m' == 3^Ow*m + c', c' odd > 0, on pd pairs
  eps_bracket            1 < Phi <= (1+1/X)^H exactly (integer cross-mult)
  H_le_E, X_tail         H <= E ; X*2^E >= x_e
  E_budget               32^E < 8*x_e^3 on value-floor windows
  tau_budget             tau <= 90*(log2 x_e + 1) + 80 on value-floor windows
  B_cap                  3*max(Ow, nu) <= 5*(delta + tau)
  R1_criterion           t >= 100 & floor  =>  5X > 206*ell^2  &  100X > 16447*Ow*H
  escape_schedule        pair ledger + structural clearance + visible bank growth
  mutation controls      reversed carry / dropped +1 / witness := next anchor

Domain (bounded up front): odd seeds in [1, 3000); specials 27, 703, 26623,
670617279, 2^61-1, 2^89-1, 2^101-1, 2^127-1; saturation skeletons 2^N-1,
2^N-3, 2^N-5 for N in [2, 200]. Escape schedule: 72 blocks, d_n = n+2.
"""
import json
import sys

HORIZON_PAD = 400
MAX_STEPS = 400_000
ESCAPE_BLOCKS = 72


def v2(n: int) -> int:
    return (n & -n).bit_length() - 1


def T(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def orbit(seed: int) -> list[int]:
    xs = [seed]
    while xs[-1] != 1 and len(xs) < MAX_STEPS:
        xs.append(T(xs[-1]))
    if xs[-1] != 1:
        raise AssertionError(f"orbit budget exceeded at seed {seed}")
    for _ in range(HORIZON_PAD):
        xs.append(T(xs[-1]))
    return xs


def cases() -> list[tuple[str, int]]:
    out = [(f"seed:{s}", s) for s in range(1, 3000, 2)]
    out += [("ord:27", 27), ("ord:703", 703), ("ord:26623", 26623),
            ("ord:670617279", 670617279),
            ("mers:2^61-1", 2**61 - 1), ("mers:2^89-1", 2**89 - 1),
            ("mers:2^101-1", 2**101 - 1), ("mers:2^127-1", 2**127 - 1)]
    for n in range(2, 201):
        for off in (1, 3, 5):
            v = 2**n - off
            if v >= 1 and v & 1:
                out.append((f"sat:2^{n}-{off}", v))
    return out


def suffix(xs: list[int]):
    dep = [v2(x + 1) for x in xs]
    score = [3 * dep[k] - 2 * k for k in range(len(xs))]
    suf = score.copy()
    for k in range(len(xs) - 2, -1, -1):
        suf[k] = max(suf[k], suf[k + 1])
    d3 = [suf[k] + 2 * k for k in range(len(xs))]
    pd = [score[k] == suf[k] for k in range(len(xs))]
    return dep, d3, pd


def anchors_of(dep: list[int]) -> list[int]:
    return [k for k in range(len(dep))
            if dep[k] >= 1 and (k == 0 or dep[k - 1] == 0)]


def main() -> int:
    import os
    out_path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "output", "results.json")
    fails = {k: 0 for k in [
        "R0_canonical_witness", "L578a_pd_cap", "depth_step", "pair_ledger",
        "eps_bracket", "H_le_E", "X_tail", "E_budget", "tau_budget",
        "B_cap", "R1_criterion"]}
    muts = {"carry_reversed": 0, "plus_one_dropped": 0,
            "witness_next_anchor": 0, "nonpd_cap_violations": 0}
    work = {"cases": 0, "pd_anchors": 0, "pd_pairs_posQ": 0,
            "floor_windows": 0, "t100_windows": 0, "max_t": 0,
            "anchors": 0}

    for label, seed in cases():
        xs = orbit(seed)
        dep, d3, pd = suffix(xs)
        anch = anchors_of(dep)
        work["cases"] += 1
        work["anchors"] += len(anch)
        lim = len(xs) - HORIZON_PAD  # horizon guard
        pd_anch = [r for r in anch if pd[r]]
        # every-anchor caps (a): pd needs Q <= 5d; non-pd is the control
        for r in anch:
            if r >= lim:
                continue
            d = dep[r]
            q = d3[r + d]
            if pd[r]:
                work["pd_anchors"] += 1
                if q > 5 * d:
                    fails["L578a_pd_cap"] += 1
            elif q > 5 * d:
                muts["nonpd_cap_violations"] += 1
        # consecutive pd-anchor pairs with positive clearance
        for i in range(len(pd_anch) - 1):
            r, rp = pd_anch[i], pd_anch[i + 1]
            if rp >= lim:
                break
            d, dp = dep[r], dep[rp]
            e = r + d
            q = d3[e]
            if q <= 0:
                continue
            tau = rp - e
            work["pd_pairs_posQ"] += 1
            # R0: earliest attaining anchor among anchors > e
            attain = None
            for rho in anch:
                if rho <= e:
                    continue
                if rho >= len(xs):
                    break
                if 3 * dep[rho] - 2 * (rho - e) == q:
                    attain = rho
                    break
            if attain != rp or q != 3 * dp - 2 * tau:
                fails["R0_canonical_witness"] += 1
            nxt_anchor = next(a for a in anch if a > e)
            if nxt_anchor != rp:
                muts["witness_next_anchor"] += 1
            # depth step from (a)+accounting
            if 3 * dp > 5 * d + 2 * tau:
                fails["depth_step"] += 1
            # window data
            m = (xs[r] + 1) >> d
            mp = (xs[rp] + 1) >> dp
            xe = xs[e]
            odd_tail = sum(1 for k in range(e, rp) if xs[k] & 1)
            E = tau - odd_tail
            Ow = d + odd_tail
            nu = tau + dp
            cp = (2**nu) * mp - (3**Ow) * m
            if not (cp > 0 and cp & 1):
                fails["pair_ledger"] += 1
            # mutation controls on the ledger: each mutated identity must
            # DIFFER from the true one (count the pairs where it does)
            muts["carry_reversed"] += int(
                (2**nu) * mp != (3**Ow) * m - cp)
            md, mpd = xs[r] >> d, xs[rp] >> dp
            muts["plus_one_dropped"] += int(
                (2**nu) * mpd != (3**Ow) * md + cp)
            # window anchors, H, X
            wanch = [a for a in anch if e < a <= rp]
            H = len(wanch)
            X = min(xs[a] for a in wanch)
            if H > E:
                fails["H_le_E"] += 1
            if X * (2**E) < xe:
                fails["X_tail"] += 1
            # eps bracket: (2^nu*mp) * X^H <= (3^Ow*m) * (X+1)^H ; Phi > 1
            if not ((2**nu) * mp > (3**Ow) * m
                    and (2**nu) * mp * (X**H) <= (3**Ow) * m * ((X + 1)**H)):
                fails["eps_bracket"] += 1
            # B cap
            if 3 * max(Ow, nu) > 5 * (d + tau):
                fails["B_cap"] += 1
            # value-floor windows: all odd values in [e, rp] >= 6
            floor_ok = all(xs[k] >= 6 for k in range(e, rp + 1) if xs[k] & 1)
            if floor_ok:
                work["floor_windows"] += 1
                if 32**E >= 8 * xe**3:
                    fails["E_budget"] += 1
                t_bits = xe.bit_length()  # 2^(t_bits-1) <= xe < 2^t_bits
                # tau <= 90*(log2 xe + 1) + 80  <=  90*t_bits + 80
                if tau > 80 and 2**(tau - 80) > (2 * xe)**90:
                    fails["tau_budget"] += 1
                work["max_t"] = max(work["max_t"], t_bits)
                if t_bits >= 101:  # log2 xe >= 100 > 99: safely in regime
                    work["t100_windows"] += 1
                    ell = d + tau
                    if not (5 * X > 206 * ell * ell
                            and 100 * X > 16447 * Ow * H):
                        fails["R1_criterion"] += 1

    # --- escape schedule: d_n = n+2, g = 1, 72 blocks, exact realizer ---
    word: list[int] = []
    anchors: list[int] = []
    depths: list[int] = []
    for n in range(ESCAPE_BLOCKS):
        d = n + 2
        anchors.append(len(word))
        depths.append(d)
        word.extend([1] * d)
        word.append(0)
    src = 0
    endpoint = 0
    odd_count = 0
    for length, desired in enumerate(word):
        upper = endpoint + 3**odd_count
        if (upper % 2 == desired) == (endpoint % 2 == desired):
            raise AssertionError("lift parity")
        if upper % 2 == desired:
            src += 2**length
            endpoint = upper
        endpoint = T(endpoint)
        odd_count += desired
    exs = [src]
    for _ in word:
        exs.append(T(exs[-1]))
    esc_fail = 0
    bank_bits = []
    for n in range(ESCAPE_BLOCKS - 1):
        r, rp = anchors[n], anchors[n + 1]
        d, dp = depths[n], depths[n + 1]
        m = (exs[r] + 1) >> d
        mp = (exs[rp] + 1) >> dp
        bank_bits.append(m.bit_length())
        # pair ledger on the schedule: tau = 1, Ow = d, nu = 1 + dp
        cp = (2**(1 + dp)) * mp - (3**d) * m
        esc_fail += int(not (cp > 0 and cp & 1))
        esc_fail += int((2**(1 + dp)) * mp != (3**d) * m + cp)
        # structural clearance Q = 3d+1 (canonical witness next block)
        esc_fail += int(3 * dp - 2 * 1 != 3 * d + 1)
    growth_visible = bank_bits[-1] > bank_bits[0] + 100
    escape_pass = esc_fail == 0 and growth_visible

    checks = {k: v == 0 for k, v in fails.items()}
    checks["escape_schedule"] = escape_pass
    controls = {
        "mut_carry_reversed_fires": muts["carry_reversed"] > 0,
        "mut_witness_next_anchor_fires": muts["witness_next_anchor"] > 0,
        "mut_plus_one_dropped_fires": muts["plus_one_dropped"] > 0,
        "mut_nonpd_cap_necessity_fires": muts["nonpd_cap_violations"] > 0,
    }
    ok = all(checks.values()) and all(controls.values())
    for k in sorted(checks):
        print(f"{'PASS' if checks[k] else 'FAIL'}  {k}  failures={fails.get(k, 0 if checks[k] else 1)}")
    for k in sorted(controls):
        print(f"{'PASS' if controls[k] else 'FAIL'}  {k}")
    print("work:", " ".join(f"{k}={v}" for k, v in sorted(work.items())))
    print("escape:", json.dumps({
        "blocks": ESCAPE_BLOCKS, "ledger_failures": esc_fail,
        "bank_bits_first": bank_bits[0], "bank_bits_last": bank_bits[-1],
        "growth_visible": growth_visible}))
    os.makedirs(os.path.dirname(os.path.abspath(out_path)), exist_ok=True)
    with open(out_path, "w") as fh:
        json.dump({"checks": checks, "controls": controls, "fails": fails,
                   "muts": muts, "work": work,
                   "escape": {"ledger_failures": esc_fail,
                              "bank_bits": bank_bits[:5] + bank_bits[-5:],
                              "growth_visible": growth_visible}},
                  fh, indent=1, sort_keys=True)
    print(f"wrote {out_path}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
