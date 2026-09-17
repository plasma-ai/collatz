# 138.2 CONVERGE independent verifier.
"""Independent re-derivation of the confinement-digit-ledger claims.

Written from THEOREM.md's STATED RULES only; it shares no code with the
attack's driver.  Where the attack computes a number, this recomputes it by a
different route (brute-force cylinder search vs. closed formula; direct
2-adic series vs. raw-column carry normalization).
"""

from fractions import Fraction

STAMP = "138.2"


# --- ground truth: brute force, no formula ----------------------------------
def parity_word_of(n, steps):
    """Parity prefix of the shortcut orbit of n, computed by stepping."""
    w, x = [], n
    for _ in range(steps):
        w.append(x & 1)
        x = (3 * x + 1) // 2 if x & 1 else x // 2
    return w


def brute_force_residue(word):
    """Least n in [0,2^N) whose parity prefix is `word`, by exhaustive search."""
    N = len(word)
    for n in range(1 << N):
        if parity_word_of(n, N) == word:
            return n
    return None


# --- the claimed objects, transcribed from THEOREM.md -----------------------
def family(code, count):
    """(d_j, N_j, D_j, p_j) from THEOREM.md section 0, exclusive sums."""
    out, N, D = [], 0, 0
    for j in range(count):
        d = 2 + code(j)
        out.append({"j": j, "d": d, "N": N, "D": D, "p": N + d, "Dn": D + d})
        N += d + 1
        D += d
    return out


def word_of(blocks):
    w = []
    for b in blocks:
        w += [1] * b["d"] + [0]
    return w


def deposit_ledger(blocks, N):
    """(I.1): nu = -1 - sum_j 2^{p_j} 3^{-D_{j+1}}, truncated mod 2^N."""
    M = 1 << N
    s = sum((1 << b["p"]) * pow(3, -b["Dn"], M) for b in blocks if b["p"] < N)
    return (-1 - s) % M


def carry_bits(blocks, horizon):
    """(C.1)-(C.3): raw columns of A = 1 + sum 2^p 3^{-D_next}, normalized."""
    bits, kappa = [], 0
    for t in range(horizon):
        a = 1 if t == 0 else 0
        for b in blocks:
            if b["p"] <= t:
                r = t - b["p"]
                a += (pow(3, -b["Dn"], 1 << (r + 1)) >> r) & 1
        b_t = (a + kappa) & 1
        assert (a + kappa + b_t) % 2 == 0
        kappa = (a + kappa + b_t) // 2
        bits.append(b_t)
    return bits


def periodic_fixed_point(period_word):
    """Composed affine fixed point of a periodic parity word (L260 T1)."""
    C = O = 0
    for t, w in enumerate(period_word):
        C = 3**w * C + w * (1 << t)
        O += w
    return Fraction(C, (1 << len(period_word)) - 3**O)


CODES = {
    "zero": lambda j: 0,
    "periodic_010": lambda j: (0, 1, 0)[j % 3],
    "powers": lambda j: int(j >= 1 and (j & (j - 1)) == 0),
    "thue_morse": lambda j: j.bit_count() & 1,
}


def main():
    print(STAMP)
    n_ok = 0

    # (1) BRUTE FORCE vs the deposit ledger (I.1), all 16 four-block codes.
    for mask in range(1 << 4):
        blocks = family(lambda j: (mask >> j) & 1, 4)
        w = word_of(blocks)
        N = len(w)
        bf = brute_force_residue(w)
        led = deposit_ledger(blocks, N)
        assert bf is not None and bf == led, (mask, bf, led)
        n_ok += 1
    print(f"(1) brute-force cylinder == deposit ledger (I.1): 16/16 codes, N<=15  OK")

    # (2) BRUTE FORCE vs the raw-column carry criterion (C.1)-(C.3).
    for mask in range(1 << 4):
        blocks = family(lambda j: (mask >> j) & 1, 4)
        w = word_of(blocks)
        N = len(w)
        bits = carry_bits(blocks, N)
        val = sum(b << t for t, b in enumerate(bits))
        assert val == brute_force_residue(w), (mask, val)
        n_ok += 1
    print(f"(2) brute-force cylinder == carry-normalised bits (C.1)-(C.3): 16/16  OK")

    # (3) The all-zero code is the (110)^inf profile: nu must be -5 exactly.
    blocks = family(CODES["zero"], 100)
    hz = blocks[-1]["N"] + blocks[-1]["d"] + 1
    assert deposit_ledger(blocks, hz) == (1 << hz) - 5
    bits = carry_bits(blocks, hz)
    assert sum(b << t for t, b in enumerate(bits)) == (1 << hz) - 5
    zero_fail = [t for t in range(32, hz) if bits[t] == 1]
    print(f"(3) zero code: nu == -5 by both routes; b_t=1 count on [32,{hz}) = {len(zero_fail)}")

    # (4) The periodic 010 fixture's fixed point, recomputed independently.
    pb = family(CODES["periodic_010"], 3)
    pw = word_of(pb)
    fp = periodic_fixed_point(pw)
    ones, plen = sum(pw), len(pw)
    print(f"(4) periodic 010 fixture: word len {plen}, ones {ones}, "
          f"3^k={3**ones} > 2^p={2**plen}: {3**ones > 2**plen}; fixed point {fp}")

    # (5) The powers code: deposit-site output bits (the stated 66/62 split).
    pw_blocks = family(CODES["powers"], 128)
    hz = pw_blocks[-1]["N"] + pw_blocks[-1]["d"] + 1
    bits = carry_bits(pw_blocks, hz)
    assert sum(b << t for t, b in enumerate(bits)) == deposit_ledger(pw_blocks, hz)
    site = [bits[b["p"]] for b in pw_blocks]
    pf = [t for t in range(32, hz) if bits[t] == 1]
    print(f"(5) powers code: horizon {hz}; deposit-site bits zeros={site.count(0)} "
          f"ones={site.count(1)}; b_t=1 count on [32,{hz}) = {len(pf)}")

    # (6) Horn-A windows re-derived from the STATED RULE, not the artifact.
    lam_lt = Fraction(3, 5)  # lambda < 3/5 since 3^5 = 243 < 256 = 2^8
    assert 3**5 < 2**8
    rows = []
    for m in range(4, 13):
        j, r = (1 << m) + 1, (1 << m) - 1
        D = sum(2 + CODES["powers"](i) for i in range(j))       # direct sum
        assert D == 2 * j + (m + 1) == (1 << (m + 1)) + m + 3
        assert all(CODES["powers"](k) == 0 for k in range(j, j + r))
        assert 2 ** (3 * r - m + D) > 3**D                       # E(j,r) > m
        assert 3 * r - D * lam_lt > Fraction(9, 5) * (1 << m) - Fraction(3, 5) * m - Fraction(24, 5) - 1
        rows.append((m, j, r, D))
    print(f"(6) Horn-A windows re-derived from the rule: {rows}")

    # (7) Determinism (I.7) on an actual integer orbit of the powers prefix.
    blocks = family(CODES["powers"], 160)
    w = word_of(blocks)
    N = len(w)
    seed = deposit_ledger(blocks, N)
    x, hops = seed, 0
    for i, b in enumerate(blocks):
        z = x + 1
        assert (z & -z).bit_length() - 1 == b["d"], (i, "confinement depth")
        for exp in [1] * b["d"] + [0]:
            assert (x & 1) == exp, (i, "parity")
            x = (3 * x + 1) // 2 if x & 1 else x // 2
        if i + 1 < len(blocks):
            a = z >> b["d"]
            assert a & 1
            assert (lambda v: v - 1)((3**b["d"] * a + 1 & -(3**b["d"] * a + 1)).bit_length() - 1) == blocks[i + 1]["d"]
            hops += 1
    print(f"(7) actual integer realizer: {len(blocks)} anchors, {N} parity steps, "
          f"{hops} determinism hops, seed bits {seed.bit_length()}  OK")

    # (8) The strict block growth used for divergence of a positive realizer.
    for d in (2, 3):
        for z in range(1 << d, 1 << 14, 1 << (d + 1)):
            if (z & -z).bit_length() - 1 != d:
                continue
            zn = (3**d * z + (1 << d)) // (1 << (d + 1))
            assert (3**d * z + (1 << d)) % (1 << (d + 1)) == 0
            assert zn > z
    print("(8) block map (1.2) integral and strictly increasing for d=2,3  OK")

    print("INDEPENDENT CHECK PASS")


if __name__ == "__main__":
    main()
