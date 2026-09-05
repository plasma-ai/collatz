#!/usr/bin/env python3
"""Exact common-seed cross-check for the 05-A/03-M1/02-B2/04-A cluster.

The orbit is followed to 1, then through a finite piece of the 1 <-> 2 tail.
The tail is sound for suffix-record computations because its anchor scores
3*v2(x+1)-2*k then decrease strictly.  All claimed maxima are therefore global.
"""

from __future__ import annotations

import argparse
import json


def v2(n: int) -> int:
    assert n != 0
    return (n & -n).bit_length() - 1


def T(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def orbit(seed: int, step_cap: int, tail_steps: int):
    xs = [seed]
    x = seed
    hit = None
    for k in range(step_cap):
        x = T(x)
        xs.append(x)
        if x == 1:
            hit = k + 1
            break
    if hit is None:
        raise RuntimeError(f"step cap {step_cap} hit by seed {seed}")
    for _ in range(tail_steps):
        x = T(x)
        xs.append(x)
    return xs, hit


def suffix_max(vals):
    out = [0] * len(vals)
    m = None
    for i in range(len(vals) - 1, -1, -1):
        m = vals[i] if m is None else max(m, vals[i])
        out[i] = m
    return out


def analyze(seed: int, step_cap: int, tail_steps: int, mode: str):
    xs, hit = orbit(seed, step_cap, tail_steps)
    a = [v2(x + 1) for x in xs]
    B = [3 * a[k] - 2 * k for k in range(len(xs))]
    anc = [k for k in range(len(xs))
           if a[k] >= 1 and (k == 0 or a[k - 1] == 0)]
    U = [B[k] for k in anc]
    su = suffix_max(U)
    pd = [U[i] >= su[i] for i in range(len(anc))]
    next_pd = [None] * len(anc)
    nxt = None
    for i in range(len(anc) - 1, -1, -1):
        next_pd[i] = nxt
        if pd[i]:
            nxt = i

    # The final three tail anchors are only a horizon certificate, never roles.
    role_stop = max(0, len(anc) - 3)
    Q = [None] * len(anc)
    first_arg = [None] * len(anc)
    for i in range(role_stop):
        e = anc[i] + a[anc[i]]
        vals = [U[j] + 2 * e for j in range(i + 1, len(anc))]
        Q[i] = max([0] + vals)
        if Q[i] > 0:
            target = Q[i]
            first_arg[i] = next(
                j for j in range(i + 1, len(anc)) if U[j] + 2 * e == target)

    fails = []
    counts = {
        "anchors": 0, "pd_anchor_pairs": 0, "ledger_stretches": 0,
        "terminal_resets": 0, "hop_congruences": 0,
        "pd_times": 0, "nonanchor_pd_times": 0, "l305_pairs": 0,
        "zero_clearance_roles": 0,
    }
    muts = {"first_anchor_not_first_pd": 0, "ledger_5_to_4": 0,
            "wrong_carry_sign": 0, "l305_adjacent_convention": 0,
            "zero_q_immediate_anchor_not_attainer": 0}

    # 05-A first-attainer and 02-B2 terminal-reset localization.
    for i in range(role_stop):
        j = next_pd[i]
        if j is None or j >= role_stop + 2:
            continue
        counts["anchors"] += 1
        r, rp = anc[i], anc[j]
        e = r + a[r]
        pred = max(0, 3 * a[rp] - 2 * (rp - e))
        if pred != Q[i] or (Q[i] > 0 and first_arg[i] != j):
            fails.append(("A1", seed, r, Q[i], pred, first_arg[i], j))
        # The raw first attainer of the future maximum, checked on EVERY
        # role including the Q = 0 face (where both clipped formulas hide
        # the identification; witness seed 259, anchor time 0).
        raw_max = max(U[h] for h in range(i + 1, len(anc)))
        raw_first = next(h for h in range(i + 1, len(anc)) if U[h] == raw_max)
        if raw_first != j:
            fails.append(("A1-raw-attainer", seed, r, Q[i], raw_first, j))
        if Q[i] == 0:
            counts["zero_clearance_roles"] += 1
            if raw_first != i + 1:
                muts["zero_q_immediate_anchor_not_attainer"] += 1
        if i + 1 < len(anc):
            wrong_rp = anc[i + 1]
            wrong = max(0, 3 * a[wrong_rp] - 2 * (wrong_rp - e))
            if wrong != Q[i]:
                muts["first_anchor_not_first_pd"] += 1

        if pd[i]:
            counts["pd_anchor_pairs"] += 1
            delta = U[i] - U[j]
            pred2 = max(0, 5 * a[r] - delta)
            if pred2 != Q[i]:
                fails.append(("A2/delta", seed, r, Q[i], pred2, delta))
            if Q[i] > 0:
                terminal = j - 1
                rt = anc[terminal]
                et = rt + a[rt]
                gt = anc[j] - et
                spike = 3 * a[anc[j]] - 2 * gt
                if Q[terminal] != Q[i] + 2 * (et - e) or spike != Q[terminal]:
                    fails.append(("P6-deferral", seed, r, rt, rp, Q[i],
                                  Q[terminal], spike))
                counts["terminal_resets"] += 1

    # 03-M1.e on every maximal positive-Q stretch of consecutive pd anchors.
    pdis = [i for i in range(role_stop) if pd[i]]
    s = 0
    while s + 1 < len(pdis):
        eidx = s
        while eidx < len(pdis) - 1 and Q[pdis[eidx]] is not None and Q[pdis[eidx]] > 0:
            eidx += 1
        K = eidx - s
        if K > 0:
            ids = pdis[s:eidx + 1]
            lhs = sum(Q[i] for i in ids[:-1])
            ds = [a[anc[i]] for i in ids]
            rhs = 5 * sum(ds) - 3 * ds[0] - 2 * ds[-1] \
                - 2 * (anc[ids[-1]] - anc[ids[0]])
            if lhs != rhs:
                fails.append(("M1.e", seed, ids, lhs, rhs))
            rhs_mut = 4 * sum(ds) - 3 * ds[0] - 2 * ds[-1] \
                - 2 * (anc[ids[-1]] - anc[ids[0]])
            if lhs != rhs_mut:
                muts["ledger_5_to_4"] += 1
            counts["ledger_stretches"] += 1
            s = eidx
        else:
            s += 1

    if mode == "all":
        # 04-A one-hop signed congruence.
        for i in range(role_stop):
            r, rp = anc[i], anc[i + 1]
            d, dp = a[r], a[rp]
            g = rp - (r + d)
            m = (xs[r] + 1) >> d
            z = pow(3, d) * m
            mod = 1 << (g + dp)
            if v2(z - 1) != g or (z - (1 - (1 << g))) % mod:
                fails.append(("04-A-congruence", seed, r, d, g, dp))
            if (z - (1 - (1 << g))) % (mod << 1) == 0:
                fails.append(("04-A-exactness", seed, r, d, g, dp))
            if (z - (1 + (1 << g))) % mod:
                muts["wrong_carry_sign"] += 1
            counts["hop_congruences"] += 1

        # L305's pd-time index set versus the anchor-pd skeleton.
        sb = suffix_max(B)
        pdt = [k for k in range(hit + 1) if B[k] >= sb[k]]
        aset = set(anc)
        counts["pd_times"] += len(pdt)
        counts["nonanchor_pd_times"] += sum(k not in aset for k in pdt)
        for aa, bb in zip(pdt, pdt[1:]):
            gstrict = bb - aa - 1
            prof_a1 = sb[aa + 1] + 2 * (aa + 1)
            if 3 * a[bb] != 2 * gstrict + prof_a1:
                fails.append(("L305", seed, aa, bb, a[bb], gstrict, prof_a1))
            if 3 * a[bb] < 2 * (bb - aa):
                muts["l305_adjacent_convention"] += 1
            counts["l305_pairs"] += 1

    return fails, counts, muts


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed-max", type=int, required=True,
                    help="exhaust all integer seeds 1 <= n < this bound")
    ap.add_argument("--step-cap", type=int, default=10000)
    ap.add_argument("--tail-steps", type=int, default=16)
    ap.add_argument("--mode", choices=("all", "m1"), default="all")
    args = ap.parse_args()
    extras = (27, 703, 26623, 2**20 - 3, 2**20 - 5,
              2**24 - 3, 2**24 - 5)
    seeds = sorted(set(range(1, args.seed_max)) | set(extras))
    total_counts = {}
    total_muts = {}
    failures = []
    completed = 0
    for seed in seeds:
        try:
            fs, cs, ms = analyze(seed, args.step_cap, args.tail_steps, args.mode)
        except RuntimeError as exc:
            failures.append(("cap", str(exc)))
            continue
        completed += 1
        failures.extend(fs[:max(0, 20 - len(failures))])
        for k, v in cs.items():
            total_counts[k] = total_counts.get(k, 0) + v
        for k, v in ms.items():
            total_muts[k] = total_muts.get(k, 0) + v
    required_mutations = ("ledger_5_to_4", "zero_q_immediate_anchor_not_attainer")
    if args.mode == "all":
        required_mutations += ("first_anchor_not_first_pd", "wrong_carry_sign",
                               "l305_adjacent_convention")
    ok = not failures and all(total_muts.get(k, 0) > 0 for k in required_mutations)
    print(f"BOUND seed_max(exclusive)={args.seed_max} step_cap={args.step_cap} "
          f"tail_steps={args.tail_steps} mode={args.mode}")
    print(f"COMPLETED seeds={completed} (plus fixed extras, deduplicated)")
    print("COUNTS", json.dumps(total_counts, sort_keys=True))
    print("MUTATION_HITS", json.dumps(total_muts, sort_keys=True))
    print("FAILURES", json.dumps(failures[:20]))
    print("RESULT", "GREEN" if ok else "RED")
    raise SystemExit(0 if ok else 1)


if __name__ == "__main__":
    main()
