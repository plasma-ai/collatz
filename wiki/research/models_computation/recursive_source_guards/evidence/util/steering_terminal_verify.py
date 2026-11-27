"""Independent replay of the terminal chart guard with original R fixed."""
import json
from pathlib import Path
from util.steering_core import ti, word_map
HERE = globals().get('WORK', Path(__file__).resolve().parent.parent / 'output')
SW = '01011' + '0000010001'
CW = '01001' + '0111100100'
S = word_map(map(int, SW))
C = word_map(map(int, CW))
if not (S[0] == 3 ** 5 and S[1] - S[0] == 19735 and (S[2] == 2 ** 15)):
    raise ArithmeticError('S[0] == 3 ** 5 and S[1] - S[0] == 19735 and (S[2] == 2 ** 15)')
if not (C[0] == 3 ** 7 and C[1] - C[0] == 19735 and (C[2] == 2 ** 15)):
    raise ArithmeticError('C[0] == 3 ** 7 and C[1] - C[0] == 19735 and (C[2] == 2 ** 15)')
if not pow(3, 5589, 1 << 16) == (32 * 1182 - 13) % (1 << 16):
    raise ArithmeticError('pow(3, 5589, 1 << 16) == (32 * 1182 - 13) % (1 << 16)')
if not pow(3, 16384, 1 << 16) == 1:
    raise ArithmeticError('pow(3, 16384, 1 << 16) == 1')

def v3(x):
    if not x:
        raise ArithmeticError('x')
    s = 0
    while x % 3 == 0:
        x //= 3
        s += 1
    return s

def rho(x):
    while x % 2 == 0:
        x //= 2
    u = x + 1
    return u // 3 ** v3(u) * 2 ** v3(u)
constants = []
a, c, h = (1, -1, 1)
for t, p in enumerate(map(int, SW)):
    if p:
        constants.append((t, a, c + h, v3(c + h)))
        a, c = (3 * a, 3 * c + h)
    h *= 2
constants.append((15, a, c + h, v3(c + h)))
if not max((row[-1] for row in constants)) <= 2:
    raise ArithmeticError('max((row[-1] for row in constants)) <= 2')
if not all((row[2] > 0 for row in constants)):
    raise ArithmeticError('all((row[2] > 0 for row in constants))')
if not 3 ** 64 > 2 ** 64 * 2 ** 15 * 9:
    raise ArithmeticError('3 ** 64 > 2 ** 64 * 2 ** 15 * 9')
tests = []
for k in (87509, 136661):
    if not (k % 18 in (5, 11) and k % 16384 == 5589):
        raise ArithmeticError('k % 18 in (5, 11) and k % 16384 == 5589')
    R = ((1 << k + 3) - 4) // 9
    qnew = 1 << k - 2
    if not qnew < R:
        raise ArithmeticError('qnew < R')
    n, m = (R - 1, R // 2 - 1)
    if not (R % 8 == 4 and R % 3 in (1, 2)):
        raise ArithmeticError('R % 8 == 4 and R % 3 in (1, 2)')
    if not (rho(n) == R and rho(m) == R // 2):
        raise ArithmeticError('rho(n) == R and rho(m) == R // 2')
    if not (n % 4 == 3 and ti(n) % 2 == 1):
        raise ArithmeticError('n % 4 == 3 and ti(n) % 2 == 1')
    u = n
    for bit in (1, 1, 0):
        if not (u % 2 == bit and rho(u) >= R):
            raise ArithmeticError('u % 2 == bit and rho(u) >= R')
        u = ti(u)
    if not u == (1 << k) - 1:
        raise ArithmeticError('u == (1 << k) - 1')
    u = m
    for bit in (1, 0, 0, 1):
        if not (u % 2 == bit and u > 1):
            raise ArithmeticError('u % 2 == bit and u > 1')
        u = ti(u)
    if not u == 1 << k - 2:
        raise ArithmeticError('u == 1 << k - 2')
    if not R > 1 << k - 1:
        raise ArithmeticError('R > 1 << k - 1')
    x, y = (3 ** k - 1, 3 ** (k - 2) - 1)
    ranks = []
    for ps, pc in zip(SW, CW):
        if not (x & 1 == int(ps) and y & 1 == int(pc)):
            raise ArithmeticError('x & 1 == int(ps) and y & 1 == int(pc)')
        if not rho(x) > R:
            raise ArithmeticError('rho(x) > R')
        x, y = (ti(x), ti(y))
    if not (x == y and x & 1 and (rho(x) > R)):
        raise ArithmeticError('x == y and x & 1 and (rho(x) > R)')
    tests.append(dict(k=k, original_rank_bits=R.bit_length(), new_companion_rank_bits=qnew.bit_length(), meeting_bits=x.bit_length()))
out = {'source_word': SW, 'companion_word': CW, 'odd_checkpoint_constants': constants, 'strong_k_classes': [87509, 136661], 'strong_k_modulus': 147456, 'tests': tests}
print(json.dumps(out), flush=True)
(HERE / 'terminal_verify.json').write_text(json.dumps(out, indent=2) + '\n')
