"""Full-depth finite tests; float sizes are display-only diagnostics."""
import json
import math
from .arithmetic import BASE, OUT, F, need, WHOLE, PRE, make_source, A, full_trace
def step(x):
    return (3 * x + 1) // 2 if x & 1 else x // 2

def v2(x):
    need(x != 0, 'envelopes: x != 0')
    return (abs(x) & -abs(x)).bit_length() - 1

def v3(x):
    if not x:
        return 10 ** 9
    k = 0
    while x % 3 == 0:
        x //= 3
        k += 1
    return k

def full_envelope(n):
    """Stop only once the exact current-height bound excludes every later win."""
    x, best, witness, s = (n, -1, 0, 0)
    while True:
        d = v2(x + 1)
        score = 3 * d - 2 * s
        if score > best:
            best, witness = (score, s)
        power = 2 * s + best
        if 3 * (x + 1).bit_length() <= power or (x + 1) ** 3 <= 2 ** power:
            return dict(H=n.bit_length(), D=best, at=witness, cutoff=s)
        x = step(x)
        s += 1
        need(s <= 13 * (n + 1).bit_length(), 'envelopes: s <= 13 * (n + 1).bit_length()')

def family():
    rows = []
    for h in range(3, 2049):
        r = full_envelope(2 ** h - 5)
        r['H'] = h
        need(r['D'] == (9 if h == 5 else 6), "envelopes: r['D'] == (9 if h == 5 else 6)")
        rows.append(r)
    need(len(rows) == 2046, 'envelopes: len(rows) == 2046')
    (OUT / 'minus5_family.json').write_text(json.dumps(rows, indent=2))
    records = []
    m = -1
    for r in rows:
        if r['D'] > m:
            records.append(r)
            m = r['D']
    print('minus5 family records', records, flush=True)
    print('selected', [r for r in rows if r['H'] in (80, 160, 256, 512, 1024, 2048)], flush=True)

def p3(j):
    return F(3 ** j) if j >= 0 else F(1, 3 ** (-j))

def extend_cycles(xs, xo, xd, ys, yo, yd):
    """Continue the earlier convergence until both clocks have converged.

    Two further steps exhibit the terminal periodic pair. Every omitted
    future then repeats the same coefficient and value states.
    """
    end = max(len(xs) - 1, len(ys) - 1 + 36) + 2
    for vals, odds, depths, target in ((xs, xo, xd, end), (ys, yo, yd, end - 36)):
        while len(vals) <= target:
            need(vals[-1] in (1, 2), 'envelopes: vals[-1] in (1, 2)')
            odds.append(odds[-1] + vals[-1] % 2)
            vals.append(step(vals[-1]))
            depths.append(3 if vals[-1] == 1 else 1)

def logsize(q):
    if not q:
        return None
    return math.log2(abs(q.numerator)) - math.log2(q.denominator)

def shadow_depths(xs, points):
    a = 3 * max((v2(1 - z) for z in points))
    b = 3 * max((v2(2 - z) for z in points))
    ds = [0] * len(xs)
    need(xs[-1] in (1, 2), 'envelopes: xs[-1] in (1, 2)')
    ds[-1] = max(a, b - 2) if xs[-1] == 1 else max(b, a - 2)
    for i in range(len(xs) - 2, -1, -1):
        ds[i] = max(3 * max((v2(xs[i] - z) for z in points)), ds[i + 1] - 2)
    return ds

def fixture(name, tail):
    n = make_source(WHOLE + tail)
    xs, xo, xd = full_trace(n)
    m = A(xs[36])
    ys, yo, yd = full_trace(m)
    input_steps, output_steps = (len(xs) - 1, len(ys) - 1)
    extend_cycles(xs, xo, xd, ys, yo, yd)
    need(n % 103 == 6 and 0 < m < n and (m % 3 != 0), 'envelopes: n % 103 == 6 and 0 < m < n and (m % 3 != 0)')
    t0, s0 = (len(WHOLE), len(WHOLE) - 36)
    length = min(len(xs) - t0, len(ys) - s0)
    states = []
    for i in range(length):
        t, s = (t0 + i, s0 + i)
        j = 12 + (yo[s] - yo[s0]) - (xo[t] - xo[t0])
        a = p3(j) / 206
        c = xs[t] - (ys[s] + 1) / a
        beta = xs[t] - ys[s] / a
        need(c.denominator % 2 == 1 and c.numerator % 2 == xs[t] % 2, 'envelopes: c.denominator % 2 == 1 and c.numerator % 2 == xs[t] % 2')
        need(beta != -1 or j <= 0, 'envelopes: beta != -1 or j <= 0')
        states.append((j, c, beta))
    rows = []
    i = 0
    while i < length - 1:
        if not ys[s0 + i] & 1:
            i += 1
            continue
        start = i
        L = v2(ys[s0 + i] + 1)
        if i + L >= length:
            break
        st = states[i:i + L + 1]
        jden = v3(st[0][1].denominator)
        tau = next((a for a, z in enumerate(st) if z[1].denominator == 1), None)
        lo = min((z[1] for z in st))
        hi = max((z[1] for z in st))
        negwindow = hi < F(-1, 3)
        if jden and negwindow:
            need(2 ** (tau - 1 if tau is not None else L) * abs(hi) <= 3 ** (jden - 1) * abs(lo), 'envelopes: 2 ** (tau - 1 if tau is not None else L) * abs(hi) <= 3 ** (jden - 1) * abs(lo)')
        rows.append(dict(t=t0 + i, s=s0 + i, L=L, J=st[0][0], j=jden, tau=tau, pole0=str(st[0][1]), pole_log2=logsize(st[0][1]), negative_window=negwindow, small_window=lo > -10 and hi < F(-1, 3), cleared_pole=str(st[tau][1]) if tau is not None else None, D_x=xd[t0 + i], D_y=yd[s0 + i]))
        i += L
    d5 = shadow_depths(xs, [-5, -7, -10])
    c17 = [-17]
    while step(c17[-1]) != c17[0]:
        c17.append(step(c17[-1]))
    d17 = shadow_depths(xs, c17)
    cuts = []
    for t in [len(PRE), t0] + [t0 + i for i in range(length) if yd[s0 + i] <= 12][:1]:
        s = t - 36
        j, c, beta = states[t - t0] if t >= t0 else (None, None, None)
        cuts.append(dict(t=t, s=s, D_x=xd[t], D_y=yd[s], D5=d5[t], D17=d17[t], J=j, pole=str(c), zero_root=str(beta)))
    later = [r for r in rows if r['L'] >= 5]
    expected = {'paid_expanding': (1030, 22), 'even_clearing': (996, 12), 'nested_32': (1087, 43), 'nested_64': (1183, 75), 'nested_128': (1375, 139), 'nested_256': (1759, 267)}
    need((cuts[-1]['s'], cuts[-1]['J']) == expected[name], "envelopes: (cuts[-1]['s'], cuts[-1]['J']) == expected[name]")
    if name.startswith('nested_'):
        q = int(name.split('_')[1])
        need(cuts[1]['D_x'] == 4 and cuts[1]['D5'] == 9 * q, "envelopes: cuts[1]['D_x'] == 4 and cuts[1]['D5'] == 9 * q")
    rec = dict(name=name, source=str(n), companion=str(m), source_bits=n.bit_length(), input_steps=input_steps, output_steps=output_steps, cuts=cuts, paired_input_horizon=len(xs) - 1, paired_output_horizon=len(ys) - 1, runs=rows, large_runs=later, exact_free_positive_J_resets=sum((1 for j, c, b in states if b == -1 and j > 0)), input_depth_max=max(xd), output_depth_max=max(yd))
    (OUT / (name + '.json')).write_text(json.dumps(rec, indent=2))
    print(name, 'cuts', [{k: v for k, v in r.items() if k != 'zero_root'} for r in cuts], flush=True)
    print(name, 'run count', len(rows), 'large runs', len(later), 'integer starts', sum((r['j'] == 0 for r in later)), flush=True)

def fixtures():
    fixture('paid_expanding', '011111110101100110010110010111110111' + '0111')
    fixture('even_clearing', '00101111010001011011000')
    for q in (32, 64, 128, 256):
        fixture('nested_' + str(q), '011' * q + '11111')
