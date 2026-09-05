# 138.2 CONVERGE new-work evidence: the L647 bank discharged on the family.
"""Evidence for THEOREM D (CONVERGE): on any unit-gap block word with every
depth d_j >= 2, L647's storage identity A1 and pinch B1 hold unconditionally,
so the anchor-coordinate identification (I.8) needs no L647 import.

Checked here, exactly:

  (D1)  S_{N_j} = sum_{k<N_j, w_k=1} 2^k 3^{-(O_k+1)}  lies in (0,5).
  (D2)  R_{N_j} is odd and R_{N_j} <= 2^{N_j} - 5   (j >= 1).
  (D3)  hence  R_{N_j} + S_{N_j} < 2^{N_j},  i.e. y_{N_j} <= 3^{D_j}:
        A1 holds -- rep_{3^{D_j}}(c_j 2^{-N_j}) == y_{N_j} -- verified
        against a direct least-positive-residue computation.
  (D4)  Phi_j = R_{N_j} + S_{N_j} exactly, and Phi_j is strictly increasing.
  (D5)  B1 on the family: a positive realizer n bounds Phi_j <= n + 5.
  (D6)  v2(nu+1) = d_0 and v2(nu+3) = 1 -- the two exclusions of (D2).

Depths beyond {2,3} and unbounded depths are included, to test the stated
scope (unit gaps, all d_j >= 2) rather than only the L528 corner family.
"""

from fractions import Fraction

STAMP = "138.2"


def blocks_of(depths):
    out, N, D = [], 0, 0
    for j, d in enumerate(depths):
        out.append({"j": j, "d": d, "N": N, "D": D, "p": N + d, "Dn": D + d})
        N += d + 1
        D += d
    return out


def word_of(blocks):
    w = []
    for b in blocks:
        w += [1] * b["d"] + [0]
    return w


def cylinder_states(word):
    """Exact (R_t, y_t, O_t, C_t) by the L601 definitions, no shortcuts."""
    R = y = O = C = 0
    states = [(R, y, O, C)]
    for t, w in enumerate(word):
        b = (y + w) & 1
        num = 3**w * y + w + 3 ** (O + w) * b
        assert num % 2 == 0
        R += b << t
        y = num // 2
        C = 3**w * C + w * (1 << t)
        O += w
        states.append((R, y, O, C))
    return states


def S_real(word, upto):
    """S_N = sum_{k<N, w_k=1} 2^k / 3^{O_{k+1}}  as an exact rational."""
    s, O = Fraction(0), 0
    for k in range(upto):
        if word[k]:
            O += 1
            s += Fraction(1 << k, 3**O)
    return s


def v2(n):
    return (n & -n).bit_length() - 1


def check_family(depths, label):
    blocks = blocks_of(depths)
    word = word_of(blocks)
    states = cylinder_states(word)
    Ntot = len(word)

    # (D6) the two exclusions, read off the exact 2-adic seed truncation.
    R_full = states[Ntot][0]
    d0 = depths[0]
    assert v2((R_full + 1) % (1 << Ntot)) == d0, (label, "v2(nu+1)")
    assert v2((R_full + 3) % (1 << Ntot)) == 1, (label, "v2(nu+3)")

    prev_phi = None
    for j in range(1, len(blocks)):
        b = blocks[j]
        N, D = b["N"], b["D"]
        R, y, O, C = states[N]
        assert O == D

        S = S_real(word, N)
        assert 0 < S < 5, (label, j, "D1", S)                       # (D1)
        assert R & 1 and R <= (1 << N) - 5, (label, j, "D2")        # (D2)
        assert R + S < (1 << N), (label, j, "D3 pinch")             # (D3)

        # A1 itself: y_{N_j} IS the least positive residue mod 3^{D_j}.
        rep = (C * pow(pow(2, N, 3**D), -1, 3**D)) % 3**D
        rep = rep if rep else 3**D
        assert y == rep, (label, j, "A1 rep identity")
        assert 1 <= y <= 3**D, (label, j, "A1 range")

        phi = Fraction(y) * Fraction(1 << N, 3**D)
        assert phi == R + S, (label, j, "D4 Phi identity")          # (D4)
        if prev_phi is not None:
            assert phi > prev_phi, (label, j, "D4 strict increase")
        prev_phi = phi
    return blocks, states, prev_phi


def main():
    print(STAMP)

    # 1. The L528 corner family: every 10-block code over depths {2,3}.
    worst = Fraction(0)
    for mask in range(1 << 10):
        depths = [2 + ((mask >> j) & 1) for j in range(10)]
        _, _, phi = check_family(depths, f"mask{mask}")
        worst = max(worst, phi)
    print(f"(A) all 1024 ten-block codes over d in {{2,3}}: A1+B1 hold; "
          f"max Phi seen = {float(worst):.4f} (bound 2^N, S<5)")

    # 2. Wider scope: unit gaps with unbounded and mixed depths >= 2.
    families = {
        "d=2 constant (the (110)^inf profile)": [2] * 40,
        "d=3 constant": [3] * 30,
        "d = 2 + (j mod 7)": [2 + (j % 7) for j in range(25)],
        "d growing 2,3,4,...,21": list(range(2, 22)),
        "d = 2 except spikes at powers of two": [
            2 + (10 if (j >= 1 and (j & (j - 1)) == 0) else 0) for j in range(24)
        ],
    }
    for label, depths in families.items():
        _, _, phi = check_family(depths, label)
        print(f"(B) {label}: A1+B1 hold, {len(depths)} blocks, Phi_max={float(phi):.4f}")

    # 3. The scope boundary: d_j = 1 allowed -> S is NOT bounded by 5.
    depths = [1] * 40
    blocks = blocks_of(depths)
    word = word_of(blocks)
    S = S_real(word, blocks[-1]["N"])
    print(f"(C) scope boundary, all d_j=1 (unit depth): S_N = {float(S):.4f} "
          f">= 5 is {S >= 5} -- the d>=2 hypothesis is load-bearing, as stated")

    # 4. B1 on actual positive realizers: Phi_j <= n+5 along a real orbit.
    #    Two independent sources of realizers, because confinement for many
    #    consecutive blocks is rare under a naive scan (P(d>=2) ~ 1/4 per hop,
    #    so a 6-block run costs ~4^-6 of the odd seeds -- an unwidened scan
    #    returns an empty sample, not a passing one).
    #  (i) scan: every odd n below 300000 whose orbit confines for >=4 blocks.
    tested = longest = 0
    for n in range(3, 300000, 2):
        x, depths = n, []
        for _ in range(14):
            d = v2(x + 1)
            if d < 2:
                break
            depths.append(d)
            for _ in range(d + 1):
                x = (3 * x + 1) // 2 if x & 1 else x // 2
        if len(depths) < 4:
            continue
        longest = max(longest, len(depths))
        word = word_of(blocks_of(depths))
        states = cylinder_states(word)
        for j, b in enumerate(blocks_of(depths)):
            if j == 0:
                continue
            phi = states[b["N"]][0] + S_real(word, b["N"])
            assert phi <= n + 5, (n, j, float(phi))
        tested += 1
    print(f"(D.i) B1 on {tested} scanned positive orbits (>=4 confined blocks, "
          f"longest {longest}): Phi_j <= n+5 held everywhere")

    #  (ii) constructed: R_{N_J} is itself a positive integer realizing the
    #       first J blocks of ANY prescribed profile -- an exact realizer for
    #       deep profiles the scan cannot reach.
    built = 0
    for mask in range(1 << 8):
        depths = [2 + ((mask >> j) & 1) for j in range(8)]
        blocks = blocks_of(depths)
        word = word_of(blocks)
        states = cylinder_states(word)
        n = states[len(word)][0]
        x = n
        for b in blocks:                       # the orbit really follows it
            assert v2(x + 1) == b["d"], (mask, b["j"])
            for _ in range(b["d"] + 1):
                x = (3 * x + 1) // 2 if x & 1 else x // 2
        for b in blocks[1:]:
            phi = states[b["N"]][0] + S_real(word, b["N"])
            assert phi <= n + 5, (mask, b["j"], float(phi))
        built += 1
    print(f"(D.ii) B1 on {built} constructed 8-block positive realizers "
          f"(least cylinder representatives): Phi_j <= n+5 held everywhere")

    print("L647 DISCHARGE CHECK PASS")


if __name__ == "__main__":
    main()
