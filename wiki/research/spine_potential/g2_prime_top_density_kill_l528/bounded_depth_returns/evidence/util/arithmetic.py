"""Exact return arithmetic, saturated order images, and finite completions."""

from fractions import Fraction
from itertools import product
from math import gcd
import random

from .checks import require

def egcd(a, b):
    aa, bb, s0, s1, t0, t1 = (a, b, 1, 0, 0, 1)
    while bb:
        q, rr = divmod(aa, bb)
        aa, bb = (bb, rr)
        s0, s1 = (s1, s0 - q * s1)
        t0, t1 = (t1, t0 - q * t1)
    if aa < 0:
        return (-aa, -s0, -t0)
    return (aa, s0, t0)

def valuation(n, p=2):
    if n == 0:
        raise ValueError('zero valuation needs separate treatment')
    n = abs(n)
    s = 0
    while n % p == 0:
        n //= p
        s += 1
    return s

def carry(word, a=3):
    c, power = (0, 1)
    for bit in word:
        c = a * c + power if bit else c
        power *= 2
    return c

def seed(word, a=3, b=1):
    return -b * carry(word, a) * pow(pow(a, sum(word)), -1, 1 << len(word)) % (1 << len(word))

def step(n, a=3, b=1):
    return (a * n + b) // 2 if n % 2 else n // 2

def kernel(rows, size):
    """Saturated integer kernel, by unimodular two-column gcd operations."""
    columns = [[int(i == j) for i in range(size)] for j in range(size)]
    for row in rows:
        vals = [sum((a * b for a, b in zip(row, col))) for col in columns]
        if not any(vals):
            continue
        pivot = next((j for j, v in enumerate(vals) if v))
        columns[0], columns[pivot] = (columns[pivot], columns[0])
        vals[0], vals[pivot] = (vals[pivot], vals[0])
        for j in range(1, len(columns)):
            if vals[j] == 0:
                continue
            a, b = (vals[0], vals[j])
            g, s, t = egcd(a, b)
            old0, oldj = (columns[0], columns[j])
            columns[0] = [s * x + t * y for x, y in zip(old0, oldj)]
            columns[j] = [-b // g * x + a // g * y for x, y in zip(old0, oldj)]
            vals[0], vals[j] = (g, 0)
        columns = columns[1:]
    require(all((sum((a * b for a, b in zip(row, col))) == 0 for row in rows for col in columns)), 'all((sum((a * b for a, b in zip(row, col))) == 0 for row in rows for col in columns))')
    return columns

def image_basis(columns):
    """HNF basis in convention (a,b),(0,c); rank one handled separately."""
    a, b = (0, 0)
    for x, y in columns:
        g, s, t = egcd(a, x)
        a, b = (g, s * b + t * y)
    if a == 0:
        c = 0
        for _, y in columns:
            c = gcd(c, y)
        return [(0, c)] if c else []
    c = 0
    for x, y in columns:
        require(x % a == 0, 'x % a == 0')
        c = gcd(c, y - x // a * b)
    if c == 0:
        return [(a, b)]
    return [(a, b % c), (0, c)]

def saturate_three(basis):
    """Allow Z[1/3] coefficients, but require the evaluated pair integral."""
    if len(basis) == 1:
        a, b = basis[0]
        while a % 3 == b % 3 == 0:
            a //= 3
            b //= 3
        return [(a, b)]
    if len(basis) == 0:
        return []
    (a, b), (_, c) = basis
    while c % 3 == 0:
        c //= 3
        b %= c
    while a % 3 == 0:
        k = -b * pow(c, -1, 3) % 3
        a //= 3
        b = (b + k * c) // 3 % c
    return [(a, b), (0, c)]

def reduced(basis):
    if len(basis) < 2:
        return basis
    u, v = basis
    norm = lambda x: x[0] * x[0] + x[1] * x[1]
    while True:
        if norm(v) < norm(u):
            u, v = (v, u)
        dot = u[0] * v[0] + u[1] * v[1]
        nn = norm(u)
        q = (2 * dot + nn) // (2 * nn)
        if q == 0:
            return [u, v]
        v = (v[0] - q * u[0], v[1] - q * u[1])

def integral_root(a, b):
    return a != 0 and -b % a == 0 and (-b // a >= 1)

def quality_candidate(basis, precision):
    red = reduced(basis)
    best = None
    for cs in product(range(-4, 5), repeat=len(red)):
        a = sum((k * v[0] for k, v in zip(cs, red)))
        b = sum((k * v[1] for k, v in zip(cs, red)))
        if (a, b) == (0, 0):
            continue
        content = gcd(a, b)
        aa, bb = (a // content, b // content)
        m = precision - valuation(content)
        if integral_root(aa, bb):
            continue
        q = m - (abs(aa) + abs(bb)).bit_length()
        candidate = (q, aa, bb, m, content)
        if best is None or q > best[0]:
            best = candidate
    if best is None:
        return None
    q, a, b, m, content = best
    return {'quality_strict_lower_bound': q, 'pair': [a, b], 'precision': m, 'removed_content': content, 'same_sign': a * b >= 0}

def order_image(word, p, support):
    """Complete evaluated image for deg P<=p and specified Q support.

    Solve Q G-P'=0 mod X^M with G=3^O F (mod X^M), over integers.
    Evaluate (3^O Q(2),P'(2)), then 3-saturate. This is precisely
    {(Q(2),P(2)) in Z^2 : P,Q in Z[1/3][X], deg P<=p,
      supp Q contained in support, QF-P = O(X^M)}.
    """
    m, o = (len(word), sum(word))
    odd = 0
    g = []
    for bit in word:
        odd += bit
        g.append(bit * 3 ** (o - odd))
    rows = [[g[k - i] if 0 <= k - i < m else 0 for i in support] for k in range(p + 1, m)]
    null = kernel(rows, len(support))
    cols = []
    for vector in null:
        q2 = sum((v * 2 ** i for i, v in zip(support, vector)))
        p2 = sum((2 ** k * sum((v * g[k - i] for i, v in zip(support, vector) if 0 <= k - i < m)) for k in range(min(p, m - 1) + 1)))
        cols.append((3 ** o * q2, p2))
    basis = saturate_three(image_basis(cols))
    r = seed(word)
    for a, b in basis:
        require((a * r + b) % (1 << m) == 0, '(a * r + b) % (1 << m) == 0')
    out = {'M': m, 'p': p, 'support_size': len(support), 'kernel_rank': len(null), 'image_rank': len(basis), 'best_candidate': quality_candidate(basis, m)}
    if len(basis) == 2:
        det = basis[0][0] * basis[1][1]
        require(det % (1 << m) == 0, 'det % (1 << m) == 0')
        out['index_in_seed_lattice'] = det // (1 << m)
    if len(basis) == 1:
        out['image_generator'] = basis[0]
    return out

def block_word(ds):
    return [b for d in ds for b in [1] * d + [0]]

def module_checks():
    rng = random.Random(5281010)
    cases = {'d2': block_word([2] * 28), 'd3': block_word([3] * 22), 'alternating': block_word([2, 3] * 12), 'random_p5': block_word([rng.choice([2, 3]) for _ in range(24)]), 'deep_excursion': block_word([2] * 5 + [14] + [3, 2] * 7)}
    out = []
    for name, word in cases.items():
        for m in [12, 18, 24, 30]:
            ww = word[:m]
            q = m // 2
            for p in [m - q - 1, m - q]:
                data = order_image(ww, p, list(range(q + 1)))
                data.update(case=name, family='all_monomials')
                out.append(data)
            cuts = [0] + [j + 1 for j, b in enumerate(ww[:q]) if b == 0]
            p = m - len(cuts) + 1
            data = order_image(ww, p, cuts)
            data.update(case=name, family='return_cuts')
            out.append(data)
    return out

def reconstruct_lift(m=30, target=(65203, -6533)):
    rng = random.Random(5281010)
    full_word = block_word([rng.choice([2, 3]) for _ in range(24)])
    word = full_word[:m]
    p = q = m // 2
    o = sum(word)
    odd, f, g = (0, [], [])
    for bit in word:
        odd += bit
        f.append(Fraction(bit, 3 ** odd))
        g.append(bit * 3 ** (o - odd))
    rows = [[g[k - i] if 0 <= k - i < m else 0 for i in range(q + 1)] for k in range(p + 1, m)]
    null = kernel(rows, q + 1)
    require(len(null) == 2, 'len(null) == 2')
    ps, cols = ([], [])
    for v in null:
        pp = [sum((v[i] * g[k - i] for i in range(q + 1) if 0 <= k - i < m)) for k in range(p + 1)]
        ps.append(pp)
        cols.append((3 ** o * sum((v[i] * 2 ** i for i in range(q + 1))), sum((pp[k] * 2 ** k for k in range(p + 1)))))
    (a, b), (c, d) = cols
    det = a * d - b * c
    aa, bb = target
    coefficients = [Fraction(aa * d - bb * c, det), Fraction(a * bb - b * aa, det)]
    qq = [3 ** o * sum((coefficients[j] * null[j][i] for j in range(2))) for i in range(q + 1)]
    pp = [sum((coefficients[j] * ps[j][i] for j in range(2))) for i in range(p + 1)]
    scale = 1
    for v in qq + pp:
        scale = scale * v.denominator // gcd(scale, v.denominator)
    rr = scale
    while rr % 3 == 0:
        rr //= 3
    require(rr == 1, 'rr == 1')
    qi, pi = ([int(scale * v) for v in qq], [int(scale * v) for v in pp])
    for k in range(m):
        require(sum((qi[i] * f[k - i] for i in range(q + 1) if 0 <= k - i < m)) == (pi[k] if k <= p else 0), 'sum((qi[i] * f[k - i] for i in range(q + 1) if 0 <= k - i < m)) == (pi[k] if k <= p else 0)')
    require(sum((qi[i] * 2 ** i for i in range(q + 1))) == scale * aa, 'sum((qi[i] * 2 ** i for i in range(q + 1))) == scale * aa')
    require(sum((pi[i] * 2 ** i for i in range(p + 1))) == scale * bb, 'sum((pi[i] * 2 ** i for i in range(p + 1))) == scale * bb')
    require((aa * seed(word) + bb) % 2 ** m == 0, '(aa * seed(word) + bb) % 2 ** m == 0')
    require(not integral_root(aa, bb), 'not integral_root(aa, bb)')
    comparison = order_image(word, p - 1, list(range(q + 1)))
    enlarged = order_image(word, p, list(range(q + 1)))
    out = {'word': ''.join(map(str, word)), 'M': m, 'p': p, 'q': q, 'primitive_pair': target, 'odd_content': scale, 'Q_integer_coefficients': qi, 'P_integer_coefficients': pi, 'lift_coefficient_height_bits': max((abs(v).bit_length() for v in qi + pi)), 'seed_residue': seed(word), 'ends_at_block_start': full_word[m - 1] == 0, 'narrow_family': comparison, 'joint_family': enlarged}
    if full_word[m - 1] == 0:
        total_odd = sum(full_word)
        spacer = 0
        while 2 ** (2 * spacer) < (2 * 3 ** total_odd + 1) ** 3:
            spacer += 1
        n = seed(full_word + [0] * spacer)
        x = n
        for bit in word:
            require(x % 2 == bit, 'x % 2 == bit')
            x = step(x)
        require(exact_pd(n, 0) and exact_pd(n, m), 'exact_pd(n, 0) and exact_pd(n, m)')
        d, e = (valuation(n + 1), valuation(x + 1))
        left_bank, right_bank = ((n + 1) // 2 ** d, (x + 1) // 2 ** e)
        ee = carry(word) + 2 ** m - 3 ** o
        require(2 ** (m + e) * right_bank == 3 ** o * 2 ** d * left_bank + ee, '2 ** (m + e) * right_bank == 3 ** o * 2 ** d * left_bank + ee')
        require((aa * n + bb) % 2 ** m == 0, '(aa * n + bb) % 2 ** m == 0')
        out['positive_pd_completion'] = {'seed': n, 'zero_spacer': spacer, 'left_depth': d, 'right_depth': e, 'left_bank': left_bank, 'right_bank': right_bank, 'E': ee}
    return out

def fixed_seed_controls():
    results = []
    for n in [1, 27, 101]:
        x, word = (n, [])
        for _ in range(60):
            word.append(x % 2)
            x = step(x)
        for m in [18, 30, 42, 60]:
            q = m // 2
            result = order_image(word[:m], q, list(range(q + 1)))
            result['seed'] = n
            c = result['best_candidate']
            if c:
                a, b = c['pair']
                val = a * n + b
                require(val != 0, 'val != 0')
                require(val % (1 << max(c['precision'], 0)) == 0, "val % (1 << max(c['precision'], 0)) == 0")
                if c['precision'] >= 0:
                    require(1 << c['precision'] <= n * (abs(a) + abs(b)), "1 << c['precision'] <= n * (abs(a) + abs(b))")
            results.append(result)
    cycles = [{'a': 3, 'b': -1, 'word': [1, 1, 0], 'seed': 5, 'Q2': 1, 'P2': 5}, {'a': 5, 'b': 1, 'word': [1, 1, 0, 0, 0], 'seed': 1, 'Q2': -7, 'P2': 7}]
    for c in cycles:
        require(c['Q2'] * c['seed'] + c['b'] * c['P2'] == 0, "c['Q2'] * c['seed'] + c['b'] * c['P2'] == 0")
        x = c['seed']
        for bit in c['word']:
            require(x % 2 == bit, 'x % 2 == bit')
            x = step(x, c['a'], c['b'])
        require(x == c['seed'], "x == c['seed']")
    return {'fixed_seed_modules': results, 'cycle_root_controls': cycles}

def quadratic_drift_checks():
    c, limit, odd, three, two = (64, 4096, 0, 1, 1)
    counts, word, rows = ([0], [], [])
    for n in range(1, limit + 1):
        two *= 2
        while three * c * c < two * (n + c) ** 2:
            odd += 1
            three *= 3
        require(two * (n + c) ** 2 <= three * c * c < 3 * two * (n + c) ** 2, 'two * (n + c) ** 2 <= three * c * c < 3 * two * (n + c) ** 2')
        bit = odd - counts[-1]
        require(bit in [0, 1], 'bit in [0, 1]')
        word.append(bit)
        counts.append(odd)
        if n in [0, 16, 64, 256, 1024, 4096]:
            low = Fraction((n + c) ** 2, 12 * (n + c + 2))
            high = Fraction(3 * (n + c), 2)
            rows.append({'time': n, 'odd_count': odd, 'shadow_lower_bound': str(low), 'shadow_upper_bound': str(high)})
    require(all((word[i:i + 2] != [0, 0] for i in range(limit - 1))), 'all((word[i:i + 2] != [0, 0] for i in range(limit - 1)))')
    require(all((word[i:i + 3] != [1, 1, 1] for i in range(limit - 2))), 'all((word[i:i + 3] != [1, 1, 1] for i in range(limit - 2)))')
    depth = [next((j - i for j in range(i, min(i + 3, limit)) if word[j] == 0)) if word[i] else 0 for i in range(limit - 3)]
    pd = [t for t in range(len(depth) - 3) if all((3 * depth[t + s] - 2 * s <= 3 * depth[t] for s in range(4)))]
    require(all((any((t <= u <= t + 3 for u in pd)) for t in range(len(depth) - 7))), 'all((any((t <= u <= t + 3 for u in pd)) for t in range(len(depth) - 7)))')
    return {'c': c, 'checked_length': limit, 'definition': 'O_N = min{o>=0: 3^o*64^2 >= 2^N*(N+64)^2}', 'pd_depth_ceiling': 2, 'certified_pd_positions_in_prefix': len(pd), 'shadow_bounds': rows, 'first_60_bits': ''.join(map(str, word[:60])), 'modules': [order_image(word[:m], m // 2, list(range(m // 2 + 1))) for m in [18, 30, 42]]}

def deep_anchor_checks():
    word = block_word([2] * 6 + [14] + [3, 2] * 8)
    depths = [next((j - i for j in range(i, len(word)) if word[j] == 0)) if word[i] else 0 for i in range(len(word))]
    anchors = [i for i, d in enumerate(depths) if d <= 3 and all((3 * depths[j] - 2 * (j - i) <= 3 * d for j in range(i, len(word))))]
    require(anchors[:3] == [0, 29, 30], 'anchors[:3] == [0, 29, 30]')
    c, o, m = (0, sum(word), len(word))
    while 2 ** (2 * c) < (2 * 3 ** o + 1) ** 3:
        c += 1
    n = seed(word + [0] * c)
    require(n > 0, 'n > 0')
    values, x = ([n], n)
    for bit in word:
        require(x % 2 == bit, 'x % 2 == bit')
        x = step(x)
        values.append(x)
    returns = []
    for start, end in zip(anchors[:4], anchors[1:5]):
        ww = word[start:end]
        d, e = (depths[start], depths[end])
        old_bank, new_bank = ((values[start] + 1) // (1 << d), (values[end] + 1) // (1 << e))
        oo, ll = (sum(ww), len(ww))
        ee = carry(ww) + (1 << ll) - 3 ** oo
        require((1 << ll + e) * new_bank == 3 ** oo * (1 << d) * old_bank + ee, '(1 << ll + e) * new_bank == 3 ** oo * (1 << d) * old_bank + ee')
        require(exact_pd(n, start) and exact_pd(n, end), 'exact_pd(n, start) and exact_pd(n, end)')
        returns.append({'start': start, 'end': end, 'old_depth': d, 'new_depth': e, 'interior_max_depth': max(depths[start:end]), 'length': ll, 'odd_count': oo, 'old_bank': old_bank, 'new_bank': new_bank, 'E': ee})
    return {'word': ''.join(map(str, word)), 'seed': n, 'zero_spacer': c, 'shallow_anchors': anchors, 'first_returns': returns}

def exact_pd(n, t):
    """Check all future scores using the proved 27/32 cutoff, exactly."""
    x = n
    for _ in range(t):
        x = step(x)
    d = valuation(x + 1)
    y, s, left, right = (x, 0, (x + 1) ** 3, 2 ** (3 * d))
    while left > right:
        if 3 * valuation(y + 1) - 2 * s > 3 * d:
            return False
        y = step(y)
        s += 1
        left *= 27
        right *= 32
    return True

def completion_checks():
    rng = random.Random(528)
    examples = [[], [0], [1, 0], [0] * 4, block_word([2] * 7 + [14] + [3] * 4)]
    examples += [[rng.randrange(2) for _ in range(rng.randrange(1, 40))] + [0] for _ in range(100)]
    count, anchors = (0, 0)
    for word in examples:
        m, o = (len(word), sum(word))
        if not m:
            continue
        ds = [next((j - i for j in range(i, m) if word[j] == 0)) if word[i] else 0 for i in range(m)]
        candidate = [i for i in range(m) if ds[i] <= 3 and all((3 * ds[j] - 2 * (j - i) <= 3 * ds[i] for j in range(i, m)))]
        for q in [0, 1, 11]:
            c = 0
            threshold = ((q + 2) * 3 ** o + 1) ** 3
            while 2 ** (2 * c) < threshold:
                c += 1
            r = seed(word + [0] * c)
            n = r + q * 2 ** (m + c)
            if n == 0:
                n = 2 ** (m + c)
            x = n
            for b in word + [0] * c:
                require(x % 2 == b, 'x % 2 == b')
                x = step(x)
            require(x <= (q + 2) * 3 ** o, 'x <= (q + 2) * 3 ** o')
            for t in candidate:
                require(exact_pd(n, t), 'exact_pd(n, t)')
                anchors += 1
            count += 1
    return {'completions': count, 'retained_pd_checks': anchors, 'zero_word_counterexample_to_strict_size': {'word': [0], 'c': 3, 'n': 16, 'modulus': 16}}
