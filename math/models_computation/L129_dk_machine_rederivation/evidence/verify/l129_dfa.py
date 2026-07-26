"""L129: independent third DFA construction for enc(D_k) + legs.

Written from the L129 statement text alone (before reading its PROOF
or evidence). Construction — residual-descriptor consing:
  - trichotomy per class s mod 2^k: at level j with class data
    (a_j, rho_j), d_j = 2^j - m^{a_j} != 0; dip at j <=> n d_j >
    rho_j; for d>0 a ray in u (n = s + 2^k u), for d<0 & rho<0 a
    down-set in u; the class tail set is A_s = [0,P] cup [T,inf).
  - tail automaton on descriptors (P, T, last-digit): reading d maps
    P -> floor((P-d)/2), T -> max(0, ceil((T-d)/2)); accept iff
    last = 1 and 0 in A. Closed finite system; Moore-minimized.
  - prefix layer (i, v), i <= k: accept iff i>=1, v >= 2^{i-1}, and
    sigma(v) <= k; depth-k children enter the tail system; acyclic,
    so exact minimization = bottom-up consing on (acc, c0, c1).
  - final Moore pass over the combined quotient (catches
    prefix-vs-tail merges); count = minimal complete DFA size.

Usage: python3 l129_dfa.py [--quick]
"""

import sys
import time


def sigma_le(n, m, b, k):
    """sigma(n) <= k by direct T-orbit simulation (n >= 1)."""
    x = n
    for _ in range(k):
        x = (m * x + b) // 2 if x & 1 else x // 2
        if x < n:
            return True
    return False


def class_data(s, m, b, k):
    """Tail set A_s = [0, P] cup [T, inf) over u for class s mod 2^k.

    Returns (P, T): P = -1 means no down-set part; T = None means no
    ray part; the pair ('ALL',) is normalized later.
    """
    N = s + (1 << k)          # representative fixing parities j <= k
    x = N
    a, rho = 0, 0
    P, T = -1, None
    for j in range(1, k + 1):
        if x & 1:
            x = (m * x + b) // 2
            rho = m * rho + b * (1 << (j - 1))
            a += 1
        else:
            x //= 2
        d = (1 << j) - m ** a
        assert d != 0, 'trichotomy d = 0 hit'
        if d > 0:
            # n d > rho <=> u > (rho - s d)/(d 2^k); floor+1, clamp >= 0
            U = (rho - s * d) // (d << k) + 1
            if U < 0:
                U = 0
            T = U if T is None else min(T, U)
        elif rho < 0:
            # dip <=> n < rho/d <=> n <= ceil(rho/d) - 1 = B
            q, r = divmod(rho, d)
            B = q + (1 if r else 0) - 1
            if B >= s:
                P = max(P, (B - s) >> k)
    return P, T


def norm_desc(P, T):
    """Canonical descriptor; 'ALL' when the two parts touch."""
    if T is not None and T <= (P if P >= 0 else -1) + 1:
        return 'ALL'
    return (P, T)


def desc_step(desc, d):
    """Descriptor transition reading digit d."""
    if desc == 'ALL':
        return 'ALL'
    P, T = desc
    P2 = (P - d) // 2 if P >= 0 else -1
    T2 = None if T is None else max(0, -(-(T - d) // 2))
    return norm_desc(P2, T2)


def desc_zero_in(desc):
    if desc == 'ALL':
        return True
    P, T = desc
    return P >= 0 or T == 0


def build_and_minimize(m, b, k):
    """Return (minimal complete DFA size, eval function)."""
    # sigma table for v in [1, 2^k)
    sig = [False] * (1 << k)
    for v in range(1, 1 << k):
        sig[v] = sigma_le(v, m, b, k)

    # class descriptors
    descs = [norm_desc(*class_data(s, m, b, k)) for s in range(1 << k)]

    # ---- tail system: states (desc, last), BFS closure ----
    tail_ids = {}
    tail_list = []

    def tid(desc, last):
        key = (desc, last)
        if key not in tail_ids:
            tail_ids[key] = len(tail_list)
            tail_list.append(key)
        return tail_ids[key]

    frontier = []
    for desc in set(descs):
        for d in (0, 1):
            frontier.append(tid(desc_step(desc, d), d))
    seen = set(frontier)
    while frontier:
        nxt = []
        for t in frontier:
            desc, last = tail_list[t]
            for d in (0, 1):
                t2 = tid(desc_step(desc, d), d)
                if t2 not in seen:
                    seen.add(t2)
                    nxt.append(t2)
        frontier = nxt
    nt = len(tail_list)
    t_acc = [last == 1 and desc_zero_in(desc) for desc, last in tail_list]
    t_trans = [[tail_ids[(desc_step(desc, d), d)] for d in (0, 1)]
               for desc, last in tail_list]

    # Moore-minimize the tail system
    cls = [1 if a else 0 for a in t_acc]
    while True:
        sigs = {}
        new = [0] * nt
        for i in range(nt):
            key = (cls[i], cls[t_trans[i][0]], cls[t_trans[i][1]])
            if key not in sigs:
                sigs[key] = len(sigs)
            new[i] = sigs[key]
        if new == cls:
            break
        cls = new
    n_tcls = len(set(cls))
    # tail-class transition table + acceptance
    tc_trans = {}
    tc_acc = {}
    for i in range(nt):
        c = cls[i]
        tc_trans[c] = (cls[t_trans[i][0]], cls[t_trans[i][1]])
        tc_acc[c] = t_acc[i]

    # ---- prefix layers, bottom-up consing ----
    # node ids: ('t', tail_class) or ('p', cons_id); cons table maps
    # (acc, child0, child1) -> cons_id
    cons = {}

    def cons_id(acc_bit, c0, c1):
        key = (acc_bit, c0, c1)
        if key not in cons:
            cons[key] = len(cons)
        return ('p', cons[key])

    # depth k layer
    layer = {}
    for v in range(1 << k):
        acc_bit = v >= (1 << (k - 1)) and sig[v]
        c0 = ('t', cls[tail_ids[(desc_step(descs[v], 0), 0)]])
        c1 = ('t', cls[tail_ids[(desc_step(descs[v], 1), 1)]])
        layer[v] = cons_id(acc_bit, c0, c1)
    # depths k-1 .. 0
    for i in range(k - 1, -1, -1):
        newlayer = {}
        for v in range(1 << i):
            acc_bit = i >= 1 and v >= (1 << (i - 1)) and sig[v]
            newlayer[v] = cons_id(acc_bit, layer[v], layer[v + (1 << i)])
        layer = newlayer
    root = layer[0]

    # ---- combined quotient automaton ----
    # enumerate: prefix cons entries + tail classes
    p_keys = {v: kkey for kkey, v in cons.items()}
    n_p = len(cons)
    total = n_p + n_tcls
    tcls_index = {c: n_p + idx for idx, c in
                  enumerate(sorted(set(cls)))}

    def node_index(node):
        return node[1] if node[0] == 'p' else tcls_index[node[1]]

    T2 = [[0, 0] for _ in range(total)]
    A2 = [False] * total
    for pid_, key in p_keys.items():
        acc_bit, c0, c1 = key
        A2[pid_] = acc_bit
        T2[pid_][0] = node_index(c0)
        T2[pid_][1] = node_index(c1)
    for c, idx in tcls_index.items():
        A2[idx] = tc_acc[c]
        T2[idx][0] = tcls_index[tc_trans[c][0]]
        T2[idx][1] = tcls_index[tc_trans[c][1]]

    # final Moore pass on the combined machine
    cls2 = [1 if a else 0 for a in A2]
    while True:
        sigs = {}
        new = [0] * total
        for i in range(total):
            key = (cls2[i], cls2[T2[i][0]], cls2[T2[i][1]])
            if key not in sigs:
                sigs[key] = len(sigs)
            new[i] = sigs[key]
        if new == cls2:
            break
        cls2 = new

    # reachable classes from root
    start = cls2[node_index(root)]
    # build class transition map
    ctrans = {}
    for i in range(total):
        ctrans[cls2[i]] = (cls2[T2[i][0]], cls2[T2[i][1]])
    reach_cls = {start}
    stack = [start]
    while stack:
        c = stack.pop()
        for c2 in ctrans[c]:
            if c2 not in reach_cls:
                reach_cls.add(c2)
                stack.append(c2)
    size = len(reach_cls)

    # eval function on the ORIGINAL (unminimized) machine
    def accepts(word):
        node = root
        for ch in word:
            d = 1 if ch == '1' else 0
            if node[0] == 'p':
                key = p_keys[node[1]]
                node = key[1 + d]
            else:
                node = ('t', tc_trans[node[1]][d])
        if node[0] == 'p':
            return p_keys[node[1]][0]
        return tc_acc[node[1]]

    return size, accepts


def enc(n):
    return bin(n)[2:][::-1]


def leg_sizes_and_oracle(m, b, kmax, oracle_span_pow=2):
    sizes = {}
    for k in range(1, kmax + 1):
        t0 = time.time()
        size, accepts = build_and_minimize(m, b, k)
        sizes[k] = size
        # oracle: exhaustive n up to 2^{k+span} (trimmed at large k)
        span = oracle_span_pow if k <= 14 else 1
        hi = 1 << (k + span)
        bad = 0
        for n in range(1, hi):
            if accepts(enc(n)) != sigma_le(n, m, b, k):
                bad += 1
                if bad < 4:
                    print(f'    ORACLE MISMATCH k={k} n={n}')
        status = 'oracle exact' if bad == 0 else f'{bad} MISMATCHES'
        print(f'  ({m},{b:+d}) k={k}: minimal complete DFA = {size} '
              f'[{status} to {hi}]  ({time.time() - t0:.1f}s)')
        if bad:
            raise AssertionError('oracle mismatch')
    return sizes


def leg_trichotomy():
    print('== trichotomy (iii): exhaustive identity + piece census ==')
    # identity at m in {3,5,7}, both b, j <= 10, n <= 2^13
    for m in (3, 5, 7):
        for b in (1, -1):
            for n in range(1, 1 << 13):
                x = n
                a, rho = 0, 0
                for j in range(1, 11):
                    if x & 1:
                        x = (m * x + b) // 2
                        rho = m * rho + b * (1 << (j - 1))
                        a += 1
                    else:
                        x //= 2
                    d = (1 << j) - m ** a
                    assert (x < n) == (n * d > rho), \
                        f'trichotomy identity FAILS m={m} b={b} n={n} j={j}'
                    if b > 0:
                        assert rho >= 0, 'b>0 rho>=0 FAILS'
            print(f'  m={m} b={b:+d}: T^j(n)<n <=> n d_j > rho_j exact '
                  f'(n < 2^13, j <= 10); b>0 => rho >= 0 checked')
    # piece census at (3,-1), levels j <= 12
    m, b = 3, -1
    total = 0
    inhabited = 0
    onemember = True
    first = None
    first_interval = None
    for j in range(1, 13):
        for s in range(1 << j):
            N = s + (1 << j)
            x, a, rho = N, 0, 0
            for i in range(1, j + 1):
                if x & 1:
                    x = (m * x + b) // 2
                    rho = m * rho + b * (1 << (i - 1))
                    a += 1
                else:
                    x //= 2
            d = (1 << j) - m ** a
            if d < 0 and rho < 0:
                q, r = divmod(rho, d)
                B = q + (1 if r else 0) - 1
                if B >= 1:
                    total += 1          # interval reading: [1, B] nonempty
                    if first_interval is None:
                        first_interval = (j, s, B)
                lo = s if s >= 1 else (1 << j)
                if lo <= B:
                    inhabited += 1      # class-member reading
                    members = list(range(lo, B + 1, 1 << j))
                    onemember &= len(members) == 1
                    if first is None:
                        first = (j, s, members)
    print(f'  (3,-1) piece census j <= 12: {total} interval-nonempty '
          f'pieces (statement: 1,755); {inhabited} contain a member of '
          f'their own class; every inhabited piece has exactly one '
          f'member: {onemember}')
    print(f'  first interval-nonempty piece: {first_interval}; first '
          f'inhabited piece: {first} (statement: level 3, class 2 mod 8, '
          f'piece {{2}})')
    return total, first


def leg_mutation():
    print('== mutation: corrupted descriptor must break the oracle ==')
    import types
    m, b, k = 3, 1, 6
    size, accepts = build_and_minimize(m, b, k)
    # global sabotage: shift every ray threshold by +1 via monkeypatch
    orig = class_data

    def bad_class_data(s, mm, bb, kk):
        P, T = orig(s, mm, bb, kk)
        return P, (None if T is None else T + 1)
    globals()['class_data'] = bad_class_data
    _, accepts_bad = build_and_minimize(m, b, k)
    globals()['class_data'] = orig
    diff = sum(1 for n in range(1, 1 << (k + 3))
               if accepts(enc(n)) != accepts_bad(enc(n)))
    print(f'  sabotaged build differs on {diff} of {(1 << (k + 3)) - 1} '
          f'inputs (must be > 0)')
    assert diff > 0
    return True


def main():
    quick = '--quick' in sys.argv
    t0 = time.time()
    DP = {2: 5, 4: 7, 6: 10, 8: 25, 10: 38, 12: 75, 14: 118,
          16: 352, 18: 645}
    kmax31 = 10 if quick else 18
    print(f'== (3,+1): minimal sizes k <= {kmax31} ==')
    sizes = leg_sizes_and_oracle(3, 1, kmax31)
    for kk, expect in DP.items():
        if kk <= kmax31:
            got = sizes[kk]
            mark = 'MATCH' if got == expect else f'MISMATCH (page {expect})'
            print(f'  DP diff k={kk}: mine {got} — {mark}')
    if not quick:
        print('== (3,-1): minimal sizes k <= 12 ==')
        s31 = leg_sizes_and_oracle(3, -1, 12)
        print('== (5,+1): minimal sizes k <= 12 ==')
        s51 = leg_sizes_and_oracle(5, 1, 12)
        print(f'  tables: (3,-1) {s31}')
        print(f'          (5,+1) {s51}')
    leg_trichotomy()
    leg_mutation()
    print(f'TOTAL {time.time() - t0:.1f}s')


if __name__ == '__main__':
    main()
