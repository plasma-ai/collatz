from pathlib import Path
OUT = Path(__file__).resolve().parents[1] / 'output'
OUT.mkdir(exist_ok=True)
import json
from pathlib import Path
ROOT = OUT

def word_data(word):
    p = b = 0
    for j, ch in enumerate(word):
        if ch == 'O':
            p += 1
            b = 3 * b + 2 ** j
    return (len(word), p, b, b - 3 ** p)

def decode(q, d):
    p, b, word = (q, 3 ** q + d, '')
    while p or b:
        if b == 0:
            return (None, (word, p, b, 'zero carry with remaining odds'))
        if b % 2 == 0:
            word += 'E'
            b //= 2
        elif p and b >= 3 ** (p - 1):
            word += 'O'
            b = (b - 3 ** (p - 1)) // 2
            p -= 1
        else:
            return (None, (word, p, b, 'forced odd makes carry negative'))
    return (word, None)

def replay(n, word, multiplier=3, constant=1):
    for j, ch in enumerate(word):
        if (n % 2 == 0) != (ch == 'E'):
            return {'ok': False, 'position': j, 'state': n}
        n = n // 2 if ch == 'E' else (multiplier * n + constant) // 2
    return {'ok': True, 'endpoint': n}

def v3(n):
    if not n != 0:
        raise AssertionError('mathematical obligation failed')
    k = 0
    while n % 3 == 0:
        n //= 3
        k += 1
    return k
P = 'EOEEEO'
blocks = ['EEOOOOOOOOOOEEEOOOEOEE', 'EEOOOOOOOOOEEOOEOOEOEE']
tails = []
for W in [P] + [P + b for b in blocks]:
    L, p, B, D = word_data(W)
    decoded, _ = decode(p, D)
    if not (decoded is not None and decoded.rstrip('E') == W.rstrip('E')):
        raise AssertionError('mathematical obligation failed')
    candidates = []
    q = p + 1
    while 3 ** q - 2 ** (q + 1) <= D:
        V, failure = decode(q, D)
        if not V is None:
            raise AssertionError('mathematical obligation failed')
        candidates.append({'q': q, 'failure': failure})
        q += 1
    tails.append({'word': W, 'L': L, 'p': p, 'B': B, 'D': D, 'candidates': candidates, 'first_excluded_q': q})
Uword, Vword = ('EEEEEEEO', 'EOEOOOEE')
if not word_data(Uword)[3] == word_data(Vword)[3] == 125:
    raise AssertionError('mathematical obligation failed')
i = 4
w = 129 * pow(3 ** i, -1, 256) % 256
while w % 3 == 0:
    w += 256
U = 3 ** i * w
upper = replay(U - 1, Uword)
lower = replay(U // 27 - 1, Vword)
if not (upper == lower and upper['ok']):
    raise AssertionError('mathematical obligation failed')
positive_control = {'i': i, 'w': w, 'R': 2 ** i * w, 'Q': 2 ** (i - 3) * w, 'U': U, 'upper': upper, 'lower': lower, 'control_minus': [replay(U - 1, Uword, 3, -1), replay(U // 27 - 1, Vword, 3, -1)], 'control_five': [replay(U - 1, Uword, 5, 1), replay(U // 27 - 1, Vword, 5, 1)]}
if not not positive_control['control_minus'][1]['ok']:
    raise AssertionError('mathematical obligation failed')
if not not positive_control['control_five'][1]['ok']:
    raise AssertionError('mathematical obligation failed')
local_flips = []
for block in blocks:
    p = b = 0
    entries = []
    for j, ch in enumerate(block):
        if ch == 'E':
            if j == 0:
                initial = later = 0
            else:
                H = b - 3 ** p + 2 ** (j - 1)
                if H and v3(H) < p + 1:
                    initial = later = v3(H)
                else:
                    if not H % 3 ** (p + 1) == 0:
                        raise AssertionError('mathematical obligation failed')
                    c = H // 3 ** (p + 1)
                    initial = p + 1 + v3(31 + 64 * c)
                    residues = [(B + c * 2 ** 22) % 3 ** 14 for B in [6867833, 6886265]]
                    if not all(residues):
                        raise AssertionError('mathematical obligation failed')
                    vals = [p + 1 + v3(x) for x in residues]
                    if not vals[0] == vals[1]:
                        raise AssertionError('mathematical obligation failed')
                    later = vals[0]
            if not initial < 1 + 2 + p:
                raise AssertionError('mathematical obligation failed')
            if not later < 1 + 2 + 14 + p:
                raise AssertionError('mathematical obligation failed')
            entries.append((j, p, initial, later))
        if ch == 'O':
            b = 3 * b + 2 ** j
            p += 1
    local_flips.append({'word': block, 'entries_j_p_initial_later': entries})
fixed_clock = []
for D in [1495004597, 1498543541]:
    for d in range(1, 11):
        q = 16 + d
        minimum = 3 ** q - 2 ** (q + 1)
        maximum = 2 ** (28 - q) * (3 ** q - 2 ** q) - 3 ** q
        increment = 2 * 3 ** 27
        if not D - increment < minimum:
            raise AssertionError('mathematical obligation failed')
        if not D + increment > maximum:
            raise AssertionError('mathematical obligation failed')
        fixed_clock.append((D, d, minimum, maximum, increment))
i, a, r, b = (3, 18, 1, 1)
A = 'E' * a + 'O' * r + 'E' * b
W, V = (A + 'E', A + 'O')
j, _, _, D = word_data(A)
h = (D + 2 ** (j - 1)) // 3 ** (i + r)
if not (D + 2 ** (j - 1) == h * 3 ** (i + r) and h == 9709):
    raise AssertionError('mathematical obligation failed')
modulus = 2 ** len(W)
w = (1 + 5 * 2 ** a) * pow(3 ** i, -1, modulus) % modulus
while w <= 2 * h or w % 3 == 0 or (w - 2 * h) % 3 == 0:
    w += modulus
U, Up = (3 ** i * w, 3 ** (i - 1) * (w - 2 * h))
upper, lower = (replay(U - 1, W), replay(Up - 1, V))
if not (upper == lower and upper['ok']):
    raise AssertionError('mathematical obligation failed')
changed_control = {'i': i, 'w': w, 'h': h, 'R': 2 ** i * w, 'Q': 2 ** (i - 1) * (w - 2 * h), 'word': W, 'alternate': V, 'upper': upper, 'lower': lower, 'forward_after_initial_evens': (U - 1) // 2 ** a, 'control_minus': [replay(U - 1, W, 3, -1), replay(Up - 1, V, 3, -1)], 'control_five': [replay(U - 1, W, 5, 1), replay(Up - 1, V, 5, 1)]}
if not all((not x['ok'] for x in changed_control['control_minus'])):
    raise AssertionError('mathematical obligation failed')
if not all((not x['ok'] for x in changed_control['control_five'])):
    raise AssertionError('mathematical obligation failed')
i, w, a = (2, 83, 1)
A = 'E' * a + 'OEE'
j, r, _, D = word_data(A)
c = (5 * D + 2 ** (j + 1)) // 3 ** (i + r)
if not (5 * D + 2 ** (j + 1) == c * 3 ** (i + r) and c == 1):
    raise AssertionError('mathematical obligation failed')
v = (w - c) // 2
if not (w - c == 2 * v and v % 2 == 1 and v % 3):
    raise AssertionError('mathematical obligation failed')
W, V = (A + 'EE', A + 'O')
U, Up = (3 ** i * w, 3 ** (i - 1) * v)
upper, lower = (replay(U - 1, W), replay(Up - 1, V))
if not upper == lower == {'ok': True, 'endpoint': 35}:
    raise AssertionError('mathematical obligation failed')
unequal_control = {'i': i, 'w': w, 'c': c, 'R': 2 ** i * w, 'Q': 2 ** (i - 1) * v, 'word': W, 'alternate': V, 'upper': upper, 'lower': lower, 'original_state_at_clock_3': replay(U - 1, 'EOE'), 'control_minus': [replay(U - 1, W, 3, -1), replay(Up - 1, V, 3, -1)], 'control_five': [replay(U - 1, W, 5, 1), replay(Up - 1, V, 5, 1)]}
if not unequal_control['original_state_at_clock_3']['endpoint'] < 2 ** i * w:
    raise AssertionError('mathematical obligation failed')
if not all((not x['ok'] for x in unequal_control['control_minus'])):
    raise AssertionError('mathematical obligation failed')
if not all((not x['ok'] for x in unequal_control['control_five'])):
    raise AssertionError('mathematical obligation failed')
result = {'all_even_tail_exclusions': tails, 'pure_half_positive_control': positive_control, 'single_flip_local_valuations': local_flips, 'changed_unit_fixed_clock_inequality_count': len(fixed_clock), 'changed_unit_positive_control': changed_control, 'unequal_clock_positive_control': unequal_control}
(OUT / 'word_decoder.json').write_text(json.dumps(result, indent=2) + '\n')
print(json.dumps(result, indent=2))
