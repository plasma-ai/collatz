"""Exact tests of integer recentering, including its unpaid unit-cofactor state."""
import json
from pathlib import Path
HERE = globals().get('WORK', Path(__file__).resolve().parent.parent / 'output')

def require(condition, message):
    if not condition:
        raise ArithmeticError(message)

def native(x, a=3, b=1):
    return (a * x + b) // 2 if x & 1 else x // 2

def rank(x):
    while not x & 1:
        x //= 2
    z = x + 1
    s = 0
    while not z % 3:
        z //= 3
        s += 1
    return z * 2 ** s

def recenter(x, M, C, q, a=3, b=1, strip=False):
    require(x == C + M * q and x > 0 and (-M <= C < 0), 'input state')
    p, eps = (x & 1, q & 1)
    MM = a ** p * M
    numerator = a ** p * C + b * p - eps * MM
    require(numerator % 2 == 0, 'integral new center')
    CC, qq = (numerator // 2, (q + eps) // 2)
    xx = native(x, a, b)
    if strip:
        while qq % a == 0:
            qq //= a
            MM *= a
    require(xx == CC + MM * qq and -MM <= CC < 0, 'output state')
    require(qq < q if q > 1 else qq == 1, 'cofactor change')
    return (xx, MM, CC, qq)

def lower_odd_originals(R):
    out = {}
    s = 1
    while 2 ** s < R:
        for w in range(1, (R - 1) // 2 ** s + 1, 2):
            if w % 3 == 0:
                continue
            for u in range(1, s + 1):
                m = 2 ** u * 3 ** (s - u) * w - 1
                require(rank(m) == 2 ** s * w < R, 'enumerated original rank')
                out[m] = rank(m)
        s += 1
    return out
out = {'reset': [], 'unit_control_cycles': [], 'budget_counterexample': {}}
for q in (1, 7, 11, 19, 31, 103):
    r = 75
    M = 3 ** r
    x = M * q - 10
    xx, MM, CC, qq = recenter(x, M, -10, q)
    require(MM == 3 ** 76 and CC == -(3 ** 76 + 29) // 2, 'r=75 center')
    require(qq == (q + 1) // 2, 'r=75 quotient')
    if q % 4 == 3:
        y2, M2, C2, q2 = recenter(xx, MM, CC, qq)
        require(M2 == 3 ** 77 and C2 == -(3 ** 77 + 85) // 4, 'second center')
        require(q2 == (q + 1) // 4, 'second quotient')
    out['reset'].append(dict(q=q, new_q=qq, new_center=CC, new_M=MM))
cycles = [(3, -1, [5, 7, 10]), (3, -1, [17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34]), (5, 1, [13, 33, 83, 208, 104, 52, 26]), (5, 1, [17, 43, 108, 54, 27, 68, 34])]
for a, b, cyc in cycles:
    x = cyc[0]
    M = a ** 5
    C, q = (x - M, 1)
    initial_M = M
    for j in range(2 * len(cyc)):
        require(x == cyc[j % len(cyc)], 'control point')
        x, M, C, q = recenter(x, M, C, q, a, b, strip=True)
        require(q == 1 and x != 1, 'unit cofactor is not absorption')
    require(x == cyc[0], 'complete control cycle')
    out['unit_control_cycles'].append(dict(a=a, b=b, cycle=cyc, initial_M=initial_M, final_M=M, final_center=C, cofactor=q))
R = rank(27)
originals = lower_odd_originals(R)
visited = set()
orbits = {}
for m in originals:
    path, x = ([], m)
    for _ in range(10000):
        path.append(x)
        visited.add(x)
        if x == 1:
            break
        x = native(x)
    else:
        raise ArithmeticError('unclosed lower-rank original orbit')
    orbits[m] = path
rows = []
x, M, C, q = (27, 1, -1, 28)
a_word, c_word, h_word = (1, 0, 1)
for t in range(9):
    seed = 27 - 2 ** t * q
    require((a_word * seed + c_word) // h_word == C, 'original-center pullback')
    require(q == (28 + 2 ** t - 1) // 2 ** t, 'closed quotient formula')
    require(x not in visited and rank(x) >= R, 'source remains unpaid')
    rows.append(dict(t=t, x=x, M=M, C=C, q=q, original_seed=seed, seed_height=-seed, seed_positive_rank=rank(-seed), source_rank=rank(x)))
    p = x & 1
    if p:
        a_word, c_word = (3 * a_word, 3 * c_word + h_word)
    h_word *= 2
    x, M, C, q = recenter(x, M, C, q, strip=True)
require(rows[6]['seed_height'] > R and rows[6]['seed_positive_rank'] > R, 'center budget crosses before a merger or rank payment')
out['budget_counterexample'] = dict(n=27, R=R, original_atom='1/196', lower_odd_originals=originals, complete_lower_orbits=orbits, max_lower_orbit=max(visited), rows=rows)
known = 80
known_path = [known]
while known != 1:
    known = native(known)
    known_path.append(known)
require(len(known_path) - 1 == 8 and rank(80) == 4 and (rows[8]['x'] == 242), 'known upper deadline counterexample')
out['known_upper_deadline'] = dict(target_original=27, known_original=80, known_rank=4, original_R=28, known_path=known_path, target_at_deadline=242, target_rank_at_deadline=rank(242), no_smaller_original_merger_through_deadline=True)
(HERE / 'adaptive_centers.json').write_text(json.dumps(out, indent=2) + '\n')
print('Adaptive center r=75: integral cofactor reduction verified; unit state preserves all four control cycles.')
print(f'Original 27: all {len(originals)} lower-rank odd originals closed; center budget crossed at clock6 while unpaid through8.')
print('Known upper80=3*27-1 reaches1 at8; target is242, rank122, still unpaid.')
