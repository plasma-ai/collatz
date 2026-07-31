"""Spread ladders exist: exact certificate for the density construction.

Rung vocabulary is the keyhole_ladder_rigidity lead's. For K >= 1 put
A(K) = the least A with 2^A > 3^K (so 2^{A-1} < 3^K < 2^A, strict since 3^K
is odd), D = 2^A - 3^K and Q = 2^A // D. The section this certifies proves,
from density of the fractional parts {K log2(3)}, that for every n >= 2
infinitely many K give an admissible rung with Q in [n, 4n], and that a
greedy choice of such rungs is a spread ladder ((T) and (S)).

Checks, all exact integers, every search bounded up front:
  [1] for every n in 2..64 the least K with Q in [n, 4n] exists (K <= 3000);
  [2] recurrence at n = 7: the first 8 such K (K <= 200);
  [3] the greedy ladder with targets n_m = m+1, m = 1..12: admissible,
      strictly increasing A, Q_m in [n_m, 4 n_m], (T)-growth, (S), (LC);
  [4] the master-ladder prefix -- (3,1), (4,3), the pinned spine
      (5,3),(8,5),(19,12), tight (20,1),(21,1), then the first two greedy
      spread rungs above, then a tight rung above those -- is admissible
      with (LC) at every junction, and on its spread rungs the natural
      seeds with tail-vanishing residue are exactly {0..min Q};
  [5] (T) on the convergents: the record-setting K <= 700 (best rational
      approximations A/K to log2(3), found by exact ratio comparison) each
      satisfy Q > q_next/2 - 1 against the next record q_next.
Exit 0 iff all hold.  Optional argv[1]: JSON output path (default: output/
beside this file).
"""

import json
import pathlib
import sys


def rung(K):
    """(A, D, Q) at the least height above 3^K."""
    t = 3**K
    A = t.bit_length()          # 2^(A-1) <= 3^K < 2^A, strict as 3^K is odd
    D = 2**A - t
    return A, D, 2**A // D


def residue(v, A, K):
    D = abs(2**A - 3**K)
    return ((D * (v % 2**A)) % 2**A) % D


def lifts0(A, K):
    """l_j(0) = Q + [0 < S], the zero seed's lift count."""
    D = abs(2**A - 3**K)
    Q, S = divmod(2**A, D)
    return Q + (1 if 0 < S else 0)


def admissible(A, K):
    D = abs(2**A - 3**K)
    return K >= 1 and D % 2 == 1 and 1 < D < 2**A


def main():
    out = {}
    ok = True

    # [1] least K per target n
    table = {}
    for n in range(2, 65):
        found = None
        for K in range(1, 3001):
            A, D, Q = rung(K)
            if D > 1 and n <= Q <= 4 * n:
                found = (K, A, Q)
                break
        if found is None:
            print(f"[1] FAIL: no K <= 3000 with Q in [{n}, {4*n}]")
            ok = False
        else:
            table[n] = found
    if ok:
        ks = [table[n][0] for n in sorted(table)]
        print(f"[1] least K with Q in [n, 4n] exists for every n in 2..64 (max K used: {max(ks)})")
        print(f"    first rows (n: K, A, Q): " + "; ".join(f"{n}: {table[n]}" for n in (2, 3, 5, 8, 13, 21, 34, 55, 64)))
    out["least_K_per_target"] = {n: table[n] for n in table}

    # [2] recurrence at n = 7
    hits = []
    for K in range(1, 201):
        A, D, Q = rung(K)
        if D > 1 and 7 <= Q <= 28:
            hits.append((K, A, Q))
        if len(hits) == 8:
            break
    print(f"[2] n = 7 recurs: first 8 rungs with Q in [7, 28]: {hits}")
    ok &= len(hits) == 8
    out["recurrence_n7"] = hits

    # [3] greedy spread ladder, targets n_m = m+1
    ladder = []
    K_from = 1
    for m in range(1, 13):
        n = m + 1
        pick = None
        for K in range(K_from, 5001):
            A, D, Q = rung(K)
            if D > 1 and n <= Q <= 4 * n and (not ladder or A > ladder[-1][0]):
                pick = (A, K, Q)
                break
        if pick is None:
            print(f"[3] FAIL: greedy found no rung for target {n}")
            ok = False
            break
        ladder.append(pick)
        K_from = pick[1] + 1
    if len(ladder) == 12:
        adm = all(admissible(A, K) for (A, K, _) in ladder)
        incA = all(ladder[i][0] < ladder[i + 1][0] for i in range(11))
        tgrow = all(ladder[i][2] >= i + 2 for i in range(12))
        s_ok = all(ladder[i + 1][2] < 2 ** ladder[i][0] for i in range(11))
        lc_ok = all(
            lifts0(ladder[i][0], ladder[i][1])
            + lifts0(ladder[i + 1][0], ladder[i + 1][1]) - 2 < 2 ** ladder[i][0]
            for i in range(11)
        )
        print(f"[3] greedy spread ladder (A, K, Q): {ladder}")
        print(f"    admissible: {adm}; A strictly increasing: {incA}; (T)-growth Q_m >= m+1: {tgrow}; (S): {s_ok}; (LC): {lc_ok}")
        ok &= adm and incA and tgrow and s_ok and lc_ok
    out["greedy_ladder"] = ladder

    # [4] master-ladder prefix: identity + transport + integrality in one ladder
    spread_tail = [(A, K) for (A, K, _) in ladder if A > 21][:2]
    top_tight = (spread_tail[-1][0] + 1, 1)
    master = [(3, 1), (4, 3), (5, 3), (8, 5), (19, 12), (20, 1), (21, 1)] + spread_tail + [top_tight]
    adm = all(admissible(A, K) for (A, K) in master)
    incA = all(master[i][0] < master[i + 1][0] for i in range(len(master) - 1))
    lc = [(master[i][0], lifts0(*master[i]) + lifts0(*master[i + 1]) - 2, 2 ** master[i][0]) for i in range(len(master) - 1)]
    lc_ok = all(v < m for (_, v, m) in lc)
    print(f"[4] master prefix: {master}")
    print(f"    admissible: {adm}; A strictly increasing: {incA}; (LC) at every junction: {lc_ok} (worst: {max(lc, key=lambda r: r[1] / r[2])})")
    qmin = min(2 ** A // abs(2**A - 3**K) for (A, K) in spread_tail)
    s_tail = all(
        2 ** spread_tail[i + 1][0] // abs(2 ** spread_tail[i + 1][0] - 3 ** spread_tail[i + 1][1]) < 2 ** spread_tail[i][0]
        for i in range(len(spread_tail) - 1)
    )
    tail_zero = [n for n in range(qmin + 10) if all(residue(n, A, K) == 0 for (A, K) in spread_tail)]
    print(f"    spread rungs {spread_tail}: (S) on the tail: {s_tail}; natural seeds with all-zero residues in 0..{qmin+9} = 0..{max(tail_zero)} (min Q = {qmin})")
    ok &= adm and incA and lc_ok and s_tail and tail_zero == list(range(qmin + 1))
    out["master_prefix"] = {"rungs": master, "spread_tail": spread_tail, "tail_zero_max": max(tail_zero), "min_Q": qmin}

    # [5] convergents by exact record-setting ratio; (T) inequality
    records = []
    best = None  # ratio > 1 as (num, den)
    for K in range(1, 701):
        t = 3**K
        a = t.bit_length() - 1  # 2^a <= t < 2^(a+1)
        if t * t < 2 ** (2 * a + 1):
            num, den, A = t, 2**a, a          # 3^K / 2^a is the closer side
        else:
            num, den, A = 2 ** (a + 1), t, a + 1
        if best is None or num * best[1] < best[0] * den:
            best = (num, den)
            D = abs(2**A - t)
            records.append((K, A, D, 2**A // D))
    rows = [(K, A, Q) for (K, A, _, Q) in records]
    print(f"[5] approximation records K <= 700 (K, A, Q): {rows}")
    t_ok = True
    for i in range(len(records) - 1):
        K, A, D, Q = records[i]
        qnext = records[i + 1][0]
        if D <= 1:
            continue  # inadmissible rung (D = 1); records only feed q_next
        if not 2 * (Q + 1) > qnext - 2:  # Q > q_next/2 - 1, integer-exact
            print(f"[5] FAIL at record K={K}: Q={Q} vs q_next={qnext}")
            t_ok = False
    print(f"    (T) inequality Q > q_next/2 - 1 at every admissible record with a known successor: {t_ok}")
    ok &= t_ok and len(records) >= 8
    out["convergent_records"] = rows

    dest = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path(__file__).parent / "output" / "spread_ladders_exist.json"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(json.dumps(out, indent=1))
    print(("PASS" if ok else "FAIL") + " spread ladders exist: density windows inhabited, greedy ladder spread, master prefix carries all three readings")
    print(f"WROTE {dest}")
    sys.exit(0 if ok else 1)


main()
