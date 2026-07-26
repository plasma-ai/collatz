#!/usr/bin/env python3
"""V14 attack harness for L313 (critical-line residue routing).

Independent legs (all exact integers, no floats):
  A1  e(m*) for the five N-rows recomputed by an independent method
      (Newton-style seed from bit lengths + exact bracket confirm),
      plus first-violation scan for the two in-horizon caps.
  A2  the 27 rotation constants of the (17,27) floor word recomputed
      by AFFINE MAP COMPOSITION (not the closed-form sum); no residue
      0 mod 5077565; min distance re-derived.
  A3  Z-block firing-phase analysis: the b0=60 kill fires AT the
      min-defect phase (sound under the strictest per-phase reading
      of the chained defect floor).
  A4  rung profile (84,53) rebuilt as the Christoffel/lower mechanical
      word of slope 53/84 by an independent construction; defect-3
      min-phase pin re-derived against an independently generated
      mechanical word (e via my own oracle).
  A5  straddle certificates re-derived from scratch inequalities.
Exit 0 iff every leg holds.
"""

import sys

OK = True


def fail(msg):
    global OK
    OK = False
    print(f'  [ATTACK-KILL] {msg}')


def leg(msg, cond, note=''):
    print(f'  [{"ok" if cond else "XX"}] {msg}' + (f' ({note})' if note else ''))
    if not cond:
        fail(msg)


# ---- independent primitives ------------------------------------------------

def e_indep(n):
    """e(n) = floor(n / log2 3) via bit-length seed + exact walk."""
    # seed: 3^k has about k*1.585 bits; e(n) ~ n * 0.6309
    k = max(0, int(n * 0.6309) - 3)
    p3 = 3 ** k
    p2 = 2 ** n
    while p3 * 3 <= p2:
        p3 *= 3
        k += 1
    while p3 > p2:
        p3 //= 3
        k -= 1
    return k


def mech_word_indep(horizon):
    """letters[n] = e(n+1) - e(n) using e_indep only at endpoints and
    an independent incremental carry (multiply-compare, no shared code)."""
    letters = []
    e_prev = 0
    p3next = 3  # 3^(e_prev+1)
    p2 = 1
    for n in range(1, horizon + 1):
        p2 *= 2
        if p3next <= p2:
            letters.append(1)
            e_prev += 1
            p3next *= 3
        else:
            letters.append(0)
    return letters


def christoffel_lower(p, q):
    """Lower Christoffel word of slope p/q over length p+q... here:
    lower mechanical word of density q ones in h letters via
    floor((n+1)*q/h) - floor(n*q/h)."""
    h, ones = p, q
    return [((n + 1) * ones) // h - (n * ones) // h for n in range(h)]


def compose_affine(word):
    """Compose the per-letter affine maps of T through word.
    Odd step (letter 1): x -> (3x+1)/2 ; even: x -> x/2.
    Returns (A, B, P) with x_end = (A*x + B)/P exactly."""
    A, B, P = 1, 0, 1
    for b in word:
        if b:
            A, B, P = 3 * A, 3 * B + P, 2 * P
        else:
            P = 2 * P
    return A, B, P


# ---- A5: straddle from scratch ----------------------------------------------

leg('A5 lower edge: 124 > 3*41', 124 > 3 * 41)
leg('A5 upper edge: 2^3 < 3^2', 2 ** 3 < 3 ** 2)
leg('A5 witness left: 2^100 * 41^63 < 124^63', 2 ** 100 * 41 ** 63 < 124 ** 63)
leg('A5 witness right: 3^63 < 2^100', 3 ** 63 < 2 ** 100)
leg('A5 wall: 3^39168 < 2^62539', 3 ** 39168 < 2 ** 62539)
leg('A5 collar: (3*2^20+1)^8192 < 2*(3*2^20)^8192',
    (3 * 2 ** 20 + 1) ** 8192 < 2 * (3 * 2 ** 20) ** 8192)
leg('A5 convergent: 3^15601 < 2^24727', 3 ** 15601 < 2 ** 24727)
leg('A5 margin: 15601*485 - 306*24727 == 23',
    15601 * 485 - 306 * 24727 == 23)

# ---- A1: N-row e(m*) independent + first-violation scan ---------------------

N_ROWS = [
    (5, 8, 1, 338, 213, 6),
    (5, 8, 10, 1856, 1171, 8),
    (41, 65, 1, 12460, 7861, 40),
    (41, 65, 5, 37379, 23583, 31),
    (306, 485, 1, 1042835, 657955, 180),
]
for a, b, D, m_star, e_star, slack in N_ROWS:
    e_ms = e_indep(m_star)
    leg(f'A1 e({m_star}) = {e_star} (independent oracle)', e_ms == e_star,
        f'got {e_ms}')
    leg(f'A1 slack row ({a}/{b},{D}): {e_star}*{b}-{a}*{m_star}-{D}*{b} == '
        f'{slack} > 0', e_star * b - a * m_star - D * b == slack and slack > 0)
    # exact bracket confirm with independent powers
    leg(f'A1 bracket 3^{e_star} <= 2^{m_star} < 3^{e_star + 1}',
        3 ** e_star <= 2 ** m_star < 3 ** (e_star + 1))

# first-violation scan for the two 5/8 caps on an independent word
W = mech_word_indep(2000)
ones = 0
first = {}
for m in range(1, 2001):
    ones += W[m - 1]
    for (a, b, D) in [(5, 8, 1), (5, 8, 10)]:
        if (a, b, D) not in first and ones * b - a * m - D * b > 0:
            first[(a, b, D)] = m
leg('A1 first violation of (5/8,1) exists and <= 338',
    first.get((5, 8, 1), 10 ** 9) <= 338, f"first={first.get((5, 8, 1))}")
leg('A1 first violation of (5/8,10) exists and <= 1856',
    first.get((5, 8, 10), 10 ** 9) <= 1856, f"first={first.get((5, 8, 10))}")

# ---- A2: rotation constants by affine composition ---------------------------

interior = [0, 1] + [0, 1, 1] * 8
full = [0] + interior
assert len(full) == 27 and sum(full) == 17
M = 2 ** 27 - 3 ** 17
leg('A2 modulus 2^27 - 3^17 == 5077565', M == 5077565)
residues = []
for r in range(27):
    rot = full[r:] + full[:r]
    A, B, P = compose_affine(rot)
    # x_end = (A x + B)/P ; exact period: x = (3^17 x + c)/2^27
    leg2 = (A == 3 ** 17 and P == 2 ** 27) or fail(
        f'A2 rotation {r}: composed (A,P) != (3^17, 2^27)')
    residues.append(B % M)
leg('A2 no rotation constant is 0 mod 5077565 (composed route)',
    all(res != 0 for res in residues))
min_dist = min(min(res, M - res) for res in residues)
leg('A2 min residue distance == 121789 (composed route)',
    min_dist == 121789, f'got {min_dist}')
# fixed-point positivity sanity: subcritical => positive fixed points
leg('A2 all fixed points positive rationals (2^27 > 3^17)', M > 0)

# ---- A3/A4: Z-block firing phase + independent rung profile -----------------

h, q = 84, 53
prof_christoffel = christoffel_lower(h, q)
leg('A4 Christoffel profile: 84 letters, 53 ones',
    len(prof_christoffel) == h and sum(prof_christoffel) == q)

# evidence formula profile for comparison
prof_evidence = [(2 * q * (n + 1) - 1) // (2 * h) - (2 * q * n - 1) // (2 * h)
                 for n in range(h)]
# The two constructions may differ by rotation only; find alignment.
def is_rotation(u, v):
    return len(u) == len(v) and any(v == u[r:] + u[:r] for r in range(len(u)))
leg('A4 evidence profile is a rotation of the Christoffel word',
    is_rotation(prof_evidence, prof_christoffel))

W600 = mech_word_indep(600)
dvec = [sum(1 for i in range(600) if W600[i] != prof_evidence[(i + ph) % h])
        for ph in range(h)]
leg('A4 min-phase defects == 3 (independent word + profile)',
    min(dvec) == 3, f'got {min(dvec)}')

# rotation constants of the rung profile (evidence closed-form vs composed)
D_rung = 3 ** q - 2 ** h
leg('A3 rung (84,53) supercritical: 3^53 > 2^84', D_rung > 0)
c_ph = []
for r in range(h):
    rot = prof_evidence[r:] + prof_evidence[:r]
    A, B, P = compose_affine(rot)
    leg2 = (A == 3 ** q and P == 2 ** h) or fail(f'A3 rung rot {r} compose')
    c_ph.append(B)

X = 2 ** 60
firing = [ph for ph in range(h)
          if 2 ** (600 - dvec[ph]) > (D_rung * X + c_ph[ph]) ** (dvec[ph] + 1)]
leg('A3 b0=60 kill fires at some phase', len(firing) > 0,
    f'{len(firing)} firing phases')
min_phases = [ph for ph in range(h) if dvec[ph] == min(dvec)]
leg('A3 kill fires at the min-defect phase (strictest reading sound)',
    all(mp in firing for mp in min_phases),
    f'min phases {min_phases}, firing {firing[:5]}...')
X1000 = 2 ** 1000
firing1000 = [ph for ph in range(h)
              if 2 ** (600 - dvec[ph])
              > (D_rung * X1000 + c_ph[ph]) ** (dvec[ph] + 1)]
leg('A3 b0=1000 does not fire anywhere (control)', not firing1000)

print()
print('ATTACK RESULT: ' + ('all legs hold, no kill' if OK else 'KILL FOUND'))
sys.exit(0 if OK else 1)
