"""One fixed ordinary late merger and its two post-bit height returns.

Each full-D computation uses the ternary cutoff, with exact handling of the
1,2 tail on reaching 1. A failed finite cap raises, never certifies completion.
The infinite progressions are proved in prose; modular powers check their base.
"""

from fractions import Fraction as F
from math import gcd
from .arithmetic import FIXED, T, branch, require
from .odd_returns import FIXTURES, order, prefix

H = FIXED['odd_prehistory']
V = FIXED['odd_part']


def full_envelope(z):
    J = 13 * (z + 1).bit_length()
    x = z
    best = 3 * order(x)[1]
    witness = 0
    for r in range(1, J + 1):
        x = T(x)
        value = 3 * order(x)[1] - 2 * r
        if value > best:
            best, witness = (value, r)
        if x == 1:
            return dict(D=best, witness=witness, cutoff=J, steps=r, reached_one=True)
    return dict(D=best, witness=witness, cutoff=J, steps=J, reached_one=False)


def source_history(n, cuts):
    x = n
    rows = {}
    loss = None
    initial = order(n)
    peak = n
    for t in range(max(cuts) + 1):
        if order(x) < initial and loss is None:
            loss = t
        peak = max(peak, x)
        if t in cuts:
            rows[t] = x
        x = T(x)
    return (rows, loss, peak)


def complete_pair(n, m):
    seen = {}
    output = []
    y = m
    while y not in seen:
        require(len(output) < 200000, 'len(output) < 200000')
        seen[y] = len(output)
        output.append(y)
        y = T(y)
    cycle_start = seen[y]
    x = n
    hit = None
    loss = None
    price = order(n)
    old = None
    for t in range(200000):
        if loss is None and order(x) < price:
            loss = t
        if hit is None and x in seen:
            s = seen[x]
            hit = dict(
                t=t,
                s=s,
                value=x,
                input_predecessor=old,
                output_predecessor=output[s - 1] if s else None,
            )
        if x == 1:
            break
        old = x
        x = T(x)
    else:
        raise AssertionError('input did not reach one at the stated cap')
    require(hit is not None, 'hit is not None')
    ht, hs = (hit['t'], hit['s'])
    _, O, Cx, iw = prefix(n, ht)
    _, Q, Cy, ow = prefix(m, hs)
    A = 2**ht * 3**Q - 2 ** (hs + 1) * 3**O
    B = 2 ** (hs + 1) * Cx + 2**ht * 3**Q - 2 ** (ht + 1) * Cy
    require(A == B == 0, 'A == B == 0')
    require(
        hit['output_predecessor'] == 3 * hit['input_predecessor'] + 1,
        "hit['output_predecessor'] == 3 * hit['input_predecessor'] + 1",
    )
    input_word = iw[H:]
    output_word = ow[H:]
    pi, Ci, Mi, ri = branch(input_word)
    po, Co, Mo, ro = branch(output_word)
    require(
        (len(input_word), len(output_word)) == (713, 712),
        '(len(input_word), len(output_word)) == (713, 712)',
    )
    require(
        pi == po == 3**360 and Mi == 2 * Mo, 'pi == po == 3 ** 360 and Mi == 2 * Mo'
    )
    require(Ci + pi == 2 * Co, 'Ci + pi == 2 * Co')
    require(ri == 2 * ro + 1, 'ri == 2 * ro + 1')
    require((ri + 1) % 8 == 0, '(ri + 1) % 8 == 0')
    require(
        (ri + 1) // 8 == 61 * pow(3, H, 2**710) % 2**710,
        '(ri + 1) // 8 == 61 * pow(3, H, 2 ** 710) % 2 ** 710',
    )
    require(pow(3, 2**708, 2**710) == 1, 'pow(3, 2 ** 708, 2 ** 710) == 1')
    require(
        487 * 3 ** (H + 360) > 488 * 2 ** (H + 713),
        '487 * 3 ** (H + 360) > 488 * 2 ** (H + 713)',
    )
    hit.update(
        odd_input=O,
        odd_output=Q,
        full_D=full_envelope(hit['value']),
        input_suffix_after_h=input_word,
        output_suffix_after_h=output_word,
        cylinder_merger=True,
        gate=dict(
            input_length=713,
            output_length=712,
            odd_count=360,
            input_deposit=Ci,
            output_deposit=Co,
            input_residue=ri,
            output_residue=ro,
            U_modulus=2**710,
            U_residue=(ri + 1) // 8,
            h_period=2**708,
        ),
    )
    return dict(
        input_first_one=t,
        output_first_repeat=len(output),
        output_cycle_start=cycle_start,
        output_cycle=output[cycle_start:],
        first_price_loss=loss,
        first_common_input=hit,
    )


def forms(n, merger):
    rows = [
        dict(name='near', a=0, b=1, t=H + 10, s=H + 9),
        dict(
            name='next',
            a=5 * 3 ** (H + 9),
            b=5 * 3 ** (H + 9) + 139813 * 2 ** (H + 3),
            t=H + 17,
            s=H + 11,
        ),
        dict(name='merger', a=0, b=0, t=merger['t'], s=merger['s']),
    ]
    for row in rows:
        t, s = (row['t'], row['s'])
        _, O, Cx, _ = prefix(n, t)
        _, Q, Cy, _ = prefix(n >> 1, s)
        A = 2**t * 3**Q - 2 ** (s + 1) * 3**O
        B = 2 ** (s + 1) * Cx + 2**t * 3**Q - 2 ** (t + 1) * Cy
        divisor = gcd(A, B)
        actual = (A // divisor, -B // divisor) if divisor else (0, 0)
        require(actual == (row['a'], row['b']), "actual == (row['a'], row['b'])")
        mod = 2 ** max(row['t'], row['s'] + 1)
        row.update(
            coordinate='original positive source N',
            domain_modulus=mod,
            domain_residue=n % mod,
        )
        row['evaluations'] = {
            name: dict(
                value=row['a'] * FIXTURES[name] + row['b'],
                vanishes=row['a'] * FIXTURES[name] + row['b'] == 0,
                in_domain=(FIXTURES[name] - n) % mod == 0,
            )
            for name in ('y0', 'zeta', 'L4292_positive')
        }
    require(
        all((not e['in_domain'] for r in rows for e in r['evaluations'].values())),
        "all((not e['in_domain'] for r in rows for e in r['evaluations'].values()))",
    )
    require(
        [all((e['vanishes'] for e in r['evaluations'].values())) for r in rows]
        == [False, False, True],
        "[all((e['vanishes'] for e in r['evaluations'].values())) for r in rows] == [False, False, True]",
    )
    return rows


def finite_word_construction():
    """Solve a finite word's original odd-prehistory parameter, exactly.

    An h is selected once per word. This does NOT extend one unchanged source
    through increasing word horizons. Large integers are specified by formula;
    the full ordinary K=3 instance is separately followed to repetition above.
    """
    result = []
    for K in range(2, 9):
        w = '1110110' + '1101110' * (K - 1)
        r = branch(w)[3]
        bits = 7 * K - 3
        mod = 2**bits
        require((r + 1) % 8 == 0, '(r + 1) % 8 == 0')
        U = (r + 1) // 8
        a = U * pow(61, -1, mod) % mod
        require(a % 8 == 1, 'a % 8 == 1')
        rho = 0
        for k in range(3, bits):
            if pow(9, rho, 2 ** (k + 1)) != a % 2 ** (k + 1):
                rho += 2 ** (k - 3)
            require(
                pow(9, rho, 2 ** (k + 1)) == a % 2 ** (k + 1),
                'pow(9, rho, 2 ** (k + 1)) == a % 2 ** (k + 1)',
            )
        h = 2 * rho
        require(61 * pow(3, h, mod) % mod == U, '61 * pow(3, h, mod) % mod == U')
        result.append(
            dict(
                blocks=K,
                word=w,
                h=h,
                bitlength=h + 9,
                past_bit_length=7 * K - 9,
                source=f'61*2^{h + 3}-1',
                paid_output=f'61*2^{h + 2}-1',
                original_price=[61, h + 3],
                output_price=[61, h + 2],
                full_orbit_checked=K == 3,
            )
        )
    require(result[1]['h'] == H, "result[1]['h'] == H")
    return result


def run():
    require(
        pow(3, H, 2**18) * V % 2**18 == 71509,
        'pow(3, H, 2 ** 18) * V % 2 ** 18 == 71509',
    )
    require(pow(3, 2**16, 2**18) == 1, 'pow(3, 2 ** 16, 2 ** 18) == 1')
    require(
        branch('1110110' + '1101110' * 2)[3] == 572071,
        "branch('1110110' + '1101110' * 2)[3] == 572071",
    )
    n = V * 2 ** (H + 3) - 1
    m = n >> 1
    require(m == V * 2 ** (H + 2) - 1, 'm == V * 2 ** (H + 2) - 1')
    require(
        order(n) == (V, H + 3) and order(m) == (V, H + 2),
        'order(n) == (V, H + 3) and order(m) == (V, H + 2)',
    )
    require(
        n.bit_length() == H + 9 and m.bit_length() == H + 8,
        'n.bit_length() == H + 9 and m.bit_length() == H + 8',
    )
    a = V * 3**H
    N = 8 * a - 1
    M = 4 * a - 1
    require(
        prefix(n, H)[0] == N and prefix(m, H)[0] == M,
        'prefix(n, H)[0] == N and prefix(m, H)[0] == M',
    )
    require(N % 2**21 == 572071, 'N % 2 ** 21 == 572071')
    require(
        prefix(N, 21)[3] == '1110110' + '1101110' * 2,
        "prefix(N, 21)[3] == '1110110' + '1101110' * 2",
    )
    require(prefix(M, 11)[3] == '11001111111', "prefix(M, 11)[3] == '11001111111'")
    t0, s0 = (H + 10, H + 9)
    t1, s1 = (H + 17, H + 11)
    xs, loss, _ = source_history(n, {H, t0, t1, H + 21})
    ys, _, _ = source_history(m, {H, s0, s1})
    require(loss is None, 'loss is None')
    x, y, x1, y1 = (xs[t0], ys[s0], xs[t1], ys[s1])
    require(x == prefix(N, 10)[0], 'x == prefix(N, 10)[0]')
    require(y == x + 4, 'y == x + 4')
    require(x1 == (243 * x + 251) // 128, 'x1 == (243 * x + 251) // 128')
    require(y1 == (9 * x + 41) // 4, 'y1 == (9 * x + 41) // 4')
    require(y1 - x1 == (45 * x + 1061) // 128, 'y1 - x1 == (45 * x + 1061) // 128')
    require(
        t0 > n.bit_length() and s0 > m.bit_length(),
        't0 > n.bit_length() and s0 > m.bit_length()',
    )
    require(x1 > x and y1 > y and (y < x1), 'x1 > x and y1 > y and (y < x1)')
    require(T(y) < x1 <= T(T(y)), 'T(y) < x1 <= T(T(y))')
    require(
        M < x and all((prefix(M, r)[0] < x for r in range(9))),
        'M < x and all((prefix(M, r)[0] < x for r in range(9)))',
    )
    require(prefix(x, 7)[3] == '1110110', "prefix(x, 7)[3] == '1110110'")
    require(prefix(y, 2)[3] == '11', "prefix(y, 2)[3] == '11'")
    require(F(y1 - x1, x1) > F(y - x, x), 'F(y1 - x1, x1) > F(y - x, x)')
    require(x == (2187 * a + 89) // 128, 'x == (2187 * a + 89) // 128')
    require(
        y1 - x1 == (98415 * a + 139813) // 16384,
        'y1 - x1 == (98415 * a + 139813) // 16384',
    )
    controls = {}
    for q, c in ((3, 1), (3, -1), (5, 1)):
        row = {}
        for name, t, s in (
            ('near', t0, s0),
            ('next', t1, s1),
            ('merger', H + 713, H + 712),
        ):
            X, O, Cx, iw = prefix(n, t, q, c)
            Y, Q, Cy, ow = prefix(m, s, q, c)
            require(2**t * X == q**O * n + Cx, '2 ** t * X == q ** O * n + Cx')
            require(2**s * Y == q**Q * m + Cy, '2 ** s * Y == q ** Q * m + Cy')
            row[name] = dict(
                input=X, output=Y, gap=Y - X, odd_input=O, odd_output=Q, equal=X == Y
            )
        controls[f'{q},{c}'] = row
    require(controls['3,1']['merger']['equal'], "controls['3,1']['merger']['equal']")
    require(
        not controls['3,-1']['merger']['equal'],
        "not controls['3,-1']['merger']['equal']",
    )
    require(
        not controls['5,1']['merger']['equal'], "not controls['5,1']['merger']['equal']"
    )
    finished = complete_pair(n, m)
    require(
        finished['first_common_input']['t'] == 7607,
        "finished['first_common_input']['t'] == 7607",
    )
    require(
        finished['first_common_input']['s'] == 7606,
        "finished['first_common_input']['s'] == 7606",
    )
    require(
        finished['first_price_loss'] == 58493, "finished['first_price_loss'] == 58493"
    )
    require(
        finished['first_common_input']['value'] > n,
        "finished['first_common_input']['value'] > n",
    )
    X = N
    blocks = 0
    while prefix(X, 7)[3] in ('1101110', '1110110'):
        X = prefix(X, 7)[0]
        blocks += 1
    require(blocks == 3, 'blocks == 3')
    report = dict(
        H=H,
        V=V,
        n=n,
        m=m,
        price_n=order(n),
        price_m=order(m),
        bit_n=n.bit_length(),
        bit_m=m.bit_length(),
        family=dict(
            h_base=H, h_period=2**16, source='61*2^(h+3)-1', output='61*2^(h+2)-1'
        ),
        near=dict(
            t=t0,
            s=s0,
            x=x,
            y=y,
            gap=4,
            D_input=full_envelope(x),
            D_output=full_envelope(y),
        ),
        next=dict(
            t=t1,
            s=s1,
            x=x1,
            y=y1,
            gap=y1 - x1,
            D_input=full_envelope(x1),
            D_output=full_envelope(y1),
        ),
        prescribed_end=H + 21,
        first_price_loss_in_window=loss,
        GE_block_count=blocks,
        complete_pair=finished,
        forms=forms(n, finished['first_common_input']),
        controls=controls,
        finite_word_construction=finite_word_construction(),
    )
    return report
