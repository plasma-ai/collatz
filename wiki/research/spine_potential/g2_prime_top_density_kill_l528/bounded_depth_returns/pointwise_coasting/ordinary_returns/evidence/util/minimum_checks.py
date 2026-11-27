"""Exact minimum-price, long-ancestor and fixed-prefix counterexamples.

The finite inverse-tree search is pruned at its recorded depth and height;
absence of a returned ancestor is not an exclusion theorem. Complete fixed
ordinary futures and the three original-coordinate fixtures are replayed.
"""

from __future__ import annotations

from collections import deque

from .arithmetic import require


def T(x, q=3, c=1):
    return (q * x + c) // 2 if x & 1 else x // 2


def price(x):
    X = x + 1
    e = (X & -X).bit_length() - 1
    return (X >> e, e)


def iterate(x, k, q=3, c=1):
    for _ in range(k):
        x = T(x, q, c)
    return x


def word(x, k, q=3, c=1):
    w = []
    for _ in range(k):
        w.append(str(x & 1))
        x = T(x, q, c)
    return (''.join(w), x)


def local_minimum_tests():
    count = 0
    for n in range(5, 100000, 4):
        if n % 8 == 1:
            z = iterate(n, 2)
            require(price(z) < price(n), 'price(z) < price(n)')
        else:
            m = n >> 1
            require(iterate(n, 3) == iterate(m, 2), 'iterate(n, 3) == iterate(m, 2)')
            require(price(m) < price(n), 'price(m) < price(n)')
        count += 1
    for n in range(3, 100000, 2):
        u, e = price(n)
        if u % 3 == 0:
            p = (2 * n - 1) // 3
            require(
                T(p) == n and price(p) == (u // 3, e + 1),
                'T(p) == n and price(p) == (u // 3, e + 1)',
            )
        a = pow(3, e - 1) * u - 1
        require(iterate(n, e) == 3 * a + 2, 'iterate(n, e) == 3 * a + 2')
        require(iterate(n >> 1, e - 1) == a, 'iterate(n >> 1, e - 1) == a')
        require(a % 2 == 0, 'a % 2 == 0')
        if a % 4 == 2:
            require(
                iterate(n, e + 2) == iterate(n >> 1, e + 1),
                'iterate(n, e + 2) == iterate(n >> 1, e + 1)',
            )
    require(price(7) == (1, 3), 'price(7) == (1, 3)')
    require((pow(3, 2) - 1) % 4 == 0, '(pow(3, 2) - 1) % 4 == 0')
    require(
        price(1) < price(7) and iterate(7, 11) == 1,
        'price(1) < price(7) and iterate(7, 11) == 1',
    )
    return {'depth_one_checked': count, 'local_conditions_not_sufficient': [7, 1]}


def fresh_ancestor(n, entry, end, depth=24, per_cut_cap=250000):
    xs = [n]
    for _ in range(end):
        xs.append(T(xs[-1]))
    pn = price(n)
    visits = 0
    for t in range(entry, end + 1):
        target = xs[t]
        previous = xs[t - 1] if t else None
        todo = deque([(target, '', 0)])
        seen = {target}
        while todo and len(seen) <= per_cut_cap:
            y, rev, d = todo.popleft()
            if d >= depth:
                continue
            children = [(2 * y, '0')]
            if (2 * y - 1) % 3 == 0:
                z = (2 * y - 1) // 3
                if z > 0 and z & 1:
                    children.append((z, '1'))
            for z, b in children:
                if not rev and z == previous:
                    continue
                if z > 8 * target or z in seen:
                    continue
                seen.add(z)
                w = b + rev
                if price(z) < pn:
                    require(
                        word(z, len(w)) == (w, target), 'word(z, len(w)) == (w, target)'
                    )
                    return {
                        'source': n,
                        'source_price': pn,
                        'cut': t,
                        'target': target,
                        'ancestor': z,
                        'ancestor_price': price(z),
                        'word': w,
                        'searched_states': visits + len(seen),
                        'is_original_prefix': any(
                            n >> j == z for j in range(1, n.bit_length())
                        ),
                    }
                todo.append((z, w, d + 1))
        visits += len(seen)
    return {
        'source': n,
        'source_price': pn,
        'found': False,
        'depth_cap': depth,
        'per_cut_cap': per_cut_cap,
        'searched_states': visits,
        'maximum_value_multiple': 8,
    }


def exact_controls():
    out = {}
    for q, c in ((3, 1), (3, -1), (5, 1)):
        n, m = (270271, 8445)
        o = {}
        for t, s in ((146, 65), (250, 104)):
            x, y = (iterate(n, t, q, c), iterate(m, s, q, c))
            o[f'{t}/{s}'] = [x, y]
        if (q, c) == (3, 1):
            require(
                o['146/65'] == [57834163, 75248], "o['146/65'] == [57834163, 75248]"
            )
            require(o['250/104'] == [20, 20], "o['250/104'] == [20, 20]")
        else:
            require(
                o['250/104'][0] != o['250/104'][1], "o['250/104'][0] != o['250/104'][1]"
            )
        o['source_gate_difference'] = T(27, q, c) - 3 * (27 >> 1)
        out[f'{q},{c}'] = o
    require(word(5, 3, 3, -1) == ('110', 5), "word(5, 3, 3, -1) == ('110', 5)")
    require(
        word(17, 11, 3, -1) == ('11110111000', 17),
        "word(17, 11, 3, -1) == ('11110111000', 17)",
    )
    require(word(13, 7, 5, 1)[1] == 13, 'word(13, 7, 5, 1)[1] == 13')
    for w, deposit in (('110', 7), ('101', 9)):
        r = next(x for x in range(8) if word(x, 3, 5, 1)[0] == w)
        require(
            8 * word(r, 3, 5, 1)[1] - 25 * r == deposit,
            '8 * word(r, 3, 5, 1)[1] - 25 * r == deposit',
        )
    return out


def long_ancestor_test():
    b, r = (64, 85)
    modulus = 1 << r + 7
    u = (1 + (39 << r)) * pow(3**b, -1, modulus) % modulus
    z = (u << b) - 1
    y = 3**b * u - 1 >> r
    require(3**b * u - 1 == y << r, '3 ** b * u - 1 == y << r')
    n = (128 * y - 251) // 243
    require(243 * n + 251 == 128 * y, '243 * n + 251 == 128 * y')
    require(word(n, 7) == ('1110110', y), "word(n, 7) == ('1110110', y)")
    require(word(y, 7)[0] == '1110110', "word(y, 7)[0] == '1110110'")
    require(
        word(z, b + r) == ('1' * b + '0' * r, y),
        "word(z, b + r) == ('1' * b + '0' * r, y)",
    )
    un, en = price(n)
    require(en == 3 and un % 3 != 0, 'en == 3 and un % 3 != 0')
    require((3 ** (en - 1) * un - 1) % 4 == 0, '(3 ** (en - 1) * un - 1) % 4 == 0')
    require(price(z) == (u, b) < price(n), 'price(z) == (u, b) < price(n)')
    require(z > n, 'z > n')
    new_controls = {}
    for q, c in ((3, 1), (3, -1), (5, 1)):
        lhs, rhs = (iterate(n, 7, q, c), iterate(z, b + r, q, c))
        new_controls[f'{q},{c}'] = {
            'equal': lhs == rhs,
            'n_endpoint': lhs,
            'z_endpoint': rhs,
        }
    require(new_controls['3,1']['equal'], "new_controls['3,1']['equal']")
    require(not new_controls['3,-1']['equal'], "not new_controls['3,-1']['equal']")
    require(not new_controls['5,1']['equal'], "not new_controls['5,1']['equal']")
    fixed_futures = {}
    for name, source in (('n', n), ('half_prefix', n >> 1), ('z', z)):
        x, count, seen = (source, 0, set())
        while x not in seen and count <= 200000:
            seen.add(x)
            if x == 1:
                break
            x = T(x)
            count += 1
        require(x == 1, 'x == 1')
        fixed_futures[name] = {
            'source': source,
            'price': price(source),
            'bit_length': source.bit_length(),
            'first_one': count,
        }
    return {
        'b': b,
        'r': r,
        'u': u,
        'n': n,
        'z': z,
        'y': y,
        'n_price': price(n),
        'z_price': price(z),
        'n_first_14': word(n, 14)[0],
        'native_controls': new_controls,
        'complete_futures': fixed_futures,
        'scope': 'Cheaper common-future ancestor and finite GE words; not a prefix-bank supplier or an infinite-GE source.',
    }


def auxiliary_fixture_futures():
    out = []
    for n in (
        173654016,
        14038596381612258492094717403681372,
        14038596381612258492094717403681371,
    ):
        x, t = (n, 0)
        while x != 1 and t < 200000:
            x = T(x)
            t += 1
        require(x == 1, 'x == 1')
        out.append(
            {'original': n, 'first_one': t, 'first_seven_letters': word(n, 7)[0]}
        )
    return out


def fixed_prefix_pump_test():
    n, m = (270271, 8445)
    b = price(m)[1]
    y = iterate(m, b)
    r = (y & -y).bit_length() - 1
    require((b, r) == (1, 2), '(b, r) == (1, 2)')
    early = [iterate(m, s) for s in range(b + r + 1)]
    require(early == [8445, 12668, 6334, 3167], 'early == [8445, 12668, 6334, 3167]')
    xs, ys = ([], [])
    for source, out in ((n, xs), (m, ys)):
        v, seen = (source, set())
        while v not in seen:
            seen.add(v)
            out.append(v)
            v = T(v)
    require(not set(xs).intersection(early), 'not set(xs).intersection(early)')
    lookup = {v: s for s, v in reversed(list(enumerate(ys)))}
    t = next((t for t, v in enumerate(xs) if v in lookup))
    s = lookup[xs[t]]
    require((t, s, xs[t]) == (250, 104, 20), '(t, s, xs[t]) == (250, 104, 20)')
    return {
        'n': n,
        'm': m,
        'initial_pump': [b, r],
        'initial_pump_values': early,
        'initial_pump_hit': False,
        'first_actual_merger': [t, s, xs[t]],
        'last_output_edge': [ys[s - 1], ys[s]],
    }


def run():
    out = {
        'minimum': local_minimum_tests(),
        'controls': exact_controls(),
        'long_ancestor': long_ancestor_test(),
        'auxiliary_fixture_futures': auxiliary_fixture_futures(),
        'fixed_prefix_pump': fixed_prefix_pump_test(),
    }
    n = 918571683993821058195536210810599
    a = 483856689511148540942504670715047
    out['new_tail_ancestors'] = [fresh_ancestor(n, 4, 130), fresh_ancestor(a, 11, 137)]
    return out
