#!/usr/bin/env python3
"""RESOLVE 4.5 adversarial battery: attempt to refute the named break as the
BINDING obstruction by exhibiting alternative transfer routes around it, at
the same pairs. Fresh implementation, stdlib only, exact integers.

Routes tested (per non-base pair i = 3..9, both signs; conventions pinned
from RT_CANDIDATES.md, independently re-implemented):

  R1a GUARDED MEMBERSHIP + SCALAR SUBSTITUTION. Guarded carries (2^t < D,
      canonical by G0) looked up in the PREVIOUS rung's pinned-window value
      set (both prev signs); the pinned-window scalar substitution
      m_i(guarded) >= ceil((D * m_{i-1} - 2^T)/D_p) tested with the actual
      previous windowed head-minimum in both prev signs.
  R1b PINNED-MINIMIZER TRANSPORT (the HEAD-WINDOW hypothesis, empirically,
      at the pinned object). For every stored pinned-window minimizing
      offset: the reduced carry r_t looked up in the previous rung's
      pinned-window values; on hits, the measured anchor shift
      delta = tau_prev - t_cur and its constancy; the exact lift lambda_t
      (bit length) at up to 3 minimizers -- the quantity any anchor-fixed
      transfer still has to pay.
  R2  UNCONDITIONAL FULL-COSET FRAGMENT (mu-transport). At pairs whose
      carry coset is sweepable (ord_{D_p}(2) <= 2e6): mu = the exact
      full-period minimum of the transported carry coset; every guarded
      carry >= mu asserted (coset membership); the resulting unconditional
      guarded bound compared against the guarded minimum, the s>=1 floor,
      and the pinned-window minimum (which it cannot reach).
  R4  SIGN DATA. First offset with lambda != 0 per cell -- where the lift
      first diverges, by sign.

Exit 0 iff every mathematical assertion holds (route verdicts are reports,
not assertions). Output: --out JSON + printed lines.
"""

import argparse
import json
import sys

RUNGS = [(3, 2), (5, 3), (8, 5), (19, 12), (27, 17), (46, 29),
         (65, 41), (84, 53), (149, 94)]
W = 200000
FAILURES = []


def check(label, ok, detail=""):
    print(f"{'OK  ' if ok else 'FAIL'} {label}" + (f"  {detail}" if detail else ""))
    if not ok:
        FAILURES.append(label)
    return ok


def spine():
    out = []
    for i, (A, K) in enumerate(RUNGS, start=1):
        e = 2**A - 3**K
        out.append({"index": i, "A": A, "K": K, "e": e, "D": abs(e),
                    "eps": 1 if e > 0 else -1})
    return out


def sweep_values(D, D_anchor, sigma, window=W):
    """value -> first offset over the pinned window; plus head minimum."""
    y = (sigma * pow(D_anchor, -1, D)) % D
    seen = {}
    head_min = None
    for t in range(window):
        if y not in seen:
            seen[y] = t
        if (y & 1) and (y + y < D) and (head_min is None or y < head_min):
            head_min = y
        y += y
        if y >= D:
            y -= D
    return seen, head_min


def sweep_minimizers(D, D_anchor, sigma, window=W, cap=200):
    y = (sigma * pow(D_anchor, -1, D)) % D
    best, mins, n = None, [], 0
    for t in range(window):
        if (y & 1) and (y + y < D):
            if best is None or y < best:
                best, mins, n = y, [t], 1
            elif y == best:
                n += 1
                if len(mins) < cap:
                    mins.append(t)
        y += y
        if y >= D:
            y -= D
    return best, mins, n


def ceil_div(a, b):
    return -((-a) // b)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    S = spine()
    report = {"pairs": []}

    for i in range(3, 10):
        pp, p, c = S[i - 3], S[i - 2], S[i - 1]
        D_pp, D_p, D = pp["D"], p["D"], c["D"]
        a, cc = c["A"] - p["A"], c["K"] - p["K"]
        e_prime = 2**a - 3**cc
        eps = c["eps"]
        T = D.bit_length() - 1
        pair_label = f"{p['A'],p['K']}->{c['A'],c['K']}"
        print(f"\n==== pair {pair_label}  D_p={D_p} D={D} T={T} ====")

        # previous rung's pinned-window data (the 18-row rows for rung i-1)
        prev = {}
        for sig_prev in (1, -1):
            vals, hmin = sweep_values(D_p, D_pp, sig_prev)
            prev[sig_prev] = {"vals": vals, "head_min": hmin}
        print(f"  prev rung ({p['A']},{p['K']}) window head minima: "
              f"+{prev[1]['head_min']}  -{prev[-1]['head_min']}"
              f"  values_seen +{len(prev[1]['vals'])} -{len(prev[-1]['vals'])}")

        pair_out = {"pair": pair_label, "D_prev": str(D_p), "D": str(D), "T": T,
                    "prev_head_min": {"+1": str(prev[1]["head_min"]),
                                      "-1": str(prev[-1]["head_min"])},
                    "cells": []}

        for sigma in (1, -1):
            # transport unit: s_t == unit * 2^t (mod D_p)   [RT_CANDIDATES (T)]
            inv3K = pow(pow(3, p["K"], D_p), -1, D_p)
            invE = pow(e_prime % D_p, -1, D_p)
            unit = ((-eps * sigma) * inv3K * invE) % D_p
            inv_prev = pow(D_p, -1, D)

            # ---- guarded zone: heads, exact carries (G0 canonical) ----
            y = (sigma * inv_prev) % D
            gheads = []
            for t in range(T + 1):
                if (y & 1) and (y + y < D):
                    num = y * D_p - sigma * (1 << t)
                    assert num % D == 0
                    s = num // D
                    assert 1 <= s < D_p, "G0 violated"
                    assert s == (unit * pow(2, t, D_p)) % D_p, "transport unit mismatch"
                    gheads.append((t, y, s))
                y += y
                if y >= D:
                    y -= D
            m_g = min(h[1] for h in gheads)
            B_all = min(h[2] for h in gheads)

            # R1a: membership of guarded carries in the previous window
            memb = {1: 0, -1: 0}
            both = 0
            for t, yv, s in gheads:
                hit_p = s in prev[1]["vals"]
                hit_m = s in prev[-1]["vals"]
                memb[1] += hit_p
                memb[-1] += hit_m
                both += hit_p and hit_m
            # scalar substitution at the pinned window, both prev signs
            subst = {}
            for sig_prev in (1, -1):
                Bprev = prev[sig_prev]["head_min"]
                bound = ceil_div(D * Bprev - (1 << T), D_p)
                subst[sig_prev] = {"B_prev": str(Bprev), "bound": str(bound),
                                   "holds": bool(m_g >= bound)}
            print(f"  sigma={sigma:+d} R1a: guarded_heads={len(gheads)} m_g={m_g} "
                  f"B_all={B_all} carries_in_prev_window +:{memb[1]} -:{memb[-1]} "
                  f"of {len(gheads)}")
            for sig_prev in (1, -1):
                sb = subst[sig_prev]
                print(f"      SUBST prev_sign={sig_prev:+d}: m_g={m_g} >= "
                      f"ceil((D*{sb['B_prev']}-2^{T})/D_p)={sb['bound']} -> "
                      f"{'HOLDS' if sb['holds'] else 'FAILS'}")

            # R1b: pinned-window minimizers -- transport of the reduced carry
            m_W, mins, n_min = sweep_minimizers(D, D_p, sigma)
            hits = []
            lambdas = []
            for t in mins:
                r = (unit * pow(2, t, D_p)) % D_p
                hit = None
                for sig_prev in (1, -1):
                    tau = prev[sig_prev]["vals"].get(r)
                    if tau is not None:
                        hit = (sig_prev, tau, tau - t)
                        break
                hits.append((t, r, hit))
            # exact lift at up to 3 minimizers (sanity: r two ways)
            for t in mins[:3]:
                yv = (sigma * pow(2, t, D) * inv_prev) % D
                num = yv * D_p - sigma * (1 << t)
                assert num % D == 0
                s = num // D
                r2 = s % D_p
                assert r2 == (unit * pow(2, t, D_p)) % D_p, "r mismatch"
                lam = (s - r2) // D_p
                lambdas.append((t, lam.bit_length() * (1 if lam >= 0 else -1)))
            n_hit = sum(1 for _, _, h in hits if h)
            deltas = sorted({h[2] for _, _, h in hits if h})
            delta_note = (f"delta={deltas[0]}" if len(deltas) == 1 else
                          f"deltas={deltas[:4]}{'...' if len(deltas) > 4 else ''}")
            print(f"  sigma={sigma:+d} R1b: pinned m_W={m_W} minimizers={n_min} "
                  f"(stored {len(mins)}) r-in-prev-window {n_hit}/{len(mins)}"
                  + (f" {delta_note}" if n_hit else "")
                  + f"  lambda_bits_at_first_minimizers={lambdas}")

            cell = {"sigma": sigma, "guarded_heads": len(gheads), "m_guarded": str(m_g),
                    "B_all_guarded": str(B_all),
                    "R1a_membership": {"+1": memb[1], "-1": memb[-1], "both": both},
                    "R1a_substitution": {str(k): v for k, v in subst.items()},
                    "R1b": {"m_window": str(m_W), "n_minimizers": n_min,
                            "stored": len(mins), "hits": n_hit,
                            "deltas": [str(d) for d in deltas[:8]],
                            "lambda_bits": lambdas},
                    }

            # R2: unconditional full-coset fragment where sweepable
            # ord of 2 mod D_p by brute doubling, capped
            o = None
            x, cnt = 2 % D_p, 1
            cap = 2_100_000
            while cnt <= cap:
                if x == 1:
                    o = cnt
                    break
                x = (2 * x) % D_p
                cnt += 1
            if o is not None:
                x = unit
                mu = x
                for _ in range(o):
                    if x < mu:
                        mu = x
                    x = (2 * x) % D_p
                for t, yv, s in gheads:
                    assert s >= mu, "coset membership floor violated"
                if sigma == 1:
                    bound_mu = ceil_div(D * mu + 1, D_p)
                    bound_1 = ceil_div(D * 1 + 1, D_p)
                else:
                    bound_mu = ceil_div(D * mu - (1 << T), D_p)
                    bound_1 = ceil_div(D * 1 - (1 << T), D_p)
                holds = m_g >= bound_mu
                check(f"R2 mu-fragment pair {pair_label} sigma={sigma:+d}",
                      holds,
                      f"mu={mu} ord={o} bound_mu={bound_mu} vs m_g={m_g} "
                      f"(s>=1 floor: {bound_1}; pinned m_W={m_W})")
                cell["R2"] = {"mu": str(mu), "ord_prev": o,
                              "bound_mu": str(bound_mu), "bound_s_ge_1": str(bound_1),
                              "holds_guarded": holds, "m_window": str(m_W)}
            else:
                print(f"  sigma={sigma:+d} R2: ord_{{{D_p}}}(2) > {cap}, coset not sweepable "
                      f"-- fragment holds by the same 3-line argument, untested here")
                cell["R2"] = {"ord_prev": f"> {cap}", "swept": False}

            # R4: first lambda != 0 (exact cocycle iteration)
            yv = (sigma * inv_prev) % D
            num = yv * D_p - sigma
            s = num // D
            r = s % D_p
            lam = (s - r) // D_p
            t_first = None
            tcap = 5000
            for t in range(tcap):
                if lam != 0:
                    t_first = t
                    break
                q = 1 if 2 * yv >= D else 0
                pbit = 1 if 2 * r >= D_p else 0
                yv = 2 * yv - q * D
                s = 2 * s - q * D_p
                r = 2 * r - pbit * D_p
                lam = (s - r) // D_p
            print(f"  sigma={sigma:+d} R4: first lambda!=0 at t={t_first}"
                  f"  (log2(D*D_p)~{(D * D_p).bit_length() - 1})")
            cell["R4_first_nonzero_lambda"] = t_first
            pair_out["cells"].append(cell)

        report["pairs"].append(pair_out)

    report["failures"] = FAILURES
    report["verdict"] = "PASS" if not FAILURES else "FAIL"
    with open(args.out, "w") as f:
        json.dump(report, f, indent=1)
    print(f"\nRZ_ADVERSARIAL {report['verdict']} failures={len(FAILURES)}")
    sys.exit(0 if not FAILURES else 1)


if __name__ == "__main__":
    main()
