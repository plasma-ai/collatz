"""Exact all-sign entry maps and complete selected-history transport checks."""

import runpy
from fractions import Fraction
from pathlib import Path

AREA = Path(__file__).resolve().parents[3]
LIB = runpy.run_path(str(AREA / 'L4874_half_source_normalized_price/evidence/util/checks.py'))
require, step, v2 = LIB['require'], LIB['step'], LIB['v2']
complete_pair = LIB['complete_pair']


def data(x, y, a):
    p, q = 3**max(a, 0), 3**max(-a, 0)
    b = q*x-p*y
    return p, q, b, b+q-p


def entry_constant(a, f, e):
    p, q = 3**max(a, 0), 3**max(-a, 0)
    if (f, e) == (0, 0):
        return p-q
    if (f, e) == (1, 0):
        return p if a >= 0 else 1
    if (f, e) == (0, 1):
        return -1 if a > 0 else -q
    raise ValueError('a common odd step is not an entry')


def inspect(n):
    states, tail = complete_pair(n, cap=20000)
    period = len(states)-tail

    def at(t):
        return states[t] if t < len(states) else states[tail+(t-tail) % period]

    K = max(abs(a) for _, _, a in states)
    entries = []
    benign = []
    max_j = 0
    max_price = Fraction(0)
    max_entry_price = Fraction(0)
    negative_entries = 0
    for t, (x, y, a) in enumerate(states):
        p, q, b, c = data(x, y, a)
        max_price = max(max_price, Fraction(abs(b), n*3**abs(a)))
        if c and y % 2 and v2(c) >= v2(y+1):
            benign.append((v2(c), t, a, v2(y+1), c))
        f, e = x % 2, y % 2
        xx, yy, aa = at(t+1)
        require((xx, yy, aa) == (step(x), step(y), a+f-e), 'full pair replay')
        pp, qq, bb, cc = data(xx, yy, aa)
        k = f+min(a, 0)-min(aa, 0)
        require(2*cc == 3**k*c+qq*(1-f)-pp*(1-e), 'all-sign recurrence')
        if f == e == 1:
            continue
        kap = entry_constant(a, f, e)
        require(2*cc == 3**k*(c-kap), 'all-sign entry constant')
        if not cc:
            continue
        require(v2(cc) == v2(c-kap)-1, 'entry valuation')
        if not (xx % 2 and yy % 2):
            continue
        j, R = v2(cc), v2(yy+1)
        if j >= R:
            continue
        require(v2(xx+1) == j, 'interior run length')
        require(all(at(t+1+i)[0] % 2 and at(t+1+i)[1] % 2
                    for i in range(j)), 'common interior run')
        xe, ye, ae = at(t+1+j)
        require(xe % 2 == 0 and ye % 2 == 1 and ae == aa, 'interior termination')
        require(data(xe, ye, ae)[3] == 3**j*(cc//2**j), 'endpoint carry')
        unit = cc//2**j
        xafter, yafter, aafter = at(t+2+j)
        expected_after = ((3**j*unit+1)//2 if aa > 0 else
                          3*(3**j*unit+3**(-aa))//2)
        require(aafter == aa-1 and data(xafter, yafter, aafter)[3] == expected_after,
                'all-sign accelerated interior exit')
        local_K = max(abs(z[2]) for z in states[:t+2])
        ratio = Fraction(abs(c-kap), n*3**local_K)
        max_entry_price = max(max_entry_price, ratio)
        negative_entries += int(aa < 0)
        max_j = max(max_j, j)
        entries.append(dict(t=t, a=a, next_a=aa, bits=[f, e], kappa=kap,
                            c=c, difference=c-kap, next_c=cc, j=j,
                            output_remaining=R, odd_unit=cc//2**j,
                            original_prefix_K=local_K, entry_price_ratio=str(ratio)))

    # This checks the sharper consumer on the actual complete history, with
    # the finite H independently measured from all concurrent segment starts.
    H = 0
    for t, (x, y, a) in enumerate(states):
        if y % 2 and x % 2 and v2(x+1) < v2(y+1):
            H = max(H, v2(x+1))
    lower, upper = min(a for _, _, a in states), max(a for _, _, a in states)
    M = (upper-lower)*(H+1)
    max_delay = 0
    J = 0
    for t, (x, y, a) in enumerate(states):
        if not y % 2:
            continue
        d = v2(y+1)
        zeros = [i for i in range(d) if at(t+i)[0] % 2 == 0]
        J = max(J, len(zeros))
        delta = zeros[-1]+1 if zeros else 0
        max_delay = max(max_delay, delta)
        require(delta <= M, 'bounded interior delay')
        if delta < d:
            require(v2(at(t+delta)[0]+1) >= d-delta, 'final covering run')

    # The last column is the same future phase as the first periodic state.
    envelopes = []
    for coordinate in (0, 1):
        value = max(3*v2(at(len(states)+r)[coordinate]+1)-2*r
                    for r in range(period))
        values = []
        for x, y, _ in reversed(states):
            endpoint = (x, y)[coordinate]
            value = max(3*v2(endpoint+1), value-2)
            values.append(value)
        envelopes.append(list(reversed(values)))
    loss = 5*J*(H+1)
    require(all(y <= x+loss for x, y in zip(*envelopes)), 'complete-envelope consumer')

    return dict(n=n, n_bits=n.bit_length(), states=len(states), tail=tail,
                period=period, lag_range=[lower, upper], maximum_price=str(max_price),
                entries=len(entries), negative_entries=negative_entries,
                maximum_entry_price=str(max_entry_price), maximum_entry_depth=max_j,
                all_segment_H=H, delay_bound=M, actual_maximum_delay=max_delay,
                per_run_J=J, sharper_loss=loss,
                largest_envelope_gap=max(y-x for x, y in zip(*envelopes)),
                largest_benign=sorted(benign, reverse=True)[:3],
                deepest_entries=sorted(entries, key=lambda z:(z['j'], abs(z['odd_unit'])),
                                       reverse=True)[:5])


def free_prefix_control(j=12, odd_unit=101):
    # Valuation alone leaves the odd unit unrestricted.  Both endpoints are
    # ordinary, but no half-source provenance is asserted for this free pair.
    a = 1
    U = 2**(j+1)*(odd_unit+1)
    c = -2**j*odd_unit
    Z = 3*U+c
    require(Z > 0 and v2(Z) == j < v2(U), 'free positive interior pair')
    x, y = Z-1, U-1
    for _ in range(j):
        require(x % 2 and y % 2, 'common odd run')
        x, y = step(x), step(y)
    require(x % 2 == 0 and y % 2 == 1, 'free interior exit')
    require(data(x, y, a)[3] == -3**j*odd_unit, 'large odd unit persists')
    return dict(j=j, odd_unit=odd_unit, start=[Z-1, U-1],
                start_c=c, end=[x, y], end_c=data(x, y, a)[3])


def long_burst_controls():
    rows = []
    for q in (2, 3, 19, 64):
        a, b = 0, -1
        for e in (0, 0):
            a, b, _ = LIB['pair_step'](a, b, e)
        require((a, b) == (2, -1), 'long burst entry')
        word = ''
        for _ in range(3*q+2):
            a, b, f = LIB['pair_step'](a, b, 1)
            word += str(f)
        require(word == '011'*q+'01', 'exact long burst input')
        zeros = [i for i, bit in enumerate(word) if bit == '0']
        require(len(zeros) == q+1 and zeros[-1]+1 == 3*q+1,
                'unbounded per-run mismatch cost')
        rows.append(dict(q=q, J=q+1, interior_H=2, delta=3*q+1, terminal_a=a))
    return rows


def deep_ordinary_control():
    # A bounded-strip reachability first test found this exact output prefix.
    # The source below is reconstructed from its complete word, never varied
    # during the subsequent replay.
    word = '0011111111110111101111101011001111110101111111101101101'
    a, b = 1, 2
    forced = []
    for e in map(int, word):
        a, b, f = LIB['pair_step'](a, b, e)
        forced.append(f)
        require(abs(a) <= 2, 'bounded-strip word')
    require((a, b+3**max(-a, 0)-3**max(a, 0)) == (1, -16384),
            'deep entry state')
    extension = word+'1'*15
    guard = 0
    while True:
        a, b, multiplier = 1, 2, Fraction(3, 2)**(guard+1)
        floor_ok = True
        for e in map(int, extension):
            a, b, f = LIB['pair_step'](a, b, e)
            multiplier *= Fraction(3**f, 2)
            floor_ok = floor_ok and multiplier >= 1
        if floor_ok:
            break
        guard += 1
    full_word = '1'*guard+extension
    n = LIB['original'](full_word)
    x, y, a = step(n), (n-1)//2, 1
    minimum, K = min(n, x), 1
    entry = None
    for t, e in enumerate(map(int, full_word)):
        require(y % 2 == e, 'deep ordinary output provenance')
        minimum = min(minimum, x)
        if t == guard+len(word):
            c = data(x, y, a)[3]
            require(a == 1 and c == -16384 and v2(x+1) == 14 and v2(y+1) >= 15,
                    'actual deep ordinary entry')
            entry = dict(t=t, X=x, Y=y, a=a, c=c, j=14, Y_run=v2(y+1))
        a += x % 2-y % 2
        x, y = step(x), step(y)
        K = max(K, abs(a))
    minimum = min(minimum, x)
    require(minimum >= n and K == 2, 'deep whole original floor and lag strip')
    return dict(n=n, n_bits=n.bit_length(), guard=guard, output=full_word,
                minimum=minimum, displayed_K=K, entry=entry)


def unit_minus_one_control():
    for j in range(1, 257):
        after = (1-3**j)//2
        expected = 0 if j % 2 else 1+v2(j)
        require(v2(after) == expected, 'unit-minus-one valuation collapse')
    return {'scope': 'j=1,...,256; the report gives the all-j elementary proof'}



def complete_histories():
    sources = [27, 23547, 111, 167]
    sources += [LIB['original'](LIB['feedback'](length))
                for length in (64, 128, 256, 512, 1024)]
    rows = [inspect(n) for n in sources]
    total = sum(row['states'] for row in rows)
    entries = sum(row['entries'] for row in rows)
    negative = sum(row['negative_entries'] for row in rows)
    require((len(rows), total, entries, negative) == (9, 14156, 1021, 524),
            'complete ordinary test domain')
    return dict(sources=len(rows), states=total, interior_entries=entries,
                negative_lag_entries=negative)


def local_controls():
    free = free_prefix_control()
    long_burst_controls()
    deep = deep_ordinary_control()
    require(deep['n'] == 1542479689823427444731, 'fixed deep original')
    unit_minus_one_control()
    states, _ = complete_pair(167)
    x, y, a = states[28]
    require((x, y, a, data(x, y, a)[3]) == (122, 377, -1, -9),
            'negative-lag multiplier control')
    xx, yy, aa = states[29]
    require(data(xx, yy, aa)[3] == -9 and x % 2 == 0,
            'integer carry uses k, not input parity')
    x, y, a = states[21]
    require(v2(data(x, y, a)[3]) == 4 and v2(y+1) == v2(x+1) == 1,
            'large benign carry does not need an interior-run bound')
    n = LIB['original'](LIB['feedback'](256))
    states, _ = complete_pair(n)
    x, y, a = states[218]
    kap = entry_constant(a, x % 2, y % 2)
    xx, yy, aa = states[219]
    c, cc = data(x, y, a)[3], data(xx, yy, aa)[3]
    require((a, kap, c-kap, aa, cc, v2(yy+1)) ==
            (1, 3, -290796160512, 2, -436194240768, 11),
            'actual large odd-unit entry with its full prefix')
    require(cc == 2**8 * (-1703883753) and
            min([n]+[x for x, _, _ in states[:220]]) == n,
            'actual odd unit and complete displayed original floor')
    return dict(free_unit=free['odd_unit'], deep_original=deep['n'],
                unit_exit_domain='1 through 256', long_burst_q=[2, 3, 19, 64])
