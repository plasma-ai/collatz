"""Literal paid sources, eight-step merger identities, full depth certificates, and fixed-history pullback controls."""
from util.arithmetic import require
from fractions import Fraction as F

def orbit(n, steps):
    a = [n]
    for _ in range(steps):
        z = a[-1]
        a.append((3 * z + 1) // 2 if z % 2 else z // 2)
    return a

def depth(z):
    a = z + 1
    return (a & -a).bit_length() - 1

def full_depth(z):
    return max((3 * depth(v) - 2 * h for h, v in enumerate(orbit(z, 13 * (z + 1).bit_length()))))

def affine(word, multiplier=3, sign=1):
    a, b, d = (1, 0, 1)
    for e in map(int, word):
        a *= multiplier ** e
        b = multiplier ** e * b + sign * e * d
        d *= 2
    return (a, b, d)

def word_check(x, word, multiplier=3, sign=1):
    for e in map(int, word):
        require(x % 2 == e, 'x % 2 == e')
        x = (multiplier ** e * x + sign * e) // 2
    return x

def merger_cylinder():
    iw, ow = ('10000101', '10011100')
    ai, bi, di = affine(iw)
    ao, bo, do = affine(ow)
    require((ai, bi, di) == (27, 233, 256), '(ai, bi, di) == (27, 233, 256)')
    require((ao, bo, do) == (81, 179, 256), '(ao, bo, do) == (81, 179, 256)')
    require(F(ao, 3) == ai and F(2 * ao, 3) + bo == bi, 'F(ao, 3) == ai and F(2 * ao, 3) + bo == bi')
    require(-bi * pow(ai, -1, di) % di == 181, '-bi * pow(ai, -1, di) % di == 181')
    require(-bo * pow(ao, -1, do) % do == 61, '-bo * pow(ao, -1, do) % do == 61')
    checked = []
    for k in range(3):
        x = 181 + 768 * k
        y = (x + 2) // 3
        require(x % 3 == 1 and y % 256 == 61, 'x % 3 == 1 and y % 256 == 61')
        common = word_check(x, iw)
        require(common == word_check(y, ow) == 20 + 81 * k, 'common == word_check(y, ow) == 20 + 81 * k')
        checked.append({'x': x, 'y': y, 'common': common})
        sx = 587 + 768 * k
        sy = (sx - 2) // 3
        require(word_check(sx, iw, sign=-1) == word_check(sy, ow, sign=-1) == 61 + 81 * k, 'word_check(sx, iw, sign=-1) == word_check(sy, ow, sign=-1) == 61 + 81 * k')
    qa, qb, qd = affine(iw, multiplier=5)
    qaa, qbb, qdd = affine(ow, multiplier=5)
    intercept = F(qb - qbb, qaa)
    require(F(qaa, 5) == qa and intercept == -F(124, 625), 'F(qaa, 5) == qa and intercept == -F(124, 625)')
    require(all(((125 * x - 124) % 5 == 1 for x in range(5))), 'all(((125 * x - 124) % 5 == 1 for x in range(5)))')
    return {'input_word': iw, 'output_word': ow, 'input_residue': '181 mod 768', 'output_row': '(x+2)/3', 'common_value': '(27*x+233)/256', 'literal_checks': checked, 'signed_control': {'input_residue': '587 mod 768', 'output_row': '(x-2)/3'}, 'quinary_control': {'required_intercept': str(intercept), 'ordinary_integer_pair_possible': False, 'reason': '125*x-124 is 1 modulo 5'}}

def run():
    n, m = (507, 253)
    xs, ys = (orbit(n, 70), orbit(m, 100))
    require(xs[9] == 724 and ys[8] == 728, 'xs[9] == 724 and ys[8] == 728')
    require(xs[10] == 362 and ys[55] == 122, 'xs[10] == 362 and ys[55] == 122')
    require(xs[11] == 181 and ys[56] == 61, 'xs[11] == 181 and ys[56] == 61')
    reset_word = ''.join((str(y % 2) for y in ys[8:55]))
    require(len(reset_word) == 47 and reset_word.count('1') == 28, "len(reset_word) == 47 and reset_word.count('1') == 28")
    a, b = (F(1, 3), F(2, 3))
    rows = []
    for t in range(11, 20):
        s = t + 45
        x, y = (xs[t], ys[s])
        require(y == a * x + b, 'y == a * x + b')
        px = F(3) ** sum((z % 2 for z in xs[:t])) / 2 ** t
        py = F(3) ** sum((z % 2 for z in ys[:s])) / 2 ** s
        require(a * px / py == F(2 ** 45, 3 ** 29), 'a * px / py == F(2 ** 45, 3 ** 29)')
        rows.append({'t': t, 's': s, 'x': x, 'y': y, 'a': str(a), 'b': str(b), 'Dx': full_depth(x), 'Dy': full_depth(y)})
        if t < 19:
            e, d = (x % 2, y % 2)
            a = 3 ** (d - e) * a if d >= e else a / 3
            b = (3 ** d * b + d - e * a) / 2
    require(xs[15] == 34 and ys[60] == 35 and (rows[4]['a'] == '1') and (rows[4]['b'] == '1'), "xs[15] == 34 and ys[60] == 35 and (rows[4]['a'] == '1') and (rows[4]['b'] == '1')")
    require(xs[19] == ys[64] == 20 and (a, b) == (F(1), F(0)), 'xs[19] == ys[64] == 20 and (a, b) == (F(1), F(0))')
    first_lower = next((t for t, x in enumerate(xs) if (x + 1 >> depth(x), depth(x)) < (n + 1 >> depth(n), depth(n))))
    require(first_lower == 11, 'first_lower == 11')
    require(sum((z % 2 for z in xs[:11])) == 6, 'sum((z % 2 for z in xs[:11])) == 6')
    require(sum((z % 2 for z in ys[:56])) == 34, 'sum((z % 2 for z in ys[:56])) == 34')
    lift_checks = []
    for k in (0, 1, 2):
        nn = n + 2 ** 57 * k
        mm = (nn - 1) // 2
        xx, yy = (orbit(nn, 11)[-1], orbit(mm, 56)[-1])
        require(xx == 181 + 3 ** 6 * 2 ** 46 * k, 'xx == 181 + 3 ** 6 * 2 ** 46 * k')
        require(yy == 61 + 3 ** 34 * k, 'yy == 61 + 3 ** 34 * k')
        require(yy - F(xx + 2, 3) == 3 ** 5 * (3 ** 29 - 2 ** 46) * k, 'yy - F(xx + 2, 3) == 3 ** 5 * (3 ** 29 - 2 ** 46) * k')
        lift_checks.append({'k': k, 'n': nn, 'm': mm, 'same_gate_row': yy == F(xx + 2, 3)})
    result = {'n': n, 'm': m, 'source_bits': [n.bit_length(), m.bit_length()], 'paid_orders': [[n + 1 >> depth(n), depth(n)], [m + 1 >> depth(m), depth(m)]], 'reset_output_word': reset_word, 'reset_output_advance': 47, 'reset_output_D': [full_depth(ys[8]), full_depth(ys[55])], 'input_to_mirror': ''.join((str(x % 2) for x in xs[11:15])), 'output_to_mirror': ''.join((str(y % 2) for y in ys[56:60])), 'new_label': str(F(2 ** 45, 3 ** 29)), 'rows': rows, 'first_lower_input_order': first_lower, 'meeting': {'input_time': 19, 'output_time': 64, 'value': 20}, 'merger_cylinder': merger_cylinder(), 'fixed_history_lifts': lift_checks}
    return result
