"""RESOLVE 4.10 shared machinery — written from the dossier STATEMENTS alone.

No code here is copied from tmp/attack/ or tmp/converge/ drivers (none of
their .py files were read before this module and its drivers were written;
only the .md statements/proofs and record files were read).

Conventions (from DIGIT_EXTRACTION_LEMMA.md):
  word = (d, g) with d = (d_0, d_1, ...), g = (g_0, g_1, ...), all >= 1
  D_0 = H_0 = C_0 = 0
  D_{N+1} = D_N + d_N
  H_{N+1} = H_N + g_N + d_{N+1}
  C_{N+1} = 3^{d_N} C_N + 2^{H_N} (2^{g_N} - 1)

Anchor coordinates: x = 2^d m - 1, m odd, d = v_2(x+1); shortcut map
T(x) = (3x+1)/2 for odd x, x/2 for even x.  d_j = depth run, g_j = gap run.
"""

from fractions import Fraction


def v2(n: int) -> int:
    """2-adic valuation of a nonzero integer."""
    assert n != 0
    return (n & -n).bit_length() - 1


def inv_mod(a: int, m: int) -> int:
    return pow(a, -1, m)


def least_pos(a: int, m: int) -> int:
    """[a]_m: least positive residue, with 0 represented by m."""
    r = a % m
    return r if r != 0 else m


def word_states(d, g, n_max):
    """Yield (N, D_N, H_N, C_N) for N = 0..n_max.

    Needs d_0..d_{n_max} and g_0..g_{n_max - 1}.
    """
    D = H = C = 0
    yield 0, D, H, C
    for N in range(n_max):
        C = 3 ** d[N] * C + 2 ** H * (2 ** g[N] - 1)
        D = D + d[N]
        H = H + g[N] + d[N + 1]
        yield N + 1, D, H, C


def s2_mod(d, g, M: int) -> int:
    """S_2 mod 2^M by direct term summation of (1):
    S_2 = sum_k 2^{H_k} (2^{g_k} - 1) / 3^{D_{k+1}}  (2-adically).
    Sums every term with H_k < M; later terms vanish mod 2^M.
    Word must be long enough that H_k reaches M."""
    mod = 1 << M
    total = 0
    D = H = 0
    k = 0
    while H < M:
        Dk1 = D + d[k]
        total = (total + 2 ** H * (2 ** g[k] - 1) * inv_mod(3 ** Dk1, mod)) % mod
        D = Dk1
        H = H + g[k] + d[k + 1]
        k += 1
    return total


def shortcut_step(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def orbit_word(m0: int, d0: int, hops: int):
    """Extract (d, g, mantissas) for the true shortcut orbit of
    x_0 = 2^{d0} m0 - 1 (m0 odd, positive), through `hops` anchor hops.

    Returns d[0..hops], g[0..hops-1], m[0..hops] with m[0] = m0.
    """
    assert m0 > 0 and m0 & 1
    d = [d0]
    g = []
    m = [m0]
    x = (1 << d0) * m0 - 1
    for _ in range(hops):
        # d[-1] odd steps from the anchor
        y = 3 ** d[-1] * (x + 1) // (1 << d[-1]) - 1  # even
        assert y % 2 == 0
        gj = v2(y)
        x = y >> gj
        assert x & 1
        dj = v2(x + 1)
        mj = (x + 1) >> dj
        g.append(gj)
        d.append(dj)
        m.append(mj)
    return d, g, m


def parity_of_word(d, g, n_runs: int) -> str:
    """Parity string 1^{d_0} 0^{g_0} ... 1^{d_{n-1}} 0^{g_{n-1}}."""
    out = []
    for j in range(n_runs):
        out.append("1" * d[j])
        out.append("0" * g[j])
    return "".join(out)


def parse_parity(w: str):
    """Parse a parity string (starting with 1, ending with 0) into runs
    (d_list, g_list)."""
    assert w[0] == "1" and w[-1] == "0"
    d, g = [], []
    i = 0
    n = len(w)
    while i < n:
        j = i
        while j < n and w[j] == "1":
            j += 1
        d.append(j - i)
        i = j
        while j < n and w[j] == "0":
            j += 1
        g.append(j - i)
        i = j
    return d, g


# ---- the {P,Q} macroblock family (repetition_length_rigidity, filed) ----

def block_B(m: int) -> str:
    return "10" + "110" * m


P_BLOCK = block_B(3) + block_B(4)   # P = B3 B4, length 25
Q_BLOCK = block_B(4) + block_B(3)   # Q = B4 B3, length 25


def member_c_blocks(n_blocks: int):
    """member c = PQQQPQPPPPPP . P^3 Q P^4 Q P^5 Q P^6 Q ...
    (repetition_length_rigidity/_index.md)."""
    seq = list("PQQQPQPPPPPP")
    run = 3
    while len(seq) < n_blocks:
        seq.extend(["P"] * run)
        seq.append("Q")
        run += 1
    return seq[:n_blocks]


def blocks_to_word(blocks):
    """Concatenate macroblocks and parse to (d, g)."""
    w = "".join(P_BLOCK if b == "P" else Q_BLOCK for b in blocks)
    return parse_parity(w)


def named_corner_words(n_blocks: int):
    """The live corner words used across the checks (each parsed to (d,g))."""
    words = {
        "member_c": member_c_blocks(n_blocks),
        "all_P": ["P"] * n_blocks,
        "PQ_alternating": ["P", "Q"] * (n_blocks // 2),
        "QP_alternating": ["Q", "P"] * (n_blocks // 2),
    }
    return {k: blocks_to_word(v) for k, v in words.items()}


def frac_S(d, g, N: int) -> Fraction:
    """S_N = C_N / 3^{D_N} as an exact Fraction."""
    last = None
    for last in word_states(d, g, N):
        pass
    assert last is not None
    _, D, _, C = last
    return Fraction(C, 3 ** D)
