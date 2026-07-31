#!/usr/bin/env python3
"""Exact-integer probe of the burst-cooldown parity word (RDX word witness).

Word: cycles j = 1..NCYC; cycle j = burst (depths 20, ceil(d*log2 3), ...,
L_j levels above entry, all gaps 1) + cooldown block (depth 1, gap 29).
Claims probed, all in exact integers:
  W1  all anchors pd within the word (anchor scores strictly decrease);
  W2  word-level clearances: episode interiors Q = 3*d_next - 2 (> V),
      burst top Q = 1, cooldown anchor Q = 2  (dips at every V >= 2);
  W3  R-A record-ledger identity + depth-supply cap on each episode;
  W4  DIV* proxy: log2 Delta = bitlen(3^O_N + C_N) - N grows without bound,
      with bounded in-cycle drawdown;
  W5  the cylinder lift R_N realizes the word's first N letters under T;
  W6  ones-density of R_N (the tape/access payment diagnostic);
  W7  the lift's TRUE orbit (run to 1): designed anchors' true pd flags and
      true Q values vs word predictions (dips busted by the post-word tail
      or not); LEMMA A bank-direction spot check at the burst-top crash.
"""

D_ENTRY = 20
COOL_GAP = 29
NCYC = 3
L_OF = {1: 4, 2: 5, 3: 6}
V = 50  # display threshold; dips have Q <= 2, so any V >= 2 works


def ceil_log2_pow3(d):
    """least k with 2^k >= 3^d (= ceil(d*log2 3); equality impossible)."""
    t = 3 ** d
    k = t.bit_length() - 1
    while (1 << k) < t:
        k += 1
    return k


# ---- build the word as a list of (depth, gap) blocks -----------------------
blocks = []       # (d, g, tag)
for j in range(1, NCYC + 1):
    L = L_OF[j]
    d = D_ENTRY
    depths = [d]
    for _ in range(L):
        d = ceil_log2_pow3(d)
        depths.append(d)
    for i, dd in enumerate(depths):
        tag = 'entry' if i == 0 else ('top' if i == L else 'mid')
        blocks.append((dd, 1, f'c{j}:{tag}:d={dd}'))
    blocks.append((1, COOL_GAP, f'c{j}:cool'))

word = []         # parity letters
anchors = []      # (rho, depth, tag)
t = 0
for (d, g, tag) in blocks:
    anchors.append((t, d, tag))
    word += [1] * d + [0] * g
    t += d + g
N = len(word)
print(f'word: {N} letters, {len(anchors)} anchors, {NCYC} cycles')

# ---- W1: anchor scores strictly decreasing (=> every anchor pd in-word) ----
scores = [3 * d - 2 * r for (r, d, _) in anchors]
w1 = all(scores[i] > scores[i + 1] for i in range(len(scores) - 1))
print(f'W1 anchor scores strictly decreasing (all pd in-word): {w1}')

# ---- W2: word-level clearances ---------------------------------------------
# decreasing scores => in-word Q_i = max(0, B_{i+1} + 2 e_i), attained at the
# next anchor; verify against the direct future max as a control.
qs = []
for i, (r, d, tag) in enumerate(anchors[:-1]):
    e = r + d
    direct = max(3 * a2 - 2 * (r2 - e) for (r2, a2, _) in anchors[i + 1:])
    q = max(0, direct)
    nxt = max(0, scores[i + 1] + 2 * e)
    assert q == nxt, (i, q, nxt)
    qs.append(q)
ok_int = ok_top = ok_cool = True
for i, (r, d, tag) in enumerate(anchors[:-1]):
    q = qs[i]
    if ':mid' in tag or ':entry' in tag:
        d_next = anchors[i + 1][1]
        ok_int &= (q == 3 * d_next - 2) and (q > V) and (q <= 5 * d)
    elif ':top' in tag:
        ok_top &= (q == 1)
    elif ':cool' in tag:
        ok_cool &= (q == 2)
print(f'W2 episode-interior Q = 3*d_next - 2 > V and <= 5d: {ok_int}')
print(f'W2 burst-top Q == 1 (dip): {ok_top};  cooldown Q == 2 (dip): {ok_cool}')

# ---- W3: R-A ledger identity + depth cap on each episode -------------------
w3 = True
i0 = 0
for j in range(1, NCYC + 1):
    L = L_OF[j]
    ep = anchors[i0:i0 + L + 1]           # entry..top (episode + endpoint)
    s = L
    dd = [a[1] for a in ep]
    rr = [a[0] for a in ep]
    lhs = sum(qs[i0 + h] for h in range(s))
    rhs = 5 * sum(dd) - 3 * dd[0] - 2 * dd[-1] - 2 * (rr[-1] - rr[0])
    cap = sum(dd) <= (rr[-1] - rr[0]) + dd[-1]
    sparse = s * V < lhs
    w3 &= (lhs == rhs) and cap and sparse
    if j == 1:
        print(f'W3 cycle1: s={s} sumQ={lhs} ledger_rhs={rhs} '
              f'sum_d={sum(dd)} span={rr[-1]-rr[0]} cap={cap}')
    i0 += L + 2                            # skip top + cooldown
print(f'W3 R-A identity + depth-supply cap + s*V < sumQ on all episodes: {w3}')

# ---- W4: DIV* proxy ---------------------------------------------------------
C = 0
O = 0
log2_delta = []
for k, w in enumerate(word):
    if w:
        C = 3 * C + (1 << k)
        O += 1
    log2_delta.append(((3 ** O) + C).bit_length() - 1 - (k + 1))
print(f'W4 log2 Delta at cycle ends: '
      f'{[log2_delta[sum(d+g for d,g,_ in blocks[:m]) - 1] for m in (7, 15, 25)]}'
      f'  (block counts 7/15/25 = cycle boundaries)')
print(f'W4 min log2 Delta over last cycle: '
      f'{min(log2_delta[sum(d+g for d,g,_ in blocks[:15]):])}')

# ---- W5/W6: cylinder lift ----------------------------------------------------
Cn = 0
On = 0
for k, w in enumerate(word):
    if w:
        Cn = 3 * Cn + (1 << k)
        On += 1
M = 1 << N
R = (-Cn * pow(3 ** On, -1, M)) % M
if R == 0:
    R = M
x = R
ok_prefix = True
for k in range(N):
    if (x & 1) != word[k]:
        ok_prefix = False
        break
    x = (3 * x + 1) // 2 if (x & 1) else x // 2
print(f'W5 lift R_N ({R.bit_length()} bits) realizes all {N} letters: {ok_prefix}')
print(f'W6 ones(R_N) = {bin(R).count("1")}  density = '
      f'{bin(R).count("1") / R.bit_length():.4f}')

# ---- W7: the lift's true orbit ----------------------------------------------
orbit = [R]
x = R
steps = 0
CAP = 3_000_000
while x != 1 and steps < CAP:
    x = (3 * x + 1) // 2 if (x & 1) else x // 2
    orbit.append(x)
    steps += 1
term = (x == 1)
print(f'W7 lift orbit reaches 1: {term} in {steps} shortcut steps')
if term:
    # extend two tail steps (1 -> 2 -> 1) so suffix maxima are exact
    orbit += [2, 1, 2, 1]
    depth = [(v + 1) & -(v + 1) for v in orbit]
    a = [d.bit_length() - 1 for d in depth]
    B = [3 * a[k] - 2 * k for k in range(len(orbit))]
    # true suffix max of B (finite: B -> -inf; tail included)
    sufmax = [0] * len(B)
    m = -10**18
    for k in range(len(B) - 1, -1, -1):
        m = max(m, B[k])
        sufmax[k] = m
    n_pd_ok = n_pd_bad = 0
    dip_ok = dip_bad = []
    dip_ok, dip_bad, ep_ok, ep_bad = 0, 0, 0, 0
    for i, (r, d, tag) in enumerate(anchors[:-1]):
        true_pd = (B[r] == sufmax[r])
        e = r + d
        true_q = max(0, sufmax[e] + 2 * e)
        if true_pd:
            n_pd_ok += 1
        else:
            n_pd_bad += 1
        if ':top' in tag or ':cool' in tag:
            if true_pd and true_q <= V:
                dip_ok += 1
            else:
                dip_bad += 1
        else:
            if true_pd and true_q > V and true_q >= qs[i]:
                ep_ok += 1
            else:
                ep_bad += 1
    print(f'W7 designed anchors truly pd: {n_pd_ok}/{n_pd_ok + n_pd_bad}')
    print(f'W7 dips surviving on the lift (pd and Q <= {V}): {dip_ok}, '
          f'busted: {dip_bad}')
    print(f'W7 episode anchors surviving (pd, Q > {V}, Q >= word-Q): {ep_ok}, '
          f'failing: {ep_bad}')
    # LEMMA A bank spot check at the three burst-top crashes
    crashes = []
    for i, (r, d, tag) in enumerate(anchors[:-1]):
        if ':top' in tag:
            m_src = (orbit[r] + 1) >> a[r]
            r2, d2, _ = anchors[i + 1]
            m_dst = (orbit[r2] + 1) >> a[r2]
            crashes.append(m_dst > m_src)
    print(f'W7 bank rises at every burst-top crash (LEMMA A sign): '
          f'{all(crashes)} {crashes}')
