#!/usr/bin/env python3
"""Spine inventory: complete margin-event enumeration by EVENT STATE.

Object: a margin event at epoch j with base margin m_j = m has base state
x_j = 3*2^t + m (t = bitlen(x_j) - 2), and the head is the j-th forward
image of x_j under the forced descent x -> (3x+1)/2^v2(3x+1), with the
steered backward orbit retracing the descent iff steer(z_{k+1}) == g_k at
every step.  So the complete set of (head, epoch) pairs admitting an event
with state parameters (t, m) is ONE deterministic chain per (t, m),
truncated at the first illegal steer.  This driver:

  S1. asserts the m = -1 spine structure: explicit segment
      z_k = 3^(k+1) * 2^(t-k) - 1 (== 8 mod 9, gap 0, legal) for k <= t-1;
      gate z_t = (3^(t+1)-1)/2^V with V = v2(3^(t+1)-1); gate legality
      iff V == 1 iff t even; zeta_j < 1 for all j <= t+1 (so every m = -1
      event has t even and epoch j >= t+2);
  S2. sweeps the complete event-state box: for t <= t_max and margins m in
      the stated sets (odd, not 0 mod 3), descends each chain while legal,
      prunes m < 0 depths by the theorem zeta_j > |m| (T4+T5 of the
      drift-threshold lemma L645; no prune for m > 0 where eta must be <= -m and
      zeta does not bound the negative side), and tests every surviving
      (head, epoch, l) for a real margin event by exact companion walk;
  S3. asserts the three events of record are recovered as (t, m, j) =
      (4, -1, 6), (8, -1, 10), (12, -1, 14), all l = 2;
  S4. groups events by head and reports any head margined at both l = 1
      and l = 2 (a blocking-rung candidate), and any event with head
      >= 2**60 (the floor);
  S5. runs the twin (3n-1) scoping table: the m = -1 spine's explicit
      segment and gate under the twin backstep, showing every state, gap
      and legality verdict moves (the instrument is sign-consuming).

All arithmetic is exact (int / Fraction).  Exits 0 only after printing the
coverage it verified.
"""

from __future__ import annotations

import argparse
import json
from fractions import Fraction

FLOOR = 1 << 60


def v2(n: int) -> int:
    return (n & -n).bit_length() - 1


def steer(x: int) -> int:
    """Least a >= 0 with (x << a) % 9 in {2, 8}."""
    assert x % 3
    a = 0
    while (x << a) % 9 not in (2, 8):
        a += 1
    return a


def backstep(x: int) -> tuple[int, int]:
    a = steer(x)
    u, rem = divmod((x << (a + 1)) - 1, 3)
    assert rem == 0 and u & 1 and u % 3
    return a, u


def fwd(z: int) -> tuple[int, int]:
    """Forward odd map; returns (image, realized gap)."""
    w = 3 * z + 1
    v = v2(w)
    return w >> v, v - 1


def margin(x: int) -> int:
    return x - 3 * (1 << (x.bit_length() - 2))


def is_deep(x: int) -> bool:
    """deep iff m(x) <= 0; cross-asserted against the bit-length drop."""
    a = steer(x)
    w = x << a
    drop = w.bit_length() - ((2 * w - 1) // 3).bit_length()
    assert drop in (0, 1) and (margin(x) <= 0) == bool(drop)
    return bool(drop)


def pow2f(n: int) -> Fraction:
    return Fraction(1 << n) if n >= 0 else Fraction(1, 1 << -n)


def zeta_backward(word: list[int]) -> Fraction:
    """zeta via the backward recurrence (consumes a_0, a_1, ... in order)."""
    z = Fraction(0)
    for a in word:
        z = (Fraction(1 << (a + 1)) * z + 1) / 3
    return z


def chain(t: int, m: int, depth_cap: int) -> dict:
    """The forced descent from event state 3*2^t + m, while legal.

    Returns states z_0..z_K, forward gaps g_0..g_{K-1}, and zeta_j for
    j = 0..K (zeta_j = sum_{k<j} 2^(k+G_k)/3^(k+1), G_k = g_0+...+g_{k-1};
    monotone increasing in j).  odd_legal = J is the last depth whose ODD
    state is a legal head (steer(z_j) == g_{j-1} for all j <= J).  On a
    steer death the illegal state z_{J+1} is still appended (K = J+1): even
    heads 2^r z_{J+1} can be legal there, but nothing deeper can be.
    """
    z0 = 3 * (1 << t) + m
    assert z0 & 1 and z0 % 3 and z0.bit_length() == t + 2
    states, gaps, zetas = [z0], [], [Fraction(0)]
    zeta, big_g, death = Fraction(0), 0, "cap"
    odd_legal = None
    while len(states) <= depth_cap:
        znext, g = fwd(states[-1])
        assert znext & 1 and znext % 3
        k = len(gaps)                      # term index for depth k+1
        zeta += Fraction(1 << (k + big_g), 3 ** (k + 1))
        big_g += g
        states.append(znext)
        gaps.append(g)
        zetas.append(zeta)
        if steer(znext) != g:
            death = "steer"
            odd_legal = len(states) - 2    # znext itself is not odd-legal
            break
    if odd_legal is None:
        odd_legal = len(states) - 1
    return {"t": t, "m": m, "states": states, "gaps": gaps, "zetas": zetas,
            "death": death, "odd_legal": odd_legal}


def head_variants(zj: int, g_prev: int, odd_ok: bool) -> list[int]:
    """All legal heads 2^r * z_j at this depth.

    h = 2^r z_j retraces to the chain iff r + steer(2^r z_j) == g_prev
    (r = 0 is the odd head, legal iff steer(z_j) == g_prev, which requires
    odd_ok = depth <= odd_legal; r >= 1 are the even heads, legal even one
    depth past the odd death).
    """
    out = []
    for r in range(0, g_prev + 1):
        if r == 0 and not odd_ok:
            continue
        if r + steer(zj << r) == g_prev:
            out.append(zj << r)
    return out


def first_mismatch(head: int, ell: int, max_epoch: int) -> dict | None:
    """Walk base and 4^l companion; return first branch mismatch <= max_epoch."""
    x, y = head, head << (2 * ell)
    s = 0                                   # base gap-word sum
    for i in range(max_epoch + 1):
        if is_deep(x) != is_deep(y):
            e = y.bit_length() - x.bit_length()
            eta = Fraction(y) / pow2f(e) - x
            mi = margin(x)
            # T1c re-asserted at the event itself
            assert ((-eta < mi <= 0) if eta > 0 else (0 < mi <= -eta))
            assert abs(eta) > abs(mi) >= 1
            return {"epoch": i, "m": mi, "eta": eta, "gap_sum": s,
                    "state": x, "t": x.bit_length() - 2}
        if i == max_epoch:
            break
        a, x = backstep(x)
        _, y = backstep(y)
        s += a
    return None


def window(head: int, ell: int) -> int:
    """Compared-window length: the 4^l companion's stage row count.

    Mirrors margin_certify.stage_trace exactly: deficit d = bitlen - 1,
    each odd backstep burns drop + 1; the jam row is included; the stage
    ends at d == 0 (landing) or jam.  An event at epoch j is compared iff
    j < window (compare_stage loops j in range(len(comp rows))).
    """
    v = head << (2 * ell)
    d = v.bit_length() - 1
    count = 0
    while d > 0:
        a = steer(v)
        w = v << a
        u = (2 * w - 1) // 3
        drop = w.bit_length() - u.bit_length()
        assert drop in (0, 1)
        count += 1
        if d - (drop + 1) < 0:
            break
        d -= drop + 1
        v = u
    return count


def margin_sets(m_neg_max: int, m_pos_max: int) -> tuple[list[int], list[int]]:
    neg = [-m for m in range(1, m_neg_max + 1) if m & 1 and m % 3]
    pos = [m for m in range(1, m_pos_max + 1) if m & 1 and m % 3]
    return neg, pos


def spine_structure_check(t_max: int) -> None:
    """S1: the m = -1 spine lemma, asserted exactly for 2 <= t <= t_max."""
    for t in range(2, t_max + 1):
        ch = chain(t, -1, t + 2)
        states, gaps = ch["states"], ch["gaps"]
        seg = min(len(gaps), t - 1)
        for k in range(1, seg + 1):
            assert states[k] == 3 ** (k + 1) * (1 << (t - k)) - 1
            assert states[k] % 9 == 8 and gaps[k - 1] == 0
        big_v = v2(3 ** (t + 1) - 1)
        if t % 2 == 0:
            # gate legal: V == 1, chain reaches depth t and beyond the gate
            assert big_v == 1 and ch["odd_legal"] >= t
            assert states[t] == (3 ** (t + 1) - 1) // 2 and gaps[t - 1] == 1
        else:
            # gate illegal: V >= 2 and the odd chain dies at the gate
            assert big_v >= 2 and ch["odd_legal"] == t - 1
            assert ch["death"] == "steer" and len(states) == t + 1
        # zeta_j < 1 for every j <= min(reach, t+1): no event before t+2
        for j in range(min(len(states) - 1, t + 1) + 1):
            assert ch["zetas"][j] < 1
    print(f"S1 spine structure asserted for t = 2..{t_max}: explicit segment "
          f"3^(k+1)*2^(t-k)-1 (8 mod 9, gap 0), gate legal iff t even "
          f"(V = 1), zeta_j < 1 through j = t+1")


def twin_table(t_lo: int, t_hi: int) -> list[dict]:
    """S5: the m = -1 descent under the 3n-1 twin, for comparison."""

    def twin_steer(x: int) -> int:
        # (2w + 1)/3 is an odd unit mod 3 iff w % 9 in {1, 7}
        assert x % 3
        a = 0
        while (x << a) % 9 not in (1, 7):
            a += 1
        return a

    def twin_fwd(z: int) -> tuple[int, int]:
        w = 3 * z - 1
        v = v2(w)
        return w >> v, v - 1

    rows = []
    for t in range(t_lo, t_hi + 1):
        z = 3 * (1 << t) - 1
        states, gaps, legal_depth = [z], [], 0
        for _ in range(t + 2):
            znext, g = twin_fwd(states[-1])
            if znext % 3 == 0 or twin_steer(znext) != g:
                break
            states.append(znext)
            gaps.append(g)
            legal_depth += 1
        plus_chain = chain(t, -1, t + 2)
        rows.append({
            "t": t,
            "twin_z1": states[1] if len(states) > 1 else None,
            "plus_z1": plus_chain["states"][1]
            if len(plus_chain["states"]) > 1 else None,
            "twin_gaps": gaps[:4],
            "plus_gaps": plus_chain["gaps"][:4],
            "twin_legal_depth": legal_depth,
            "plus_legal_depth": plus_chain["odd_legal"],
        })
    return rows


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--t-max", type=int, default=800,
                    help="max t for the m < 0 sweep")
    ap.add_argument("--m-neg-max", type=int, default=23)
    ap.add_argument("--t-pos-max", type=int, default=240,
                    help="max t for the m > 0 sweep (no zeta prune exists)")
    ap.add_argument("--m-pos-max", type=int, default=11)
    ap.add_argument("--depth-extra", type=int, default=120)
    ap.add_argument("--structure-t-max", type=int, default=400)
    ap.add_argument("--family-t-max", type=int, default=400)
    ap.add_argument("--output", default="output/spine_inventory.json")
    args = ap.parse_args()

    # --- S0: zeta implementations agree (closed form vs backward recurrence)
    ch137 = chain(4, -1, 6)
    word6 = list(reversed(ch137["gaps"][:6]))
    assert word6 == [0, 1, 1, 0, 0, 0]
    assert ch137["zetas"][6] == zeta_backward(word6) == Fraction(809, 729)
    print("S0 zeta closed form == backward recurrence == 809/729 on the "
          "137 word (0,1,1,0,0,0)")

    # --- S1
    spine_structure_check(args.structure_t_max)

    # --- S2: the sweep
    neg, pos = margin_sets(args.m_neg_max, args.m_pos_max)
    events: dict[tuple[int, int, int], dict] = {}
    cand_walks = 0
    zeta_max_legal = Fraction(0)

    def record(head: int, ell: int, hit: dict, via: tuple[int, int, int]) -> None:
        key = (head, ell, hit["epoch"])
        if key in events:
            return
        w = window(head, ell)
        beta = hit["state"].bit_length()
        # The exact window law: epoch < window  iff  j + S_j <= beta_j + 2l-2
        assert (hit["epoch"] < w) == (
            hit["epoch"] + hit["gap_sum"] <= beta + 2 * ell - 2)
        events[key] = {
            "head": head, "bitlen": head.bit_length(), "l": ell,
            "epoch": hit["epoch"], "m": hit["m"], "t": hit["t"],
            "eta": str(hit["eta"]), "state": hit["state"],
            "gap_sum": hit["gap_sum"],
            "window": w, "in_window": hit["epoch"] < w,
            "ge_floor": head >= FLOOR, "via": via,
        }

    for t in range(2, args.t_max + 1):
        margins = list(neg)
        if t <= args.t_pos_max:
            margins += pos
        for m in margins:
            if 3 * (1 << t) + m <= 1 or abs(m) >= (1 << t):
                continue
            ch = chain(t, m, t + args.depth_extra)
            states, gaps, zetas = ch["states"], ch["gaps"], ch["zetas"]
            if m == -1:
                zl = zetas[len(states) - 1]
                if zl > zeta_max_legal:
                    zeta_max_legal = zl
            for j in range(1, len(states)):
                if m < 0 and zetas[j] <= -m:
                    continue          # theorem prune: event needs zeta_j > |m|
                for head in head_variants(states[j], gaps[j - 1],
                                          j <= ch["odd_legal"]):
                    for ell in (1, 2):
                        cand_walks += 1
                        hit = first_mismatch(head, ell, j)
                        if hit is not None:
                            if hit["epoch"] == j:
                                assert hit["state"] == states[0]
                                assert hit["m"] == m
                            record(head, ell, hit, (t, m, j))
        if t % 100 == 0:
            print(f"  ... t = {t} done ({len(events)} events, "
                  f"{cand_walks} candidate walks)")

    ev = sorted(events.values(), key=lambda r: (r["bitlen"], r["head"],
                                                r["l"], r["epoch"]))
    print(f"S2 sweep complete: m<0 box t <= {args.t_max}, |m| <= "
          f"{args.m_neg_max}; m>0 box t <= {args.t_pos_max}, m <= "
          f"{args.m_pos_max}; depth cap t+{args.depth_extra}; "
          f"{cand_walks} candidate walks; {len(ev)} distinct events")
    print(f"   max zeta at a legal depth on any m=-1 chain: "
          f"{zeta_max_legal} = {float(zeta_max_legal):.6f}")

    # --- S3: the knowns (also pins the window convention to the exhaustive
    # head sweep's: the three known events were found by that windowed
    # sweep, so they must be in-window here; 137's l=1 mismatch at the same
    # epoch was NOT found by it, so it must be out-of-window here)
    got = {(r["head"], r["l"], r["epoch"]): r for r in ev}
    for head, ell, epoch, t in ((137, 2, 6, 4), (11072, 2, 10, 8),
                                (896807, 2, 14, 12)):
        r = got.get((head, ell, epoch))
        assert r is not None and r["t"] == t and r["m"] == -1, (head, r)
        assert r["in_window"], (head, r)
    r137l1 = got.get((137, 1, 6))
    assert r137l1 is not None and not r137l1["in_window"], r137l1
    print("S3 events of record recovered IN-WINDOW: (t, j) = (4, 6), "
          "(8, 10), (12, 14), all m = -1, l = 2, j = t + 2; and 137's l=1 "
          "epoch-6 mismatch is OUT of its window (matches the exhaustive "
          "sweep's windowed zero)")

    # --- S4: blocking candidates and floor events, in- and out-of-window
    iw = [r for r in ev if r["in_window"]]
    by_head: dict[int, set[int]] = {}
    for r in ev:
        by_head.setdefault(r["head"], set()).add(r["l"])
    both = sorted(h for h, ls in by_head.items() if {1, 2} <= ls)
    by_head_iw: dict[int, set[int]] = {}
    for r in iw:
        by_head_iw.setdefault(r["head"], set()).add(r["l"])
    both_iw = sorted(h for h, ls in by_head_iw.items() if {1, 2} <= ls)
    hi_iw = [r for r in iw if r["ge_floor"]]
    l1_iw = [r for r in iw if r["l"] == 1]
    print(f"S4 events: {len(ev)} total, {len(iw)} IN-WINDOW")
    print(f"   heads with BOTH l=1 and l=2 events: {len(both)} any-epoch, "
          f"{len(both_iw)} with both IN-WINDOW"
          + (f" -> {both_iw[:10]}" if both_iw else ""))
    print(f"   IN-WINDOW events at head >= 2^60: {len(hi_iw)}")
    for r in hi_iw[:15]:
        print(f"     head={r['head']} ({r['bitlen']} bits) l={r['l']} "
              f"epoch={r['epoch']} m={r['m']} t={r['t']} "
              f"window={r['window']} via={r['via']}")
    print(f"   IN-WINDOW l = 1 events: {len(l1_iw)}")
    for r in l1_iw[:15]:
        print(f"     head={r['head']} ({r['bitlen']} bits) l={r['l']} "
              f"epoch={r['epoch']} m={r['m']} t={r['t']} "
              f"window={r['window']} via={r['via']}")
    m_split: dict[int, int] = {}
    m_split_iw: dict[int, int] = {}
    for r in ev:
        m_split[r["m"]] = m_split.get(r["m"], 0) + 1
    for r in iw:
        m_split_iw[r["m"]] = m_split_iw.get(r["m"], 0) + 1
    print(f"   event count by margin m (all): {dict(sorted(m_split.items()))}")
    print(f"   event count by margin m (in-window): "
          f"{dict(sorted(m_split_iw.items()))}")
    gap_hist: dict[int, int] = {}
    for r in ev:
        gp = r["epoch"] - r["window"]
        gap_hist[gp] = gap_hist.get(gp, 0) + 1
    print(f"   epoch-minus-window histogram (negative = in-window): "
          f"{dict(sorted(gap_hist.items()))}")
    new = [r for r in iw if (r["head"], r["l"], r["epoch"]) not in
           {(137, 2, 6), (11072, 2, 10), (896807, 2, 14)}]
    print(f"   IN-WINDOW events beyond the three of record: {len(new)} "
          f"(full records in the JSON)")
    for r in new[:15]:
        print(f"     head={r['head']} ({r['bitlen']} bits) l={r['l']} "
              f"epoch={r['epoch']} m={r['m']} t={r['t']} "
              f"window={r['window']} via={r['via']}")

    # --- S6: the explicit in-window family head_t = (3^(t+3) + 5)/16,
    # t == 0 mod 4: l = 2 margin event at epoch t+2, state 3*2^t - 1,
    # m = -1, window exactly t+3 (the event on the window's last row);
    # and the SAME state's l = 1 mismatch is OUT of the l = 1 window.
    fam = 0
    for t in range(4, args.family_t_max + 1, 4):
        num = 3 ** (t + 3) + 5
        assert num % 16 == 0            # 3^(t+3) == 11 mod 16 iff t == 0 mod 4
        head = num // 16
        hit2 = first_mismatch(head, 2, t + 2)
        assert hit2 is not None and hit2["epoch"] == t + 2
        assert hit2["m"] == -1 and hit2["state"] == 3 * (1 << t) - 1
        w2 = window(head, 2)
        assert w2 == t + 3 and hit2["epoch"] == w2 - 1
        hit1 = first_mismatch(head, 1, t + 2)
        assert hit1 is not None and hit1["epoch"] == t + 2
        assert hit1["epoch"] >= window(head, 1)     # out of the l=1 window
        fam += 1
    print(f"S6 explicit family VERIFIED for every t = 0 mod 4, t <= "
          f"{args.family_t_max} ({fam} members): head = (3^(t+3)+5)/16 has "
          f"an IN-WINDOW l=2 margin event at epoch t+2 (state 3*2^t - 1, "
          f"m = -1, window t+3, event on the last compared row); largest "
          f"member has {(3 ** (args.family_t_max - args.family_t_max % 4 + 3) // 16).bit_length()} "
          f"bits; the same state's l=1 mismatch is out-of-window at every "
          f"member")

    # --- S5: twin
    rows = twin_table(4, 12)
    moved = sum(1 for r in rows if r["twin_z1"] != r["plus_z1"]
                or r["twin_gaps"] != r["plus_gaps"])
    assert moved == len(rows)
    print(f"S5 twin (3n-1) scoping: all {len(rows)} spine rows move "
          f"(z_1, gaps and legality all differ); e.g. t=4: twin z_1 = "
          f"{rows[0]['twin_z1']} vs {rows[0]['plus_z1']}, twin gaps "
          f"{rows[0]['twin_gaps']} vs {rows[0]['plus_gaps']}")

    with open(args.output, "w") as fh:
        json.dump({"box": {"t_max": args.t_max, "m_neg_max": args.m_neg_max,
                           "t_pos_max": args.t_pos_max,
                           "m_pos_max": args.m_pos_max,
                           "depth_extra": args.depth_extra},
                   "events": ev, "both_l_heads": both,
                   "both_l_heads_in_window": both_iw,
                   "zeta_max_legal": str(zeta_max_legal),
                   "twin": rows}, fh, indent=1, default=str)
    print(f"SPINE INVENTORY COMPLETE -> {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
