#!/usr/bin/env python3
"""Independent verification for the W-star complexity lemma and the kill.

Independent implementation (shares no code with the sibling driver): W-star
is rebuilt from its stated greedy rule; every PASS/FAIL is an
exact integer comparison; floats appear only in NOTE lines.

Checks, in order:
  1. W-star rebuild: head/tail (D_i, m_i), 488 blocks in 30,000 letters.
  2. Cross-implementation pin: factor counts on the 30k prefix must equal
     the sibling driver's table {8:17, 16:33, 32:119, 64:564, 128:1445, 256:2858}.
  3. Stretch structure: D_i = ceil(log2(i+2)) + 20 constant on
     [2^{e-1}-1, 2^e-2] (e = D-20); D nondecreasing with steps in {0,1}.
  4. q_d = floor(c_d/gamma) by exact power comparison
     (2^{3q+d+1} <= 3^{d+q} < 2^{3q+d+4} shifted), and m_i in {q_d, q_d+1},
     m_i >= 7, for every block.
  5. Boundary band: 3^O >= 2^N and 3^{O+1} < 2^{N+3} at every block boundary.
  6. P_k >= 1 (3^{O_k} >= 2^k) at every one of the first 60,000 positions.
  7. Envelope with the repaired constant: 3^{5 O_k} <= 2^{70+5k} (k+2)^3
     (i.e. P_k <= 2^14 (k+2)^{3/5}) at every block-peak position, all blocks.
  8. Anchor scores strictly decreasing (3 D_{i+1} - 2 k_{i+1} < 3 D_i - 2 k_i).
  9. Rotation-coding cylinder bound, empirically: within each constant-D
     stretch, the number of distinct m-words of length L is <= 2L.
 10. Factor counts on the long prefix: p(K) nondecreasing in K and
     p(K) <= 13 K^2 + 130 K + 10 for K in the grid (the lemma's bound).
 11. Exclusion arithmetic: for M in {1, 2^20, 2^100, 2^1000}, with
     K = 130 + 2 ceil(log2(M+1)) and n = 13K^2 + 130K + 10, the exact
     comparison 2^70 (n+2)^3 (3M+n)^5 < 243 * 2^{5K} holds
     (i.e. Phi_M(p(K)) < 2^K + 2 for the envelope
     Phi_M(n) = 2^14 (n+2)^{3/5} (M + n/3) + 1).

Usage: complexity_lemma_check.py OUTPUT.json [--letters 250000]
"""

import json
import sys

CHECKS = []


def check(name, ok, detail=""):
    CHECKS.append({"name": name, "ok": bool(ok), "detail": detail})
    print(("PASS " if ok else "FAIL ") + name + (f" -- {detail}" if detail else ""))
    return ok


def note(msg):
    print("NOTE " + msg)


def ceil_log2(n):
    # smallest e with 2^e >= n, n >= 1
    e = 0
    while (1 << e) < n:
        e += 1
    return e


def build_wstar(min_letters):
    """Build W-star per the stated rule until the word has >= min_letters.

    block i = 1^{D_i} 0 (100)^{m_i};  D_i = ceil(log2(i+2)) + 20;
    m_i = largest m >= 0 with 3^{O + D_i + m} >= 2^{N + D_i + 1 + 3m}.
    Returns (letters as bytes of 0/1, list of (D_i, m_i), block start positions).
    """
    word = bytearray()
    blocks = []
    starts = []
    pow3_O = 1  # 3^O for current prefix
    N = 0
    i = 0
    while len(word) < min_letters:
        D = ceil_log2(i + 2) + 20
        # find largest m >= 0 with 3^{O+D+m} >= 2^{N+D+1+3m}
        lhs = pow3_O * (3 ** D)          # 3^{O+D+m} at m=0
        rhs = (1 << (N + D + 1))         # 2^{N+D+1+3m} at m=0
        if lhs < rhs:
            raise AssertionError(f"block {i}: no m >= 0 admissible")
        m = 0
        while True:
            lhs3 = lhs * 3
            rhs3 = rhs << 3
            if lhs3 >= rhs3:
                m += 1
                lhs, rhs = lhs3, rhs3
            else:
                break
        starts.append(N)
        blocks.append((D, m))
        word.extend(b"\x01" * D)
        word.append(0)
        word.extend(b"\x01\x00\x00" * m)
        pow3_O = pow3_O * (3 ** (D + m))
        N += D + 1 + 3 * m
        i += 1
    return bytes(word), blocks, starts


def factor_counts(word, ks, limit):
    """Distinct length-K factors w[t:t+K], t+K <= limit."""
    out = {}
    for K in ks:
        seen = set()
        for t in range(0, limit - K + 1):
            seen.add(word[t : t + K])
        out[K] = len(seen)
    return out


def main():
    out_path = sys.argv[1]
    letters = 250_000
    if "--letters" in sys.argv:
        letters = int(sys.argv[sys.argv.index("--letters") + 1])

    word, blocks, starts = build_wstar(letters + 600)
    note(f"built {len(blocks)} blocks, {len(word)} letters")

    # -- 1. head/tail and block count in 30k --
    head = blocks[:6]
    check(
        "W-star head (D,m) = [(21,7),(22,9),(22,8),(23,9),(23,9),(23,9)]",
        head == [(21, 7), (22, 9), (22, 8), (23, 9), (23, 9), (23, 9)],
        f"head={head}",
    )
    n30 = sum(1 for s in starts if s < 30_000)
    check("488 super-blocks start in the first 30,000 letters", n30 == 488, f"n={n30}")
    check(
        "block 488 (the 30k tail) carries (D,m) = (29,11)",
        blocks[487] == (29, 11),
        f"blocks[487]={blocks[487]}",
    )

    # -- 2. cross-implementation pin: 30k factor table --
    conv = {8: 17, 16: 33, 32: 119, 64: 564, 128: 1445, 256: 2858}
    mine30 = factor_counts(word, sorted(conv), 30_000)
    check(
        "30k-prefix factor counts equal CONVERGE's table",
        mine30 == conv,
        f"mine={mine30}",
    )

    # -- 3. stretch structure --
    ok = True
    for i, (D, _) in enumerate(blocks):
        e = D - 20
        if not ((1 << (e - 1)) - 1 <= i <= (1 << e) - 2):
            ok = False
            break
    for i in range(len(blocks) - 1):
        if blocks[i + 1][0] - blocks[i][0] not in (0, 1):
            ok = False
            break
    check("stretch structure: D_i = ceil(log2(i+2))+20, steps in {0,1}", ok)

    # -- 4. q_d exact and m_i in {q_d, q_d+1}, m_i >= 7 --
    def q_of_d(d):
        # q = floor((d*log2(3) - d - 1) / (3 - log2 3)):
        # q*gamma <= c_d  <=>  2^{3q+d+1} <= 3^{d+q}
        q = 0
        while (1 << (3 * (q + 1) + d + 1)) <= 3 ** (d + q + 1):
            q += 1
        # verify both sides exactly
        assert (1 << (3 * q + d + 1)) <= 3 ** (d + q)
        assert 3 ** (d + q + 1) < (1 << (3 * q + d + 4))
        return q

    qs = {}
    ok = True
    bad = ""
    for i, (D, m) in enumerate(blocks):
        if D not in qs:
            qs[D] = q_of_d(D)
        q = qs[D]
        if not (m in (q, q + 1) and m >= 7):
            ok = False
            bad = f"block {i}: D={D} m={m} q_d={q}"
            break
    check("m_i in {q_d, q_d+1} and m_i >= 7 at every block", ok, bad or f"q_d table {qs}")

    # -- 5. boundary band at every block boundary --
    ok = True
    ones = 0
    bidx = set(starts[1:])  # boundaries after block 0
    O_at = {}
    for k, c in enumerate(word):
        if k in bidx:
            O_at[k] = ones
        ones += c
    for k, O in O_at.items():
        if not (3 ** O >= (1 << k) and 3 ** (O + 1) < (1 << (k + 3))):
            ok = False
            break
    check(
        "boundary band: 3^O >= 2^N and 3^{O+1} < 2^{N+3} at every boundary",
        ok,
        f"{len(O_at)} boundaries",
    )

    # -- 6. P_k >= 1 on the first 60,000 positions --
    ok = True
    A = 1
    lim6 = min(60_000, len(word))
    for k in range(lim6):
        if A < (1 << k):
            ok = False
            break
        A = A * 3 if word[k] else A
    check("P_k >= 1 (3^{O_k} >= 2^k) at every position k < 60000", ok)

    # -- 7. envelope at every block peak, resolve constant 2^14 --
    ok = True
    O = 0
    worst = None
    for (D, m), s in zip(blocks, starts):
        kpk = s + D  # peak position: after the run
        Opk = O + D
        lhs = 3 ** (5 * Opk)
        rhs = (1 << (70 + 5 * kpk)) * (kpk + 2) ** 3
        if lhs > rhs:
            ok = False
            worst = (s, D, m)
            break
        O = Opk + m
    check(
        "peak envelope: 3^{5 O} <= 2^{70+5k} (k+2)^3 at every block peak "
        "(P_k <= 2^14 (k+2)^{3/5})",
        ok,
        f"{len(blocks)} peaks" if ok else f"fails at {worst}",
    )

    # -- 8. anchor scores strictly decreasing --
    ok = True
    for i in range(len(blocks) - 1):
        Ai = 3 * blocks[i][0] - 2 * starts[i]
        Aj = 3 * blocks[i + 1][0] - 2 * starts[i + 1]
        if not Aj < Ai:
            ok = False
            break
    check("anchor scores 3D_i - 2k_i strictly decreasing along blocks", ok)

    # -- 9. rotation-coding cylinder bound within stretches --
    by_d = {}
    for i, (D, m) in enumerate(blocks):
        by_d.setdefault(D, []).append(m)
    ok = True
    detail = []
    for d, ms in sorted(by_d.items()):
        for L in (2, 4, 8):
            if len(ms) >= L + 4:
                words = {tuple(ms[j : j + L]) for j in range(len(ms) - L + 1)}
                detail.append(f"d={d} L={L}: {len(words)}<=2L={2*L}")
                if len(words) > 2 * L:
                    ok = False
    check("cylinder bound: distinct m-words of length L within a stretch <= 2L", ok,
          "; ".join(detail[-6:]))

    # -- 10. factor counts on the long prefix vs the lemma's bound --
    ks = [8, 16, 32, 64, 128, 256, 512]
    limit = min(letters, len(word))
    counts = factor_counts(word, ks, limit)
    note(f"factor counts on {limit}-letter prefix: {counts}")
    ok_mono = all(counts[ks[j]] <= counts[ks[j + 1]] for j in range(len(ks) - 1))
    check("p(K) nondecreasing on the grid", ok_mono)
    ok_bound = all(counts[K] <= 13 * K * K + 130 * K + 10 for K in ks)
    check("p(K) <= 13K^2 + 130K + 10 on the grid (lemma bound, measured side)", ok_bound,
          f"ratios {[round(counts[K]/(13*K*K+130*K+10), 4) for K in ks]}")

    # -- 11. exclusion arithmetic --
    ok = True
    rows = []
    for M in (1, 1 << 20, 1 << 100, 1 << 1000):
        b = ceil_log2(M + 1 + 1) if M + 1 > 1 else 1  # ceil(log2(M+1))
        # exact ceil(log2(M+1)):
        b = 0
        while (1 << b) < M + 1:
            b += 1
        K = 130 + 2 * b
        n = 13 * K * K + 130 * K + 10
        lhs = (1 << 70) * (n + 2) ** 3 * (3 * M + n) ** 5
        rhs = 243 * (1 << (5 * K))
        rows.append((M.bit_length(), K, lhs < rhs))
        if not lhs < rhs:
            ok = False
    check(
        "exclusion: 2^70 (n+2)^3 (3M+n)^5 < 243*2^{5K} at K=130+2ceil(log2(M+1)), "
        "n=13K^2+130K+10",
        ok,
        f"rows (bitlen(M),K,ok): {rows}",
    )

    failures = sum(1 for c in CHECKS if not c["ok"])
    with open(out_path, "w") as fh:
        json.dump(
            {
                "letters": limit,
                "blocks": len(blocks),
                "factor_counts_30k": mine30,
                "factor_counts_long": counts,
                "q_d": qs,
                "checks": CHECKS,
                "failures": failures,
            },
            fh,
            indent=1,
        )
    print(f"\nchecks={len(CHECKS)} failures={failures}")
    sys.exit(0 if failures == 0 else 1)


if __name__ == "__main__":
    main()
