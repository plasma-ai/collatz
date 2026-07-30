#!/usr/bin/env python3
"""RESOLVE 21.3 -- R1: pre-gate governance, the deficit identity, and the
post-gate boundary layer, asserted at every real margin event.

Objects (conventions of the staged lemmas / independent_l1.py):

  steered backstep 3 x_{i+1} = 2^(a_i+1) x_i - 1, a_i the mod-9 steering gap;
  margin m(x) = x - 3*2^(bitlen(x)-2), deep iff m <= 0; event = first
  deep/shallow disagreement of head h vs companion 4^l h, at epoch j, with
  event state x_j = 3*2^t + m (t = bitlen(x_j)-2, m = m(x_j)).

Event-side objects, reading the chain DOWNWARD from the event (z_k = x_{j-k},
the forward Syracuse orbit of z_0 = x_j):

  v_k = a_{j-1-k} + 1  (chain valuations, event-side order), Q_k = sum_{i<k} v_i,
  C_k = sum_{p<k} 3^(k-1-p) 2^(Q_p)   (event-side carry; zeta_k = C_k/3^k),
  N_k = 3^k m + C_k                    (the scaled deviation).

Margin-orbit objects (intrinsic to m, no chain):

  m_0 = m, w_k = v2(3 m_k + 1), m_{k+1} = (3 m_k + 1)/2^(w_k), Qm as partial
  sums of w; the GATE k* = min{k : w_k >= t - Qm_k} (infinity if none).

Asserted at every event (exact arithmetic, no floats):

  (A) retrace + carry: z-orbit retraces the chain, and
      3^k x_j = 2^(Q_k) x_{j-k} - C_k for all k <= j
      (equivalently x_{j-k} = 3^(k+1) 2^(t-Q_k) + N_k/2^(Q_k)); Q_j = t + d.
  (B) governance: for k < min(k*, j): v_k = w_k; and for k <= min(k*, j):
      N_k = m_k * 2^(Q_k)  (the deviation IS the margin's own orbit).
  (C) deficit sign (m < 0): N_k < 0 for k <= min(k*, j)  (zeta_k < |m|:
      no negative margin fires while governed), N_j > 0 at the event
      (zeta_j > |m|), hence k* < j: the gate sits strictly inside the chain.
  (D) gate consumption: if k* < j then Q_{k*+1} >= t;
      boundary layer: j <= k* + 1 + d  (d the offset A - beta + 2).
      With (C), every m < 0 event has  k*+1 <= j <= k*+1+d;
      an in-window l=1 event (d <= 2) would have j <= k*+3.
  (E) mod-9 intrinsicality: for 1 <= k <= min(k*, j) with t - Qm_k >= 0:
      x_{j-k} == m_k (mod 9), and the chain's steering gap at that row is
      the margin's own:  GAP_PLUS[m_k mod 9] == v_{k-1} - 1.

Plus a pure-orbit box (no chains): for every odd unit m, 5 <= |m| <= m-max
(and m = -1), K steps: the orbit-side identity N_k = m_k 2^(Qm_k) with
N_k := 3^k m + C_k built from the ORBIT valuations, and N_k < 0 throughout
for m < 0 -- the t-free content of (C).

Usage: governance_check.py [--bits 14] [--m-max 5001] [--k-steps 300]
                           [--output out/governance.json]
"""

from __future__ import annotations

import argparse
import json
from collections import Counter

# least a >= 0 with 2^a x = 2 or 8 (mod 9) -- base (3n+1) sign
GAP_PLUS = {1: 1, 2: 0, 4: 1, 5: 2, 7: 3, 8: 0}


def v2(n: int) -> int:
    n = abs(n)
    return (n & -n).bit_length() - 1


def margin(x: int) -> int:
    return x - 3 * (1 << (x.bit_length() - 2))


def up(x: int) -> tuple[int, int]:
    a = GAP_PLUS[x % 9]
    q, r = divmod((x << (a + 1)) - 1, 3)
    assert r == 0 and q & 1 and q % 3, (x, a, q, r)
    return a, q


def margin_orbit(m: int, steps: int) -> tuple[list[int], list[int]]:
    """First `steps` states and valuations of m's own signed Syracuse orbit."""
    ms, ws = [m], []
    for _ in range(steps):
        w = v2(3 * ms[-1] + 1)
        ws.append(w)
        ms.append((3 * ms[-1] + 1) >> w)
    return ms, ws


def check_event(head: int, ell: int, stats: Counter) -> dict | None:
    """Walk head vs 4^ell companion to the first mismatch; assert (A)-(E)."""
    b = head.bit_length()
    cap = 3 * b
    xs = [head]
    gaps: list[int] = []
    x, y = head, head << (2 * ell)
    j = 0
    while j <= cap:
        if x < 2 or y < 2:
            return None  # degenerate (head 2)
        if (margin(x) <= 0) != (margin(y) <= 0):
            break
        a, x = up(x)
        _, y = up(y)
        xs.append(x)
        gaps.append(a)
        j += 1
    else:
        return None  # no mismatch within cap
    m = margin(x)
    beta = x.bit_length()
    t = beta - 2
    A = j + sum(gaps)
    d = A - beta + 2

    # event-side words: v_k = gaps[j-1-k] + 1 (chain valuations); the TRUE
    # 2-adic word vt of the forward orbit differs only at the final step,
    # by e0 = v2(head) (x_1..x_j are odd by construction; only the head
    # may be even, and the Syracuse step into it divides out all 2s).
    e0 = v2(head)
    vs = [gaps[j - 1 - k] + 1 for k in range(j)]
    vt = vs[:]
    if j >= 1:
        vt[j - 1] += e0
    Q = [0]
    for v in vs:
        Q.append(Q[-1] + v)
    assert Q[j] == A == t + d, (head, ell, j)

    # (A) retrace + event-side carry identity
    z = x
    C = 0
    Ns = [m]  # N_0 = m
    for k in range(j):
        zn = 3 * z + 1
        v = v2(zn)
        assert v == vt[k], (head, ell, k, v, vt[k])
        z = zn >> v
        assert z == (xs[j - 1 - k] if k < j - 1 else xs[0] >> e0), \
            (head, ell, k)
        C = 3 * C + (1 << Q[k])  # C_{k+1} = 3 C_k + 2^(Q_k)
        Ns.append(3 ** (k + 1) * m + C)
    # integer form of (A), all k <= j:
    C = 0
    for k in range(j + 1):
        assert (3 ** k) * x == (1 << Q[k]) * xs[j - k] - C, (head, ell, k)
        assert Ns[k] == (3 ** k) * m + C, (head, ell, k)
        if k < j:
            C = 3 * C + (1 << Q[k])

    # margin orbit + gate index
    ms, ws = margin_orbit(m, j + 1)
    Qm = [0]
    for w in ws:
        Qm.append(Qm[-1] + w)
    kstar = j + 1  # sentinel: no gate within the chain
    for k in range(j + 1):
        if ws[k] >= t - Qm[k]:
            kstar = k
            break
    kg = min(kstar, j)

    # (B) governance (true word = chain word except the final e0 shift)
    for k in range(kg):
        assert vt[k] == ws[k], (head, ell, k, kstar)
    for k in range(min(kg, j - 1) + 1):
        assert Ns[k] == ms[k] * (1 << Q[k]), (head, ell, k, kstar)
    if kg == j:  # governed through the head: orbit carries the e0 shift
        assert Ns[j] == ms[j] * (1 << (Q[j] + e0)), (head, ell, kstar)

    # (C) deficit sign for m < 0; event fires post-gate
    if m < 0:
        for k in range(min(kg, j - 1) + 1):
            assert Ns[k] < 0, (head, ell, k)
        assert Ns[j] > 0, (head, ell, j)  # zeta_j > |m| at the event
        assert kstar < j, (head, ell, kstar, j)
    else:
        stats["pos_events"] += 1
        stats["pos_pregate" if kstar > j else "pos_postgate"] += 1

    # (D) gate consumption + boundary layer (+e0 slack for even heads)
    if kstar < j:
        if kstar <= j - 2:
            assert Q[kstar + 1] >= t, (head, ell, kstar, Q[kstar + 1], t)
        else:
            assert Q[kstar] + ws[kstar] >= t, (head, ell, kstar)
        assert j <= kstar + 1 + d + e0, (head, ell, j, kstar, d, e0)
        stats[f"layer_{j - kstar - 1}"] += 1
        stats["max_layer"] = max(stats["max_layer"], j - kstar - 1)
        stats["max_layer_minus_d"] = max(stats["max_layer_minus_d"],
                                         j - kstar - 1 - d)

    # (E) mod-9 intrinsicality on the governed prefix (odd rows only:
    # the final row is the head, whose even variant shifts the class)
    for k in range(1, min(kg, j - 1) + 1):
        if t - Qm[k] >= 0:
            assert xs[j - k] % 9 == ms[k] % 9, (head, ell, k)
            assert GAP_PLUS[ms[k] % 9] == vs[k - 1] - 1, (head, ell, k)

    return {"head": head, "ell": ell, "j": j, "m": m, "t": t, "d": d,
            "kstar": (kstar if kstar <= j else None),
            "layer": (j - kstar - 1 if kstar < j else None)}


def orbit_box(m_max: int, steps: int) -> dict:
    """Pure-orbit deficit identity for every odd unit margin, both signs."""
    checked = 0
    for mm in range(1, m_max + 1, 2):
        if mm % 3 == 0:
            continue
        for m in (mm, -mm):
            ms, ws = margin_orbit(m, steps)
            Qm = 0
            C = 0
            for k in range(steps + 1):
                Nk = (3 ** k) * m + C
                assert Nk == ms[k] * (1 << Qm), (m, k)
                if m < 0:
                    assert Nk < 0, (m, k)  # zeta_k < |m| at every depth
                if k < steps:
                    C = 3 * C + (1 << Qm)
                    Qm += ws[k]
            checked += 1
    return {"margins_checked": checked, "steps": steps}


def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--bits", type=int, default=14)
    p.add_argument("--m-max", type=int, default=5001)
    p.add_argument("--k-steps", type=int, default=300)
    p.add_argument("--output", default="out/governance.json")
    args = p.parse_args()

    stats: Counter = Counter({"max_layer": 0, "max_layer_minus_d": -99})
    rows = []
    for head in range(2, 1 << args.bits):
        if head % 3 == 0:
            continue
        for ell in (1, 2):
            row = check_event(head, ell, stats)
            if row is not None:
                rows.append(row)

    neg = [r for r in rows if r["m"] < 0]
    box = orbit_box(args.m_max, args.k_steps)

    layer_census = {k: v for k, v in sorted(stats.items())
                    if k.startswith("layer_")}
    result = {
        "bits": args.bits, "events": len(rows), "neg_events": len(neg),
        "all_neg_postgate": all(r["layer"] is not None and r["layer"] >= 0
                                for r in neg),
        "max_layer": stats["max_layer"],
        "max_layer_minus_d": stats["max_layer_minus_d"],
        "layer_census": layer_census,
        "pos_events": stats["pos_events"],
        "pos_pregate": stats["pos_pregate"],
        "pos_postgate": stats["pos_postgate"],
        "orbit_box": box,
    }
    with open(args.output, "w") as fh:
        json.dump(result, fh, indent=1)
    print(f"GOVERNANCE CHECK PASSED bits={args.bits}: {len(rows)} events "
          f"({len(neg)} with m<0, every one post-gate with "
          f"k*+1 <= j <= k*+1+d asserted)")
    print(f" boundary-layer census (j-k*-1): {layer_census}; "
          f"max layer = {stats['max_layer']}")
    print(f" m>0 events: {stats['pos_events']} "
          f"(pre-gate {stats['pos_pregate']}, post-gate {stats['pos_postgate']})")
    print(f" pure-orbit box: {box['margins_checked']} margins x "
          f"{box['steps']} steps, identity + negative-sign asserted")
    print(f" output={args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
