#!/usr/bin/env python3
"""V14 attack harness for L441 (CF lock partial closing theorem).

Independent legs (exact integers only):
  E1  zero windows independently: my own W engine vs my own aligned
      comparator M at all four supercritical rungs (full window incl.
      (1054,665) to 24725) -- exactly one defect, at n = 0; and the
      three subcritical rungs with certified successors -- zero
      defects on [0, h'-2], first defect exactly at h + h' - 1.
  E2  c_max at both kill rungs by affine composition over ALL
      rotations (bits 90 / 1063); bits(D) = 1040 at (1054,665);
      demand D q' < 2^h at all 9 pairs; boundary re-derivation:
      L(23683) = 24725 = h'-2 equality, L(23684) = 24726 exits.
  E3  quadratic bound integer form on an L-grid at (84,53) with the
      d(26000) = 12983 tightness pin; anti-aligned phase realizes
      linear-rate defects (alignment load-bearing).
  E4  DIRECT ORBIT HUNT (the theorem tested on real orbits, not via
      its proof): for every odd start x <= 2^14, walk T and test
      whether the parity word from ANY of the first 200 positions
      matches W[1:L(14)) at (84,53); one hit refutes Theorem L.
Exit 0 iff all legs hold (no kill).
"""

import sys

OK = True


def leg(msg, cond, note=''):
    global OK
    print(f'  [{"ok" if cond else "XX"}] {msg}' + (f' ({note})' if note else ''))
    if not cond:
        OK = False


def mech_word(horizon):
    """W(n) = e(n+1) - e(n), incremental exact."""
    letters = []
    e, p3, p2 = 0, 1, 1
    for _ in range(horizon):
        p2 *= 2
        if p3 * 3 <= p2:
            e += 1
            p3 *= 3
            letters.append(1)
        else:
            letters.append(0)
    return letters


def comparator(h, q, s, horizon):
    """M(n) = floor((2q(n+1)+s)/(2h)) - floor((2qn+s)/(2h)), extended
    h-periodically to any horizon (compute directly; python floor div
    handles negatives correctly for s = -1)."""
    return [(2 * q * (n + 1) + s) // (2 * h) - (2 * q * n + s) // (2 * h)
            for n in range(horizon)]


def compose_c(word):
    """Affine constant by composition: B <- 3B + P on ones."""
    B, P = 0, 1
    for bit in word:
        if bit:
            B = 3 * B + P
        P *= 2
    return B


LADDER = [(1, 1), (2, 1), (3, 2), (8, 5), (19, 12), (65, 41), (84, 53),
          (485, 306), (1054, 665), (24727, 15601)]
SUPER = {(1, 1), (3, 2), (19, 12), (84, 53), (1054, 665)}

W_BIG = mech_word(26010)

# ---- E1: zero windows -------------------------------------------------------

for i in range(len(LADDER) - 1):
    h, q = LADDER[i]
    hp, qp = LADDER[i + 1]
    sup = (h, q) in SUPER
    s = -1 if sup else 1
    win = hp - 2
    if win < 1:
        continue
    M = comparator(h, q, s, win + 1)
    W = W_BIG[:win + 1]
    defects = [n for n in range(win + 1) if W[n] != M[n]]
    if sup:
        leg(f'E1 supercritical ({h},{q}): defects on [0,{win}] == [0] '
            f'(single boundary defect)', defects == [0], f'{defects[:4]}')
    else:
        leg(f'E1 subcritical ({h},{q}): zero defects on [0,{win}]',
            defects == [], f'{defects[:4]}')
        # first defect exactly at h + h' - 1
        ext = comparator(h, q, s, h + hp + 5)
        Wx = W_BIG[:h + hp + 5]
        first = next((n for n in range(len(Wx)) if Wx[n] != ext[n]), None)
        leg(f'E1 subcritical ({h},{q}): realized first defect at '
            f'h+h\'-1 = {h + hp - 1}', first == h + hp - 1, f'got {first}')

# ---- E2: constants, demand, boundary ----------------------------------------

for (h, q), want_bits in [((84, 53), 90), ((1054, 665), 1063)]:
    s = -1
    prof = comparator(h, q, s, h)
    cmax = max(compose_c(prof[r:] + prof[:r]) for r in range(h))
    leg(f'E2 c_max({h},{q}) bits == {want_bits} (all rotations, composed '
        f'route)', cmax.bit_length() == want_bits,
        f'got {cmax.bit_length()}')
    if (h, q) == (1054, 665):
        D = 3 ** q - 2 ** h
        leg('E2 bits(D) at (1054,665) == 1040', D.bit_length() == 1040)
        L1 = (D * 2 ** 23683 + cmax).bit_length() + 2
        L2 = (D * 2 ** 23684 + cmax).bit_length() + 2
        leg('E2 boundary: L(23683) == 24725 == h\'-2 (equality)',
            L1 == 24725 and 24727 - 2 == 24725, f'L={L1}')
        leg('E2 boundary: L(23684) == 24726 exits (> 24725)',
            L2 == 24726, f'L={L2}')

demand_ok = True
for i in range(len(LADDER) - 1):
    h, q = LADDER[i]
    hp, qp = LADDER[i + 1]
    D = abs(3 ** q - 2 ** h)
    if not D * qp < 2 ** h:
        demand_ok = False
leg('E2 demand D q\' < 2^h at all 9 consecutive pairs', demand_ok)

# ---- E3: quadratic bound + anti-aligned control ------------------------------

h, q = 84, 53
hp = 485
M_full = comparator(h, q, -1, 26000)
defcum = 0
grid_ok = True
d26000 = None
for L in range(1, 26001):
    if W_BIG[L - 1] != M_full[L - 1]:
        defcum += 1
    if L % 500 == 0 or L == 26000:
        if defcum * h * hp > 2 * (L + 1) ** 2 + 4 * (L + 1) * h + 2 * h * hp:
            grid_ok = False
    if L == 26000:
        d26000 = defcum
leg('E3 quadratic bound integer form on L-grid to 26000 at (84,53)',
    grid_ok)
leg('E3 tightness pin: d(26000) == 12983', d26000 == 12983,
    f'got {d26000}')
# anti-aligned: shift intercept by half a cell (s = -1 -> s = -1 + h)
M_anti = [(2 * q * (n + 1) - 1 + h) // (2 * h)
          - (2 * q * n - 1 + h) // (2 * h) for n in range(483)]
d_anti = sum(1 for n in range(483) if W_BIG[n] != M_anti[n])
leg('E3 anti-aligned phase realizes >= (h\'-2)/h defects on [0,483) '
    '(alignment load-bearing)', d_anti >= (485 - 2) // 84,
    f'{d_anti} defects vs aligned 1')

# ---- E4: direct orbit hunt ----------------------------------------------------

b0 = 14
D84 = 3 ** 53 - 2 ** 84
prof84 = comparator(84, 53, -1, 84)
cmax84 = max(compose_c(prof84[r:] + prof84[:r]) for r in range(84))
L14 = (D84 * 2 ** b0 + cmax84).bit_length() + 2
target = W_BIG[1:L14]          # the shifted window W[1:L)
tlen = len(target)
leg(f'E4 setup: L(b0=14) = {L14} <= 483 (in-window)', L14 <= 483,
    f'L={L14}')

hits = []
for x0 in range(1, 2 ** b0 + 1, 2):
    x = x0
    word = []
    # walk enough steps to test all start positions 0..199
    for _ in range(200 + tlen):
        word.append(x & 1)
        x = (3 * x + 1) // 2 if x & 1 else x // 2
    ws = ''.join(map(str, word))
    ts = ''.join(map(str, target))
    if ts in ws[:200 + tlen]:
        hits.append(x0)
leg(f'E4 DIRECT HUNT: no odd x <= 2^{b0} walks W[1:{L14}) anywhere in '
    f'its first 200 positions', not hits, f'hits={hits[:5]}')

print()
print('ATTACK RESULT: ' + ('all legs hold, no kill' if OK else 'KILL FOUND'))
sys.exit(0 if OK else 1)
