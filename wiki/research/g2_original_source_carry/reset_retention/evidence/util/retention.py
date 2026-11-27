"""Native chart exits, complete odd ancestry, and unchanged-bank repairs.

This is a finite test of necessary minimum conditions, not a complete S
minimum. Products are disposable output, never verification inputs from a prior run.
"""
from collections import deque
from fractions import Fraction as F
from pathlib import Path
import json
import sys



def need(c, msg):
    if not c:
        raise RuntimeError(msg)


def T(n):
    return (3*n+1)//2 if n & 1 else n//2


def val(n, p):
    need(n > 0, 'positive valuation')
    if p == 2:
        return (n & -n).bit_length()-1
    e = 0
    while n % p == 0:
        e += 1
        n //= p
    return e


def J(n):
    d = val(n+1, 2)
    return ((n+1) >> d)**9 << d


def core(n):
    """Entire available odd-predecessor chain, not just one predecessor."""
    z = n+1
    v = val(z, 3)
    m = (z//3**v)*2**v-1
    need(m > 0, 'positive original ancestor')
    y = m
    for _ in range(v):
        need(y & 1, 'odd predecessor word')
        y = T(y)
    need(y == n and J(m)*3**(9*v) == J(n)*2**v,
         'literal ancestor and whole price')
    return m, v


def predecessor_floor(n, original_J, depth):
    """All inverse words through depth, plus all odd ancestors at each leaf."""
    seen = {n}
    todo = deque([(n, 0)])
    best = (J(n), n, 0)
    while todo:
        y, dep = todo.popleft()
        c, v = core(y)
        if J(c) < best[0]:
            best = (J(c), c, dep+v)
        if dep == depth:
            continue
        parents = [2*y]
        if y % 3 == 2:
            parents.append((2*y-1)//3)
        for m in parents:
            if m > 0 and m not in seen:
                need(T(m) == y, 'inverse edge')
                seen.add(m)
                todo.append((m, dep+1))
    return best[0] >= original_J, best, len(seen)


def affine_step(a, b, i, j):
    aa = a*F(3**j, 3**i)
    return aa, (3**j*b+j-aa*i)/2


def states_on(a, b, wx, wy):
    need(len(wx) == len(wy), 'equal clocks')
    states = {(a, b)}
    for i, j in zip(wx, wy):
        a, b = affine_step(a, b, int(i), int(j))
        states.add((a, b))
    return states, (a, b)


# Reconstruct the already specified finite chart family, not a larger box.
from affine import search, edges


def chart_union(q):
    paths, targets = search(F(q), 500, 20)
    rev = {s: [] for s in paths}
    for s in paths:
        for nxt, label in edges(*s):
            if nxt in rev:
                rev[nxt].append((s, label))
    root = (F(q), F(0))
    back = {root: ('', '')}
    todo = deque([root])
    while todo:
        ss = todo.popleft()
        tx, ty = back[ss]
        for prv, (i, j) in rev[ss]:
            if prv not in back:
                back[prv] = (str(i)+tx, str(j)+ty)
                todo.append(prv)
    states = {root}
    charts = []
    for state, ux, uy in targets:
        if state not in back:
            continue
        rat = F(q)/state[0]
        k = 0
        while rat > 1:
            rat /= 3
            k += 1
        if rat != 1 or k < 1 or 2**k >= q**9:
            continue
        cx, cy = back[state]
        s1, end1 = states_on(*root, ux, uy)
        s2, end2 = states_on(*state, cx, cy)
        need(end1 == state and end2 == root, 'chart two-reset identity')
        states.update(s1 | s2)
        charts.append(dict(k=k, forward=[ux, uy], back=[cx, cy]))
    return states, charts


def full_D(n):
    best, y = 0, n
    for t in range(15*(n+1).bit_length()+1):
        best = max(best, 3*val(y+1, 2)-2*t)
        y = T(y)
    return best


def bank_trace(q, h, states, ks, horizon, inverse_depth=0):
    n = q*h-1
    orig = J(n)
    sources = [2**k*h-1 for k in ks]
    xs = [3**k*h-1 for k in ks]
    aa = [F(q, 3**k) for k in ks]
    bb = [a-1 for a in aa]
    e = [0 for _ in ks]
    exits = [None if (a, b) in states else 0 for a, b in zip(aa, bb)]
    returns = [[] for _ in ks]
    for k, m, x in zip(ks, sources, xs):
        need(J(m)*q**9 == orig*2**k, 'whole original bank price')
        z = m
        for _ in range(k):
            need(z & 1, 'source initial clock')
            z = T(z)
        need(z == x, 'source fixed initial k steps')
    y = n
    core_fail = inv_fail = forward_fail = None
    min_core_ratio = F(1)
    exact_escapes = []
    for t in range(horizon+1):
        cy, v = core(y)
        jp = J(y)
        cp = J(cy)
        min_core_ratio = min(min_core_ratio, F(cp, orig))
        if jp < orig and forward_fail is None:
            forward_fail = t
        if cp < orig and core_fail is None:
            core_fail = dict(clock=t, value=str(y), ancestor=str(cy), odd_length=v)
        if inverse_depth:
            passed, best, _ = predecessor_floor(y, orig, inverse_depth)
            if not passed and inv_fail is None:
                inv_fail = dict(clock=t, ancestor=str(best[1]), inverse_length=best[2])
        for zidx, k in enumerate(ks):
            need(y == aa[zidx]*xs[zidx]+bb[zidx], 'both actual coordinates')
            need(aa[zidx] == F(q, 3**k)*F(3)**e[zidx], 'original count defect')
            if (aa[zidx], bb[zidx]) not in states and exits[zidx] is None:
                exits[zidx] = t
                exact_escapes.append(dict(k=k, clock=t, a=str(aa[zidx]), b=str(bb[zidx]),
                                          source_value=str(xs[zidx]), input_value=str(y)))
            if exits[zidx] is not None and t > exits[zidx] and (aa[zidx], bb[zidx]) in states:
                if len(returns[zidx]) < 3:
                    returns[zidx].append(t)
        if t == horizon:
            break
        j = y & 1
        for zidx in range(len(ks)):
            i = xs[zidx] & 1
            aa[zidx], bb[zidx] = affine_step(aa[zidx], bb[zidx], i, j)
            e[zidx] += j-i
            xs[zidx] = T(xs[zidx])
        y = T(y)
    return dict(q=q, h=str(h), input=str(n), ks=ks,
                originals=[str(m) for m in sources], depth=val(n+1, 2),
                full_input_D=full_D(n), horizon=horizon,
                exit_clocks=exits, reentry_clocks=returns, exact_escapes=exact_escapes,
                first_forward_failure=forward_fail, first_core_failure=core_fail,
                first_inverse_failure=inv_fail, inverse_depth=inverse_depth,
                minimum_core_ratio=str(min_core_ratio))


def q5_guard(h):
    s = val(h, 2)
    h1 = 3**s*(h >> s)
    # After maximal OO, the C/D bridge is valid iff h1 == 7 mod16.
    xx, yy = 3*h1-1, 5*h1-1
    wx, wy = '', ''
    for _ in range(4):
        wx += str(xx & 1)
        wy += str(yy & 1)
        xx, yy = T(xx), T(yy)
    valid = wx == '0010' and wy == '0101'
    need(valid == (h1 % 16 == 7), 'complete first-return binary guard')
    row = dict(s=s, u=str(h >> s), h1_mod16=h1 % 16, return_valid=valid,
               actual_words=[wx, wy])
    if not valid:
        return row
    w = (9*h1+1)//16
    need(xx == w and yy == 5*w, 'even reset integer')
    r = val(w, 2)
    w0 = w >> r
    R = (-777*pow(81, -1, 2048)) % 2048
    xx, yy = w0, 5*w0
    wx, wy = '', ''
    for _ in range(11):
        wx += str(xx & 1)
        wy += str(yy & 1)
        xx, yy = T(xx), T(yy)
    valid2 = wx == '11101010000' and wy == '11000000101'
    need(valid2 == (w0 % 2048 == R), 'complete outward binary guard')
    row.update(r=r, w0_mod2048=w0 % 2048, required_mod2048=R,
               outward_valid=valid2, outward_actual_words=[wx, wy])
    if valid2:
        hn = (81*w0+777)//2048
        need(xx == 3*hn-1 and yy == 5*hn-1, 'same-original next reset')
        need(val(hn, 3) == 1, 'exact ternary content at next reset')
        row['next_h'] = str(hn)
    return row


all_rows, summaries = [], []
for q in (5, 7, 11, 13, 17, 19):
    states, charts = chart_union(q)
    ks = sorted(set(c['k'] for c in charts))
    need(ks, 'acquired chart bank nonempty')
    # Fix the first common odd-run length, then test every odd residue mod 32.
    # h=2 mod3 makes the q=5 originals explicitly three-divisible.
    residue_rows = []
    for u0 in range(1, 32, 2):
        found = None
        for j in range(48):
            u = u0+32*j
            h = 2**20*u
            if (q*h-1) % 3 == 2:
                continue
            row = bank_trace(q, h, states, ks, 48)
            if all(t is not None and t <= 40 for t in row['exit_clocks']) and row['first_core_failure'] is None:
                found = row
                break
        residue_rows.append(dict(u_mod32=u0, found=found))
    passing = [r['found'] for r in residue_rows if r['found']]
    # Stronger repair: all inverse paths through six steps at every cut,
    # with the whole odd-ancestor chain added at every visited node.
    strong = None
    for r in passing:
        z = bank_trace(q, int(r['h']), states, ks, 48, inverse_depth=6)
        if z['first_inverse_failure'] is None and z['full_input_D'] == 60:
            strong = z
            break
    summaries.append(dict(q=q, chart_ks=ks, union_states=len(states),
                          escape_residues_with_core_floor=len(passing),
                          strong_witness=strong, charts=charts))
    all_rows.append(dict(q=q, residue_tests=residue_rows))
    print('q', q, 'states', len(states), 'ks', ks, 'escape classes', len(passing),
          'inverse-floor pd witness', strong is not None, flush=True)

guards = [q5_guard(2**s*u) for s in (2, 3, 8, 20) for u in range(1, 32, 2)]
old = json.loads(Path(sys.argv[2]).read_text())
states5, charts5 = chart_union(5)
ks5 = sorted(set(c['k'] for c in charts5))
buffered = old['rows'][-1]
long_row = bank_trace(5, int(buffered['h']), states5, ks5,
                      buffered['head_length']+24)
print('buffered unchanged bank', long_row['exit_clocks'],
      'core failure', long_row['first_core_failure'], flush=True)

out = dict(scope='Finite ordinary original tests, not complete global minima.',
           chart_banks=summaries, residue_tests=all_rows, q5_guards=guards,
           buffered_original=long_row)
Path(sys.argv[1]).write_text(json.dumps(out, indent=1)+'\n')
