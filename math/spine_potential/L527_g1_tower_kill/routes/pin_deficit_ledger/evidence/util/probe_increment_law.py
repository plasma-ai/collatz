#!/usr/bin/env python3
"""Independent exact checks of the affine law and bounded borrowing dichotomy."""

from __future__ import annotations

import argparse
import json
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common import (  # noqa: E402
    T,
    address,
    address_drop_2N,
    consume,
    deficit,
    h1_window,
    pin_at,
    v2,
)


def check_transition(prev, nxt, d, g):
    O2 = nxt[1]
    M2 = 3**O2
    q = address(prev)
    q2 = address(nxt)
    invdg = pow(1 << (d + g), -1, M2)
    invg = pow(1 << g, -1, M2)
    pred_a = (3**d * invdg * q + 1 - invg) % M2
    p = pin_at(prev, d)
    pred_p = (invg * (3**d * p + (1 << g) - 1)) % M2
    pred_sign = (invg * (3**d * p - ((1 << g) - 1))) % M2
    qdrop = address_drop_2N(prev)
    pred_drop = (3**d * invdg * qdrop + 1 - invg) % M2
    return q2 == pred_a == pred_p, pred_sign != q2, pred_drop != q2


def realized_blocks(seed: int, max_blocks: int = 200):
    x = seed
    out = []
    for _ in range(max_blocks):
        d = v2(x + 1)
        m = (x + 1) >> d
        y = 3**d * m - 1
        g = v2(y)
        out.append((d, g, m))
        x = y >> g
        if x == 1:
            break
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--random-trials", type=int, required=True)
    ap.add_argument("--designed-min-modulus-bits", type=int, required=True)
    ap.add_argument("--output", type=Path, required=True)
    args = ap.parse_args()
    rng = random.Random(0x205A1)

    law = sign = drop = 0
    random_checks = 0
    for trial in range(args.random_trials):
        ds = [rng.randint(2, 5)]
        gs = [rng.randint(1, 3)]
        for _ in range(rng.randint(4, 9)):
            ds.append(rng.choice(list(h1_window(ds[-1]))))
            gs.append(rng.randint(1, 3))
        st = (0, 0, 0)
        for d, g in zip(ds, gs):
            prev = st
            st = consume(st, d, g)
            if prev[1] == 0:
                continue
            ok, sm, dm = check_transition(prev, st, d, g)
            random_checks += 1
            law += ok
            sign += sm
            drop += dm

    orbit_rows = {}
    orbit_total = 0
    for seed in (27, 703, 26623):
        st = (0, 0, 0)
        okn = mut_sign = mut_drop = pins = 0
        for d, g, m in realized_blocks(seed):
            prev = st
            if prev[1] > 0:
                M = 3 ** prev[1]
                assert m % M == pin_at(prev, d)
                pins += 1
            st = consume(st, d, g)
            if prev[1] > 0:
                ok, sm, dm = check_transition(prev, st, d, g)
                okn += ok
                mut_sign += sm
                mut_drop += dm
        orbit_rows[str(seed)] = {
            "law_checks": okn,
            "pin_checks": pins,
            "sign_mutations": mut_sign,
            "drop_mutations": mut_drop,
        }
        orbit_total += okn

    # A deliberately tame ramp reaches the requested modulus without an
    # enormous top-of-window exponent.
    ds = [4]
    while (3 ** sum(ds)).bit_length() <= args.designed_min_modulus_bits:
        ds.append(ds[-1] + 1)
    st = (0, 0, 0)
    designed = 0
    for d in ds:
        prev = st
        st = consume(st, d, 1)
        if prev[1]:
            ok, sm, dm = check_transition(prev, st, d, 1)
            assert ok and sm and dm
            designed += 1

    # Independent bounded D1--D4/R1--R3 walk.
    violations = []
    transitions = super_pairs = 0
    stack = [(consume((0, 0, 0), d0, 1), d0, None, None) for d0 in (2, 3, 4)]
    while stack:
        st, dprev, pprev, delprev = stack.pop()
        M = 3 ** st[1]
        q = address(st)
        dq = deficit(M, q)
        vq = v2(q)
        for d2 in h1_window(dprev):
            if d2 > 11 or st[1] + d2 > 40:
                continue
            p2 = pin_at(st, d2)
            de2 = deficit(M, p2)
            transitions += 1
            if vq < d2 and de2 > d2:
                violations.append(("D1", st, d2))
            if de2 >= d2 + 1:
                if not (vq >= d2 and p2 == q >> d2 and de2 == dq + d2):
                    violations.append(("D2", st, d2))
            if de2 >= d2 + 2 and pprev is not None:
                if pprev % 2 == 0 or not (delprev - 1 <= dq <= delprev + 2):
                    violations.append(("D3", st, d2))
                else:
                    # R1/R2 at this transition.
                    num = 3**dprev * pprev + 1
                    if v2(num) != d2 + 1 or num >> (d2 + 1) != p2:
                        violations.append(("R1R2", st, d2))
                    if not (-1 <= (de2 - delprev - d2) <= 2):
                        violations.append(("R3", st, d2))
                    super_pairs += 1
            if st[1] + d2 <= 32:
                stack.append((consume(st, d2, 1), d2, p2, de2))

    # Nonvacuous R1--R3 face: the pre-registered aimed witness.  The H1
    # tree above is expected to starve this event at its bounded scale.
    wst = (0, 0, 0)
    for dd in (1, 4, 6, 3, 5):
        wst = consume(wst, dd, 1)
    pcur = pin_at(wst, 3)
    dcur = 3
    delcur = deficit(3 ** wst[1], pcur)
    witness_borrow_checks = 0
    for dnext in (4, 5):
        wst = consume(wst, dcur, 1)
        qnext = address(wst)
        pnext = pin_at(wst, dnext)
        denext = deficit(3 ** wst[1], pnext)
        num = 3**dcur * pcur + 1
        assert pcur & 1
        assert v2(num) == dnext + 1
        assert pnext == num >> (dnext + 1)
        assert -1 <= denext - delcur - dnext <= 2
        witness_borrow_checks += 1
        pcur, dcur, delcur = pnext, dnext, denext

    result = {
        "bounds": {
            "random_trials": args.random_trials,
            "designed_final_modulus_bits": (3 ** st[1]).bit_length()
            if False
            else (3 ** sum(ds)).bit_length(),
            "dichotomy_O_plus_next_d_at_most": 40,
            "dichotomy_next_depth_at_most": 11,
        },
        "random": {
            "checks": random_checks,
            "law": law,
            "sign_mutation": sign,
            "drop_2N_mutation": drop,
        },
        "realized_orbits": orbit_rows,
        "realized_noninitial_anchors": orbit_total,
        "designed_schedule": {
            "depths": ds,
            "law_checks": designed,
            "final_O": sum(ds),
            "final_modulus_bits": (3 ** sum(ds)).bit_length(),
        },
        "dichotomy": {
            "transitions": transitions,
            "consecutive_super_ceiling_pairs": super_pairs,
            "aimed_witness_borrowing_pairs": witness_borrow_checks,
            "violations": violations[:20],
            "n_violations": len(violations),
        },
        "assertions": {
            "random_law": law == random_checks,
            "random_mutations": sign == drop == random_checks,
            "realized_anchors_at_least_60": orbit_total >= 60,
            "realized_all_green": all(
                row["law_checks"]
                == row["pin_checks"]
                == row["sign_mutations"]
                == row["drop_mutations"]
                for row in orbit_rows.values()
            ),
            "designed_modulus_over_2000_bits": (3 ** sum(ds)).bit_length()
            >= args.designed_min_modulus_bits,
            "dichotomy_nonvacuous_and_green": transitions > 0
            and witness_borrow_checks == 2
            and not violations,
        },
    }
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))
    return 0 if all(result["assertions"].values()) else 1


if __name__ == "__main__":
    raise SystemExit(main())
