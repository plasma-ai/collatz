#!/usr/bin/env python3
"""Independent re-derivation of the lead's executed claims.

Writes nothing outside its --output path.  Imports nothing from the primary
drivers; every rule is re-implemented from the stated mathematics:

* THEOREM U as quoted on L379 (m'*2^(d'+g) = 3^d*m + (2^g - 1));
* the four-term S-unit reduction and ALL 14 proper subsums;
* the quadruple -> hop reconstruction and the nested-source injection;
* the pd/clearance/J bookkeeping, INCLUDING an independent derivation of the
  over-depth equivalence (internal run point t is pd  <=>  t <= J);
* the psi_O generalized inverse on the FULL positive-J event set;
* the ESS rank specialization by explicit exponent-vector reconstruction;
* the near-critical staircase (the coset-codimension obstruction record on
  L527's break_ledger_rate door), including a large-J witness beyond the
  primary driver's executed cases;
* the primitive-root / even-tail completion lemma;
* the rate-class arithmetic behind the radical-currency slack record.

Fresh seed battery, disjoint from the primary's (odd 1..3000 + specials).
"""

from __future__ import annotations

import argparse
import json
import math
import sys
from fractions import Fraction
from functools import lru_cache
from pathlib import Path

if hasattr(sys, "set_int_max_str_digits"):
    sys.set_int_max_str_digits(0)


def T(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def v2(n: int) -> int:
    return (n & -n).bit_length() - 1


def v3(n: int) -> int:
    k = 0
    while n % 3 == 0:
        n //= 3
        k += 1
    return k


def _rho(n: int) -> int:
    """Pollard rho with a deterministic polynomial ladder (no randomness)."""
    if n % 2 == 0:
        return 2
    for c in range(1, 40):
        x = y = 2
        d = 1
        while d == 1:
            x = (x * x + c) % n
            y = (y * y + c) % n
            y = (y * y + c) % n
            d = math.gcd(abs(x - y), n)
        if d != n:
            return d
    raise RuntimeError(f"rho failed on {n}")


def _is_prime(n: int) -> bool:
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d, r = n - 1, 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(r - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


@lru_cache(maxsize=None)
def support(n: int) -> frozenset[int]:
    out: set[int] = set()
    p = 2
    while p * p <= n and p < 50_000:
        if n % p == 0:
            out.add(p)
            while n % p == 0:
                n //= p
        p = 3 if p == 2 else p + 2
    stack = [n] if n > 1 else []
    while stack:
        v = stack.pop()
        if v == 1:
            continue
        if _is_prime(v):
            out.add(v)
            continue
        f = _rho(v)
        stack.extend([f, v // f])
    return frozenset(out)


def orbit(seed: int, cap: int = 2_000_000) -> list[int]:
    xs, x = [seed], seed
    while x != 1:
        x = T(x)
        xs.append(x)
        if len(xs) > cap:
            raise RuntimeError("cap")
    xs.extend([2, 1])
    return xs


def scores(xs: list[int]) -> tuple[list[int], list[int]]:
    """Per-index depth a[k] = v2(x+1) and L577 score 3a-2k."""
    a = [v2(x + 1) for x in xs]
    return a, [3 * a[k] - 2 * k for k in range(len(xs))]


def suffix_max(vals: list[int]) -> list[int]:
    out = [0] * len(vals)
    run = -(10**100)
    for k in range(len(vals) - 1, -1, -1):
        run = max(run, vals[k])
        out[k] = run
    return out


def anchors(xs: list[int]) -> list[dict]:
    a, B = scores(xs)
    suf = suffix_max(B)
    rows = []
    for k, x in enumerate(xs):
        if a[k] >= 1 and (k == 0 or a[k - 1] == 0):
            rows.append(
                {
                    "r": k,
                    "d": a[k],
                    "e": k + a[k],
                    "m": (x + 1) >> a[k],
                    "B": B[k],
                    "pd": B[k] == suf[k],
                    "x": x,
                }
            )
    # Clearance measured from the even exit over all strictly later anchors.
    for i, row in enumerate(rows):
        later = [3 * z["d"] - 2 * (z["r"] - row["e"]) for z in rows[i + 1 :]]
        row["Q"] = max([0, *later])
        row["J"] = row["d"] - -(-row["Q"] // 5)  # d - ceil(Q/5)
    return rows


def ess_exponent_reconstruction(A: int, B: int, C: int, g: int, dp: int) -> bool:
    """(A,B,C) rebuilt from the derivation's 2s+2 generators, exactly.

    generators: (p,1,1) and (1,1,p) for odd p in P, (1,2,2), (1,1,2).
    """
    a_odd, c_odd = A, C >> v2(C) if C % 2 == 0 else C
    va, vb, vc = 1, 1, 1
    for p in support(a_odd):
        va *= p ** (0 if p == 1 else _vp(a_odd, p))
    for p in support(c_odd):
        vc *= p ** _vp(c_odd, p)
    # (1,2,2)^g then (1,1,2)^dp
    vb *= 2**g
    vc *= 2 ** (g + dp)
    return (va, vb, vc) == (A, B, C)


def _vp(n: int, p: int) -> int:
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k


def hop_checks(src: dict, dst: dict) -> dict:
    d, m = src["d"], src["m"]
    dp, mp = dst["d"], dst["m"]
    g = dst["r"] - src["e"]
    A, Bt, C = m * 3**d, 2**g, mp * 2 ** (dp + g)
    terms = (A, Bt, -C, -1)
    bad = [
        msk
        for msk in range(1, 15)
        if sum(terms[i] for i in range(4) if msk & (1 << i)) == 0
    ]
    splits = [(q, A // 3**q) for q in range(1, v3(A) + 1)]
    cands = [2**q * mm - 1 for q, mm in splits]
    nested = all(T(cands[i]) == cands[i - 1] for i in range(1, len(cands)))
    all_odd = all(c & 1 for c in cands)
    return {
        "u": mp * 2 ** (dp + g) == 3**d * m + (2**g - 1),
        "sum_zero": sum(terms) == 0,
        "no_bad_subsum": not bad,
        "recover_dp": v2(C) - g == dp,
        "recover_mp": (C >> (dp + g)) == mp,
        "actual_split_present": (d, m) in splits,
        "nested_chain": nested and all_odd,
        "d_ne_v3A": d != v3(A),
        "ess_generators_exact": ess_exponent_reconstruction(A, Bt, C, g, dp),
        "tuple": (A, Bt, C),
        "pplus": max(support(m) | support(mp), default=1),
        "rad_log2": math.log2(math.prod(support(m) | support(mp)) or 1),
        "g": g,
        "d": d,
        "m": m,
        "mp": mp,
    }


def overdepth_equivalence(xs: list[int], rows: list[dict], B_all: list[int],
                          suf: list[int]) -> bool:
    """Independent check: internal run index r+t is pd  <=>  t <= J.

    Derived by hand as B[r+t] = 3(d-t) - 2(r+t) = B[r] - 5t, so pd holds iff
    5(d-t) >= Q, i.e. t <= d - ceil(Q/5) = J.
    """
    for row in rows:
        r, d, J = row["r"], row["d"], row["J"]
        for t in range(0, d):
            k = r + t
            if k >= len(xs):
                break
            if B_all[k] != B_all[r] - 5 * t:
                return False
            if (B_all[k] == suf[k]) != (t <= J):
                return False
    return True


def psi_audit(events: list[dict]) -> dict:
    """Full psi_O audit on every positive-J event of the battery.

    M(B) = max({J_r : pplus(r) <= B} u {0}) is a nondecreasing step function
    jumping only at observed pplus values, so it is evaluated on the observed
    breakpoints rather than on every integer (the same definition, no cap
    artifact).  psi(j) = max({B <= j : M(B) < j} u {1}).
    """
    if not events:
        return {"ok": False, "reason": "no events"}
    ps = sorted({e["pplus"] for e in events})
    # M at each breakpoint
    Mstep: dict[int, int] = {}
    running = 0
    by_p: dict[int, int] = {}
    for e in events:
        by_p[e["pplus"]] = max(by_p.get(e["pplus"], 0), e["J"])
    for p in ps:
        running = max(running, by_p[p])
        Mstep[p] = running
    monotone = all(Mstep[ps[i]] <= Mstep[ps[i + 1]] for i in range(len(ps) - 1))

    def M(B: int) -> int:
        best = 0
        for p in ps:
            if p > B:
                break
            best = Mstep[p]
        return best

    def psi(j: int) -> int:
        # smallest breakpoint p with M(p) >= j; every B < p has M(B) < j
        star = None
        for p in ps:
            if Mstep[p] >= j:
                star = p
                break
        cap = j
        if star is None:
            return max(1, cap)
        return max(1, min(cap, star - 1))

    strict_ok, tested, table = True, 0, {}
    fail_witness = None
    for e in events:
        j, pv = e["J"], e["pplus"]
        ps_j = psi(j)
        table[j] = ps_j
        # cross-check the closed form against the definition on a small range
        if ps_j <= 64 and any(M(B) >= j for B in range(1, ps_j + 1)):
            strict_ok = False
            fail_witness = ("psi definition mismatch", j, ps_j)
        if ps_j > 1:
            tested += 1
            if not pv > ps_j:
                strict_ok = False
                fail_witness = ("strict inequality", j, pv, ps_j)
    return {
        "ok": monotone and strict_ok,
        "monotone": monotone,
        "strict_inequality_holds": strict_ok,
        "fail_witness": fail_witness,
        "events": len(events),
        "events_with_psi_gt_1": tested,
        "distinct_pplus": len(ps),
        "pplus_max": ps[-1],
        "psi_by_J": dict(sorted(table.items())),
    }


def staircase_depths(d0: int, levels: int) -> list[int]:
    ds = [d0]
    for _ in range(levels):
        ds.append((3 ** ds[-1] - 1).bit_length())  # ceil(log2(3^d))
    return ds


def word_of(ds: list[int]) -> list[int]:
    return [b for d in ds for b in ([1] * d + [0])]


def affine(word: list[int]) -> tuple[int, int]:
    O = C = 0
    for j, bit in enumerate(word):
        if bit:
            C, O = 3 * C + 2**j, O + 1
    return O, C


def replay(x: int, steps: int) -> tuple[list[int], list[int]]:
    xs, bits = [x], []
    for _ in range(steps):
        bits.append(x & 1)
        x = T(x)
        xs.append(x)
    return xs, bits


def staircase_case(d0: int, levels: int, lift: int = 0) -> dict:
    ds = staircase_depths(d0, levels)
    word = word_of(ds)
    O, C = affine(word)
    mod = 2 ** len(word)
    res = (-C * pow(pow(3, O, mod), -1, mod)) % mod
    x = (res if res else mod) + lift * mod
    xs, bits = replay(x, len(word))
    a, _ = scores(xs)
    rows = []
    idx = 0
    for i, d in enumerate(ds):
        # scheduled anchor i sits at the start of the i-th odd run
        assert a[idx] == d, (i, idx, a[idx], d)
        rows.append({"r": idx, "d": d, "e": idx + d, "m": (xs[idx] + 1) >> d})
        idx += d + 1
    hops = []
    cof = Fraction(1)
    for i in range(len(ds) - 1):
        s, t = rows[i], rows[i + 1]
        g = t["r"] - s["e"]
        Q_local = 3 * t["d"] - 2
        J = s["d"] - -(-Q_local // 5)
        cof *= Fraction(3 ** s["d"] * s["m"] + 1, 3 ** s["d"] * s["m"])
        hops.append(
            {
                "i": i,
                "d": s["d"],
                "dp": t["d"],
                "g": g,
                "Q_local_formula": Q_local,
                "J": J,
                "u_at_gap_one": t["m"] * 2 ** (t["d"] + g)
                == 3 ** s["d"] * s["m"] + (2**g - 1),
                "gap_is_one": g == 1,
                "score_decreases": 3 * t["d"] - 5 * s["d"] - 2 < 0,
                "score_bound_17": 3 * t["d"] - 5 * s["d"] - 2 < 1 - Fraction(4 * s["d"], 17),
                "J_bound_85": Fraction(J) > Fraction(4 * s["d"], 85) - 1,
                "bank_decreases": t["m"] < s["m"],
                "bank_ratio_lt_4": s["m"] < 4 * t["m"],
                "coprime": math.gcd(s["m"], t["m"]) == 1,
                "delta_log2_m_lt_2": abs(math.log2(s["m"] / t["m"])) < 2,
                "internal_mantissa_formula": all(
                    ((xs[s["r"] + q] + 1) >> (s["d"] - q)) == 3**q * s["m"]
                    for q in range(0, min(J, s["d"] - 1) + 1)
                ),
                # rad(3^q m) = rad(3m) certified factor-free by mutual
                # divisibility of powers: 3^q m | (3m)^(q+1) and 3m | 3^q m.
                "internal_support_independent_of_J": all(
                    (3 * s["m"]) ** (q + 1) % (3**q * s["m"]) == 0
                    and (3**q * s["m"]) % (3 * s["m"]) == 0
                    for q in range(1, min(J, s["d"] - 1) + 1)
                ),
            }
        )
    return {
        "d0": d0,
        "levels": levels,
        "lift": lift,
        "depths": ds,
        "word_len": len(word),
        "O": O,
        "seed_bits": x.bit_length(),
        "word_realized": bits == word,
        "max_J": max([h["J"] for h in hops], default=0),
        "sum_J": sum(h["J"] for h in hops),
        "cofactor_minus_one_lt_1e_6": (cof.numerator - cof.denominator) * 10**6
        < cof.denominator,
        "all_hops_ok": all(
            all(
                bool(h[k])
                for k in (
                    "u_at_gap_one",
                    "gap_is_one",
                    "score_decreases",
                    "score_bound_17",
                    "J_bound_85",
                    "bank_decreases",
                    "bank_ratio_lt_4",
                    "coprime",
                    "delta_log2_m_lt_2",
                    "internal_mantissa_formula",
                    "internal_support_independent_of_J",
                )
            )
            for h in hops
        ),
        "hops": hops[:4],
    }


def completion_case(d0: int, levels: int, extra: int = 60) -> dict:
    """Even-tail completion: 2^E = C mod 3^O, x=(2^E-C)/3^O, verified to 1."""
    ds = staircase_depths(d0, levels)
    word = word_of(ds)
    N, (O, C) = len(word), affine(word)
    phi = 2 * 3 ** (O - 1)
    # discrete log of C base 2 mod 3^O by ternary lifting (own implementation)
    e = 0 if C % 3 == 1 else 1
    for k in range(1, O):
        step, mod = 2 * 3 ** (k - 1), 3 ** (k + 1)
        hits = [e + t * step for t in range(3) if pow(2, e + t * step, mod) == C % mod]
        assert len(hits) == 1, (k, hits)
        e = hits[0]
    E = e if e >= N + extra else e + ((N + extra - e + phi - 1) // phi) * phi
    x = (2**E - C) // 3**O
    xs, bits = replay(x, N)
    # full trajectory to 1, then global pd of the scheduled anchors
    full = orbit(x)
    rows = anchors(full)
    sched = rows[: len(ds)]
    return {
        "d0": d0,
        "levels": levels,
        "O": O,
        "E": E,
        "seed_bits": x.bit_length(),
        "integral": (2**E - C) % 3**O == 0,
        "positive": x > 0,
        "word_realized": bits == word,
        "tail_is_power_of_two": xs[-1] == 2 ** (E - N),
        "reaches_one_steps": len(full) - 3,
        "scheduled_depths_exact": [r["d"] for r in sched] == ds,
        "all_scheduled_globally_pd": all(bool(r["pd"]) for r in sched),
        "scheduled_J": [r["J"] for r in sched[:-1]],
        "wrong_exponent_fires": (2 ** (E + 1) - C) % 3**O != 0,
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--output", type=Path, required=True)
    ap.add_argument("--seed-lo", type=int, default=3001)
    ap.add_argument("--seed-hi", type=int, default=4001)
    args = ap.parse_args()

    seeds = list(range(args.seed_lo, args.seed_hi + 1, 2))
    seeds += [2**20 - 1, 2**20 - 3, 1048573, 837799, 999999]

    hop_by_source: dict[int, dict] = {}
    events: list[dict] = []
    collisions = 0
    overdepth_ok = True
    consec_mersenne = 0
    for si, seed in enumerate(seeds):
        if si % 100 == 0:
            print(f"... seed {si}/{len(seeds)}", flush=True)
        xs = orbit(seed)
        a, B_all = scores(xs)
        suf = suffix_max(B_all)
        rows = anchors(xs)
        overdepth_ok &= overdepth_equivalence(xs, rows, B_all, suf)
        seen: set[tuple[int, int, int]] = set()
        pd_idx = [i for i, r in enumerate(rows) if r["pd"]]
        next_pd = {}
        for i, j in zip(pd_idx, pd_idx[1:]):
            next_pd[i] = j
        for i in range(len(rows) - 1):
            s, t = rows[i], rows[i + 1]
            src_val = s["x"]
            chk = hop_checks(s, t)
            if src_val != 1:
                collisions += int(chk["tuple"] in seen)
                seen.add(chk["tuple"])
            if s["m"] == 1 and t["m"] == 1 and src_val != 1:
                consec_mersenne += 1
            hop_by_source.setdefault(src_val, chk)
            if s["pd"] and i in next_pd and s["Q"] > 0 and s["J"] > 0:
                events.append(
                    {
                        "src": src_val,
                        "J": s["J"],
                        "Q": s["Q"],
                        "pplus": chk["pplus"],
                        "rad_log2": chk["rad_log2"],
                        "attain_exact": s["Q"]
                        == 3 * rows[next_pd[i]]["d"]
                        - 2 * (rows[next_pd[i]]["r"] - s["e"]),
                    }
                )

    print("... battery loop done, aggregating", flush=True)
    hops = list(hop_by_source.values())
    algebra = {
        "theorem_u_all": all(h["u"] and h["sum_zero"] for h in hops),
        "no_vanishing_proper_subsum_all": all(h["no_bad_subsum"] for h in hops),
        "quadruple_recovers_target": all(
            h["recover_dp"] and h["recover_mp"] for h in hops
        ),
        "actual_split_in_finite_list": all(h["actual_split_present"] for h in hops),
        "nested_source_chain_all_odd": all(h["nested_chain"] for h in hops),
        "occurrence_to_tuple_injective": collisions == 0,
        "ess_generator_reconstruction_all": all(
            h["ess_generators_exact"] for h in hops
        ),
        "overdepth_pd_equivalence": overdepth_ok,
        "clearance_attained_at_next_pd": all(e["attain_exact"] for e in events),
        "no_consecutive_mersenne_hops": consec_mersenne == 0,
    }
    psi = psi_audit(events)
    print(f"... psi audit done ok={psi['ok']}", flush=True)

    # ESS rate arithmetic (the radical-currency slack record).
    ess_c = 18**9
    onset = 3 * ess_c  # ln N must exceed this before the bound says s >= 1
    supply_per_event = math.log2(3)
    rate = {
        "ess_constant_18_pow_9": ess_c,
        "ln_N_threshold_for_s_ge_1": onset,
        "N_threshold_is_exp_of": onset,
        "demand_at_N_1e6": max(0.0, (math.log(10**6) / ess_c - 3) / 2),
        "demand_at_N_1e100": max(0.0, (math.log(10**100) / ess_c - 3) / 2),
        "supply_lower_bound_per_event_log2": supply_per_event,
        "demand_over_supply_at_N_1e6": (
            max(0.0, (math.log(10**6) / ess_c - 3) / 2) / (10**6 * supply_per_event)
        ),
        "inversion_identity_checks": all(
            abs(((ess_c * (2 * s + 3)) / ess_c - 3) / 2 - s) < 1e-9
            for s in (1, 5, 1000)
        ),
    }

    # Primitive-root / LTE leg, own implementation.
    lte = [v3(2 ** (2 * 3**k) - 1) == 1 + k for k in range(0, 9)]
    orders = [
        pow(2, 2 * 3 ** (k - 1), 3**k) == 1
        and pow(2, 3 ** (k - 1), 3**k) != 1
        and (k == 1 or pow(2, 2 * 3 ** (k - 2), 3**k) != 1)
        for k in range(1, 41)
    ]

    print("... battery done, staircase legs", flush=True)
    stair = [
        staircase_case(5, 7),
        staircase_case(20, 2, lift=10**12),
        staircase_case(200, 3),
        staircase_case(200, 3, lift=10**40),
        staircase_case(1000, 2),
    ]
    print("... staircase done, completions", flush=True)
    completions = [completion_case(3, 1, extra=40), completion_case(2, 2, extra=40)]

    checks = {
        **algebra,
        "psi_audit_full_event_set": psi["ok"],
        "lte_v3_identity": all(lte),
        "two_is_primitive_root_mod_3_pow_k": all(orders),
        "three_pow_17_lt_two_pow_27": 3**17 < 2**27,
        "log2_3_below_27_over_17": Fraction(27, 17) > Fraction(1, 1)
        and 3**17 < 2**27,
        "staircase_all_cases": all(
            s["word_realized"] and s["all_hops_ok"] for s in stair
        ),
        "staircase_large_J_witness": max(s["max_J"] for s in stair) >= 20,
        "staircase_cofactor_neutral": all(
            s["cofactor_minus_one_lt_1e_6"] for s in stair if s["d0"] >= 20
        ),
        "completions_exact": all(
            c["integral"]
            and c["positive"]
            and c["word_realized"]
            and c["tail_is_power_of_two"]
            and c["scheduled_depths_exact"]
            and c["all_scheduled_globally_pd"]
            and c["wrong_exponent_fires"]
            for c in completions
        ),
        "ess_inversion_algebra": rate["inversion_identity_checks"],
        "nonempty": len(hops) > 500 and len(events) > 50,
    }

    payload = {
        "all_pass": all(checks.values()),
        "battery": {
            "seed_range": [args.seed_lo, args.seed_hi],
            "seeds": len(seeds),
            "dedup_hops": len(hops),
            "positive_J_events": len(events),
            "hops_with_d_ne_v3A": sum(int(h["d_ne_v3A"]) for h in hops),
            "tuple_collisions": collisions,
            "consecutive_mersenne_hops": consec_mersenne,
        },
        "checks": checks,
        "psi": psi,
        "rate_arithmetic": rate,
        "staircase": stair,
        "completions": completions,
    }
    args.output.write_text(json.dumps(payload, indent=2, sort_keys=True, default=str) + "\n")
    for k, v in checks.items():
        print(f"{'PASS' if v else 'FAIL'}  {k}")
    print(
        "BATTERY "
        f"seeds={len(seeds)} hops={len(hops)} events={len(events)} "
        f"d!=v3A={payload['battery']['hops_with_d_ne_v3A']} "
        f"collisions={collisions} consec_mersenne={consec_mersenne}"
    )
    for s in stair:
        print(
            f"STAIR d0={s['d0']} levels={s['levels']} lift={s['lift']} "
            f"depths={s['depths'][:4]} maxJ={s['max_J']} sumJ={s['sum_J']} "
            f"word={s['word_realized']} hops_ok={s['all_hops_ok']}"
        )
    for c in completions:
        print(
            f"COMPLETION d0={c['d0']} O={c['O']} E={c['E']} bits={c['seed_bits']} "
            f"word={c['word_realized']} pd={c['all_scheduled_globally_pd']} "
            f"J={c['scheduled_J']} steps={c['reaches_one_steps']}"
        )
    print(f"PSI events={psi['events']} tested={psi['events_with_psi_gt_1']}")
    print(f"WROTE {args.output}")
    print("RESULT", "GREEN" if payload["all_pass"] else "RED")
    return 0 if payload["all_pass"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
