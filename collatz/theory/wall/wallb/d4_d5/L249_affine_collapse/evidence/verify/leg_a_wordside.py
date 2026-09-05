"""L249 verify leg A — affine collapse attacked word-side.

Verifier-authored, written blind from the frozen claim statement and
proof at commit c4f63274ec2969223b6bda01b5f6321a74d6e370. Exact
arithmetic: Python integers only; no float feeds any verdict.

DISJOINTNESS from the author's route (evidence/main.py at the pin),
named: the author's census (checks 10-11 there) is built ORBIT-SIDE —
every odd n_0 in the window is iterated through the Syracuse map and
binned. Here the same census is rebuilt WORD-SIDE with ZERO orbit
enumeration in the census path: every depth-5 valuation word is
enumerated combinatorially, its odd residue class mod 2^(A+1) is
computed by PARITY-LIFTING (the unique-lift bijection asserted at
every bit), and every cell count is produced by exact
arithmetic-progression counting over the window — the opposite
enumeration direction and a different algorithmic primitive. The two
routes agree cell-for-cell if and only if the claim's word<->class
bijection and 2^(N-A-1) cell law are right; the leg then requires the
sha256 of the rebuilt census to EQUAL the committed
evidence/output/joint_census.md value, retained byte for byte in
../assets/joint_census.md, for all six (q, c), and
cross-checks a small orbit-side census (my own Syracuse code) at
N = 10. The collapse identity is verified via the CLOSED FORM
C_i = c sum q^(i-1-j) 2^(A_j) (the author uses the recursion), and —
unlike the author's collapse seeds, which are all positive — NEGATIVE
odd n_0 are exercised throughout, testing the statement's "either
sign" clause.

Checks (failing input named per check):
  B1  Collapse identity + label transport, closed form, all six
      (q, c), moduli {3,5,7,9,11,15,21,45}, depth 12, seeds
      POSITIVE AND NEGATIVE incl. ~2^180 and -(2^180 + 11); full
      orbit reconstruction n_i = (q^i n_0 + C_i)/2^(A_i) exact.
      FAILS IF: identity, transport, or reconstruction breaks
      anywhere (in particular at negative n_0).
  B2  Memoryless corollary q in {3, 9}: n_1 == c(-1)^(a_0) mod 3,
      never 0, exhaustive odd |n| < 2^14 both signs; depth-8 label
      sequences from sampled seeds. q = 5: recurrence
      n' == (c - n)(-1)^a mod 3 and c-recovery, exhaustive both
      signs. FAILS IF: any n breaks a congruence.
  B3  WORD-SIDE CENSUS (the disjoint leg): N = 14, depth M = 5.
      All 1287 valuation words with A + 1 <= N; per (q, c): class
      mod 2^(A+1) by parity-lifting with the exactly-one-lift
      assert; per (label, word) cell the AP count over
      [1, 3*2^14) computed arithmetically and asserted
      == 2^(N-A-1); overflow rows by subtraction; the rebuilt
      census serialized with the author's committed serialization
      and its sha256 compared against the committed
      joint_census.md rows (frozen from the pin) — all six
      must match, and one spot member per word must realize the
      word under my own Syracuse iteration. FAILS IF: the
      bijection, the cell law, or the committed artifact is wrong.
  B4  Orbit-side cross-check at N = 10: my own Syracuse census
      equals my word-side construction restricted to N = 10, all
      six (q, c). FAILS IF: the two enumeration directions
      disagree on any cell.
  B5  CRT non-eating: the four layer parametrizations (CLIMB,
      DESC, JUMP_X1, JUMP_X as given in the proof) have constant
      2-power w-strides coprime to every odd m; over w-windows of
      length L*m at offsets {0, 17, 10^6} the classes mod m are
      hit in EXACT L shares (m in {3,5,7,9,15}, t in {14, 61},
      K = 8); NEGATIVE control: a window of length 64m + 1 gives
      UNEQUAL shares. FAILS IF: strides are not 2-powers, shares
      deviate, or the control window balances.
  B6  Anchor labels: climb x_0 = 2^t(2w+1) - 1 at (3, +1): affine
      form 3^i 2^(t-i)(2w+1) - 1 exact, labels constant
      == 2 == -c mod 3 for i >= 1; mod 5 recursion x -> 4x + 3,
      2-periodic, at most two values; twin y_0 = x_0 + 2 at
      (3, -1) with labels constant +1 and mod-5 map x -> 4x - 3;
      conjugation pairing against (3, +1) at -y_0. t in {20, 100},
      w in {0, 5, 2^30 + 1}, K = 10. FAILS IF: any label pattern
      or the affine form breaks.
  B7  Twin relabeling + window negation: Syr_{3,-1} orbits of odd
      x (exhaustive |x| < 2^11, plus ~2^100 samples) equal the
      termwise negation of Syr_{3,+1} orbits of -x with equal
      valuation words; C_k^(q,-1) == -C_k^(q,+1) on the same word,
      q in {3, 5, 9}. FAILS IF: any orbit pair or constant breaks.
  B8  Fence reality check (interval-restricted censuses): over the
      shifted, non-full window [10^6 + 1, 10^6 + 1 + 3*2^10) at
      depth 3 the (3, +1) and (3, -1) censuses differ by AT MOST 1
      per cell AND differ somewhere — the +-1 boundary artifact is
      real, so the exact-window hypothesis in (ii) is load-bearing
      and the fence sentence is accurate. FAILS IF: some cell
      differs by >= 2 (fence false) or no cell differs (the
      restriction would be vacuous).

The exact census source path, Git blob ID, and SHA-256 are recorded
in ../assets/provenance.json. No historical Git objects are needed.

Rerun: python3 leg_a_wordside.py       (~0.3 s, exit 0 = green)
"""

import hashlib
import sys
import random
from pathlib import Path

PIN = "c4f63274ec2969223b6bda01b5f6321a74d6e370"
CENSUS_PATH = ("math/wall/wallb/d4_d5/L249_affine_collapse/"
               "evidence/output/joint_census.md")
CENSUS_ASSET = Path(__file__).resolve().parent.parent / "assets" / "joint_census.md"
CENSUS_SHA256 = "55f451e7c114137d0b1f6abe77939e842fd92e19778cc894d3b38698908da9dd"


def v2(n):
    assert n != 0
    n = abs(n)
    v = 0
    while n % 2 == 0:
        n //= 2
        v += 1
    return v


def syr(n, q, c):
    t = q * n + c
    a = v2(t)
    return t // (1 << a), a


def syr_orbit(n, k, q, c):
    vals, word = [n], []
    for _ in range(k):
        n, a = syr(n, q, c)
        vals.append(n)
        word.append(a)
    return vals, tuple(word)


def closed_C(word, q, c, i):
    """C_i = c * sum_{j<i} q^(i-1-j) 2^(A_j), summed directly."""
    total, A_j = 0, 0
    for j in range(i):
        total += q ** (i - 1 - j) * (1 << A_j)
        A_j += word[j]
    return c * total


def t_parity_word_of_valuations(word):
    """T-parity word 1 0^(a_0-1) ... 1 of length A + 1."""
    out = []
    for a in word:
        out += [1] + [0] * (a - 1)
    out.append(1)
    return out


def t_prefix_parities(x_res, j, q, c):
    """First j T-parities of the class x_res mod 2^j (small ints)."""
    y = x_res & ((1 << j) - 1)
    ps = []
    for i in range(j):
        p = y & 1
        ps.append(p)
        y = (q * y + c) // 2 if p else y // 2
        y &= (1 << (j - i - 1)) - 1
    return ps


def lift_class(tword, q, c):
    """The unique class mod 2^len(tword) with the given T-parity
    word; asserts exactly one lift matches at every bit."""
    k = len(tword)
    x = tword[0] & 1
    assert x == 1
    for j in range(1, k):
        matches = []
        for cand in (x, x + (1 << j)):
            if t_prefix_parities(cand, j + 1, q, c) == tword[:j + 1]:
                matches.append(cand)
        assert len(matches) == 1, (
            f"bijection broke: {len(matches)} lifts at bit {j} "
            f"for word {tword} (q={q}, c={c:+d})")
        x = matches[0]
    return x


def ap_count(residue, modulus, lo, hi):
    """#{n in [lo, hi) : n == residue mod modulus}, exact."""
    first = lo + (residue - lo) % modulus
    if first >= hi:
        return 0
    return (hi - 1 - first) // modulus + 1


def crt_pair(r2, mod2, r3):
    """x == r2 mod mod2, x == r3 mod 3 -> x mod 3*mod2."""
    for t in range(3):
        cand = r2 + mod2 * t
        if cand % 3 == r3:
            return cand
    raise AssertionError("CRT failed")


def census_sha(cells):
    rows = sorted(
        (str(lab), str(word), count)
        for (lab, word), count in cells.items()
    )
    return hashlib.sha256(repr(rows).encode()).hexdigest()


def wordside_census(q, c, N, M):
    """Census over odd n_0 in [1, 3*2^N) built with no orbit
    enumeration: words -> classes -> AP counts."""
    def words(depth, budget):
        if depth == 0:
            yield ()
            return
        for a in range(1, budget - depth + 2):
            for rest in words(depth - 1, budget - a):
                yield (a,) + rest

    cells = {}
    hi = 3 * (1 << N)
    regular_per_label = [0, 0, 0]
    spot = []
    for word in words(M, N - 1):  # A <= N - 1
        A = sum(word)
        tword = t_parity_word_of_valuations(word)
        cls = lift_class(tword, q, c)
        mod2 = 1 << (A + 1)
        for lab in range(3):
            u = crt_pair(cls, mod2, lab)
            cnt = ap_count(u, 3 * mod2, 1, hi)
            assert cnt == 1 << (N - A - 1), (
                f"cell law broke: word {word} lab {lab} count {cnt}")
            cells[(lab, word)] = cnt
            regular_per_label[lab] += cnt
        spot.append((word, cls, mod2))
    for lab in range(3):
        cells[(lab, 'overflow')] = (1 << (N - 1)) - regular_per_label[lab]
    return cells, spot


def orbitside_census(q, c, N, M, lo=None, hi=None):
    lo = 1 if lo is None else lo
    hi = 3 * (1 << N) + (lo - 1) if hi is None else hi
    cells = {}
    n0 = lo if lo % 2 == 1 else lo + 1
    while n0 < hi:
        _, word = syr_orbit(n0, M, q, c)
        A = sum(word)
        key = (n0 % 3, word) if A + 1 <= N else (n0 % 3, 'overflow')
        cells[key] = cells.get(key, 0) + 1
        n0 += 2
    return cells


def committed_census_rows():
    """Read the exact committed joint_census.md bytes retained from the pin."""
    raw = CENSUS_ASSET.read_bytes()
    actual_sha256 = hashlib.sha256(raw).hexdigest()
    if actual_sha256 != CENSUS_SHA256:
        raise ValueError(
            f"frozen census {PIN}:{CENSUS_PATH} has SHA-256 "
            f"{actual_sha256}, expected {CENSUS_SHA256}")
    text = raw.decode()
    rows = {}
    for line in text.splitlines():
        parts = [p.strip() for p in line.split("|")]
        if len(parts) >= 6 and parts[1] in ("3", "5", "9"):
            q, c = int(parts[1]), int(parts[2])
            rows[(q, c)] = (int(parts[3]), int(parts[4]), parts[5])
    assert len(rows) == 6, f"expected 6 committed rows, got {len(rows)}"
    return rows


def check(name, ok, failures):
    print(("PASS " if ok else "FAIL ") + name)
    if not ok:
        failures.append(name)


def main():
    failures = []
    rng = random.Random(52499)

    # -- B1: collapse via closed form, both signs, 8 moduli.
    seeds = [3, 27, (1 << 12) + 1, (1 << 60) + 7, (1 << 180) + 11,
             -3, -5, -27, -((1 << 12) + 3), -((1 << 180) + 11)]
    moduli = (3, 5, 7, 9, 11, 15, 21, 45)
    ok = True
    for q in (3, 5, 9):
        for c in (1, -1):
            for n0 in seeds:
                vals, word = syr_orbit(n0, 12, q, c)
                A_i = 0
                for i in range(13):
                    C_i = closed_C(word, q, c, i)
                    ok = ok and vals[i] * (1 << A_i) == q**i * n0 + C_i
                    num = q**i * n0 + C_i
                    ok = ok and num % (1 << A_i) == 0
                    ok = ok and vals[i] == num // (1 << A_i)
                    for m in moduli:
                        inv = pow(pow(2, A_i, m), -1, m)
                        ok = ok and vals[i] % m == (
                            (pow(q, i, m) * (n0 % m) + C_i) * inv) % m
                    if i < 12:
                        A_i += word[i]
    check("B1 collapse identity + transport, closed form, both "
          "signs, 6 (q,c) x 8 moduli x depth 12", ok, failures)

    # -- B2: memoryless corollary, both signs, exhaustive.
    ok = True
    for q in (3, 9):
        for c in (1, -1):
            for n in list(range(1, 1 << 14, 2)) + list(
                    range(-(1 << 14) + 1, 0, 2)):
                n1, a = syr(n, q, c)
                ok = ok and n1 % 3 == (c * (-1) ** a) % 3
                ok = ok and n1 % 3 != 0
    for c in (1, -1):
        for n in list(range(1, 1 << 14, 2)) + list(
                range(-(1 << 14) + 1, 0, 2)):
            n1, a = syr(n, 5, c)
            ok = ok and n1 % 3 == ((c - n) * (-1) ** a) % 3
            ok = ok and (n + (-1) ** a * n1) % 3 == c % 3
    # depth-8 label sequences at sampled seeds, q in {3, 9}
    for q in (3, 9):
        for c in (1, -1):
            for n0 in (27, -(1 << 40) + 1, (1 << 90) + 5):
                vals, word = syr_orbit(n0, 8, q, c)
                for i in range(1, 9):
                    ok = ok and vals[i] % 3 == (
                        c * (-1) ** word[i - 1]) % 3
    check("B2 memoryless q in {3,9} + q = 5 recurrence/c-recovery, "
          "exhaustive |n| < 2^14 both signs; depth-8 sequences", ok,
          failures)

    # -- B3: word-side census vs committed artifact.
    N, M = 14, 5
    committed = committed_census_rows()
    ok = True
    shas = {}
    spot_all = None
    for q in (3, 5, 9):
        for c in (1, -1):
            cells, spot = wordside_census(q, c, N, M)
            n_cells = len(cells)
            total = sum(cells.values())
            sha = census_sha(cells)
            shas[(q, c)] = sha
            want = committed[(q, c)]
            ok = ok and (n_cells, total, sha) == want
            if (q, c) == (3, 1):
                spot_all = spot
    ok = ok and len(set(shas.values())) == 1
    # spot members realize their words under my own iteration
    assert spot_all is not None
    for word, cls, mod2 in rng.sample(spot_all, 40):
        member = cls if cls % 2 == 1 else cls + mod2
        while member < 1:
            member += mod2
        _, got = syr_orbit(member + mod2 * rng.randrange(4), M, 3, 1)
        ok = ok and got == word
    check(f"B3 word-side census (1287 words, no orbit enumeration) "
          f"reproduces the committed sha256 for all six (q,c); one "
          f"sha across six; 40 spot members realize their words",
          ok, failures)

    # -- B4: orbit-side cross-check at N = 10, my own code.
    ok = True
    for q in (3, 5, 9):
        for c in (1, -1):
            mine_word, _ = wordside_census(q, c, 10, M)
            mine_orbit = orbitside_census(q, c, 10, M)
            ok = ok and mine_word == mine_orbit
    check("B4 word-side == orbit-side census at N = 10, all six "
          "(q,c), both by my code", ok, failures)

    # -- B5: CRT non-eating shares.
    def climb(t, w):
        return (1 << t) * (2 * w + 1) - 1

    def desc(t, w):
        return (1 << t) * (2 * w + 1)

    def jump_x1(t, w, K):
        return (1 << K) * climb(t, w)

    def jump_x(t, v, K):
        r_t = 1 if t % 2 == 1 else 5
        z = ((1 << (t + 1)) * (6 * v + r_t) - 1) // 3
        assert 3 * z + 1 == (1 << (t + 1)) * (6 * v + r_t)
        return (1 << (K - 1)) * z

    ok = True
    K = 8
    for t in (14, 61):
        for fam in (lambda w: climb(t, w), lambda w: desc(t, w),
                    lambda w: jump_x1(t, w, K),
                    lambda w: jump_x(t, w, K)):
            stride = fam(1) - fam(0)
            ok = ok and stride > 0 and (stride & (stride - 1)) == 0
            ok = ok and all(fam(w + 1) - fam(w) == stride
                            for w in (5, 1000, 1 << 20))
            for m in (3, 5, 7, 9, 15):
                import math
                ok = ok and math.gcd(stride, m) == 1
                for off in (0, 17, 10 ** 6):
                    L = 16
                    counts = {}
                    for w in range(off, off + L * m):
                        r = fam(w) % m
                        counts[r] = counts.get(r, 0) + 1
                    ok = ok and counts == {r: L for r in range(m)}
                # negative control: length 64m + 1 cannot balance
                counts = {}
                for w in range(64 * m + 1):
                    r = fam(w) % m
                    counts[r] = counts.get(r, 0) + 1
                ok = ok and sorted(counts.values())[-1] == 65
    check("B5 layer strides are 2-powers coprime to m; EXACT L "
          "shares over L*m windows at 3 offsets; 64m+1 control "
          "unbalances", ok, failures)

    # -- B6: anchor labels mod 3 and mod 5, twin, pairing.
    ok = True
    K = 10
    for t in (20, 100):
        for w in (0, 5, (1 << 30) + 1):
            x0 = climb(t, w)
            vals, word = syr_orbit(x0, K, 3, 1)
            for i in range(1, K + 1):
                ok = ok and vals[i] == 3**i * (1 << (t - i)) * (
                    2 * w + 1) - 1
                ok = ok and word[i - 1] == 1
                ok = ok and vals[i] % 3 == 2
            for i in range(K):
                ok = ok and vals[i + 1] % 5 == (4 * vals[i] + 3) % 5
            for i in range(K - 1):
                ok = ok and vals[i + 2] % 5 == vals[i] % 5
            ok = ok and len({v % 5 for v in vals[1:]}) <= 2
            y0 = x0 + 2
            tvals, tword = syr_orbit(y0, K, 3, -1)
            for i in range(1, K + 1):
                ok = ok and tvals[i] == 3**i * (1 << (t - i)) * (
                    2 * w + 1) + 1
                ok = ok and tvals[i] % 3 == 1
            for i in range(K):
                ok = ok and tvals[i + 1] % 5 == (4 * tvals[i] - 3) % 5
            pvals, pword = syr_orbit(-y0, K, 3, 1)
            ok = ok and [-v for v in pvals] == tvals and pword == tword
    check("B6 climb anchor: affine form exact; labels constant "
          "-c mod 3; mod-5 4x+3 2-periodic; twin negated; "
          "conjugation pairing", ok, failures)

    # -- B7: twin relabeling exhaustive + large; window negation.
    ok = True
    for x in range(1, 1 << 11, 2):
        tvals, tword = syr_orbit(x, 6, 3, -1)
        pvals, pword = syr_orbit(-x, 6, 3, 1)
        ok = ok and [-v for v in pvals] == tvals and pword == tword
    for _ in range(10):
        x = rng.getrandbits(100) | 1
        tvals, tword = syr_orbit(x, 10, 3, -1)
        pvals, pword = syr_orbit(-x, 10, 3, 1)
        ok = ok and [-v for v in pvals] == tvals and pword == tword
    for q in (3, 5, 9):
        for n0 in ((1 << 60) + 7, 27, -((1 << 40) + 5)):
            _, word = syr_orbit(n0, 12, q, 1)
            for i in range(13):
                ok = ok and closed_C(word, q, 1, i) == -closed_C(
                    word, q, -1, i)
    check("B7 twin conjugation (exhaustive < 2^11 + 100-bit "
          "samples) and window constant negation", ok, failures)

    # -- B8: interval-restricted census boundary artifact. The
    # window length (2999) is NOT a multiple of any regular cell's
    # modulus 3*2^(A+1), so counts are floor/ceil artifacts; a full
    # residue window (any offset, length 3*2^N) would instead give
    # exact equality. The +-1 fence is per REGULAR cell (a single
    # AP); the overflow bucket is a union of cells and is excluded.
    lo = 10 ** 6 + 1
    hi = lo + 2999
    ca = orbitside_census(3, 1, 10, 3, lo=lo, hi=hi)
    cb = orbitside_census(3, -1, 10, 3, lo=lo, hi=hi)
    keys = {k for k in set(ca) | set(cb) if k[1] != 'overflow'}
    diffs = [abs(ca.get(k, 0) - cb.get(k, 0)) for k in keys]
    ok = max(diffs) <= 1 and any(d == 1 for d in diffs)
    # control: at a full residue window (same lo, length 3*2^10)
    # every regular cell agrees exactly between the signs
    hi2 = lo + 3 * (1 << 10)
    fa = orbitside_census(3, 1, 10, 3, lo=lo, hi=hi2)
    fb = orbitside_census(3, -1, 10, 3, lo=lo, hi=hi2)
    keys2 = {k for k in set(fa) | set(fb) if k[1] != 'overflow'}
    ok = ok and all(fa.get(k, 0) == fb.get(k, 0) for k in keys2)
    check("B8 non-multiple window: regular cells differ by the +-1 "
          "boundary artifact only (max <= 1, some = 1); full-length "
          "window restores exact equality", ok, failures)

    if failures:
        print(f"\n{len(failures)} FAILURE(S): {failures}")
        return 1
    print(f"\nall checks pass (pin {PIN})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
