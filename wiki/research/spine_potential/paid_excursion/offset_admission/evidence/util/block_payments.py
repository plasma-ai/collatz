"""Exact block records and finite potential controls. No infinite assertion."""

from fractions import Fraction as F
from math import log2, lcm

import source_escape


def need(ok, message):
    if not ok:
        raise RuntimeError(message)


def v2(n):
    need(n != 0, 'valuation zero')
    return (abs(n) & -abs(n)).bit_length() - 1


def forced(m, cap=250):
    x, p, c = m, 1, 0
    lo, hi = F(0), F(3, 2)
    rows = [(x, p, c)]
    for n in range(cap):
        e = x % 2
        p2, c2 = (3 * p, 3 * c) if e else (p, c + (1 << n))
        x2 = (3 * x + 1) // 2 if e else x // 2
        ln, hn = max(lo, F(c2, p2)), min(hi, F(c2 + 3 * (1 << n), p2))
        if ln >= hn:
            return rows, lo, hi
        x, p, c, lo, hi = x2, p2, c2, ln, hn
        rows.append((x, p, c))
    raise RuntimeError('cap reached')


def blocks(m):
    rows, lo, hi = forced(m)
    t0 = (lo + hi) / 2
    out = []
    for n, (x, p, c) in enumerate(rows):
        if n == 0 or rows[n - 1][0] % 2 or x % 2 == 0:
            continue
        k = v2(x + 1)
        if n + k + 1 >= len(rows):
            continue
        t = F(p * t0 - c, 1 << n)
        a = F(3, 2) ** k * t - 1
        need(F(0) < a < F(1, 2), 'strict terminal fraction')
        out.append(dict(n=n, k=k, V=(x + 1) >> k, t=t, a=a))
    if not out:
        return [], len(rows) - 1
    D = 0
    for i, b in enumerate(out):
        b['D'] = D
        if i + 1 < len(out):
            nb = out[i + 1]
            need(
                3 ** b['k'] * b['V'] + 1 == 2 ** (nb['k'] + 1) * nb['V'], 'integer lock'
            )
            need((F(3, 2) ** b['k'] * b['t'] - 1) / 2 == nb['t'], 'real lock')
            D += nb['k'] + 1
    return out, len(rows) - 1


def family():
    # k0=5, followed by a variable L, then two complete k=5 blocks.
    # V1 is chosen so V0=(2^(L+1)*V1-1)/243 is a small positive integer.
    found = None
    for L in range(5, 200000):
        V1 = pow(pow(2, L + 1, 243), -1, 243)
        if V1 % 2 == 0:
            continue
        # Prepend 110 without a coefficient dip; the first post-even block
        # has k0=5. Its predecessor needs V0=1 mod9.
        if (pow(2, L + 1, 2187) * V1 - 244) % 2187:
            continue
        mod = 1 << 13
        num = (pow(3, L, mod) * V1 + 1) % mod
        if num % 64 or (num // 64) % 2 == 0:
            continue
        V2mod = num // 64
        if (243 * V2mod + 1) % 128 != 64:
            continue
        found = (L, V1)
        break
    need(found is not None, 'family seed not found')
    L, V1 = found
    V0 = ((1 << (L + 1)) * V1 - 1) // 243
    V2 = (3**L * V1 + 1) // 64
    V3 = (243 * V2 + 1) // 64
    need(243 * V0 + 1 == (1 << (L + 1)) * V1, 'first native block')
    need(v2(3**L * V1 + 1) == 6 and v2(243 * V2 + 1) == 6, 'two five runs')
    need(V0 < 1 << (L + 1) and V1 < 1 << (L + 1), 'both source budget tests')
    t2 = F(32, 179)
    t1 = F(2, 3) ** L * (1 + 2 * t2)
    t0 = F(2, 3) ** 5 * (1 + 2 * t1)
    need(0 < t0 < F(1, 4) and 0 < t1 < F(1, 4), 'post-even block window')
    a1 = F(3, 2) ** L * t1 - 1
    a2 = F(3, 2) ** 5 * t2 - 1
    need(a1 == a2 == F(64, 179), 'phase cancellation')
    period = lcm(1458, 2048)
    need(
        pow(2, period, 2187) == 1 and pow(3, period, 8192) == 1, 'family modular period'
    )
    # All L+period*r preserve V1 and both future valuations. The symbolic
    # potential drift is log2((3^L+1/V1)/64)+6*kappa, unbounded with L.
    Vpre = (64 * V0 - 1) // 9
    need(9 * Vpre + 1 == 64 * V0 and Vpre % 2 == 1, 'live prefix admission')
    original = 4 * Vpre - 1
    current = original
    t = F(2, 3) ** 2 * (1 + 2 * t0)
    lam = F(1)
    word = [1, 1, 0] + [1] * 5 + [0] + [1] * L + [0] + [1] * 5 + [0] + [1] * 5 + [0]
    for e in word:
        need(current % 2 == e, 'same-original parity')
        need(0 < t < F(3, 2), 'whole finite offset corridor')
        current = (3 * current + 1) // 2 if e else current // 2
        t = F(3, 2) * t if e else (t - 1) / 2
        lam *= F(3 if e else 1, 2)
        need(lam >= 1, 'no original coefficient dip')
    need(0 < t < F(3, 2), 'terminal offset')
    return dict(
        L=L,
        V1=V1,
        source_bits=original.bit_length(),
        period=period,
        a1=str(a1),
        a2=str(a2),
        drift_at_kappa_zero=log2(V2) - log2(V1),
        finite_letters=len(word),
        source_precision=L + 1,
        V0_formula='(2^(L+1)*V1-1)/243',
        original_formula='4*(64*V0-1)/9-1',
        all_original_coefficients_live=True,
    )


def small_sources(bits=21):
    # A pair of complete post-even blocks needs >=11 letters. Enumerating
    # admissible length-10 cylinders and all their lifts includes every
    # source <2^bits at which a candidate potential difference is defined.
    stack = [(0, 1, 0, 0, 0, (0, 1), (3, 2))]
    residues = []
    while stack:
        state = stack.pop()
        if state[0] == 10:
            residues.append(state[3])
        else:
            for e in (0, 1):
                nxt = source_escape.child(*state, e)
                if nxt is not None:
                    stack.append(nxt)
    sources = set()
    for r in residues:
        sources.update(range(r, 1 << bits, 1 << 10))
    sources.discard(0)
    controls = [27, 31, 542959, 2004763, 47900411685033, 757737883, 63728127]
    sources.update(controls)
    alpha = log2(1.5)
    worst = []
    n_pairs = 0
    n_paid = 0
    post_bits = []
    control_rows = []
    for m in sorted(sources):
        bs, N = blocks(m)
        if m in controls:
            control_rows.append(dict(m=m, N=N, ks=[b['k'] for b in bs]))
        for j in range(len(bs) - 1):
            b, nb = bs[j], bs[j + 1]
            d = nb['D'] - b['D']
            drift = log2(nb['V'] / b['V']) + log2(float(nb['a'] / b['a'])) / alpha
            n_pairs += 1
            paid = bs[0]['V'] < (1 << b['D'])
            if paid:
                n_paid += 1
            rec = dict(
                m=m,
                j=j,
                k=b['k'],
                knext=nb['k'],
                D=b['D'],
                n=b['n'],
                source_bit_length=m.bit_length(),
                V0=bs[0]['V'],
                V=b['V'],
                Vnext=nb['V'],
                a=str(b['a']),
                anext=str(nb['a']),
                paid=paid,
                kappa_upper=-drift / d,
                delta_zero=drift,
            )
            if paid:
                worst.append(rec)
            if b['n'] >= m.bit_length():
                post_bits.append(rec)
    worst.sort(key=lambda r: r['kappa_upper'])
    post_bits.sort(key=lambda r: r['kappa_upper'])
    return dict(
        bits=bits,
        admissible_depth10=len(residues),
        sources_tested=len(sources),
        pairs=n_pairs,
        source_paid_pairs=n_paid,
        worst_paid=worst[:12],
        post_source_bit_pairs=len(post_bits),
        post_source_bit_records=post_bits[:12],
        post_source_bit_kappa_minus_one_failures=sum(
            r['kappa_upper'] <= -1 for r in post_bits
        ),
        controls=control_rows,
    )


def repairs():
    records = []
    for m in [27, 31, 542959, 2004763, 47900411685033, 63728127]:
        bs, N = blocks(m)
        if not bs:
            continue
        W0 = 2 ** bs[0]['k'] * bs[0]['V']
        y0 = F(W0) + bs[0]['t']
        n = 0
        for j, b in enumerate(bs):
            W = 2 ** b['k'] * b['V']
            # Y_j = Y_0*(3/2)^n / 3^j, retaining the true initial scale.
            need(
                W + b['t'] == y0 * F(3, 2) ** n / F(3) ** j,
                'amortized boundary identity',
            )
            need(F(4, 5) < F(W) / (W + b['t']) < 1, 'bounded terminal correction')
            # All previously existing source digits and current integer size
            # imply this bound; it does not bound the sum of earlier runs.
            need((1 << b['k']) <= W, 'native valuation versus size')
            need(
                (1 << b['k']) * 3**j < y0 * F(3, 2) ** n, 'finite record-length credit'
            )
            if j + 1 < len(bs):
                nb = bs[j + 1]
                Wn = 2 ** nb['k'] * nb['V']
                # The exact rational exponentiated change in Phi, with the
                # irrational common factors canceled symbolically.
                ratio = F(3 ** b['k'] * b['V'] + 1, 3 * 3 ** b['k'] * b['V'])
                need(ratio <= F(82, 243) < 1, 'uniform repaired drift')
                need(
                    F(Wn, W) == F(3, 2) ** (b['k'] + 1) * ratio, 'actual repaired drift'
                )
            n += b['k'] + 1
        records.append(dict(m=m, blocks=len(bs), N=N, exact_amortized_identity=True))
    native = []
    # The same repaired drift formula holds natively for a=5, after keeping
    # the required lattice W=(a-2)*x+1; it supplies no native-three separation.
    for a, m in [(3, 27), (3, 31), (5, 27), (5, 31)]:
        x = m
        seen = []
        for j in range(4):
            while x % 2 == 0:
                x //= 2
            W = (a - 2) * x + 1
            k = v2(W)
            if k == 0:
                raise RuntimeError('odd source must have even W')
            V = W // 2**k
            xx = x
            for _ in range(k):
                need(xx % 2 == 1, 'native odd run')
                xx = (a * xx + 1) // 2
            need(xx % 2 == 0, 'native zero after run')
            xx //= 2
            Wnext = (a - 2) * xx + 1
            need(2 * Wnext == a**k * V + 1, 'native multiplier retained')
            seen.append(
                dict(k=k, V=V, exp_phi_delta=str(F(a**k * V + 1, a * a**k * V)))
            )
            x = xx
        native.append(dict(a=a, m=m, records=seen))
    mirror = []
    for k in [5, 6, 7]:
        V = F(-1, 3**k - 2 ** (k + 1))
        W = 2**k * V
        t = -W
        need((3**k * V + 1) / 2 == W, 'periodic negative block')
        need(F(3, 2) ** k * t / 2 - F(1, 2) == t, 'mirror real recurrence')
        mirror.append(
            dict(
                k=k,
                V=str(V),
                W=str(W),
                t=str(t),
                exp_abs_phi_delta=str(F(2, 3) ** (k + 1)),
            )
        )
    return dict(
        amortized=records, native_multipliers=native, negative_rational_mirrors=mirror
    )


def run():
    result = dict(family=family(), census=small_sources(), repairs=repairs())
    need(result['family']['L'] == 19755, 'fixed family seed')
    need(result['census']['pairs'] == 6395, 'complete small-source pair coverage')
    return result
