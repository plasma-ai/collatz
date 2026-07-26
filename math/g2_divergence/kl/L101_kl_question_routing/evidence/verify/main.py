"""V7 attack harness for L101 (Q(KL) routing). Independent implementation.

Attack A (the sharp one): fixed-member lift-extension probe. Lemma F's
three-lift freedom is LOCAL (all three lifts satisfy every BX0-BX3
constraint at the pair (x, O(x))) / design-space freedom. In a FIXED
member the lift is further pinned by BX3 downstream of the forced
propagation: for genuine T at K = 2, sample non-periodic enabled x,
propagate each lift of lambda_2(O(x)) through the backward subtree
(E-ray doubling + Lemma-A at odd steps) and check BX3's iff at every
interior point against the member's true structure. Expected: the local
check passes 3/3 lifts (the lemma, machine-confirmed), while global
extension inside the fixed member survives for the genuine lift ONLY --
documenting that the freedom is design freedom, not relabeling freedom.

Attack B: Ray-Pattern Lemma on S_W (the lemma quantifies over any
BX(eps, 2) member; the filed evidence tests genuine-T rays only).
Both tracks, transported labels index mod 9: alternation, (2, 8, 5)
phase cycle, (1, 2, 0) O-children.

Attack C: cycle-point necessity at S_W's planted cycle {5, 10} (page
asserts it "by conjugacy"; evidence checks genuine T / T_minus only).

Attack D: three-lift local enumeration at K = 7, 8 (past evidence's 6).
"""

import sys

FAIL = []


def check(name, ok):
    print(('  [ok] ' if ok else '  [FAIL] ') + name)
    if not ok:
        FAIL.append(name)


# --- Attack A: fixed-member lift extension, genuine T, K = 2 -----------

def has_odd_pre(n):
    return n % 3 == 2


def odd_pre(n):
    return (2 * n - 1) // 3


def extend_ok(root, lam2_root, depth):
    """Propagate lambda_2 from root through the backward subtree to
    `depth` E/O-steps; return False iff BX3's iff breaks somewhere
    (label says enabled but no odd preimage exists, or vice versa)."""
    stack = [(root, lam2_root, depth)]
    while stack:
        v, lam, d = stack.pop()
        lab_enabled = (lam % 3) == 2
        struct_enabled = has_odd_pre(v)
        if lab_enabled != struct_enabled:
            return False
        if d == 0:
            continue
        stack.append((2 * v, (2 * lam) % 9, d - 1))     # E-child, doubling
        if struct_enabled:
            oc = odd_pre(v)
            lemA1 = ((2 * lam - 1) // 3) % 3            # forced level-1 label
            # the O-child's own lambda_2 has a free trit: try all 3 lifts,
            # child survives if ANY lift extends (design freedom below)
            if not any(extend_ok(oc, lemA1 + 3 * t, d - 1) for t in range(3)):
                return False
    return True


sample = [x for x in range(5, 2000) if x % 3 == 2 and x not in (2,)][:60]
local3 = all(
    len([lo for lo in range(9) if (3 * lo - (2 * (x % 9) - 1)) % 9 == 0]) == 3
    for x in sample)
check('A. local three-lift structure at every sampled enabled x (the lemma)',
      local3)

dichotomy = True
witnesses = []
for x in sample:
    ox = odd_pre(x)
    lifts = [(((2 * (x % 9) - 1) // 3) % 3) + 3 * t for t in range(3)]
    ok_lifts = [lo for lo in lifts if extend_ok(ox, lo, 8)]
    dead_child = (ox % 3 == 0)
    expected = lifts if dead_child else [ox % 9]
    if ok_lifts != expected:
        dichotomy = False
        witnesses.append((x, ox, ok_lifts))
check('A. fixed-member extension (depth 8): live O(x) -> only the genuine '
      'lift survives; dead O(x) (bare ray) -> all three survive -- the '
      'freedom in a FIXED member is exactly the label-inert part'
      + (f' (exceptions: {witnesses[:3]})' if witnesses else ''),
      dichotomy)
# the two non-genuine lifts at x = 8 break within depth 2/4 (documented case)
l2_8 = [lo for lo in (2, 5, 8) if extend_ok(5, lo, 8)]
check('A. documented witness x = 8: lifts {2, 8} of lambda_2(5) break BX3 '
      'downstream; only 5 (genuine) extends', l2_8 == [5])

# --- Attack B: Ray-Pattern on S_W (both tracks) -------------------------

def g(n):
    q, r = divmod(n - 1, 4)
    return 5 * q + r + 1


def g_inv(x):
    q, r = divmod(x - 1, 5)
    return 4 * q + r + 1


def sw_index(x):
    return ('F', x // 5) if x % 5 == 0 else ('G', g_inv(x))


def sw_E(x):
    tr, n = sw_index(x)
    return 10 * n if tr == 'F' else g(2 * n)


def sw_O(x):
    tr, n = sw_index(x)
    m = (2 * n - 1) // 3
    return 5 * m if tr == 'F' else g(m)


def sw_ray_ok(v0, steps=40):
    steering = {2: 1, 8: 2, 5: 0}
    v, seen = v0, []
    for _ in range(steps):
        tr, n = sw_index(v)
        if n % 3 == 0:
            return False
        if n % 3 == 2:
            oc = sw_O(v)
            seen.append((n % 9, sw_index(oc)[1] % 3))
        v = sw_E(v)
    phases = [p for p, _ in seen]
    exp = [2, 8, 5]
    st = exp.index(phases[0])
    return (len(seen) >= steps // 2 - 1
            and all(p == exp[(st + i) % 3] for i, p in enumerate(phases))
            and all(c == steering[p] for p, c in seen))


roots_f = [5 * n for n in range(1, 400) if n % 3 != 0][:80]
roots_g = [g(n) for n in range(1, 400) if n % 3 != 0][:80]
check('B. S_W F-track rays: live-live-dead with predicted phase (80 rays)',
      all(sw_ray_ok(v) for v in roots_f))
check('B. S_W G-track rays: live-live-dead with predicted phase (80 rays)',
      all(sw_ray_ok(v) for v in roots_g))

# --- Attack C: cycle-point necessity at S_W's planted cycle -------------

# x = 10 (index 2, enabled), O(10) = 5, E(5) = 10 = x wraps.
lam_x = 2                                     # lambda_2(10) = index 2 mod 9
lifts = [(((2 * lam_x - 1) // 3) % 3) + 3 * t for t in range(3)]
surv = [lo for lo in lifts
        if (3 * lo - (2 * lam_x - 1)) % 9 == 0
        and (lam_x - 2 * lo) % 9 == 0]        # BX2-even wrap E(5) = 10
check('C. S_W planted cycle x = 10: wrap keeps only the genuine lift '
      'lambda_2(5) = 1 (zero free trits)',
      sw_O(10) == 5 and sw_E(5) == 10 and lifts == [1, 4, 7] and surv == [1])

# --- Attack D: three-lift enumeration at K = 7, 8 ------------------------

for K in (7, 8):
    M = 3**K
    ok = True
    for lam in range(2, M, 3):                # enabled labels only
        lemA = ((2 * lam - 1) // 3) % (M // 3)
        n_sol = sum(1 for t in range(3)
                    if (3 * ((lemA + t * (M // 3)) % M) - (2 * lam - 1)) % M == 0)
        got = ((3 * lemA - (2 * lam - 1)) % M == 0) and n_sol == 3
        if not got:
            ok = False
            break
    check(f'D. K = {K}: all three lifts solve BX2-odd, every enabled label', ok)

print()
print('ATTACKS SURVIVED (A documents design-vs-fixed distinction)'
      if not FAIL else f'{len(FAIL)} ATTACK(S) LANDED')
sys.exit(1 if FAIL else 0)
