"""Exact finite checks; author code, with optimization-safe obligations."""
from .arithmetic import require
from fractions import Fraction

def branch(word, multiplier=3, sign=1):
    a, b, d = (1, 0, 1)
    for e in word:
        a *= multiplier ** e
        b = multiplier ** e * b + sign * e * d
        d *= 2
    return (a, b, d)

def actual(z, word, multiplier=3, sign=1):
    vals = [z]
    for e in word:
        if z <= 0 or z % 2 != e:
            return None
        z = (multiplier ** e * z + sign * e) // 2
        vals.append(z)
    return vals

def compose(left, right):
    """Return the affine triple for right after left."""
    a, b, d = left
    aa, bb, dd = right
    return (aa * a, aa * b + bb * d, dd * d)

def power(block, maximum, multiplier, sign):
    ans = [(1, 0, 1)]
    step = branch(block, multiplier, sign)
    for _ in range(maximum):
        ans.append(compose(ans[-1], step))
    return ans

def depth(z):
    v = z + 1
    return (v & -v).bit_length() - 1

def order(z):
    d = depth(z)
    return (z + 1 >> d, d)

def full_d(z):
    bound = 13 * (z + 1).bit_length()
    best = 0
    for h in range(bound + 1):
        best = max(best, 3 * depth(z) - 2 * h)
        z = (3 * z + 1) // 2 if z % 2 else z // 2
    return best

def original_lifts(x, max_depth=96):
    entrance = [int(e) for e in '01000000011']
    result = []
    for d in range(1, max_depth + 1):
        word = [1] * d + entrance
        a, b, den = branch(word)
        num = den * x - b
        if num <= 0 or num % a:
            continue
        n = num // a
        vals = actual(n, word)
        if vals is None or vals[-1] != x or n % 2 != 1:
            require(False, 'inverse entrance lost its specified cylinder')
        m = (n - 1) // 2
        if m <= 0:
            continue
        output_word = [1] * (d - 1) + [int(e) for e in '00011101000']
        yy = actual(m, output_word)
        if yy is None or yy[-1] != x - 1:
            require(False, 'paired entrance failed')
        min_loss = next((t for t, value in enumerate(vals[1:], 1) if order(value) < order(n)), None)
        result.append({'n': n, 'm': m, 'd': d, 't': len(word), 's': len(output_word), 'bits': n.bit_length(), 'post_bit': len(word) >= n.bit_length(), 'earlier_min_loss': min_loss})
    return result

def scan_case(multiplier, sign, prefix, expanding, contracting, limits):
    first = branch(prefix, multiplier, sign)
    r_max, p_max, q_max = limits
    powers_e = power(expanding, p_max, multiplier, sign)
    powers_c = power(contracting, q_max, multiplier, sign)
    integer_count = 0
    positive_count = 0
    legal = []
    sign_reflected_legal = []
    for r in range(r_max + 1):
        descend = compose(first, (1, 0, 2 ** r))
        for p in range(p_max + 1):
            first_two = compose(descend, powers_e[p])
            for q in range(q_max + 1):
                aa, bb, dd = compose(first_two, powers_c[q])
                denominator = dd - 4 * aa
                numerator = bb + sign * (dd - aa)
                if not denominator or numerator % denominator:
                    continue
                integer_count += 1
                z = numerator // denominator
                word = prefix + [0] * r + expanding * p + contracting * q
                if multiplier == 3 and z < 0:
                    reflected = actual(-4 * z + sign, word, 3, -sign)
                    if reflected is not None and reflected[-1] == -z + sign:
                        sign_reflected_legal.append({'r': r, 'p': p, 'q': q, 'z': -z, 'clock': len(word)})
                if z <= max(0, sign):
                    continue
                positive_count += 1
                yy = actual(4 * z - sign, word, multiplier, sign)
                if yy is None:
                    continue
                if yy[-1] != z - sign:
                    require(False, 'incidence equation failed')
                x = 4 * z
                item = {'r': r, 'p': p, 'q': q, 'x': x, 'z': z, 'clock': len(word), 'min_output': min(yy), 'output_start': yy[0], 'output_end': yy[-1], 'slope_exact': Fraction(aa, dd) == Fraction(1, 4), 'word': ''.join(map(str, word)), 'input_tail_unit': x % multiplier != 0, 'output_tail_unit': (x - sign) % multiplier != 0}
                if multiplier == 3 and sign == 1:
                    item['D_output_start'] = full_d(yy[0])
                    item['D_output_end'] = full_d(yy[-1])
                    item['original_lifts'] = original_lifts(x)
                legal.append(item)
    return {'multiplier': multiplier, 'sign': sign, 'limits': limits, 'parameter_triples': (r_max + 1) * (p_max + 1) * (q_max + 1), 'integer_roots': integer_count, 'positive_roots': positive_count, 'legal_resets': legal, 'reflected_positive_resets': sign_reflected_legal}

def parents(z, multiplier=3, sign=1):
    ans = [2 * z]
    numerator = 2 * z - sign
    if numerator > 0 and numerator % multiplier == 0:
        odd = numerator // multiplier
        if odd % 2 == 1:
            ans.append(odd)
    return ans

def history(z, length):
    vals = [z]
    for _ in range(length):
        z = (3 * z + 1) // 2 if z % 2 else z // 2
        vals.append(z)
    return vals

def prehistory():
    depth = 32
    max_states = 750000
    x_all, y_all = ({116: 0}, {115: 0})
    x_front, y_front = ({116}, {115})
    levels, hits = ([], [])
    for d in range(1, depth + 1):
        x_new = {p for z in x_front for p in parents(z)}
        y_new = {p for z in y_front for p in parents(z)}
        if any((p in x_all for p in x_new)) or any((p in y_all for p in y_new)):
            require(False, "target's reverse tree unexpectedly repeats")
        if len(x_all) + len(y_all) + len(x_new) + len(y_new) > max_states:
            raise RuntimeError('state ceiling reached; no complete-box claim')
        x_all.update({n: d for n in x_new})
        y_all.update({m: d for m in y_new})
        new_pairs = {(n, (n - 1) // 2) for n in x_new if n % 2 and (n - 1) // 2 in y_all}
        new_pairs.update({(2 * m + 1, m) for m in y_new if 2 * m + 1 in x_all})
        for n, m in sorted(new_pairs):
            t, s = (x_all[n], y_all[m])
            xx, yy = (history(n, t + 5), history(m, s + 13))
            if xx[t] != 116 or yy[s] != 115 or xx[-1] != 11 or (yy[-1] != 11):
                require(False, 'fixed-source reset/merger path failed')
            if order(m) >= order(n):
                require(False, 'original binary prefix not paid')
            first_loss = next((h for h, z in enumerate(xx[1:], 1) if order(z) < order(n)), None)
            hits.append({'n': n, 'm': m, 't': t, 's': s, 'bitlength_n': n.bit_length(), 'bitlength_m': m.bit_length(), 'post_bit': t >= n.bit_length() and s >= m.bit_length(), 'min_loss_through_merger': first_loss, 'canonical_original_label': t == s + 1 and sum((z % 2 for z in xx[:t])) == sum((z % 2 for z in yy[:s])), 'D_input_reset': full_d(116), 'D_output_reset': full_d(115), 'input_prefix': ''.join((str(z % 2) for z in xx[:t])), 'output_prefix': ''.join((str(z % 2) for z in yy[:s]))})
        levels.append({'depth': d, 'input_new': len(x_new), 'output_new': len(y_new), 'input_total': len(x_all), 'output_total': len(y_all), 'hits_total': len(hits)})
        x_front, y_front = (x_new, y_new)
    result = {'depth': depth, 'levels': levels, 'hits': hits, 'reset_input': '00', 'reset_output': '1100101010', 'merger_input': '100', 'merger_output': '001'}
    return result

def direct_box():
    roots = []
    for r in range(27):
        a = 2 ** r
        for p in range(100):
            b, c = (8 ** p, 9 ** p)
            for q in range(62):
                d, e = (3 ** q, 4 ** q)
                denominator = a * b * e - 9 * c * d
                numerator = (5 * a - 1) * c * d - 6 * a * b * d + 2 * a * b * e
                if denominator == 0:
                    require(False, 'coprime powers have coincided')
                if numerator % denominator == 0:
                    roots.append((r, p, q, numerator // denominator))
    expected = [(0, 0, 0, 0), (2, 0, 3, 29), (3, 0, 0, -7)]
    if roots != expected:
        require(False, (roots, expected))
    x, y = (116, 115)
    input_word, output_word = ('00100', '1100101010001')
    paths = []
    for start, word in ((x, input_word), (y, output_word)):
        vals = [start]
        z = start
        for symbol in word:
            if z % 2 != int(symbol):
                require(False, 'literal control word is illegal')
            z = (3 * z + 1) // 2 if z % 2 else z // 2
            vals.append(z)
        if z != 11:
            require(False, 'literal control did not merge at 11')
        paths.append(vals)
    return {'complete_box': [27, 100, 62], 'integer_roots': roots, 'literal_input': paths[0], 'literal_output': paths[1]}
