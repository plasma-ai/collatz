#!/usr/bin/env python3
"""Independent verifier.

Written from the tracked lead's Setting section
(wiki/research/spine_potential/g1_tower_kill_l527/leads/rooted_growth_certificate):
  T(x) = (3x+1)/2 if x odd else x/2
  d(x) = v2(x+1);  D3(x) = max_j {3 d(T^j x) - 2j}
  pd  <=>  D3(x) = 3 d(x)
  anchor = first odd point of a maximal odd run; clock r, depth d = d(x_r),
  even exit e = r + d, clearance Q_r = D3(T^e n)
  compliant prefix at V = longest initial segment of the time-ordered pd
  anchor list with every clearance strictly > V
  post-tape <=> clock >= bitlength(seed)

No attack or converge code is imported.  Streaming two-pass D3: the forward
pass stores ONLY d_j = v2(x_j + 1) per clock (x_j odd iff d_j >= 1) plus any
explicitly requested orbit values; the backward pass computes
D3_j = max(3 d_j, D3_{j+1} - 2) from the exact terminal D3(1) = 3 (from the
1<->2 cycle: d(1)=1, d(2)=0 give D3(1)=max(3, D3(2)-2), D3(2)=max(0, D3(1)-2),
whose unique solution is D3(1)=3, D3(2)=1).

Also re-checks, on every anchor of every processed orbit, the run-sequence
calculus (D1):
  (R1) Q_i = max(0, N_{i+1} - 2 g_i)   [g_i = r_{i+1} - r_i - Delta_i >= 1]
  (R2) N_i = max(3 Delta_i, Q_i - 2 Delta_i)
  (R3) pd_i <=> Q_i <= 5 Delta_i
where N_i = D3 at anchor i and Delta_i its depth.
"""
import argparse
import json
import os
import sys
from array import array


def orbit_d_stream(n, want_clocks=(), progress_every=0):
    """Forward pass to first arrival at 1.  Returns (d, wanted) where
    d[j] = v2(x_j + 1) for j = 0..N with x_N = 1 (d[N] = 1), and wanted
    maps each requested clock to its exact orbit value."""
    d = array('q')
    wanted = {}
    want = set(want_clocks)
    x = n
    j = 0
    while True:
        if j in want:
            wanted[j] = x
        y = x + 1
        d.append((y & -y).bit_length() - 1)
        if x == 1:
            break
        x = (3 * x + 1) >> 1 if x & 1 else x >> 1
        j += 1
        if progress_every and j % progress_every == 0:
            print(f"    ... clock {j}, bits {x.bit_length()}", flush=True)
    return d, wanted


def d3_backward(d):
    """D3_j for j = 0..N from D3(x_N) = D3(1) = 3."""
    D3 = array('q', bytes(8 * len(d)))
    D3[-1] = 3
    for j in range(len(d) - 2, -1, -1):
        a = 3 * d[j]
        b = D3[j + 1] - 2
        D3[j] = a if a >= b else b
    return D3


def anchors_of(d, D3):
    """All anchors through first arrival at 1, as (r, depth, Q, pd, N).
    The terminal anchor (x=1 at clock N) exits at N+1 where the value is 2:
    Q = D3(2) = 1, from the same 1<->2 cycle."""
    A = []
    N = len(d)
    j = 0
    while j < N:
        if d[j] >= 1:
            r = j
            delta = d[r]
            # in-run consistency: depth falls by exactly 1 per clock
            for i in range(1, delta):
                assert r + i < N and d[r + i] == delta - i, (r, i, delta)
            e = r + delta
            if e < N:
                assert d[e] == 0, (r, e)  # exit is even
                Q = D3[e]
            else:
                assert e == N, (r, e)
                Q = 1  # D3(2) = 1
            A.append((r, delta, Q, D3[r] == 3 * delta, D3[r]))
            j = e + 1
        else:
            j += 1
    return A


def check_run_calculus(anchors):
    """(R1)-(R3) across the full anchor sequence; returns #checked."""
    m = len(anchors)
    for i, (r, delta, Q, pd, Nv) in enumerate(anchors):
        assert Nv == max(3 * delta, Q - 2 * delta), ("R2", i, r)
        assert pd == (Q <= 5 * delta), ("R3", i, r)
        if i + 1 < m:
            r2, _, _, _, N2 = anchors[i + 1]
            g = r2 - r - delta
            assert g >= 1, ("gap", i, r)
            assert Q == max(0, N2 - 2 * g), ("R1", i, r)
    return m


def compliant_prefix(anchors, V):
    """(prefix, terminator): prefix = longest initial segment of the pd
    anchor list with Q > V; terminator = the pd anchor that ends it."""
    prefix, terminator = [], None
    for (r, delta, Q, pd, _) in anchors:
        if not pd:
            continue
        if Q > V:
            prefix.append((r, delta, Q))
        else:
            terminator = (r, delta, Q)
            break
    return prefix, terminator


def post_tape(prefix, bits):
    return [a for a in prefix if a[0] >= bits]


def report_case(name, n, checks, want_clocks=(), sweep=(), progress_every=0):
    bits = n.bit_length()
    print(f"case {name}: bitlength={bits}", flush=True)
    d, wanted = orbit_d_stream(n, want_clocks, progress_every)
    D3 = d3_backward(d)
    anchors = anchors_of(d, D3)
    n_runs = check_run_calculus(anchors)
    pd_count = sum(1 for a in anchors if a[3])
    print(f"  orbit points to first 1 = {len(d)}, anchors = {len(anchors)}, pd = {pd_count}")
    print(f"  run-sequence calculus (R1)-(R3): exact on all {n_runs} runs")
    out = {"name": name, "n": str(n) if bits <= 64 else f"~2^{bits}", "bitlength": bits,
           "orbit_points": len(d), "anchors": len(anchors), "pd": pd_count,
           "run_calculus_checked": n_runs, "V": {}}
    ok = True
    for V, expect in checks:
        prefix, term = compliant_prefix(anchors, V)
        pt = post_tape(prefix, bits)
        row = {"prefix": prefix if len(prefix) <= 12 else prefix[:12],
               "post_tape": pt, "k": len(pt), "terminator": term}
        out["V"][V] = row
        print(f"  V={V}: prefix={row['prefix']} post_tape={pt} k={len(pt)} terminator={term}")
        for key, val in expect.items():
            got = row[key]
            good = (got == val)
            ok = ok and good
            print(f"    expect {key} == {val}: {'OK' if good else 'MISMATCH got ' + repr(got)}")
    for j, v in wanted.items():
        print(f"  T^{j}(n) = {v}")
        out.setdefault("values", {})[j] = str(v)
    if sweep:
        tab = {}
        for V in sweep:
            prefix, _ = compliant_prefix(anchors, V)
            tab[V] = len(post_tape(prefix, bits))
        out["sweep_post_tape_k"] = tab
        print(f"  sweep k(V) = {tab}")
    out["ok"] = ok
    return out, ok


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cases", required=True, choices=["small", "m7", "v27"])
    ap.add_argument("--output", default=os.path.join(
        os.path.dirname(__file__), "output", "rs_verify_v27.json"))
    args = ap.parse_args()
    os.makedirs(os.path.dirname(os.path.abspath(args.output)), exist_ok=True)
    results, all_ok = [], True

    if args.cases == "v27":
        n = 14083839511624275732040723641
        out, ok = report_case(
            "n27_candidate", n,
            checks=[
                (27, {
                    "prefix": [(54, 39, 28), (94, 10, 28), (105, 10, 28)],
                    "post_tape": [(94, 10, 28), (105, 10, 28)],
                    "k": 2,
                    "terminator": (116, 10, 4),
                }),
                (28, {
                    "prefix": [],
                    "post_tape": [],
                    "k": 0,
                    "terminator": (54, 39, 28),
                }),
            ],
            want_clocks=(94,), sweep=range(1, 31))
        results.append(out); all_ok &= ok
        root = int(out["values"][94])
        expected_root = 7324585146089280581463179893759
        root_ok = root == expected_root
        all_ok &= root_ok
        print(f"  expect T^94 == {expected_root}: {'OK' if root_ok else 'MISMATCH'}")
        tab = out["sweep_post_tape_k"]
        sweep_ok = all((tab[V] >= 2) == (V <= 27) for V in range(1, 31))
        all_ok &= sweep_ok
        print(
            "  sweep: k>=2 exactly for V<=27 within 1..30: "
            + ("OK" if sweep_ok else "MISMATCH")
        )
        with open(args.output, "w") as f:
            json.dump({"all_ok": all_ok,
                       "results": results}, f, indent=1, default=str)
        print(f"RESULT: {'ALL OK' if all_ok else 'MISMATCHES PRESENT'} report={args.output}")
        sys.exit(0 if all_ok else 1)

    if args.cases == "small":
        # A1's witness (attack 72.4): full anchor-list, V sweep, word check
        n26 = 116243230214582271
        out, ok = report_case(
            "n26_A1_witness", n26,
            checks=[
                (26, {"prefix": [(0, 12, 27), (33, 23, 31), (57, 11, 31), (69, 11, 31)],
                      "post_tape": [(57, 11, 31), (69, 11, 31)], "k": 2,
                      "terminator": (81, 11, 11)}),
                (27, {"k": 0, "prefix": [], "terminator": (0, 12, 27)}),
                (28, {"k": 0, "prefix": [], "terminator": (0, 12, 27)}),
            ],
            want_clocks=(57,), sweep=range(1, 31))
        results.append(out); all_ok &= ok
        v57 = int(out["values"][57])
        good = (v57 == 264771886571034404863)
        print(f"  expect T^57 == 264771886571034404863: {'OK' if good else 'MISMATCH'}")
        all_ok &= good
        # parity word from clock 57: 36 letters must read (1^11 0)^3
        d, _ = orbit_d_stream(v57)
        word = "".join("1" if d[i] >= 1 else "0" for i in range(36))
        good = (word == ("1" * 11 + "0") * 3)
        print(f"  parity word from 57 = {word} -> (1^11 0)^3: {'OK' if good else 'MISMATCH'}")
        all_ok &= good
        # sweep sanity: k >= 2 exactly for V <= 26 in 1..30
        tab = out["sweep_post_tape_k"]
        good = all((tab[V] >= 2) == (V <= 26) for V in range(1, 31))
        print(f"  sweep: k>=2 exactly for V<=26 within 1..30: {'OK' if good else 'MISMATCH'}")
        all_ok &= good

        # the tracked lead's own frontier witnesses (controls, filed values)
        n24 = 30877535909344329
        out, ok = report_case(
            "n24_filed_control", n24,
            checks=[(24, {"post_tape": [(56, 9, 25), (66, 9, 25)], "k": 2})],
            want_clocks=(56,))
        results.append(out); all_ok &= ok
        good = int(out["values"][56]) == 15629112661806311935
        print(f"  expect T^56 == 15629112661806311935: {'OK' if good else 'MISMATCH'}")
        all_ok &= good

        n25 = 1023186548584017913
        out, ok = report_case(
            "n25_filed_control", n25,
            checks=[
                (25, {"post_tape": [(60, 10, 28), (71, 10, 28)], "k": 2}),
                (26, {"k": 0, "terminator": (33, 25, 26)}),
            ],
            want_clocks=(60,))
        results.append(out); all_ok &= ok
        good = int(out["values"][60]) == 873957452025164307455
        print(f"  expect T^60 == 873957452025164307455: {'OK' if good else 'MISMATCH'}")
        all_ok &= good

        # COROLLARY C's V=1 Mersenne member (q=1183) — filed on
        # post_tape_entry_theorem; streaming-design validation instance
        q = 1183
        out, ok = report_case(
            "mersenne_v1_q1183", (1 << (2 * q)) - 1,
            checks=[(1, {"prefix": [(0, 2366, 3), (2369, 3, 7), (2373, 3, 7)],
                         "post_tape": [(2369, 3, 7), (2373, 3, 7)], "k": 2})])
        results.append(out); all_ok &= ok

        # the V=5 member (q=17799) of an earlier survey pass — filed on deficit_correlation_closure
        q = 17799
        out, ok = report_case(
            "mersenne_v5_q17799", (1 << (2 * q)) - 1,
            checks=[(5, {"prefix": [(0, 35598, 6), (35601, 4, 10), (35606, 4, 10)],
                         "post_tape": [(35601, 4, 10), (35606, 4, 10)], "k": 2})])
        results.append(out); all_ok &= ok

    else:  # m7: the V=7 member of an earlier survey pass, unverified by any non-author run
        q = 180343
        out, ok = report_case(
            "mersenne_v7_q180343", (1 << (2 * q)) - 1,
            checks=[(7, {"post_tape": [(360689, 5, 13), (360695, 5, 13)], "k": 2})],
            progress_every=500000)
        results.append(out); all_ok &= ok

    with open(args.output, "w") as f:
        json.dump({"all_ok": all_ok,
                   "results": results}, f, indent=1, default=str)
    print(f"RESULT: {'ALL OK' if all_ok else 'MISMATCHES PRESENT'} report={args.output}")
    sys.exit(0 if all_ok else 1)


main()
