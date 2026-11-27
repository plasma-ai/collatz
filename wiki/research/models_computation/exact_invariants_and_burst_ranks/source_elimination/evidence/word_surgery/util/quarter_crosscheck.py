"""Second implementation of literal and affine checks of the supplied clock-39 quarter pair."""
from pathlib import Path
OUT = Path(__file__).resolve().parents[1] / 'output'
OUT.mkdir(exist_ok=True)
import json
from fractions import Fraction
from pathlib import Path
ROOT = OUT
W = 'EOEEEOEEOOOOOOOOOOEEEOOOEOEEOEEOEEEEOEO'
V = 'EOEOOEOOOOOOOOOOOOEOEEEEEEEOEOEEOEOOOEE'
OLD_W = 'EOEEEOEOOOEEEEOEEEOOEOEEEEEO'
OLD_V = 'EOEOOEOEEEOOEEEOEOEEOOEEOOEE'

def val(n, p):
    if not n > 0:
        raise AssertionError
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k

def kap(n):
    k = val(n, 3)
    return 2 ** k * (n // 3 ** k)

def data(word, m=3, c=1):
    p, b = (0, 0)
    for j, ch in enumerate(word):
        if ch == 'O':
            b = m * b + c * 2 ** j
            p += 1
    L = len(word)
    return {'L': L, 'odds': p, 'B_physical': b, 'D_physical_shift': b - m ** p, 'C_shifted': b - m ** p + 2 ** L}

def replay(n, word, m=3, c=1):
    trace = [n]
    for ch in word:
        if not (n % 2 == 0) == (ch == 'E'):
            raise AssertionError((n, ch, word))
        n = n // 2 if ch == 'E' else (m * n + c) // 2
        trace.append(n)
    return trace

def actual(n, clock=None, m=3, c=1):
    trace, word = ([n], '')
    for j in range(clock if clock is not None else 100000):
        if clock is None and n == 1:
            return (trace, word)
        ch = 'E' if n % 2 == 0 else 'O'
        word += ch
        n = n // 2 if ch == 'E' else (m * n + c) // 2
        trace.append(n)
    if clock is None:
        raise AssertionError('terminal cap')
    return (trace, word)

def payment_row(n, clock):
    k2 = val(n, 2)
    rho = kap(n // 2 ** k2 + 1)
    oddq = kap(n + 1)
    return {'clock': clock, 'state': n, 'rho': rho, 'rho_meeting_clock': clock + k2, 'odd_only': oddq if oddq % 2 == 0 else None}

def first_common(left, right):
    ri = {}
    for j, n in enumerate(right):
        ri.setdefault(n, j)
    for i, n in enumerate(left):
        if n in ri:
            return {'actual_clock': i, 'incoming_clock': ri[n], 'state': n}
    raise AssertionError('no common state')
i, w = (14, 50912252195)
R, U = (2 ** i * w, 3 ** i * w)
Q, Us = (R // 4, U // 9)
wd, vd = (data(W), data(V))
if not wd['L'] == vd['L'] == 39:
    raise AssertionError
if not vd['odds'] == wd['odds'] + 2:
    raise AssertionError
if not wd['D_physical_shift'] == vd['D_physical_shift']:
    raise AssertionError
if not wd['C_shifted'] == vd['C_shifted']:
    raise AssertionError
if not (Us == 3 ** (i - 2) * w and Q == kap(Us)):
    raise AssertionError
wt, vt = (replay(U - 1, W), replay(Us - 1, V))
if not wt[-1] == vt[-1] == 1544454572640941:
    raise AssertionError
fullw, fw = actual(U - 1)
fullv, fv = actual(Us - 1)
if not (fw[:39] == W and fv[:39] == V):
    raise AssertionError
if not first_common(fullw, fullv) == {'actual_clock': 39, 'incoming_clock': 39, 'state': wt[-1]}:
    raise AssertionError
simultaneous = next((j for j, (a, b) in enumerate(zip(fullw, fullv)) if a == b))
if not simultaneous == 39:
    raise AssertionError
headw = replay(R - 1, 'O' * i)[:-1] + fullw
headv = replay(Q - 1, 'O' * (i - 2))[:-1] + fullv
if not first_common(headw, headv) == {'actual_clock': 53, 'incoming_clock': 51, 'state': wt[-1]}:
    raise AssertionError
rows = [payment_row(n, j) for j, n in enumerate(fullw)]
early = rows[:40]
if not all((r['rho'] >= R and (r['odd_only'] is None or r['odd_only'] >= R) for r in early)):
    raise AssertionError
first_rho = next((r for r in rows if r['rho'] < R))
first_odd = next((r for r in rows if r['odd_only'] is not None and r['odd_only'] < R))
modulus = 2 ** 39
guard = -wd['D_physical_shift'] * pow(3 ** wd['odds'], -1, modulus) % modulus
if not U % modulus == guard:
    raise AssertionError
if not w == guard * pow(3 ** i, -1, modulus) % modulus:
    raise AssertionError
families = []
for ii in (3, 4, 7, 11, 14, 23, 40, 103):
    ww = guard * pow(3 ** ii, -1, modulus) % modulus
    if ww % 3 == 0:
        ww += modulus
    uu, rr = (3 ** ii * ww, 2 ** ii * ww)
    if not replay(uu - 1, W)[-1] == replay(uu // 9 - 1, V)[-1]:
        raise AssertionError
    if not kap(uu // 9) == rr // 4:
        raise AssertionError
    families.append({'i': ii, 'w': ww, 'R': rr, 'Q': rr // 4})
oldw, oldv = (data(OLD_W), data(OLD_V))
if not oldw['C_shifted'] == oldv['C_shifted'] == 422849469:
    raise AssertionError
oldguard = -oldw['D_physical_shift'] * pow(3 ** oldw['odds'], -1, 2 ** 28) % 2 ** 28
if not oldguard == 8680203:
    raise AssertionError
if not (W[:7] == 'EOEEEOE' and V[:7] == 'EOEOOEO'):
    raise AssertionError
if not guard % 128 == 11:
    raise AssertionError
if not guard % 256 != oldguard % 256:
    raise AssertionError
if not 562059 % modulus != guard:
    raise AssertionError
controls = []
for m, c in ((3, -1), (5, 1)):
    at, aw = actual(U - 1, 39, m, c)
    bt, bw = actual(Us - 1, 39, m, c)
    if not at[-1] != bt[-1]:
        raise AssertionError
    controls.append({'map': [m, c], 'actual_word': aw, 'incoming_word': bw, 'actual_endpoint': at[-1], 'incoming_endpoint': bt[-1], 'formal_W': data(W, m, c), 'formal_V': data(V, m, c)})
negative_guard = -guard % modulus
nw = negative_guard * pow(3 ** i, -1, modulus) % modulus
if nw % 3 == 0:
    nw += modulus
nu, nr = (3 ** i * nw, 2 ** i * nw)
na = replay(nu + 1, W, 3, -1)
nb = replay(nu // 9 + 1, V, 3, -1)
if not na[-1] == nb[-1]:
    raise AssertionError
if not replay(nr + 1, 'O' * i, 3, -1)[-1] == nu + 1:
    raise AssertionError
if not replay(nr // 4 + 1, 'O' * (i - 2), 3, -1)[-1] == nu // 9 + 1:
    raise AssertionError
negative = {'native_guard_U': negative_guard, 'i': i, 'w': nw, 'R': nr, 'Q': nr // 4, 'common_endpoint': na[-1]}
strongword = W + fw[39]
if not strongword == W + 'O':
    raise AssertionError
strongdata = data(strongword)
strongmod = 2 ** 40
strongguard = -strongdata['D_physical_shift'] * pow(3 ** strongdata['odds'], -1, strongmod) % strongmod
if not U % strongmod == strongguard:
    raise AssertionError
affine_rows = []
for clock in range(40):
    prefix = data(W[:clock])
    cc, pp = (prefix['C_shifted'], prefix['odds'])
    if cc:
        hh = val(cc, 3)
        if strongword[clock] == 'O' or hh:
            aa = Fraction(2 ** hh * 3 ** pp, 3 ** hh * 2 ** clock)
            bb = Fraction(2 ** hh * cc, 3 ** hh * 2 ** clock)
            affine_rows.append({'kind': 'odd_only', 'clock': clock, 'prefix_odds': pp, 'constant_v3': hh, 'alpha': aa, 'beta': bb})
    elif not clock == 0:
        raise AssertionError
    end = clock
    while strongword[end] == 'E':
        end += 1
    prefix = data(strongword[:end])
    cc, pp = (prefix['C_shifted'], prefix['odds'])
    hh = val(cc, 3)
    aa = Fraction(2 ** hh * 3 ** pp, 3 ** hh * 2 ** end)
    bb = Fraction(2 ** hh * cc, 3 ** hh * 2 ** end)
    affine_rows.append({'kind': 'rho', 'clock': clock, 'normalization_end': end, 'prefix_odds': pp, 'constant_v3': hh, 'alpha': aa, 'beta': bb})
if not all((row['beta'] > 0 for row in affine_rows)):
    raise AssertionError
minrow = min(affine_rows, key=lambda x: x['alpha'])
threshold = next((ii for ii in range(3, 200) if all((ii + row['prefix_odds'] > row['constant_v3'] and row['alpha'] * Fraction(3, 2) ** ii >= 1 for row in affine_rows))))
if not threshold == 14:
    raise AssertionError
certificate = {'word': strongword, 'modulus': strongmod, 'U_guard': strongguard, 'reserve_threshold': threshold, 'payment_rows': len(affine_rows), 'min_alpha': str(minrow['alpha']), 'min_alpha_row': {k: str(v) if isinstance(v, Fraction) else v for k, v in minrow.items()}, 'min_alpha_times_3_over_2_to_threshold': str(minrow['alpha'] * Fraction(3, 2) ** threshold), 'max_constant_v3_minus_prefix_odds': max((row['constant_v3'] - row['prefix_odds'] for row in affine_rows))}
certificate['rows'] = [{k: str(v) if isinstance(v, Fraction) else v for k, v in row.items()} for row in affine_rows]
result = {'R': R, 'U': U, 'Q': Q, 'Us': Us, 'W': W, 'V': V, 'W_data': wd, 'V_data': vd, 'modulus': modulus, 'U_guard': guard, 'w_guard_i14': w, 'first_endpoint_meeting': first_common(fullw, fullv), 'first_head_meeting': first_common(headw, headv), 'first_equal_clock': simultaneous, 'endpoint_terminal_one_clocks': [len(fullw) - 1, len(fullv) - 1], 'min_rho_through_39': min((r['rho'] for r in early)), 'min_valid_odd_only_through_39': min((r['odd_only'] for r in early if r['odd_only'] is not None)), 'first_rho_payment': first_rho, 'first_odd_only_payment': first_odd, 'original_states_through_39': wt, 'incoming_states_through_39': vt, 'original_prefix28': data(W[:28]), 'full_original_payment_rows': rows, 'sample_reserves': families, 'L5282': {'W': OLD_W, 'V': OLD_V, 'W_data': oldw, 'V_data': oldv, 'U_guard': oldguard}, 'L5293': {'common_seed_U_mod128': guard % 128, 'held_U': 562059, 'held_U_mod_2pow39': 562059 % modulus}, 'fixed_input_controls': controls, 'opposite_guard_3xminus1': negative}
result['uniform_no_earlier_payment_certificate'] = certificate
(ROOT / 'quarter_crosscheck.json').write_text(json.dumps(result, indent=2) + '\n')
print(json.dumps({k: v for k, v in result.items() if k not in ('full_original_payment_rows', 'original_states_through_39', 'incoming_states_through_39')}, indent=2))
