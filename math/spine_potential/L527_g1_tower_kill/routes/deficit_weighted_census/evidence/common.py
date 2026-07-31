"""Shared exact arithmetic for the 20.5 detached probes.

This is scratch code, not a corpus claim.  All residues use Python integers.
"""

from __future__ import annotations


NEG = -10**9


def v2(n: int) -> int:
    if n == 0:
        raise ValueError("v2(0)")
    n = abs(n)
    return (n & -n).bit_length() - 1


def positive_residue(a: int, modulus: int) -> int:
    r = a % modulus
    return modulus if r == 0 else r


def consume(state: tuple[int, int, int], d: int, g: int = 1) -> tuple[int, int, int]:
    """Append the block 1^d 0^g to cylinder state (N,O,C)."""
    N, O, C = state
    p3 = 3**d
    return N + d + g, O + d, p3 * C + (1 << N) * (p3 - (1 << d))


def address(state: tuple[int, int, int]) -> int:
    N, O, C = state
    M = 3**O
    return ((C + (1 << N)) * pow(1 << N, -1, M)) % M


def address_drop_2N(state: tuple[int, int, int]) -> int:
    N, O, C = state
    M = 3**O
    return (C * pow(1 << N, -1, M)) % M


def pin_at(state: tuple[int, int, int], d: int) -> int:
    N, O, C = state
    M = 3**O
    return ((C + (1 << N)) * pow(1 << (N + d), -1, M)) % M


def deficit(modulus: int, representative: int) -> int:
    return modulus.bit_length() - positive_residue(representative, modulus).bit_length()


def h1_window(d: int) -> range:
    return range(d + 1, (5 * d + 2) // 3 + 1)


def T(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def orbit_word(seed: int, N: int) -> list[int]:
    x = seed
    out: list[int] = []
    for _ in range(N):
        out.append(x & 1)
        x = T(x)
    return out


def runs_of(word: list[int], N: int | None = None):
    if N is None:
        N = len(word)
    anchors: list[tuple[int, int]] = []
    trunc = None
    k = 0
    while k < N:
        if word[k]:
            r = k
            while k < N and word[k]:
                k += 1
            if k < N:
                anchors.append((r, k - r))
            else:
                trunc = (r, k - r)
        else:
            k += 1
    return anchors, trunc


def gauge_numerators(word: list[int]) -> list[int]:
    A = 1
    out = [A]
    for k, bit in enumerate(word):
        if bit:
            A = 3 * A + (1 << k)
        out.append(A)
    return out


def last_dip(As: list[int], V: int, N: int) -> int:
    for k in range(N, -1, -1):
        if As[k] <= (V << k):
            return k
    return -1


def _pd_chains(anchors, trunc):
    if not anchors:
        return
    B = [3 * d - 2 * r for r, d in anchors]
    suf = [NEG] * (len(B) + 1)
    for i in range(len(B) - 1, -1, -1):
        suf[i] = max(B[i], suf[i + 1])
    gmin = 3 * trunc[1] - 2 * trunc[0] if trunc else NEG
    for G in sorted({gmin} | {b for b in B if b >= gmin}):
        pd = [i for i, b in enumerate(B) if b >= G and b >= suf[i + 1]]
        yield B, suf, pd


def dip_align(word: list[int], N: int, V: int, F: int) -> bool:
    anchors, trunc = runs_of(word, N)
    ld = last_dip(gauge_numerators(word[:N]), V, N)
    if ld > F:
        return False
    if trunc is not None and trunc[0] <= F and ld < trunc[0]:
        return True
    for _, _, pd in _pd_chains(anchors, trunc) or ():
        if any(ld < anchors[i][0] <= F for i in pd):
            return True
    return False


def accept_outer(
    word: list[int],
    N: int,
    V: int,
    F: int,
    *,
    ledger_coefficient: int = 3,
    strict: bool = True,
) -> bool:
    """The exact outer ACCEPT predicate, definition-style."""
    anchors, trunc = runs_of(word, N)
    ld = last_dip(gauge_numerators(word[:N]), V, N)
    if ld > F:
        return False
    if trunc is not None and trunc[0] <= F and ld < trunc[0]:
        return True
    for B, suf, pd in _pd_chains(anchors, trunc) or ():
        starts = [i for i in pd if ld < anchors[i][0] <= F]
        if not starts:
            continue
        st = starts[-1]
        chain = [i for i in pd if i >= st]
        ok = True
        for t, i in enumerate(chain):
            r, d = anchors[i]
            if t + 1 < len(chain):
                # The source's suffix form is 2e+suf; the coefficient
                # mutation is evaluated in consecutive-pd coordinates.
                if ledger_coefficient == 3:
                    score = suf[i + 1] + 2 * (r + d)
                else:
                    r2, d2 = anchors[chain[t + 1]]
                    score = 2 * d + ledger_coefficient * d2 - 2 * (r2 - r)
                if (score <= V) if strict else (score < V):
                    ok = False
                    break
            else:
                if ((5 * d) <= V) if strict else ((5 * d) < V):
                    ok = False
                    break
        if ok:
            return True
    return False


def r_v(V: int) -> int:
    r = 2
    while not (2 * 3 ** (r - 1) - 2 ** (r - 1) > V * 2**r):
        r += 1
    return r

