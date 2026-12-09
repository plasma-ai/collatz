"""Exit-coalescence payer for the fixed hard original (evidence for L12433).

Runtime: about ten seconds. Run from the repository root:
    uv run --no-sync python -O wiki/theory/models_computation/source_elimination/L12433_exit_coalescence_payer/evidence/main.py


Recomputes from fixed_source.json and checks the retained payer_words.json:
  1. the source path n -> y = 3^A - 10 at clock N+36 (divisor, literal prefix, packet identities);
  2. the meeting T^1165(3^A - 10) = T^1165(3^(A+63) - 1) from literal parity words and an exact
     affine identity (equal 3-exponent, equal constant);
  3. the donor 2^(A+63) - 1 -> 3^(A+63) - 1 (O^(A+63)), canonical Q, and Q < R;
  4. the guard: the same words on j = j* + 2^1161;
  5. the two-track chain panel: centers 1,5,7,10, shifts -1100..1100, clocks <= 1200 -> no merger
     before 1165; and the exact price criterion for 5-cycle donors;
  6. control replays (3x-1 cycles through 5, 17; 5x+1 cycles through 13, 17).
Every check is explicit (no assert), so python -O keeps them; any failure exits nonzero.
"""

from __future__ import annotations

import json
import random
from fractions import Fraction as Fr
from pathlib import Path

from tools import Checker, evidence_parser

evidence_parser(__doc__ or '', quick=False).parse_args()
CHECKER = Checker()
ROOT = Path(__file__).resolve().parents[6]
with (
    ROOT / 'wiki/research/models_computation/exact_invariants_and_burst_ranks/'
    'source_elimination/evidence/late_boundary/assets/fixed_source.json'
).open(encoding='utf-8') as _f:
    SRC = json.load(_f)
WITNESS = json.loads(
    (Path(__file__).resolve().parent / 'assets/payer_words.json').read_text(
        encoding='utf-8'
    )
)
N0, P, D, C0, JSTAR = SRC['N0'], SRC['P'], SRC['D'], SRC['C0'], SRC['j']
CLOCK, SHIFT = 1165, 63


def check(cond: object, msg: str) -> None:
    """Record a check via Checker and exit immediately on failure."""
    CHECKER.check(msg, bool(cond))
    if not cond:
        raise SystemExit(CHECKER.finish())


def T(x: int) -> int:
    """Apply one compressed Collatz step."""
    return (3 * x + 1) // 2 if x & 1 else x // 2


def word(v: int, n: int) -> tuple[str, int, int]:
    """Return literal parity word of residue v (mod 2^K, K > n) and its affine data."""
    w, o, k = [], 0, 0
    for t in range(n):
        if v & 1:
            w.append('O')
            k = 3 * k + (1 << t)
            o += 1
            v = (3 * v + 1) >> 1
        else:
            w.append('E')
            v >>= 1
    return ''.join(w), o, k


def params(j: int) -> tuple[int, int]:
    """Return (N, A) parameters for family index j."""
    N = N0 + P * j
    return N, 2 * N // 3 + 2


# 1. source path
check(
    P == 2 * D and N0 % 3 == 0 and pow(2, P, D) == 1 and pow(2, N0 + 36, D) == C0 % D,
    'P = 2*3^23, 3 | N0, 2^P = 1 and 2^(N0+36) = C0 mod 3^23: the divisor holds for every j',
)
check(
    pow(2, P, 3 * D) == 1 and pow(2, N0 + 36, 3 * D) == C0 % (3 * D) and C0 % 2 == 1,
    'R is canonical for every j: n is odd and divisible by 3',
)
check(
    pow(3, 2**1163, 2**1165) == 1 and pow(3, 2**1162, 2**1165) != 1,
    '3 has order 2^1163 modulo 2^1165',
)
for j in (JSTAR,):
    N, A = params(j)
    check(N % 3 == 0 and pow(2, N + 36, D) == C0 % D, '3^23 | 2^(N+36)-C0 and 3 | N')
    W0 = 'OOE' * 10 + 'EOOO'
    w, o, k = word((-C0 * pow(D, -1, 1 << 40)) % (1 << 40), 34)
    check(
        w == W0 and o == 23 and k == C0 - 5 * 2**34,
        'literal prefix (OOE)^10 EOOO takes n to 2^(N+2)-5',
    )
    ok = all(
        word(2**a * 3**e - 5, 3)[0] == 'OOE'
        and T(T(T(2**a * 3**e - 5))) == 2 ** (a - 3) * 3 ** (e + 2) - 5
        for a in range(3, 14)
        for e in range(6)
    )
    ok = ok and all(
        word(4 * 3**e - 5, 2)[0] == 'OO' and T(T(4 * 3**e - 5)) == 3 ** (e + 2) - 10
        for e in range(10)
    )
    check(
        ok,
        'packet identity fixtures for (OOE)^(N/3) OO (the identities themselves are proved symbolically)',
    )
    check((2**37 - D) * 2**39 > C0 - D, 'R > 2^(N-1)')

# 2. the meeting
N, A = params(JSTAR)
check(
    A >= 6 * 1200 + 10,
    'short-clock masking bound through 1200: actual equality requires equal affine data',
)
F = A + SHIFT
M = 1 << (CLOCK + 200)
wy, oy, ky = word((pow(3, A, M) - 10) % M, CLOCK)
wz, oz, kz = word((pow(3, F, M) - 1) % M, CLOCK)
check(
    A + oy == F + oz and ky - 10 * 3**oy == kz - 3**oz,
    f'T^1165(3^A-10) = T^1165(3^(A+63)-1): equal 3-exponent A+{oy} and equal constant',
)
check(
    {
        'clock': CLOCK,
        'shift': SHIFT,
        'source_word': wy,
        'donor_word': wz,
        'source_odd': oy,
        'donor_odd': oz,
        'common_constant_decimal': str(ky - 10 * 3**oy),
    }
    == WITNESS,
    'retained literal words and common endpoint (3^(A+649)+K)/2^1165 match fresh reconstruction',
)
check(
    wy[-1] != wz[-1] and wy[:-1] != wz[:-1],
    'words differ through the last letter (genuine merger at 1165)',
)
# no earlier equal-clock meeting with this donor: affine data differ at every earlier clock
o1 = o2 = k1 = k2 = 0
earlier = False
for t in range(CLOCK - 1):
    if wy[t] == 'O':
        k1 = 3 * k1 + (1 << t)
        o1 += 1
    if wz[t] == 'O':
        k2 = 3 * k2 + (1 << t)
        o2 += 1
    if A + o1 == F + o2 and k1 - 10 * 3**o1 == k2 - 3**o2:
        earlier = True
check(not earlier, 'no earlier equal-clock meeting with this donor')

# 3. donor and price
check(
    all(word(2**m - 1, m)[0] == 'O' * m for m in range(1, 40)),
    '2^F - 1 -> 3^F - 1 by O^F (identity in F)',
)
check(F <= N - 2 and F % 1 == 0, 'Q = 2^(A+63) is canonical and Q <= 2^(N-2) < R')
print('     clocks: source N+36+1165 = N+1201, donor (A+63)+1165 = A+1228')

# 4. guard family
Ng, Ag = params(JSTAR + 2**1161)
wy2, _, _ = word((pow(3, Ag, M) - 10) % M, CLOCK)
wz2, _, _ = word((pow(3, Ag + SHIFT, M) - 1) % M, CLOCK)
check(
    wy2 == wy and wz2 == wz,
    'the same literal words hold for j = j* + 2^1161 (guard j = j* mod 2^1161)',
)


# 5. two-track chain panel
def chain_first_hits(
    bits: list[int], centers: tuple[int, ...], W: int, L: int
) -> list[tuple[int, int, int]]:
    """Return sorted (clock, center, delta) first-hit triples through clock L."""
    p3 = [1]
    for _ in range(L + W + 10):
        p3.append(p3[-1] * 3)
    hits = []
    for c in centers:
        for delta in range(-W, W + 1):
            r = delta
            if r >= 0:
                s, Pn = 0, 10 * p3[r] - c
            else:
                s, Pn = -r, 10 - c * p3[-r]
            for i in range(L + 1):
                if r == 0 and Pn == 0:
                    if not (c == 10 and delta == 0):
                        hits.append((i, c, delta))
                    break
                if i == L:
                    break
                if Pn & 1 == 0:
                    if bits[i]:
                        Pn = (
                            (3 * Pn + 1 - p3[r]) >> 1
                            if r >= 0
                            else (3 * Pn + p3[s] - 1) >> 1
                        )
                    else:
                        Pn >>= 1
                else:
                    if bits[i]:
                        if r >= 1:
                            Pn = (Pn - p3[r - 1]) >> 1
                        else:
                            Pn = (3 * Pn - 1) >> 1
                            s += 1
                        r -= 1
                    else:
                        if r >= 0:
                            Pn = (3 * Pn + 1) >> 1
                        else:
                            Pn = (Pn + p3[s - 1]) >> 1
                            s -= 1
                        r += 1
    return sorted(hits)


L = 1200
bits = [
    1 if ch == 'O' else 0
    for ch in word((pow(3, A, 1 << (L + 80)) - 10) % (1 << (L + 80)), L)[0]
]
hits = chain_first_hits(bits, (1, 5, 7, 10), 1100, L)
check(
    hits and hits[0][0] == CLOCK and all(h[0] == CLOCK for h in hits),
    f'panel: centers 1,5,7,10, shifts -1100..1100: no merger before 1165; {len(hits)} hits at 1165',
)
check(
    min(h[2] for h in hits if h[1] == 1) == SHIFT and (CLOCK, 1, SHIFT) in hits,
    'least center-1 shift is 63',
)


# One explicit phase-5 entrance per center and shift, not a minimum over all
# entrances, cycle phases, or subsequent canonical O normalizations.
def payable_shift(
    c: int, delta: int, Nloc: int | None = None, Aloc: int | None = None
) -> bool:
    """Return whether the phase-5 entrance at (c, delta) meets the exact price bound."""
    # heads 2^(a0+3m) 3^(F-de0-2m) - 5; maximal m keeps e in {0,1} (or 2 when e=0 is excluded).
    a0, de0 = {10: (2, 2), 7: (1, 1), 5: (3, 2)}[c]
    if Nloc is None or Aloc is None:
        Nloc, Aloc = N, A
    F = Aloc + delta
    m = (F - de0) // 2
    e = F - de0 - 2 * m
    a = a0 + 3 * m
    if e == 0 and (pow(2, a, 3) - 4) % 3 == 0:
        m -= 1
        e += 2
        a -= 3
    G = Nloc + 36 - a
    return G >= 0 and 3 ** (23 + e) < 2**G


check(
    not any(payable_shift(c, d) for (_, c, d) in hits if c != 1),
    'the tested phase-5 entrances for center 5/7/10 hits on j* fail the original price',
)
check(
    payable_shift(7, -4)
    and payable_shift(10, -2)
    and not payable_shift(10, -1)
    and not payable_shift(10, 0),
    '5-cycle donors on the fixed exponents: payable at shifts -4 and -2, not at -1 or 0 (exact criterion)',
)


# 5b. diagnostic: a CRT choice of j prescribes the first L exit letters and delays the first merger
def design_j(L: int, c0: int) -> int:
    """Return least j >= 0 with 3^(A_j) - 10 = -c0 modulo 2^L."""
    A0, u = 2 * N0 // 3 + 2, 2 * P // 3 // 4
    g = (10 - c0) % (1 << L)
    h = g * pow(9, -1, 1 << L) % (1 << L)
    t = 0
    for b in range(L - 4):
        if h * pow(pow(81, t, 1 << L), -1, 1 << L) % (1 << (b + 5)) != 1:
            t += 1 << b
    At = 2 + 4 * t
    return ((At - A0) // 4 * pow(u, -1, 1 << (L - 4))) % (1 << (L - 4))


for c0, Ld, W, expect in ((17, 1500, 150, (1573, 1, 5)), (1, 1500, 150, (1663, 7, -4))):
    jd = design_j(Ld, c0)
    Nd, Ad = params(jd)
    yd = (pow(3, Ad, 1 << (Ld + 2)) - 10) % (1 << (Ld + 2))
    check((yd + c0) % (1 << Ld) == 0, f'design: y = -{c0} modulo 2^{Ld}')
    Lr = 2200
    bd = [
        1 if ch == 'O' else 0
        for ch in word((pow(3, Ad, 1 << (Lr + 80)) - 10) % (1 << (Lr + 80)), Lr)[0]
    ]
    hd = chain_first_hits(bd, (1, 5, 7, 10), W, Lr)
    first = hd[0][0] if hd else None
    payable = [
        h
        for h in hd
        if h[0] == first and (h[1] == 1 or payable_shift(h[1], h[2], Nd, Ad))
    ]
    check(
        first == expect[0] and (expect[0], expect[1], expect[2]) in hd and payable,
        f'design y=-{c0} mod 2^{Ld}: no merger for shifts |d|<={W} before clock {first}; a payable donor meets there',
    )


# 5c. heuristic only (not used by the statement): independent fair bits, fixed seed
rng = random.Random(20261029)
merged_counts: list[int] = []
for delta in range(-3, 4):
    merged = 0
    for _ in range(100):
        bits_r = [rng.getrandbits(1) for _ in range(400)]
        merged += bool(
            chain_first_hits(bits_r, (1,), 0, 400)
            if delta == 0
            else [
                h
                for h in chain_first_hits(bits_r, (1,), abs(delta), 400)
                if h[2] == delta
            ]
        )
    merged_counts.append(merged)
check(
    all(15 <= c <= 70 for c in merged_counts),
    f'random-bit heuristic: center-1 merge counts (/100) within 400 steps, shifts -3..3: {merged_counts}',
)


# 5d. calibration original j=25: its first center-1 meeting is a power-head payer at clock 100
N25, A25 = params(25)
L25 = 160
b25 = [
    1 if ch == 'O' else 0
    for ch in word((pow(3, A25, 1 << (L25 + 80)) - 10) % (1 << (L25 + 80)), L25)[0]
]
h25 = list(chain_first_hits(b25, (1,), 200, L25))
M25 = 1 << 400
wy25, oy25, ky25 = word((pow(3, A25, M25) - 10) % M25, 100)
wz25, oz25, kz25 = word((pow(3, A25 - 12, M25) - 1) % M25, 100)
check(
    h25
    and h25[0][0] == 100
    and (100, 1, -12) in h25
    and A25 + oy25 == A25 - 12 + oz25
    and ky25 - 10 * 3**oy25 == kz25 - 3**oz25
    and A25 - 12 <= N25 - 2,
    'j=25: T^100(3^A-10) = T^100(3^(A-12)-1), first center-1 meeting for shifts -200..200; Q=2^(A-12)<R',
)


# 6. controls
def control(m: int, kappa: int, s1: int, s2: int) -> tuple[int, int] | None:
    """Verify the two-track chain identity on control cycles (m, kappa)."""

    def Tc(x: int) -> int:
        return (m * x + kappa) // 2 if x % 2 else x // 2

    def cyc(x: int) -> list[int]:
        c, y = [x], Tc(x)
        while y != x:
            c.append(y)
            y = Tc(y)
        return c

    C1, C2 = cyc(s1), cyc(s2)
    good = True
    for a0 in C1:
        for b0 in C2:
            for r0 in (-1, 0, 1, 2):
                r, Phi, a, b = r0, Fr(b0) - Fr(m) ** r0 * a0, a0, b0
                for _ in range(4 * len(C1) * len(C2)):
                    if Fr(b) != Fr(m) ** r * a + Phi or (r == 0 and Phi == 0):
                        good = False
                    if Phi.numerator % 2 == 0:
                        r, Phi = (
                            (r, (m * Phi + kappa - kappa * Fr(m) ** r) / 2)
                            if a % 2
                            else (r, Phi / 2)
                        )
                    else:
                        r, Phi = (
                            (r - 1, (Phi - kappa * Fr(m) ** (r - 1)) / 2)
                            if a % 2
                            else (r + 1, (m * Phi + kappa) / 2)
                        )
                    a, b = Tc(a), Tc(b)
    return (len(C1), len(C2)) if good else None


check(
    control(3, -1, 5, 17) == (3, 11),
    '3x-1 cycles through 5 and 17: chain identity, no forced merger',
)
check(
    control(5, 1, 13, 17) == (7, 7),
    '5x+1 cycles through 13 and 17: chain identity, no forced merger',
)
raise SystemExit(CHECKER.finish())
