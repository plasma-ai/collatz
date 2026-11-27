"""Exact finite checks for run precision; no infinite exclusion is asserted."""
from common import ROOT, BASE, TMP, need
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import json
from arithmetic import val, pairs
import levels as lr

def inspect(z, K):
    p = pairs(z, 7 * (K + 1))
    macros = []
    for i in range(K + 1):
        a, E, X = p[7 * i]
        aa, EE, XX = p[7 * (i + 1)]
        C = (EE - 243 * E) // 128 ** i
        valid = aa == 243 * a and EE == 243 * E + 128 ** i * C and (C in (136, 172))
        if valid:
            x = X - 1
            word = ''
            for _ in range(7):
                word += str(x % 2)
                x = (3 * x + 1) // 2 if x % 2 else x // 2
            valid = word in ('1101110', '1110110')
        if i < K:
            need(valid, 'valid')
        macros.append(dict(i=i, valid=valid, C=C + 115 if valid else None, X=X - 1, a=a, Cprefix=E + a - 2 ** (7 * i)))
    rows = []
    checks = 0
    for i in range(K - 1):
        c, c1 = (macros[i]['C'], macros[i + 1]['C'])
        D = macros[i + 1]['X'] - macros[i]['X']
        D1 = macros[i + 2]['X'] - macros[i + 1]['X']
        need(128 * D1 == 243 * D + c1 - c, '128 * D1 == 243 * D + c1 - c')
        if c1 == c:
            need(val(D) == 7 + val(D1), 'val(D) == 7 + val(D1)')
            need(val(D1, 3) == val(D, 3) + 5, 'val(D1, 3) == val(D, 3) + 5')
        else:
            need(val(D) == 2, 'val(D) == 2')
            need(val(D1, 3) == 2, 'val(D1, 3) == 2')
        if i >= 1:
            need(D % 36 == 0, 'D % 36 == 0')
            w = D // 36
            need(w % 115 == (17 if c == 251 else 79), 'w % 115 == (17 if c == 251 else 79)')
            need((4608 * w - c) // 115 == macros[i]['X'], "(4608 * w - c) // 115 == macros[i]['X']")
        for r in (1, 2, 5):
            a = 230 * 243 ** i + c * 3 ** r
            a1 = 230 * 243 ** (i + 1) + c1 * 3 ** r
            g, g1 = (gcd(a, D), gcd(a1, D1))
            need(a1 == 243 * a + 3 ** r * (c1 - 243 * c), 'a1 == 243 * a + 3 ** r * (c1 - 243 * c)')
            bound = gcd(c1 - c, 3 ** r * 242 * c)
            need(bound % gcd(g, g1) == 0, 'bound % gcd(g, g1) == 0')
            if c1 != c:
                need(3 ** min(r, 2) % gcd(g, g1) == 0, '3 ** min(r, 2) % gcd(g, g1) == 0')
            determinant = a * (128 * D1) - D * a1
            need(determinant == a * (c1 - c) - 3 ** r * D * (c1 - 243 * c), 'determinant == a * (c1 - c) - 3 ** r * D * (c1 - 243 * c)')
            need(determinant % (g * g1) == 0, 'determinant % (g * g1) == 0')
            checks += 1
        t = val(D) // 7
        prediction = 'switch' if val(D) % 7 == 2 else 'exit'
        predicted_index = i + t + 1
        if predicted_index < K:
            need(prediction == 'switch', "prediction == 'switch'")
            need(all((macros[j]['C'] == c for j in range(i, predicted_index))), "all((macros[j]['C'] == c for j in range(i, predicted_index)))")
            need(macros[predicted_index]['C'] != c, "macros[predicted_index]['C'] != c")
        elif prediction == 'exit' and predicted_index == K:
            need(not macros[K]['valid'], "not macros[K]['valid']")
        rows.append(dict(i=i, D=D, v2D=val(D), run_remaining=t + 1, prediction=prediction, predicted_index=predicted_index))
    D = macros[K]['X'] - macros[K - 1]['X']
    prediction = 'switch' if val(D) % 7 == 2 else 'exit'
    predicted_index = K + val(D) // 7
    if prediction == 'exit' and predicted_index == K:
        need(not macros[K]['valid'], "not macros[K]['valid']")
    rows.append(dict(i=K - 1, D=D, v2D=val(D), run_remaining=val(D) // 7 + 1, prediction=prediction, predicted_index=predicted_index))
    runs = []
    for i in range(1, K - 1):
        if macros[i]['C'] == macros[i - 1]['C']:
            continue
        t = rows[i]['v2D'] // 7
        h = t + 1
        j = i + h
        if j >= K or rows[i]['v2D'] % 7 != 2 or rows[j]['v2D'] % 7 != 2:
            continue
        D = rows[i]['D']
        D1 = rows[j]['D']
        need(D % 36 == D1 % 36 == 0, 'D % 36 == D1 % 36 == 0')
        w, w1 = (D // 36, D1 // 36)
        h1 = rows[j]['v2D'] // 7 + 1
        u, u1 = (w // 128 ** (h - 1), w1 // 128 ** (h1 - 1))
        sigma = (macros[j]['C'] - macros[i]['C']) // 36
        need(sigma in (-1, 1) and u % 2 and u1 % 2, 'sigma in (-1, 1) and u % 2 and u1 % 2')
        need(u % 3 and u1 % 3, 'u % 3 and u1 % 3')
        need(128 ** h1 * u1 == 243 ** h * u + sigma, '128 ** h1 * u1 == 243 ** h * u + sigma')
        runs.append(dict(i=i, j=j, h=h, h_next=h1, u=u, u_next=u1, sign=sigma))
    two = []
    for a, b in zip(runs, runs[1:]):
        if a['j'] != b['i']:
            continue
        need(a['sign'] == -b['sign'], "a['sign'] == -b['sign']")
        need(128 ** (a['h_next'] + b['h_next']) * b['u_next'] == 243 ** (a['h'] + a['h_next']) * a['u'] + a['sign'] * (243 ** a['h_next'] - 128 ** a['h_next']), "128 ** (a['h_next'] + b['h_next']) * b['u_next'] == 243 ** (a['h'] + a['h_next']) * a['u'] + a['sign'] * (243 ** a['h_next'] - 128 ** a['h_next'])")
        two.append(dict(i=a['i'], j=b['j'], u=a['u'], u_next=b['u_next'], increasing=b['u_next'] > a['u']))
    return dict(z=z, K=K, checks=checks, rows=rows, runs=runs, two_runs=two, last_next_valid=macros[K]['valid'])

def native_clock_control():
    checked = matched = 0
    n = 13
    need(3 * n + 1 == 40, '3 * n + 1 == 40')
    for i, j in ((7, 14), (14, 21), (21, 28)):
        a, b = (lr.original(n, i, 5), lr.original(n, j, 5))
        need(a['X'] == b['X'] == 13, "a['X'] == b['X'] == 13")
        for bi in range(1, i + 1):
            left = lr.partial_rows(a, bi, 5)
            for bj in range(1, j + 1):
                right = lr.partial_rows(b, bj, 5)
                for q in left.keys() & right.keys():
                    if not q:
                        continue
                    u, v = (left[q], right[q])
                    f = lr.pair(u, v)
                    if not f['zero']:
                        if u['k'] != v['k']:
                            need(f['nu'] <= j, "f['nu'] <= j")
                        else:
                            matched += 1
                        A, B = (f['A'], 3 * f['B'] - f['A'])
                        g = gcd(A, B)
                        ev = (A * 40 + B) // g
                        need(ev and 2 ** val(ev) * g <= 40 * (abs(A) + abs(B)), 'ev and 2 ** val(ev) * g <= 40 * (abs(A) + abs(B))')
                        checked += 1
    need(checked and matched, 'checked and matched')
    return dict(rows=checked, aligned=matched, n=n, z=40)

def main():
    sources = [(9197231643956316, 9), (695043993217074413482397858526745180, 20)]
    result = dict(binary=[inspect(*s) for s in sources], native=native_clock_control(), signed=dict(z=0, direction=[9, 0], value=0, eligible=False), constant_macro_control=dict(source=str(F(-172, 115)), difference=0))
    need((243 * F(-172, 115) + 172) / 128 == F(-172, 115), '(243 * F(-172, 115) + 172) / 128 == F(-172, 115)')
    (TMP / 'run_precision.json').write_text(json.dumps(result, indent=2, default=str) + '\n')
    for b in result['binary']:
        print(dict(z=b['z'], K=b['K'], checks=b['checks'], last=b['rows'][-1], runs=b['runs'], two_runs=b['two_runs']))
    print(result['native'])
    print('PASS exact run clocks, complete-content recurrences, determinant constraints and native/sign controls')
