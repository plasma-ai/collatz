#!/usr/bin/env python3
"""RESOLVE 125.2 — third implementation of the reset-event system.

Written from the filed route-page primitives ONLY (corner map from ADM/LET:
x = 1 (mod 8) -> (3x+1)/4 ; x = 11 (mod 16) -> (9x+5)/8 ; every other odd
class exits the corner), never from the attack's or converge's code.  Exact
integers and Fractions throughout; floats appear only in the two legs marked
CORROBORATION (irrational constants q*, B).

Legs:
  R1  event-source census, literal block walk, (E-map)/(E-domain),
      pair-only counterexample, reset-pattern (r, 0^(h-1)) verification
  R2  (E-aff) integer identity; NEW-5 general-r t-form; affine-t identity
  R3  charges 15*2^(3h) <= 16*3^r u  and  10*2^(3h) <= z
  R4  exit tables: r+=1 <=> a=5 (mod 8); mod-8 deaths; NEW-2 trichotomy;
      death test h odd & a=1 (mod 16); pins mod 3 / 12 / 24
  R5  NEW-6 closed form on valid targets
  R6  (E-READOUT): joint (rho, V) readout — one class of a per
      (rho = r+, V = v2(t+)) at modulus 2^(2rho+V+1), rotating with h;
      period/rotation certificates; mod-8 shadow gamma_1 = 5 (mod 8)
  R7  elementary value cap z_k+8 <= (9/8)^k (z_0+8) on literal chains (exact)
  R8  event streams: K_(i+1) <= q* K_i + C/3 and the EVENT-FLOOR-E floor
      (CORROBORATION: floats)
  R9  B=1 per-edge and composed telescope identities (exact)
  R10 Arm B sibling coordinate: d=2 weld exact, d=3 disjoint, probe rows
  R11 creature certificates n <= N: factor counts, Q_n, expanded code
Mutations (--mutation NAME, each must exit 1):
  emap_power, charge_129_9, readout_norotate, sibling_d3_weld,
  creature_missing, valuecap_1716
"""

import argparse
import json
import math
import sys
from fractions import Fraction


def v2(n: int) -> int:
    assert n != 0
    return (n & -n).bit_length() - 1


def corner_step(x: int):
    """The filed corner anchor map; None = the orbit exits the corner."""
    if x % 8 == 1:
        return (3 * x + 1) // 4
    if x % 16 == 11:
        return (9 * x + 5) // 8
    return None


def is_event_source(X: int):
    """Valid reset state: v2(X+5) = 4 and e = v2(3w-1) even (hence >= 2)."""
    if X % 16 != 11 or v2(X + 5) != 4:
        return None
    w = (X + 5) // 16
    e = v2(3 * w - 1)
    if e < 2 or e % 2 != 0:
        return None
    r = e // 2
    u = (3 * w - 1) >> e
    return w, r, u


def walk_block(X: int, max_steps: int = 100000):
    """Literal corner walk from event source X to the next v2(Y)=4 depth-2
    anchor or death.  Returns (completed, endpoint, h_lit, depth1_runs) where
    depth1_runs[i] = number of depth-1 hops before the (i+1)-th return."""
    x = X
    h_lit = 0
    depth1_runs = []
    run = 0
    for _ in range(max_steps):
        nxt = corner_step(x)
        if nxt is None:
            return False, x, h_lit, depth1_runs
        x = nxt
        if x % 16 == 11:  # depth-2 anchor = a return
            h_lit += 1
            depth1_runs.append(run)
            run = 0
            if v2(x + 5) == 4:
                return True, x, h_lit, depth1_runs
        elif x % 8 == 1:  # depth-1 anchor
            run += 1
        else:
            return False, x, h_lit, depth1_runs
    raise RuntimeError(f"walk from {X} exceeded {max_steps} steps")


def walk_chain(X: int, max_steps: int = 100000):
    """Full literal corner chain from X; returns the ordered list of depth-2
    return anchors visited (X first if X is one)."""
    returns = []
    x = X
    if x % 16 == 11:
        returns.append(x)
    for _ in range(max_steps):
        nxt = corner_step(x)
        if nxt is None:
            return returns
        x = nxt
        if x % 16 == 11:
            returns.append(x)
        elif x % 8 != 1:
            return returns
    raise RuntimeError(f"chain from {X} exceeded {max_steps} steps")


def inv_mod(a: int, m: int) -> int:
    return pow(a, -1, m)


def gamma_general(h: int, rho: int, V: int, frozen: bool = False) -> int:
    """(E-READOUT) class: the unique a mod 2^(2rho+V+1) with
    v2(3^(2h+rho) a + 4^rho - 3^rho) = 2rho + V."""
    M = 1 << (2 * rho + V + 1)
    exp = rho if frozen else (2 * h + rho)
    return (inv_mod(pow(3, exp, M), M) * (pow(3, rho, M) - pow(4, rho, M) + (1 << (2 * rho + V)))) % M


def creature_block(n: int, drop_last: bool = False) -> str:
    words = [format(i, f"0{n}b") for i in range(2 ** n)]
    if drop_last:
        words = words[:-1]
    return "".join(words)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int, default=1 << 20)
    ap.add_argument("--sibling-limit", type=int, default=1 << 18)
    ap.add_argument("--creature-n", type=int, default=8)
    ap.add_argument("--mutation", default=None)
    ap.add_argument("--output", default=None)
    args = ap.parse_args()
    mut = args.mutation
    out = {}

    # ---------------- R1: census + literal walk ----------------
    sources = []
    for X in range(11, args.limit, 16):
        s = is_event_source(X)
        if s is not None:
            sources.append((X,) + s)
    out["sources"] = len(sources)

    completed = []   # (X, w, r, u, t, v, h, a, endpoint)
    died = 0
    pair_only_fail = 0   # (E-complete) holds, (E-domain) fails
    first_fail = []
    for X, w, r, u in sources:
        t = 1 + 3 ** r * u
        v = v2(t)
        pred_complete = v >= 3 and v % 3 == 0
        lit_complete, endpoint, h_lit, runs = walk_block(X)
        assert lit_complete == pred_complete, (X, v, lit_complete)
        if not lit_complete:
            died += 1
            continue
        h = v // 3
        a = t >> v
        exp = 2 * h if mut == "emap_power" else 2 * h - 1
        w_plus = 3 ** exp * a
        X_plus = 16 * w_plus - 5
        if X_plus != endpoint:
            print(f"MUTATION RED: (E-map) endpoint mismatch at X={X}")
            return 1
        assert h_lit == h, (X, h, h_lit)
        # reset pattern (r, 0^(h-1)):
        assert runs[0] == r and all(g == 0 for g in runs[1:]), (X, r, runs)
        completed.append((X, w, r, u, t, v, h, a, endpoint))
        e_plus = v2(3 * w_plus - 1)
        if e_plus < 2 or e_plus % 2 != 0:
            pair_only_fail += 1
            if len(first_fail) < 3:
                first_fail.append((X, w, r, u, v, h, w_plus, e_plus))
    out["completed"] = len(completed)
    out["died"] = died
    out["target_invalid"] = pair_only_fail
    out["target_valid"] = len(completed) - pair_only_fail
    out["first_domain_failures"] = first_fail
    print(f"[R1] event sources below {args.limit}: {len(sources)}")
    print(f"[R1] completed blocks (literal walk == paired-demand prediction): {len(completed)}; died: {died}")
    print(f"[R1] (E-domain) target valid/invalid: {out['target_valid']}/{out['target_invalid']}")
    print(f"[R1] first (E-domain) failures (X,w,r,u,v,h,w+,e+): {first_fail}")

    # ---------------- R2 + R3 + R4 + R5 + R6 census ----------------
    aff_ok = tform_ok = 0
    charge_ok = charge10_ok = 0
    mod8_ok = tri_ok = death16 = pin3_ok = pin12_ok = pin24 = 0
    new6_ok = readout_ok = 0
    b1_edges = []
    for X, w, r, u, t, v, h, a, endpoint in completed:
        z = (3 * X - 1) // 2
        w_plus = 3 ** (2 * h - 1) * a
        e_plus = v2(3 * w_plus - 1)
        valid = e_plus >= 2 and e_plus % 2 == 0
        # R3 charges (exact integers)
        if 15 * 2 ** (3 * h) <= 16 * 3 ** r * u:
            charge_ok += 1
        else:
            print(f"FAIL charge at X={X}")
            return 2
        # z-form: proven constant 10; true frontier 128/9 (r=2, a=1 family)
        num, den = (129, 9) if mut == "charge_129_9" else (10, 1)
        if num * 2 ** (3 * h) <= den * z:
            charge10_ok += 1
        else:
            if mut == "charge_129_9":
                print(f"MUTATION RED: z-charge 129/9 fails at X={X} (r={r},u={u},h={h},a={a})")
                return 1
            print(f"FAIL charge10 at X={X}")
            return 2
        # R4 exit tables
        M = 9 ** h * a - 1
        assert M == 3 * w_plus - 1
        vM = v2(M)
        if a % 8 in (3, 7):
            assert vM == 1, (X, a, vM)
        elif a % 8 == 5:
            assert vM == 2, (X, a, vM)
        else:
            assert vM >= 3, (X, a, vM)
        assert valid == (vM % 2 == 0 and vM >= 2)
        assert (a % 8 == 5) == (valid and e_plus == 2), (X, a, valid, e_plus)
        mod8_ok += 1
        s, A = v2(h), (v2(a - 1) if a > 1 else None)
        if A is not None and A < 3 + s:
            assert vM == A
        elif A is None or A > 3 + s:
            assert vM == 3 + s
        else:
            assert vM >= 4 + s
        tri_ok += 1
        if h % 2 == 1 and a % 16 == 1:
            assert vM == 3
            death16 += 1
        assert a % 3 == pow(2, h, 3), (X, a, h)
        pin3_ok += 1
        if valid:
            assert a % 4 == 1
            assert a % 12 == (1 if h % 2 == 0 else 5)
            pin12_ok += 1
            rho = e_plus // 2
            u_plus = (3 * w_plus - 1) >> e_plus
            t_plus = 1 + 3 ** rho * u_plus
            # R2 (E-aff) on the event pair
            z_plus = (3 * (16 * w_plus - 5) - 1) // 2
            p_i, q_i = 3 ** (r + 2 * h), 2 ** (2 * r + 3 * h)
            c_i = 2 ** (2 * r + 3) * (9 ** h - 8 ** h)
            assert q_i * z_plus == p_i * z + c_i, (X,)
            aff_ok += 1
            # (E-demand)
            assert v2(3 ** (r + 2 * h) * u + 9 ** h - 8 ** h) == 3 * h + 2 * rho
            # NEW-5 t-form + affine-t integer identity
            assert 4 ** rho * t_plus == 3 ** (2 * h + rho) * a + (4 ** rho - 3 ** rho)
            assert 2 ** (3 * h) * 4 ** rho * t_plus == 3 ** (2 * h + rho) * t + 2 ** (3 * h) * (4 ** rho - 3 ** rho)
            tform_ok += 1
            # R5 NEW-6 closed form
            M6 = 1 << (2 * rho + 1)
            assert a % M6 == (inv_mod(pow(9, h, M6), M6) * (1 + (1 << (2 * rho)))) % M6
            new6_ok += 1
            # R6 (E-READOUT), exact-valuation joint readout
            V = v2(t_plus)
            g = gamma_general(h, rho, V, frozen=(mut == "readout_norotate"))
            if a % (1 << (2 * rho + V + 1)) != g:
                if mut == "readout_norotate":
                    print(f"MUTATION RED: frozen readout fails at X={X} (h={h},rho={rho},V={V})")
                    return 1
                print(f"FAIL readout at X={X}")
                return 2
            readout_ok += 1
            # shadow consistency: gamma mod 2^(2rho+1) == NEW-6 class
            assert g % M6 == (inv_mod(pow(9, h, M6), M6) * (1 + (1 << (2 * rho)))) % M6
            if r == 1 and rho == 1:
                assert a % 24 == (13 if h % 2 == 0 else 5)
                pin24 += 1
                b1_edges.append((X, t, h, a, t_plus))
    print(f"[R2] (E-aff) exact on valid event pairs: {aff_ok}; NEW-5 t-form + affine-t: {tform_ok}")
    print(f"[R3] charge 15*2^(3h)<=16*3^r u on: {charge_ok}; charge 10*2^(3h)<=z on: {charge10_ok}")
    print(f"[R4] mod-8 table: {mod8_ok}; trichotomy: {tri_ok}; death(h odd,a=1 mod 16): {death16}; pin3: {pin3_ok}; pin12: {pin12_ok}; mod-24 B=1 events: {pin24}")
    print(f"[R5] NEW-6 rho-readout: {new6_ok}")
    print(f"[R6] (E-READOUT) joint (rho,V) class on valid targets: {readout_ok}")
    out.update(aff=aff_ok, tform=tform_ok, charge=charge_ok, charge10=charge10_ok,
               mod8=mod8_ok, trichotomy=tri_ok, death16=death16, pin3=pin3_ok,
               pin12=pin12_ok, pin24=pin24, new6=new6_ok, readout=readout_ok)

    # ---------------- R6 rotation/period certificates ----------------
    period_rows = []
    for rho, m in [(1, 1), (1, 2), (2, 1), (1, 3), (2, 2), (3, 1)]:
        V = 3 * m
        per = 1 << (2 * rho + V - 2)
        vals = [gamma_general(h, rho, V) for h in range(1, per + 9)]
        assert all(vals[i] == vals[i + per] for i in range(8)), (rho, m)
        assert len(set(vals[:per])) == per, (rho, m)  # distinct => period exact
        if rho == 1:
            assert all(g % 8 == 5 for g in vals)
        period_rows.append((rho, m, 2 * rho + V + 1, per))
    print(f"[R6] rotation certificates (rho, m, log2 modulus, exact h-period): {period_rows}")
    out["periods"] = period_rows

    # ---------------- R7 + R8: literal chains ----------------
    ratio = Fraction(17, 16) if mut == "valuecap_1716" else Fraction(9, 8)
    cap_checked = streams2 = 0
    floor_ok = kq_ok = 0
    # the value cap governs ALL corner chains, including r=0 starts (the 9/8
    # equality case), so walk every depth-2 anchor below 2^14 as well
    cap_starts = [X for X in range(11, min(args.limit, 1 << 14), 16)]
    for X in cap_starts:
        rets = walk_chain(X)
        zs = [(3 * x - 1) // 2 for x in rets]
        z0 = zs[0]
        pw = Fraction(1)
        for k, zk in enumerate(zs):
            if k:
                pw *= ratio
            if not zk + 8 <= (z0 + 8) * pw:
                if mut == "valuecap_1716":
                    print(f"MUTATION RED: 17/16 value cap fails on chain from X={X} at k={k}")
                    return 1
                print(f"FAIL value cap X={X} k={k}")
                return 2
            cap_checked += 1
    for X, w, r, u in sources:
        rets = walk_chain(X)
        zs = [(3 * x - 1) // 2 for x in rets]
        z0 = zs[0]
        pw = Fraction(1)
        for k, zk in enumerate(zs):
            if k:
                pw *= ratio
            if not zk + 8 <= (z0 + 8) * pw:
                if mut == "valuecap_1716":
                    print(f"MUTATION RED: 17/16 value cap fails on chain from X={X} at k={k}")
                    return 1
                print(f"FAIL value cap X={X} k={k}")
                return 2
            cap_checked += 1
        # events along the chain: v2(Y)=4 faces with even e whose block completes
        events = []
        resets = []
        for k, x in enumerate(rets):
            q = v2(3 * x - 1)
            if q % 2 != 0:
                break  # death downstream; stream ends
            resets.append((q - 4) // 2)
            if v2(x + 5) == 4:
                tt = 1 + 3 ** ((q - 4) // 2) * ((3 * x - 1) >> q)
                if v2(tt) >= 3 and v2(tt) % 3 == 0:
                    events.append(k)
        if len(events) >= 2:
            streams2 += 1
            # CORROBORATION legs (floats: q*, B irrational)
            alpha = 2 * math.log2(3) - 3
            qstar = 1 + alpha / 3
            C = math.log2((z0 + 8) / 10)
            B = events[0] + C / alpha
            for i in range(len(events) - 1):
                assert events[i + 1] <= qstar * events[i] + C / 3 + 1e-9, (X, events)
                kq_ok += 1
            for K in range(1, len(rets)):
                RK = sum(resets[:K]) if K <= len(resets) else None
                if RK is None:
                    break
                if K > events[0] and B > 0 and K / B > 0:
                    lhs = RK
                    rhs = math.log(K / B, qstar) - 1 if K > B else -1
                    assert lhs >= rhs - 1e-9, (X, K, RK, rhs)
                    floor_ok += 1
    print(f"[R7] value cap (exact, ratio {ratio}) held at {cap_checked} anchors on {len(sources)} literal chains")
    print(f"[R8] CORROBORATION: K_(i+1) <= q* K_i + C/3 on {kq_ok} event pairs ({streams2} streams >= 2 events); floor R_K >= log_q*(K/B) - 1 at {floor_ok} return indices")
    out.update(cap_checked=cap_checked, streams2=streams2, kq_ok=kq_ok, floor_ok=floor_ok)

    # ---------------- R9: B=1 telescopes ----------------
    edge_ok = 0
    for X, t, h, a, t_plus in b1_edges:
        assert 2 ** (3 * h + 2) * t_plus == 3 ** (2 * h + 1) * t + 2 ** (3 * h)
        edge_ok += 1
    # composed telescope on literal B=1 streaks harvested from chains
    composed = 0
    for X, w, r, u in sources:
        if r != 1:
            continue
        # follow event-to-event transitions while r stays 1
        ts, hs = [], []
        cur = (X, w, r, u)
        for _ in range(64):
            _, _, rc, uc = cur
            if rc != 1:
                break
            tt = 1 + 3 * uc
            vv = v2(tt)
            if vv < 3 or vv % 3 != 0:
                break
            hh = vv // 3
            ts.append(tt)
            hs.append(hh)
            aa = tt >> vv
            wp = 3 ** (2 * hh - 1) * aa
            ep = v2(3 * wp - 1)
            if ep < 2 or ep % 2 != 0:
                break
            Xp = 16 * wp - 5
            sp = is_event_source(Xp)
            if sp is None:
                break
            cur = (Xp,) + sp
        # need the terminal t too (one past the last transition)
        if len(ts) >= 2:
            n = len(ts) - 1
            H = [0]
            for hh in hs[:n]:
                H.append(H[-1] + hh)
            rhs = 3 ** (2 * H[n] + n) * ts[0]
            for j in range(n):
                rhs += 3 ** ((2 * H[n] + n) - (2 * H[j + 1] + j + 1)) * 2 ** (3 * H[j + 1] + 2 * j)
            assert ts[n] * 2 ** (3 * H[n] + 2 * n) == rhs, (X, n)
            composed += 1
    print(f"[R9] B=1 per-edge identity 2^(3h+2)t+ = 3^(2h+1)t + 2^(3h): {edge_ok}; composed n-step telescopes verified: {composed}")
    out.update(b1_edges=edge_ok, b1_composed=composed)

    # ---------------- R10: Arm B sibling coordinate ----------------
    # gap-one domains, derived from oddness of the block output:
    #   d=2: (9x+5)/8 odd  <=> x = 11 (mod 16)   (the corner anchor class)
    #   d=3: (27x+19)/16 odd <=> x = 7 (mod 32)  (corner exit class)
    #   x = 3 (mod 16) has v2(x+1)=2 but gap >= 2: no gap-one block of
    #   either coordinate (sibling d=2 output even), corner exit.
    d2 = d3 = d2_exit = 0
    for x in range(3, args.sibling_limit, 2):
        z = x + 1
        if x % 16 == 11:
            assert v2(z) == 2
            zp = (9 * z + 4) // 8
            assert 8 * zp == 9 * z + 4 and (zp - 1) % 2 == 1
            assert zp - 1 == corner_step(x)
            Y = z + 4
            assert 8 * (zp + 4) == 9 * Y  # Y+ = 9Y/8 exactly
            d2 += 1
        elif x % 32 == 7:
            assert v2(z) == 3 and corner_step(x) is None
            zp = (27 * z + 8) // 16
            assert 16 * zp == 27 * z + 8 and (zp - 1) % 2 == 1
            if mut == "sibling_d3_weld":
                Y = z + 4
                if 8 * (zp + 4) != 9 * Y:
                    print(f"MUTATION RED: d=3 does not conjugate to 9Y/8 (x={x})")
                    return 1
            d3 += 1
        elif x % 16 == 3:
            assert v2(z) == 2 and corner_step(x) is None
            assert (9 * x + 5) % 8 == 0 and ((9 * x + 5) // 8) % 2 == 0
            d2_exit += 1
    if mut == "sibling_d3_weld":
        print("MUTATION FAILED TO FIRE")
        return 2
    assert corner_step(7) is None
    assert (27 * 8 + 8) // 16 == 14 and 14 - 1 == 13     # sibling d=3: 7 -> 13
    assert corner_step(11) == 13                          # corner d=2: 11 -> 13
    x = 56487
    assert v2(x + 1) == 3
    zp = (27 * (x + 1) + 8) // 16
    assert zp - 1 == 95323
    assert v2(95323 + 1) == 2 and corner_step(95323) == 107239
    print(f"[R10] sibling weld: d=2 gap-one edges exact (map == corner map + Y-conjugation) {d2}; d=3 gap-one edges {d3} (all corner-exit); v2=2 gap>=2 class (no gap-one block, corner-exit) {d2_exit}; probe rows 7->13 / 11->13 / 56487->95323->107239 confirmed")
    out.update(d2=d2, d3=d3, d2_exit=d2_exit)

    # ---------------- R11: creature certificates ----------------
    rows = []
    for n in range(1, args.creature_n + 1):
        B = creature_block(n, drop_last=(mut == "creature_missing"))
        factors = {B[i:i + n] for i in range(len(B) - n + 1)}
        if len(factors) != 2 ** n:
            if mut == "creature_missing":
                print(f"MUTATION RED: creature block missing a word at n={n} ({len(factors)} != {2**n})")
                return 1
            print(f"FAIL creature n={n}")
            return 2
        Qn = sum(m * 2 ** (m - 1) for m in range(1, n + 1))
        assert Qn == sum(creature_block(m).count("1") for m in range(1, n + 1))
        expanded = B.replace("1", "X").replace("0", "2").replace("X", "21")
        efac = {expanded[i:i + 2 * n] for i in range(len(expanded) - 2 * n + 1)}
        assert len(efac) >= 2 ** n, (n, len(efac))
        En = n * n * (Qn + 1)
        assert Fraction(Qn, En) <= Fraction(1, n * n)
        rows.append((n, 2 ** n, Qn, len(efac), En))
    print(f"[R11] creature certificates (n, factor count = 2^n, Q_n, expanded 2n-factors, E_n): {rows}")
    out["creature"] = rows

    if mut is not None:
        print("MUTATION FAILED TO FIRE")
        return 2

    if args.output:
        with open(args.output, "w") as f:
            json.dump(out, f, indent=1, default=str)
    print("RESOLVE EVENT SYSTEM PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
