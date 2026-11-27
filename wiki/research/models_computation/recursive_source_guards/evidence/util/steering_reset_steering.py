"""Separate a selected merger descendant from the same guard's fixed original."""
from pathlib import Path
import json
import sys
from util.steering_core import retained_profile, step, ZERO, ti, word_map, residue, RETURN_WORD
from util.steering_guard_steering import steer, require
HERE = globals().get('WORK', Path(__file__).resolve().parent.parent / 'output')
OLD = Path(__file__).resolve().parent.parent / 'assets'
base = json.loads((OLD / 'steering_cofactor_original.json').read_text())
N0, DN = (181549864782, 188286357654)
A0, DA = (2 * N0 // 3 + 2, 2 * DN // 3)
a, c, h = word_map(map(int, RETURN_WORD))
shadow = []
xx = -50425
for _ in range(128):
    shadow.append(xx & 1)
    xx = ti(xx)
require(xx == -10, 'shadow phase')
suffix = steer((2, 127))
word = shadow + [1] + list(map(int, suffix['source']))
r, m = residue(word)
wa, wc, wh = word_map(word)
if not (wa * r + wc) // wh & 1:
    r += m
bits = len(word) + 1
require(r % base['X_modulus'] == base['X_residue'], 'refinement retains original reset')
M = len(RETURN_WORD) + bits
mod = 2 ** M
target = (10 + (h * r - c) * pow(a, -1, mod)) % mod
cur, g = (pow(3, A0, mod), pow(3, DA, mod))
require((cur - target) % 16 == 0, 'original exponent coset')
j = 0
for i in range(M - 4):
    if cur - target >> i + 4 & 1:
        j += 2 ** i
        cur = cur * g % mod
    g = g * g % mod
require(cur == target and j % base['original_guard']['j_modulus'] == base['original_guard']['j'], 'same original guard family')
require(pow(3, A0 + DA * j, mod) == target, 'refined exponent check')
st = retained_profile()[31]
for p in word:
    st = step(st, p)
require(st == ZERO, 'original b31 merger')
oldj = base['original_guard']['j']
oldA = A0 + DA * oldj
native_bits = 161
modpow = 2 ** (len(RETURN_WORD) + native_bits)
numerator = a * pow(3, oldA, modpow) + c - 10 * a
require(numerator % h == 0, 'actual original head integer')
x = numerator // h % 2 ** native_bits
actual = []
profile = retained_profile()
hits = []
for t in range(native_bits):
    p = x & 1
    actual.append(p)
    profile = {d: step(s, p) for d, s in profile.items()}
    hh = [d for d, s in profile.items() if s == ZERO]
    if hh and (not hits):
        hits = [t + 1, hh]
    x = ti(x)
require(actual[:129] == word[:129], 'same retained actual reset')
mismatches = [i for i, (p, q) in enumerate(zip(actual[129:], map(int, suffix['source']))) if p != q]
require(mismatches, 'fixed original differs from chosen continuation')
odd_endpoint = next((t for t in range(len(word), native_bits) if actual[t]))
require(N0 + DN * oldj > 70 * (639 + native_bits), 'unchanged original window')
out = dict(refined_guard=dict(X_residue=r, X_modulus=2 ** bits, j=j, j_modulus=2 ** (M - 4), source_relative_clock=len(word), terminal_clock=639 + len(word), odd_endpoint=True, companion_offset=31), source_steering=suffix['source'], companion_steering=suffix['companion'], actual_old_j=oldj, actual_suffix=''.join(map(str, actual[129:129 + 13])), first_mismatch_offset=mismatches[0], first_full_profile_hit=hits, first_odd_at_or_after_steering_clock=odd_endpoint, no_full_window_merger_through_odd_endpoint=not hits or hits[0] > odd_endpoint)
(HERE / 'reset_steering.json').write_text(json.dumps(out, indent=2) + '\n')
print('Chosen descendant pays b31 at terminal clock', 639 + len(word), '; fixed old original suffix:', out['actual_suffix'])
print('First differing bit offset', mismatches[0], '; complete-profile first hit:', hits, '; odd endpoint', odd_endpoint)
