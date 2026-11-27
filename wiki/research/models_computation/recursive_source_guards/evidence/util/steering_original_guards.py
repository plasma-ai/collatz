"""Pull actual finite binary guards back to the unchanged L5511 originals."""
import json
from pathlib import Path
from util.steering_core import RETURN_WORD, retained_profile, profile_step, ZERO, word_map, residue, ti
HERE = globals().get('WORK', Path(__file__).resolve().parent.parent / 'output')
N0 = 181549864782
DN = 188286357654
A0 = 2 * N0 // 3 + 2
DA = 2 * DN // 3

def original_class(x_residue, bits):
    a, c, h = word_map(map(int, RETURN_WORD))
    M = len(RETURN_WORD) + bits
    mod = 1 << M
    target = (10 + (h * x_residue - c) * pow(a, -1, mod)) % mod
    cur = pow(3, A0, mod)
    g = pow(3, DA, mod)
    if not (cur - target) % 16 == 0:
        raise ArithmeticError('(cur - target) % 16 == 0')
    j = 0
    for i in range(M - 4):
        if cur - target >> i + 4 & 1:
            j += 1 << i
            cur = cur * g % mod
        g = g * g % mod
    if not cur == target:
        raise ArithmeticError('cur == target')
    N = N0 + DN * j
    A = A0 + DA * j
    if not A == 2 * N // 3 + 2:
        raise ArithmeticError('A == 2 * N // 3 + 2')
    if not pow(3, A, mod) == target:
        raise ArithmeticError('pow(3, A, mod) == target')
    return dict(j=j, j_modulus=1 << M - 4, N_bits=N.bit_length(), A_bits=A.bit_length(), head_bits=M)
word = '11111110110111000000'
r, m = residue(map(int, word))
a, c, h = word_map(map(int, word))
if (a * r + c) // h % 2 == 0:
    r += m
strong_mod = 2 * m
prof = retained_profile()
states = prof.copy()
first = []
near = {d for d, s in prof.items() if abs(s[0]) <= 5}
for t, ch in enumerate(word, 1):
    states = {d: profile_step((s,), int(ch))[0] for d, s in states.items()}
    hits = [d for d, s in states.items() if s == ZERO]
    if hits and (not first):
        first = [t, hits]
if not (first[0] == 20 and 15 in first[1]):
    raise ArithmeticError('first[0] == 20 and 15 in first[1]')
if not not any((states[d] == ZERO for d in near)):
    raise ArithmeticError('not any((states[d] == ZERO for d in near))')
cl = original_class(r, 21)
if not N0 + DN * cl['j'] > 70 * (639 + 21):
    raise ArithmeticError("N0 + DN * cl['j'] > 70 * (639 + 21)")
out = {'word': word, 'strong_X_residue': r, 'strong_X_modulus': strong_mod, 'first_meeting': first, 'all_five_near_states_live': True, 'original_guard': cl}
print(json.dumps(out), flush=True)
(HERE / 'original_guards.json').write_text(json.dumps(out, indent=2) + '\n')
x = -50425
shadow = []
for _ in range(160):
    shadow.append(x & 1)
    x = ti(x)
rr, mm = residue(shadow)
shadow_guard = original_class(rr, 160)
if not N0 + DN * shadow_guard['j'] > 70 * (639 + 161):
    raise ArithmeticError("N0 + DN * shadow_guard['j'] > 70 * (639 + 161)")
print('shadow original guard bits', shadow_guard['head_bits'], 'j bits', shadow_guard['j'].bit_length(), flush=True)
