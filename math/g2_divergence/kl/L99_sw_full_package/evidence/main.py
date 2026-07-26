"""Machine evidence for L99 (S_W full package).

Re-verifies, in exact integer arithmetic, every finite leg of the claim:

  1. g is the order isomorphism Z+ -> G = Z+ minus 5Z+ with
     |4 g(n) - 5n| <= 4 (integer form of |g(n) - 5n/4| <= 1).
  2. Track invariance of all T-preimages; BX1 (unique even-type
     preimage, E(5y) = 10y / E(g(n)) = g(2n)); BX3 (odd-type preimage
     exists iff lambda_1 = 2, formulas O(5n) = 5(2n-1)/3 /
     O(g(n)) = g((2n-1)/3)), exhaustively by forward scan.
  3. BX2 transport at levels k <= 5: even doubling and the odd forward
     law 2 lambda_k(T z) = 3 lambda_k(z) + 1 mod 3^k.
  4. Raw-residue refutation: mu_k(x) = x mod 3^k breaks BX2 at
     E(g(3)) = g(6) = 7, and the O-enabled F-points are x = 10 mod 15,
     which misreads raw BX3 (enabled points with x != 2 mod 3).
  5. Engine roots 20 and 4: cycle membership of their T-images,
     off-cycle/non-periodicity, unit label, and the BFS ancestry floor
     #Anc(u, x) >= (1/2)(x/s~)^(1/4) in cleared-denominator integer
     form ((2 cnt)^4 s~ >= x).
  6. S_W' h-track: h is a parity-preserving bijection onto G with
     |4 h(n) - 5n| <= 8, Ax-P holds, and the BX1/BX3/BX2 label laws
     hold on the h-track.
  7. S_W(3) end to end: phi_F/phi_G are parity-preserving order
     isomorphisms partitioning Z+, planted cycle {3, 4} disjoint from
     the true cycle {1, 2}, off-cycle unit root 6, and BX1/BX3 by
     forward scan.

Deterministic; no randomness, no floats. Runtime: well under a second
in quick mode (bounds 10^3), about a second in full mode (raw-value
bounds 10^5, transport at 10^4, matching the derivation's stated
check ranges).
"""

import sys

from tools import Checker, evidence_parser

arguments = evidence_parser('Verify L99: S_W full backward package.').parse_args()
checker = Checker()

# scan bounds: raw-value exhaustive range, label-transport range, BFS cap
N = 10**3 if arguments.quick else 10**5
N2 = 10**3 if arguments.quick else 10**4
X_FLOOR = 10**3 if arguments.quick else 10**5


# --- the witness S_W --------------------------------------------------

def t0(n):
    """Genuine shortcut map on Z+."""
    return n // 2 if n % 2 == 0 else (3 * n + 1) // 2


def g(n):
    """Order isomorphism Z+ -> G: n = 4q + r (r in 1..4) -> 5q + r."""
    q, r0 = divmod(n - 1, 4)
    return 5 * q + r0 + 1


def g_inv(x):
    """Inverse of g on G: x = 5q + r (r in 1..4) -> 4q + r."""
    q, r0 = divmod(x - 1, 5)
    return 4 * q + r0 + 1


def index_of(x):
    """(track, index): x = 5n in F, or x = g(n) in G."""
    if x % 5 == 0:
        return 'F', x // 5
    return 'G', g_inv(x)


def t_w(x):
    """The two-track map T of S_W."""
    track, n = index_of(x)
    return 5 * t0(n) if track == 'F' else g(t0(n))


def pi_w(x):
    """Itinerary letter of S_W: index parity."""
    return index_of(x)[1] % 2


def label(x, k):
    """Piecewise conjugacy label lambda_k: track index mod 3^k."""
    return index_of(x)[1] % 3**k


def e_w(x):
    """Even backward map: E(5y) = 10y, E(g(n)) = g(2n)."""
    track, n = index_of(x)
    return 10 * n if track == 'F' else g(2 * n)


def o_enabled(x):
    """BX3 enabling predicate: index = 2 mod 3."""
    return index_of(x)[1] % 3 == 2


def o_w(x):
    """Odd backward map where enabled: index (2n - 1)/3 on the track."""
    track, n = index_of(x)
    m = (2 * n - 1) // 3
    return 5 * m if track == 'F' else g(m)


# --- 1. the order isomorphism g ---------------------------------------

ok_g = all(g(n) < g(n + 1) and g(n) % 5 != 0 and g_inv(g(n)) == n
           and abs(4 * g(n) - 5 * n) <= 4 for n in range(1, N + 1))
ok_g_onto = sorted(g(n) for n in range(1, N + 1)) == [
    x for x in range(1, g(N) + 1) if x % 5 != 0]
checker.check(f'1. g increasing into G, g_inv exact, |4g(n)-5n| <= 4, n <= {N}',
              ok_g)
checker.check(f'1. g is onto G below g({N}) (order isomorphism)', ok_g_onto)
checker.check('1. g(1) = 1, g(2) = 2, g(6) = 7', (g(1), g(2), g(6)) == (1, 2, 7))

# --- 2. preimages by forward scan: track invariance, BX1, BX3 ---------

preimages = {}
for z in range(1, N + 1):
    preimages.setdefault(t_w(z), []).append(z)

# preimages of x live below ~2x + 5, so x <= N // 3 sees all of them
ok_track = ok_bx1 = ok_bx3 = True
for x in range(1, N // 3 + 1):
    pre = preimages.get(x, [])
    track = index_of(x)[0]
    ok_track = ok_track and all(index_of(z)[0] == track for z in pre)
    evens = [z for z in pre if pi_w(z) == 0]
    odds = [z for z in pre if pi_w(z) == 1]
    ok_bx1 = ok_bx1 and evens == [e_w(x)]
    if o_enabled(x):
        ok_bx3 = ok_bx3 and odds == [o_w(x)] and label(x, 1) == 2
    else:
        ok_bx3 = ok_bx3 and odds == []
checker.check(f'2. track invariance of all preimages, x <= {N // 3}', ok_track)
checker.check(f'2. BX1: unique even-type preimage = E (10y / g(2n)), x <= {N // 3}',
              ok_bx1)
checker.check(f'2. BX3: odd-type preimage exists iff lambda_1 = 2, = O, x <= {N // 3}',
              ok_bx3)

# --- 3. BX2 transport laws at levels k <= 5 ---------------------------

ok_even = all(label(e_w(x), k) == 2 * label(x, k) % 3**k
              for x in range(1, N2 + 1) for k in range(1, 6))
ok_odd = all(2 * label(t_w(z), k) % 3**k == (3 * label(z, k) + 1) % 3**k
             for z in range(1, N2 + 1) if pi_w(z) == 1 for k in range(1, 6))
checker.check(f'3. BX2 even: label(E x) = 2 label(x) mod 3^k, k <= 5, x <= {N2}',
              ok_even)
checker.check(f'3. BX2 odd forward: 2 label(T z) = 3 label(z) + 1 mod 3^k, z <= {N2}',
              ok_odd)

# --- 4. raw residues fail ---------------------------------------------

checker.check('4. raw BX2 failure: E(g(3)) = g(6) = 7 has mu_1 = 1 != 0 = 2 mu_1(g(3))',
              e_w(g(3)) == 7 and 7 % 3 == 1 and (2 * (g(3) % 3)) % 3 == 0)
f_enabled = [x for x in range(5, N + 1, 5) if o_enabled(x)]
checker.check(f'4. O-enabled F-points are exactly x = 10 mod 15, x <= {N}',
              f_enabled == [x for x in range(5, N + 1, 5) if x % 15 == 10])
checker.check('4. raw BX3 misread: 10 is O-enabled with 10 mod 3 = 1 != 2',
              o_enabled(10) and 10 % 3 == 1)

# --- 5. engine roots and BFS ancestry floors --------------------------

checker.check('5. root 20: T(20) = 10 in {5, 10}, off-cycle, unit label',
              t_w(20) == 10 and 20 not in (5, 10) and label(20, 1) == 1)
checker.check('5. root 20 is non-periodic: orbit 10, 5, 10, ... never returns',
              t_w(t_w(20)) == 5 and t_w(5) == 10)
checker.check('5. root 4: T(4) = 2 in {1, 2}, off-cycle, unit label',
              t_w(4) == 2 and 4 not in (1, 2) and label(4, 1) == 1)
checker.check('5. root 4 is non-periodic: orbit 2, 1, 2, ... never returns',
              t_w(t_w(4)) == 1 and t_w(1) == 2)


def ancestry_count(root, x_max, explore_cap):
    """#(Anc(root) below x_max), backward BFS via E/O up to explore_cap."""
    seen = {root}
    frontier = [root]
    while frontier:
        nxt = []
        for x in frontier:
            children = [e_w(x)] + ([o_w(x)] if o_enabled(x) else [])
            for child in children:
                if child <= explore_cap and child not in seen:
                    seen.add(child)
                    nxt.append(child)
        frontier = nxt
    return sum(1 for z in seen if z <= x_max)


for root, s_tilde in ((20, 28), (4, 12)):
    cnt = ancestry_count(root, X_FLOOR, 4 * X_FLOOR)
    checker.check(f'5. root {root}: BFS floor (2*{cnt})^4 * {s_tilde} >= {X_FLOOR}',
                  (2 * cnt)**4 * s_tilde >= X_FLOOR)

# --- 6. the parity-preserving variant S_W' ----------------------------

H_ODD = (1, 3, 7, 9, 11, 13, 17, 19)
H_EVEN = (2, 4, 6, 8, 12, 14, 16, 18)


H_INV_OFFSET = {u: 2 * j + 1 for j, u in enumerate(H_ODD)}
H_INV_OFFSET.update({v: 2 * j + 2 for j, v in enumerate(H_EVEN)})


def h(n):
    """Parity-preserving block matching Z+ -> G (blocks 16 -> 20)."""
    big_q, i = divmod(n - 1, 16)
    j, parity = divmod(i, 2)
    return 20 * big_q + (H_ODD[j] if parity == 0 else H_EVEN[j])


def h_inv(x):
    """Inverse of h on G: block offset lookup."""
    big_q, offset = divmod(x - 1, 20)
    return 16 * big_q + H_INV_OFFSET[offset + 1]


ok_h = all(h(n) % 5 != 0 and h(n) % 2 == n % 2 and abs(4 * h(n) - 5 * n) <= 8
           and h_inv(h(n)) == n for n in range(1, N + 1))
blocks = N // 16
ok_h_onto = sorted(h(n) for n in range(1, 16 * blocks + 1)) == [
    x for x in range(1, 20 * blocks + 1) if x % 5 != 0]
checker.check(f'6. h parity-preserving into G, |4h(n)-5n| <= 8, h(1)=1, h(2)=2, n <= {N}',
              ok_h and h(1) == 1 and h(2) == 2)
checker.check(f'6. h maps [1, 16Q] onto G cap [1, 20Q], Q = {blocks}', ok_h_onto)


def label_prime(x, k):
    """S_W' labels: index mod 3^k, h-track via h_inv, F-track as before."""
    return (x // 5) % 3**k if x % 5 == 0 else h_inv(x) % 3**k


def t_prime(x):
    if x % 5 == 0:
        return 5 * t0(x // 5)
    return h(t0(h_inv(x)))


ok_prime = True
for n in range(1, N2 + 1):
    x = h(n)
    # Ax-P on the h-track, BX1/BX3 formulas, BX2 at k <= 5
    ok_prime = ok_prime and x % 2 == n % 2
    ok_prime = ok_prime and t_prime(x) == h(t0(n))
    for k in range(1, 6):
        ok_prime = ok_prime and label_prime(h(2 * n), k) == 2 * label_prime(x, k) % 3**k
        if n % 2 == 1:
            ok_prime = ok_prime and \
                2 * label_prime(t_prime(x), k) % 3**k == (3 * label_prime(x, k) + 1) % 3**k
    if n % 3 == 2:
        ok_prime = ok_prime and t0((2 * n - 1) // 3) == n and (2 * n - 1) // 3 % 2 == 1
checker.check(f'6. S_W\' h-track: Ax-P, conjugacy, BX2 laws, odd-lift iff, n <= {N2}',
              ok_prime)

# --- 7. the m = 3 instance S_W(3) -------------------------------------

M = 3


def phi_g(n):
    """Order isomorphism Z+ -> U_G = {x = 1 or 2 mod 4m}."""
    j, parity = divmod(n - 1, 2)
    return 4 * M * j + 1 + parity


def phi_f(n):
    """Order isomorphism Z+ -> U_F = complement of U_G."""
    big_q, i = divmod(n - 1, 4 * M - 2)
    return 4 * M * big_q + (i + 1) + 2


ok_phi = all(phi_g(n) < phi_g(n + 1) and phi_f(n) < phi_f(n + 1)
             and phi_g(n) % 2 == n % 2 and phi_f(n) % 2 == n % 2
             for n in range(1, N2 + 1))
ok_partition = sorted([phi_g(n) for n in range(1, N2 + 1)]
                      + [phi_f(n) for n in range(1, N2 + 1)])[:N2] == \
    list(range(1, N2 + 1))
checker.check(f'7. S_W(3): phi_F, phi_G increasing, parity-preserving, n <= {N2}',
              ok_phi)
checker.check(f'7. S_W(3): images partition Z+ (first {N2} values)', ok_partition)
checker.check('7. S_W(3): planted cycle {phi_F(1), phi_F(2)} = {3, 4}, true {1, 2}',
              (phi_f(1), phi_f(2), phi_g(1), phi_g(2)) == (3, 4, 1, 2))
checker.check('7. S_W(3): root 6 = phi_F(4): image on cycle, off-cycle, unit label',
              phi_f(4) == 6 and phi_f(t0(4)) == 4 and 6 not in (3, 4) and 4 % 3 == 1)

phi_g_inv = {phi_g(n): n for n in range(1, N + 1)}
phi_f_inv = {phi_f(n): n for n in range(1, N + 1)}


def t_m(x):
    if x in phi_g_inv:
        return phi_g(t0(phi_g_inv[x]))
    return phi_f(t0(phi_f_inv[x]))


def index_m(x):
    return phi_g_inv[x] if x in phi_g_inv else phi_f_inv[x]


pre_m = {}
scan_m = min(phi_g(N), phi_f(N))
for z in range(1, scan_m + 1):
    pre_m.setdefault(t_m(z), []).append(z)
ok_bx1_m = ok_bx3_m = True
for x in range(1, scan_m // 3 + 1):
    pre = pre_m.get(x, [])
    n = index_m(x)
    in_g = x in phi_g_inv
    evens = [z for z in pre if index_m(z) % 2 == 0]
    odds = [z for z in pre if index_m(z) % 2 == 1]
    ok_bx1_m = ok_bx1_m and evens == [phi_g(2 * n) if in_g else phi_f(2 * n)]
    if n % 3 == 2:
        m_low = (2 * n - 1) // 3
        ok_bx3_m = ok_bx3_m and odds == [phi_g(m_low) if in_g else phi_f(m_low)]
    else:
        ok_bx3_m = ok_bx3_m and odds == []
checker.check(f'7. S_W(3): BX1 unique even-type preimage = phi(2n), x <= {scan_m // 3}',
              ok_bx1_m)
checker.check(f'7. S_W(3): BX3 iff (odd-type preimage exists iff index = 2 mod 3), '
              f'x <= {scan_m // 3}', ok_bx3_m)

sys.exit(checker.finish())
