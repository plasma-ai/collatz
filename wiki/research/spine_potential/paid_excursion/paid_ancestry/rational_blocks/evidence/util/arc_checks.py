"""Exact finite native checks. All inputs are literal witnesses or formulas.
No finite test certifies an infinite survivor or a uniform asymptotic cost."""
from fractions import Fraction as F
from itertools import product
from math import comb

def realize(word, p=9, q=8):
    modulus = q ** len(word)
    r = -sum((e * q ** j * pow(p, -j - 1, modulus) for j, e in enumerate(word))) % modulus
    return r or modulus

def replay(v, word, p=9, q=8):
    states = [v]
    for e in word:
        if not (p * v + e) % q == 0:
            raise RuntimeError('Exact check failed: (p * v + e) % q == 0')
        v = (p * v + e) // q
        states.append(v)
    return states

def native_three(v, word):
    x = 2 * v - 5
    if not x > 0:
        raise RuntimeError('Exact check failed: x > 0')
    for e in word:
        for b in (1, 1, 0) if e == 0 else (1, 0, 1):
            if not x % 2 == b:
                raise RuntimeError('Exact check failed: x % 2 == b')
            x = (3 * x + 1) // 2 if b else x // 2
    return x

def centered(t):
    a = (t + F(1, 2)).numerator // (t + F(1, 2)).denominator
    return (a, t - a)

def euler(word):
    return [word[0]] + [sum((word[j] * (-1) ** (n - j) * comb(n - 1, j - 1) for j in range(1, n + 1))) for n in range(1, len(word))]

def run():
    out = {}
    phase_cases = []
    for p, q, r in ((9, 8, 0), (2187, 2048, 0), (243, 128, 106), (2187, 2048, 1), (243, 128, 0), (243, 128, 114)):
        d = p - q
        checked = 0
        for length in range(1, 8):
            for word in product((0, 1), repeat=length):
                digits = [r + e for e in word]
                v = realize(digits, p, q)
                states = replay(v, digits, p, q)
                tails = [F(0)] * (length + 1)
                for j in range(length - 1, -1, -1):
                    tails[j] = (word[j] + q * tails[j + 1]) / p
                eta = F(d, q) * (v + F(r, d) + tails[0])
                for j in range(length):
                    a, y = centered(eta * F(p, q) ** j)
                    if not y == (d * tails[j + 1] - word[j]) / p:
                        raise RuntimeError('Exact check failed: y == (d * tails[j + 1] - word[j]) / p')
                    e = int(y < 0)
                    z = q * a - e
                    if not z == d * states[j] + r:
                        raise RuntimeError('Exact check failed: z == d * states[j] + r')
                    if not z % d == r:
                        raise RuntimeError('Exact check failed: z % d == r')
                    if not (z - r) // d == states[j]:
                        raise RuntimeError('Exact check failed: (z - r) // d == states[j]')
                    if not F(d * v + r, q) <= eta <= F(d * v + r + 1, q):
                        raise RuntimeError('Exact check failed: F(d * v + r, q) <= eta <= F(d * v + r + 1, q)')
                if (p, q, r) == (9, 8, 0):
                    if not native_three(v, word) == 2 * states[-1] - 5:
                        raise RuntimeError('Exact check failed: native_three(v, word) == 2 * states[-1] - 5')
                elif (p, q, r) in ((2187, 2048, 0), (243, 128, 106)):
                    if p == 2187:
                        x = 128 * v - 17
                        blocks = ('11110111000', '11110110100')
                        expected = 128 * states[-1] - 17
                    else:
                        x = 36 * (v + 1) - 5
                        blocks = ('1110110', '1101110')
                        expected = 36 * (states[-1] + 1) - 5
                    for e in word:
                        for b in map(int, blocks[e]):
                            if not (x > 0 and x % 2 == b):
                                raise RuntimeError('Exact check failed: x > 0 and x % 2 == b')
                            x = (3 * x + 1) // 2 if b else x // 2
                    if not x == expected:
                        raise RuntimeError('Exact check failed: x == expected')
                checked += 1
        phase_cases.append({'p': p, 'q': q, 'phase': r, 'words': checked, 'native': r in (0, 106) and (p != 243 or r == 106)})
    out['general_arc_phase_tests'] = phase_cases
    count = 0
    for length in range(1, 9):
        for word in product((0, 1), repeat=length):
            v = realize(word)
            states = replay(v, word)
            if not native_three(v, word) == 2 * states[-1] - 5:
                raise RuntimeError('Exact check failed: native_three(v, word) == 2 * states[-1] - 5')
            tails = [F(0)] * (length + 1)
            for j in range(length - 1, -1, -1):
                tails[j] = (word[j] + 8 * tails[j + 1]) / 9
            eta = (v + tails[0]) / 8
            for j in range(length):
                a, y = centered(eta * F(9, 8) ** j)
                if not y == (tails[j + 1] - word[j]) / 9:
                    raise RuntimeError('Exact check failed: y == (tails[j + 1] - word[j]) / 9')
                if not abs(y) <= F(1, 9):
                    raise RuntimeError('Exact check failed: abs(y) <= F(1, 9)')
                e = int(y < 0)
                if not 8 * a - e == states[j]:
                    raise RuntimeError('Exact check failed: 8 * a - e == states[j]')
                if not 8 * y + e == tails[j]:
                    raise RuntimeError('Exact check failed: 8 * y + e == tails[j]')
            ds = euler(word)
            if not (sum((d * 8 ** j for j, d in enumerate(ds))) + 9 * v) % 8 ** length == 0:
                raise RuntimeError('Exact check failed: (sum((d * 8 ** j for j, d in enumerate(ds))) + 9 * v) % 8 ** length == 0')
            count += 1
    out['finite_native_arc_and_euler_words'] = count
    word = (0, 0, 0, 1, 0)
    v = realize(word)
    states = replay(v, word)
    native_end = native_three(v, word)
    aa = [(states[j] + word[j]) // 8 for j in range(len(word))]
    arc_digits = [8 * aa[j + 1] - 9 * aa[j] for j in range(len(word) - 1)]
    if not arc_digits == [word[j + 1] - word[j] for j in range(len(word) - 1)]:
        raise RuntimeError('Exact check failed: arc_digits == [word[j + 1] - word[j] for j in range(len(word) - 1)]')
    if not set(arc_digits) == {-1, 0, 1}:
        raise RuntimeError('Exact check failed: set(arc_digits) == {-1, 0, 1}')
    coefficient = F(1)
    for e in word:
        for bit in (1, 1, 0) if e == 0 else (1, 0, 1):
            coefficient *= F(3, 2) if bit else F(1, 2)
            if not coefficient >= 1:
                raise RuntimeError('Exact check failed: coefficient >= 1')
    out['dubickas_alphabet_failure'] = {'binary_carries': list(word), 'v_original': v, 'm_original': 2 * v - 5, 'v_states': states, 'native_terminal': native_end, 'arc_integer_parts': aa, 'arc_digits': arc_digits, 'all_native_prefixes_live': True, 'normalization_error': 'binary e and ternary arc digit Delta(e) are different words'}
    eta = F(64, 9)
    vals = [centered(eta * F(9, 8) ** j) for j in range(3)]
    reconstructed = [8 * a - int(y < 0) for a, y in vals]
    if not [y for a, y in vals] == [F(1, 9), 0, 0]:
        raise RuntimeError('Exact check failed: [y for a, y in vals] == [F(1, 9), 0, 0]')
    if not 8 * reconstructed[1] - 9 * reconstructed[0] == 8:
        raise RuntimeError('Exact check failed: 8 * reconstructed[1] - 9 * reconstructed[0] == 8')
    if not abs(centered(eta * F(9, 8) ** 3)[1]) == F(1, 8):
        raise RuntimeError('Exact check failed: abs(centered(eta * F(9, 8) ** 3)[1]) == F(1, 8)')
    out['finite_arc_boundary_exception'] = {'eta': str(eta), 'first_three_errors': [str(y) for a, y in vals], 'states': reconstructed, 'bad_first_carry': 8, 'next_error': '1/8'}
    counts = {}
    for a in range(8):
        for j in range(-72, 73):
            y = F(j, 648)
            if abs(y) > F(1, 9):
                continue
            aa, yy = centered((a + y) * F(9, 8))
            if abs(yy) > F(1, 9):
                continue
            v, vv = (8 * a - int(y < 0), 8 * aa - int(yy < 0))
            carry = 8 * vv - 9 * v
            if not carry in (0, 1, 8):
                raise RuntimeError('Exact check failed: carry in (0, 1, 8)')
            if carry == 8:
                if not (y == F(1, 9) and yy == 0):
                    raise RuntimeError('Exact check failed: y == F(1, 9) and yy == 0')
            elif not carry == int(y < 0):
                raise RuntimeError('Exact check failed: carry == int(y < 0)')
            counts[carry] = counts.get(carry, 0) + 1
    out['arc_grid_carries'] = counts
    states = replay(7, (1, 0))
    if not states == [7, 8, 9]:
        raise RuntimeError('Exact check failed: states == [7, 8, 9]')
    residues = sorted((sum((9 ** (i - 1) * pow(8, -i, 81) * w[-i] for i in range(1, 3))) % 81 for w in product((0, 1), repeat=2)))
    if not residues == [0, 9, 71, 80]:
        raise RuntimeError('Exact check failed: residues == [0, 9, 71, 80]')
    positive_count = sum((0 < r < 10 for r in residues))
    if not (positive_count == 1 and positive_count > F(4 * 10, 81)):
        raise RuntimeError('Exact check failed: positive_count == 1 and positive_count > F(4 * 10, 81)')
    out['past_residue_density_failure'] = {'K': 2, 'X': 10, 'residues': residues, 'positive_count': positive_count, 'naive_bound': str(F(40, 81)), 'native_states': states}
    past_count = future_count = 0
    finite_originals = (3952696, 2295687, 3719679, 3447871, 3022791, 2582648, 2097151, 1855544, 925639, 198535)
    for original in finite_originals:
        v = original
        states, word = ([v], [])
        while v % 8 in (0, 7):
            e = int(v % 8 == 7)
            v = (9 * v + e) // 8
            word.append(e)
            states.append(v)
        if not len(word) in (9, 10):
            raise RuntimeError('Exact check failed: len(word) in (9, 10)')
        for n, state in enumerate(states):
            for k in range(1, n + 1):
                if state < 9 ** k:
                    residue = sum((9 ** (i - 1) * pow(8, -i, 9 ** k) * word[n - i] for i in range(1, k + 1))) % 9 ** k
                    if not state == residue:
                        raise RuntimeError('Exact check failed: state == residue')
                    past_count += 1
            for k in range(1, len(word) - n + 1):
                if state < 8 ** k:
                    residue = -sum((8 ** j * pow(9, -j - 1, 8 ** k) * word[n + j] for j in range(k))) % 8 ** k
                    if not state == residue:
                        raise RuntimeError('Exact check failed: state == residue')
                    future_count += 1
    if not (past_count, future_count) == (48, 48):
        raise RuntimeError('Exact check failed: (past_count, future_count) == (48, 48)')
    out['two_sided_windows'] = {'originals': len(finite_originals), 'past_checks': past_count, 'future_checks': future_count}
    alternating = [j % 2 for j in range(80)]
    ds = euler(alternating)
    if not (ds[0] == 0 and ds[1] == 1):
        raise RuntimeError('Exact check failed: ds[0] == 0 and ds[1] == 1')
    for n in range(2, 80):
        if not ds[n] == (-1) ** (n - 1) * 2 ** (n - 2):
            raise RuntimeError('Exact check failed: ds[n] == (-1) ** (n - 1) * 2 ** (n - 2)')
    carry = 0
    carries = []
    digits = []
    for d in ds:
        digit = (d + carry) % 8
        carry = (d + carry - digit) // 8
        carries.append(carry)
        digits.append(digit)
    if not abs(carries[-1]) > 2 ** 70:
        raise RuntimeError('Exact check failed: abs(carries[-1]) > 2 ** 70')
    out['alternating_euler'] = {'coefficients_first_12': ds[:12], 'digits_first_16': digits[:16], 'carry_at_80': carries[-1], 'real_original_sum': str(F(8, 9) / (1 - F(8, 9) ** 2)), 'formal_transformed_function': 't(1+t)/(1+2t)'}
    size = 256
    tm = [j.bit_count() % 2 for j in range(size)]
    lhs = [0] * size
    for j in range(size):
        lhs[j] += tm[j]
        if j + 2 < size:
            lhs[j + 2] -= tm[j]
        for shift, sign in ((0, -1), (1, 1), (2, 1), (3, -1)):
            k = 2 * j + shift
            if k < size:
                lhs[k] += sign * tm[j]
    lhs[1] -= 1
    if not not any(lhs):
        raise RuntimeError('Exact check failed: not any(lhs)')
    alpha = F(8, 9)
    if not all((alpha ** 2 ** j not in (1, -1) for j in range(10))):
        raise RuntimeError('Exact check failed: all((alpha ** 2 ** j not in (1, -1) for j in range(10)))')
    out['thue_morse_mahler'] = {'coefficients_checked': size, 'rho': 2, 'n0': 1, 'm0': 1, 'degree_test': '2 < 4', 'nonvanishing_polynomial': '(1-z)(1-z^2)', 'valuation_alpha_2': 3, 'arbitrary_tape_hypothesis': 'not supplied'}
    unit_count = 0
    first = None
    for a in range(4):
        for k in range(1, 5):
            for b in range(4):
                word = [0] * a + [1] * k + [0] * b
                v = realize(word)
                z = replay(v, word)[-1]
                terms = [v * F(9, 8) ** (a + k), F(9, 8) ** k, -z * F(9, 8) ** (-b)]
                if not sum(terms) == 1:
                    raise RuntimeError('Exact check failed: sum(terms) == 1')
                for mask in range(1, 8):
                    if not sum((terms[i] for i in range(3) if mask >> i & 1)) != 0:
                        raise RuntimeError('Exact check failed: sum((terms[i] for i in range(3) if mask >> i & 1)) != 0')
                if not native_three(v, word) == 2 * z - 5:
                    raise RuntimeError('Exact check failed: native_three(v, word) == 2 * z - 5')
                unit_count += 1
                if a == k == b == 1:
                    first = {'word': '010', 'v': v, 'z': z, 'terms': [str(t) for t in terms]}
    out['few_run_unit_identity'] = {'native_words': unit_count, 'example': first, 'fixed_pair_scope': 'rank at most three; coefficients (v,1,-z)', 'moving_pair_gap': 'uniform count per coefficient pair is not a count of the union'}
    x = -7
    xs = [x]
    for b in (1, 0, 1):
        if not x % 2 == b:
            raise RuntimeError('Exact check failed: x % 2 == b')
        x = (3 * x + 1) // 2 if b else x // 2
        xs.append(x)
    if not xs == [-7, -10, -5, -7]:
        raise RuntimeError('Exact check failed: xs == [-7, -10, -5, -7]')
    out['negative_native_control'] = xs
    v = 1
    for j in range(256):
        vv = (3 * v + 1) // 2
        if not 2 * vv - 3 * v in (0, 1):
            raise RuntimeError('Exact check failed: 2 * vv - 3 * v in (0, 1)')
        v = vv
    out['three_halves_positive_control_steps'] = 256
    for word, numerator, multiplier in (((1, 1, 0), 7, 25), ((1, 0, 1), 9, 25)):
        A, B, D = (1, 0, 1)
        for bit in word:
            if bit:
                A, B = (5 * A, 5 * B + D)
            D *= 2
        if not (A, B, D) == (multiplier, numerator, 8):
            raise RuntimeError('Exact check failed: (A, B, D) == (multiplier, numerator, 8)')
    out['native_five_blocks'] = ['(25x+7)/8', '(25x+9)/8']
    return out
