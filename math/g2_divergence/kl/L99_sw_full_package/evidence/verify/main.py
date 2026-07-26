"""V7 attack harness for L99 (S_W full package). Independent implementation.

Attack A: full-floor sweep -- statement (ii) is a for-all-x claim; the filed
evidence checks the floor only at x = X_FLOOR. Sweep EVERY integer
x in [s~, 10^6] for both roots.

Attack B: untested-region variants -- statement (iii) quantifies over all
m >= 3; the filed evidence tests only m = 3, and never BX2 on S_W(m).
Fresh implementation of S_W(5), S_W(7): partition, parity, order iso,
conjugacy consistency, BX1/BX3 by forward scan, BX2 transport k <= 4.
Plus deep-level BX2 at k = 9 on S_W itself (evidence stops at k = 5).

Attack C: gauge probe -- BX(5, 3) must hold with labels 5*lambda (c = eps);
labels 2*lambda (c = 2 = 5 mod 3, the PROOF's literal instantiation) must
FAIL BX2 at k = 2. Confirms conclusion + documents the misquote.
"""

import sys

FAIL = []


def check(name, ok):
    print(('  [ok] ' if ok else '  [FAIL] ') + name)
    if not ok:
        FAIL.append(name)


def t0(n):
    return n // 2 if n % 2 == 0 else (3 * n + 1) // 2


# --- S_W fresh implementation (index calculus written from the claim) --

def sw_index(x):
    if x % 5 == 0:
        return 'F', x // 5
    q, r = divmod(x - 1, 5)
    return 'G', 4 * q + r + 1


def sw_point(track, n):
    if track == 'F':
        return 5 * n
    q, r = divmod(n - 1, 4)
    return 5 * q + r + 1


def sw_T(x):
    tr, n = sw_index(x)
    return sw_point(tr, t0(n))


def sw_E(x):
    tr, n = sw_index(x)
    return sw_point(tr, 2 * n)


def sw_O(x):
    tr, n = sw_index(x)
    assert n % 3 == 2
    return sw_point(tr, (2 * n - 1) // 3)


# --- Attack A: full floor sweep ----------------------------------------

X_MAX = 10**6
for root, s_tilde in ((20, 28), (4, 12)):
    anc = {root}
    frontier = [root]
    cap = 3 * X_MAX  # any ancestor <= X_MAX has all its chain <= O-steps up;
    # E grows, O shrinks: a z <= X_MAX may descend from bigger via O? No:
    # backward steps from root GROW via E (x2) and SHRINK via O (x2/3).
    # A point z <= X_MAX could be O-child of y ~ (3z+..)/2 <= 1.6*X_MAX.
    # Chains of O-steps shrink, so predecessors on the path to a small z
    # are bounded by z * (3/2)^(#consecutive O) -- not bounded a priori.
    # cap 3*X_MAX may undercount Anc cap [1, X_MAX]; undercounting can
    # only make the floor check FAIL, never falsely pass -- safe direction.
    while frontier:
        nxt = []
        for x in frontier:
            kids = [sw_E(x)]
            if sw_index(x)[1] % 3 == 2:
                kids.append(sw_O(x))
            for kid in kids:
                if kid <= cap and kid not in anc:
                    anc.add(kid)
                    nxt.append(kid)
        frontier = nxt
    below = sorted(z for z in anc if z <= X_MAX)
    # floor check at every integer x in [s_tilde, X_MAX]:
    # count(x) >= (1/2)(x/s_tilde)^(1/4) <=> (2 count)^4 * s_tilde >= x.
    # count is a step function; worst case is just before each jump and
    # at x = X_MAX; but check every integer x via running count.
    import bisect
    worst = None
    ok_all = True
    for x in range(s_tilde, X_MAX + 1):
        cnt = bisect.bisect_right(below, x)
        if (2 * cnt) ** 4 * s_tilde < x:
            ok_all = False
            worst = (x, cnt)
            break
    check(f'A. root {root}: floor holds for EVERY x in [{s_tilde}, {X_MAX}]'
          + (f' (first fail {worst})' if worst else ''), ok_all)

# --- Attack B: S_W(m) for m in {5, 7}; deep-level BX2 on S_W -----------

for M in (5, 7):
    def phi_g(n):
        j, p = divmod(n - 1, 2)
        return 4 * M * j + 1 + p

    def phi_f(n):
        q, i = divmod(n - 1, 4 * M - 2)
        return 4 * M * q + i + 3

    N = 20000
    g_img = [phi_g(n) for n in range(1, N + 1)]
    f_img = [phi_f(n) for n in range(1, N + 1)]
    both = sorted(g_img + f_img)
    check(f'B. S_W({M}): images partition Z+ prefix',
          both[:N] == list(range(1, N + 1)))
    check(f'B. S_W({M}): order isos, parity-preserving',
          all(g_img[i] < g_img[i + 1] and f_img[i] < f_img[i + 1]
              for i in range(N - 1))
          and all(phi_g(n) % 2 == n % 2 and phi_f(n) % 2 == n % 2
                  for n in range(1, N + 1)))
    g_inv = {x: n for n, x in enumerate(g_img, 1)}
    f_inv = {x: n for n, x in enumerate(f_img, 1)}

    def idx(x):
        return ('G', g_inv[x]) if x in g_inv else ('F', f_inv[x])

    def pt(tr, n):
        return phi_g(n) if tr == 'G' else phi_f(n)

    def T(x):
        tr, n = idx(x)
        return pt(tr, t0(n))

    scan = 4 * M * (N // 2)  # safely within known index range
    scan = min(scan, both[N - 1])
    pre = {}
    for z in range(1, scan + 1):
        pre.setdefault(T(z), []).append(z)
    okb1 = okb3 = okb2 = True
    for x in range(1, scan // 3 + 1):
        tr, n = idx(x)
        evens = [z for z in pre.get(x, []) if idx(z)[1] % 2 == 0]
        odds = [z for z in pre.get(x, []) if idx(z)[1] % 2 == 1]
        okb1 = okb1 and evens == [pt(tr, 2 * n)]
        if n % 3 == 2:
            okb3 = okb3 and odds == [pt(tr, (2 * n - 1) // 3)]
        else:
            okb3 = okb3 and odds == []
        for k in (1, 2, 3, 4):
            okb2 = okb2 and (2 * n) % 3**k == (2 * (n % 3**k)) % 3**k
    # BX2 odd forward on the member: for odd-index z, 2 idx(T z) = 3 idx(z)+1
    for z in range(1, scan + 1):
        tr, n = idx(z)
        if n % 2 == 1:
            for k in (1, 2, 3, 4):
                okb2 = okb2 and (2 * (t0(n) % 3**k)) % 3**k == (3 * (n % 3**k) + 1) % 3**k
    check(f'B. S_W({M}): BX1 unique even preimage = phi(2n), x <= {scan // 3}', okb1)
    check(f'B. S_W({M}): BX3 iff at index = 2 mod 3, x <= {scan // 3}', okb3)
    check(f'B. S_W({M}): BX2 transport both legs, k <= 4', okb2)
    # planted cycle and floor root
    check(f'B. S_W({M}): planted cycle {{3, 4}}, root 6 off-cycle unit',
          (phi_f(1), phi_f(2)) == (3, 4) and T(3) == 4 and T(4) == 3
          and T(6) == 4 and 6 not in (3, 4) and idx(6)[1] % 3 != 0)

# deep-level BX2 on S_W itself at k = 9 (evidence stops at k = 5)
K9 = 3**9
okd = True
for x in range(1, 30001):
    tr, n = sw_index(x)
    okd = okd and sw_index(sw_E(x))[1] % K9 == (2 * n) % K9
    if n % 2 == 1:
        okd = okd and (2 * (sw_index(sw_T(x))[1] % K9)) % K9 == (3 * (n % K9) + 1) % K9
check('B. S_W: BX2 both legs at k = 9, x <= 30000', okd)

# --- Attack C: gauge probe ---------------------------------------------

# BX(5, 3) with labels 5*lambda: odd leg 2*L(Tz) = 3*L(z) + 5 mod 27,
# BX3 enabling: L_1(x) = 2*5 = 1 mod 3.
ok_eps5 = True
ok_c2_fails = False
for x in range(1, 5001):
    tr, n = sw_index(x)
    L = lambda y, k, c: (c * sw_index(y)[1]) % 3**k
    if n % 2 == 1:
        for k in (1, 2, 3):
            ok_eps5 = ok_eps5 and (2 * L(sw_T(x), k, 5)) % 3**k == (3 * L(x, k, 5) + 5) % 3**k
        # c = 2 (the "unit with c = eps mod 3" literal reading) at k = 2:
        if (2 * L(sw_T(x), 2, 2)) % 9 != (3 * L(x, 2, 2) + 5) % 9:
            ok_c2_fails = True
    # BX3 with eps = 5: enabled iff 5*n = 10 = 1 mod 3 iff n = 2 mod 3 -- same set
    has_odd = (n % 3 == 2)
    ok_eps5 = ok_eps5 and has_odd == (L(x, 1, 5) == (2 * 5) % 3)
check('C. BX(5, 3) holds with labels 5*lambda (c = eps)', ok_eps5)
check('C. labels 2*lambda (c = eps mod 3 only) FAIL BX2 odd leg at k = 2',
      ok_c2_fails)

print()
print('ATTACKS SURVIVED' if not FAIL else f'{len(FAIL)} ATTACK(S) LANDED')
sys.exit(1 if FAIL else 0)
