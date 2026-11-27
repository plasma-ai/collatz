"""Minimal DFA sizes of the odd-step levels L_r = {n>=1 : n reaches 1 with <= r odd steps}
under T(n)=n/2, (a n + b)/2 for odd n (a=3,b=1 is Collatz; a=3,b=-1 and a=5,b=1 controls).
Words: binary LSB-first, canonical (last symbol 1). Exact construction:
L_r = 0^* (1 + {m odd, m>1 : a m + b in L_{r-1}}), L_0 = 0^* 1.
Also checks each DFA against brute-force membership up to a bound."""
import sys, json

def minimize(n_states, delta, acc, init):
    reach = {init}
    st = [init]
    while st:
        q = st.pop()
        for c in (0, 1):
            r = delta[q][c]
            if r not in reach:
                reach.add(r)
                st.append(r)
    reach = sorted(reach)
    cls = {q: 1 if q in acc else 0 for q in reach}
    while True:
        sig = {q: (cls[q], cls[delta[q][0]], cls[delta[q][1]]) for q in reach}
        ids = {}
        new = {q: ids.setdefault(sig[q], len(ids)) for q in reach}
        if len(ids) == len(set(cls.values())):
            cls = new
            break
        cls = new
    k = len(set(cls.values()))
    nd = [None] * k
    nacc = set()
    for q in reach:
        nd[cls[q]] = (cls[delta[q][0]], cls[delta[q][1]])
        if q in acc:
            nacc.add(cls[q])
    return (k, nd, nacc, cls[init])

def run(D, w):
    k, d, acc, q = D
    for c in w:
        q = d[q][c]
    return q

def level_dfa(prev, a, b):
    k, d, acc, q0 = prev

    def flush(q, c):
        if c < 0:
            return None
        while c:
            q = d[q][c & 1]
            c >>= 1
        return q
    states = {}
    order = []
    trans = []

    def sid(x):
        if x not in states:
            states[x] = len(order)
            order.append(x)
            trans.append(None)
        return states[x]
    SINK = sid('sink')
    START = sid('start')
    todo = [START]
    seen = {SINK, START}
    acc_set = set()
    while todo:
        s = todo.pop()
        x = order[s]
        if x == 'sink':
            trans[s] = (SINK, SINK)
            continue
        outs = []
        for bit in (0, 1):
            if x == 'start':
                if bit == 0:
                    y = 'start'
                else:
                    v = a * 1 + b
                    y = ('m', q0, v, True)
            else:
                _, q, c, isone = x
                v = a * bit + c
                y = None
            if x != 'start':
                o = v & 1
                nc = v >> 1
                y = ('m', d[q][o], nc, False)
            elif bit == 1:
                y = ('pend', q0, a + b)
            outs.append(y)
        res = []
        for y in outs:
            if y == 'start':
                res.append(START)
                continue
            if y[0] == 'pend':
                _, q, v = y
                o = v & 1
                nc = v >> 1
                y = ('m', d[q][o], nc, True)
            t = sid(y)
            if t not in seen:
                seen.add(t)
                todo.append(t)
            res.append(t)
        trans[s] = tuple(res)
    return (order, trans, states)

def build_level_dfa(prev, a, b):
    k, d, acc, q0 = prev
    states = {}
    order = []
    trans = []

    def sid(x):
        if x not in states:
            states[x] = len(order)
            order.append(x)
            trans.append(None)
        return states[x]
    SINK = sid(('sink',))
    START = sid(('start',))
    todo = [START]
    seen = {SINK, START}
    while todo:
        s = todo.pop()
        x = order[s]
        if x[0] == 'sink':
            trans[s] = (SINK, SINK)
            continue
        res = []
        for bit in (0, 1):
            if x[0] == 'start':
                if bit == 0:
                    res.append(START)
                    continue
                v = a + b
                isone = True
                q = q0
            else:
                _, q, c, isone, last = x
                v = a * bit + c
                isone = False
            o = v & 1
            nc = v >> 1
            if abs(nc) > 64:
                res.append(SINK)
                continue
            y = ('m', d[q][o], nc, isone, bit)
            t = sid(y)
            if t not in seen:
                seen.add(t)
                todo.append(t)
            res.append(t)
        trans[s] = tuple(res)
    accs = set()
    for x, s in states.items():
        if x[0] != 'm':
            continue
        _, q, c, isone, last = x
        if last != 1:
            continue
        if isone:
            accs.add(s)
            continue
        if c < 0:
            continue
        qq = q
        cc = c
        while cc:
            qq = d[qq][cc & 1]
            cc >>= 1
        if qq in acc:
            accs.add(s)
    return minimize(len(order), trans, accs, START)

def brute_levels(a, b, N, R, cap=10 ** 7):
    lv = {}
    for n in range(1, N + 1):
        m = n
        odd = 0
        steps = 0
        ok = False
        seen = set()
        while steps < 100000:
            if m == 1:
                ok = True
                break
            if m in seen or m > cap * N:
                break
            seen.add(m)
            if m % 2:
                m = (a * m + b) // 2
                odd += 1
            else:
                m //= 2
            steps += 1
        lv[n] = odd if ok else None
    return lv

def word(n):
    w = []
    while n:
        w.append(n & 1)
        n >>= 1
    return w

def main(a, b, R, N):
    L0 = minimize(3, [(0, 1), (2, 2), (2, 2)], {1}, 0)
    lv = brute_levels(a, b, N, R)
    out = []
    D = L0
    for r in range(0, R + 1):
        if r > 0:
            D = build_level_dfa(D, a, b)
        bad = [n for n in range(1, N + 1) if (run(D, word(n)) in D[2]) != (lv[n] is not None and lv[n] <= r)]
        out.append({'r': r, 'min_dfa_states_incl_sink': D[0], 'mismatch_upto_N': len(bad), 'first_mismatch': bad[:5]})
        print(json.dumps(out[-1]), flush=True)
        if D[0] > 400000:
            break
    return out
if __name__ == '__main__':
    a, b, R, N = map(int, sys.argv[1:5])
    res = main(a, b, R, N)
    json.dump({'a': a, 'b': b, 'levels': res}, open(sys.argv[5], 'w'), indent=1)
