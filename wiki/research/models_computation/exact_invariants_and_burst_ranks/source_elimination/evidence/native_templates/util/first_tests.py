"""Exact author diagnostics of the proposed half-context construction."""
import importlib.util, json
from pathlib import Path
from fractions import Fraction
from .common import DATA, EVIDENCE_ROOT, TRITS, need, lift_exponents
f = DATA

def coeff(w):
    u, b, d = (1, 0, 1)
    for z in w:
        if z == 'E':
            u, b = (2 * u, 2 * b + d)
        else:
            u, b, d = (2 * u, 2 * b, 3 * d)
    return (u, b, d)

def ff(w, h):
    u, b, d = coeff(w)
    return (u * h - b) / d

def modreplay(j, w):
    n = f['N0'] + f['P'] * j
    p = w.count('O')
    mod = 3 ** (p + 3)
    h = 4 * (pow(2, n, mod) - 1) % mod
    for i, z in enumerate(w):
        if z == 'O':
            if h % 3:
                return dict(native=False, fail=i + 1, unit=h % 3)
            h = 2 * h // 3
            mod //= 3
            h %= mod
        else:
            h = (2 * h - 1) % mod
    u, b, d = coeff(w)
    L = d * 2 ** 36 - 4 * f['D'] * u
    K = d * (f['D'] - f['C0']) + f['D'] * (4 * u + b)
    need(n > abs(K).bit_length() + 1, 'exact price dominance')
    return dict(native=True, O=p, E=len(w) - p, residue=h % 27, canonical=w[-1:] == 'O' and h % 3 != 0, L=L, K=K, pays=L > 0 or (L == 0 and K > 0))

def allwords(n):
    for k in range(2 ** n):
        yield ''.join(('O' if k >> i & 1 else 'E' for i in range(n)))

def run_checks():
    checks = 0
    for r in range(1, 10):
        for H in (Fraction(7, 5), Fraction(19, 7), Fraction(0), Fraction(123)):
            need(ff('O' + 'E' + 'O' * (r - 1), H) == ff('EE' + 'O' * r, H) / 2, 'half identity')
            checks += 1
    for m in range(7):
        for S in allwords(m):
            u, b, d = coeff(S)
            for Sp in ('', 'EO', 'EEOO', 'OOEEO', 'EOEOO'):
                up, bp, dp = coeff(Sp)
                X = Fraction(123, 7)
                R = ff(S, X)
                G = 2 * u * bp - up * b
                need(ff(Sp, X / 2) == (up * d * R - G) / (2 * u * dp), 'complete overlap formula')
                checks += 1
    W = 'OOOEEOO' + 'EOO' * 9
    need(W == ('OOE' * 10 + 'EOOO')[::-1], 'complete original inverse return')
    u, b, d = coeff('EOO' * 9)
    need((u, b, d) == (8 ** 9, 4 * (9 ** 9 - 8 ** 9), 9 ** 9), 'exact suffix coefficients')
    need(b % d != 0, 'unchanged suffix forbidden')
    need(9 ** 9 > 2 * 8 ** 9, 'native half is above R')
    rows = []
    for j in [0, 1, 25, f['j']]:
        rows.append(dict(j=str(j), original=modreplay(j, W), half=modreplay(j, 'OOOOEO'), partial=modreplay(j, 'OOOOE'), calibration=modreplay(j, f['calibration_word'])))
        need(rows[-1]['original']['native'] and rows[-1]['original']['L'] == 0 and (rows[-1]['original']['K'] == 0), 'original equality')
        need(rows[-1]['half']['native'] and rows[-1]['half']['residue'] % 3 == 1 and (not rows[-1]['half']['pays']), 'half absorbs above price')
        n = f['N0'] + f['P'] * j
        mb = 81 * 3 ** 10
        num = (pow(2, n + 7, mb) - 209) % mb
        need(num % 81 == 0, 'partial entry full divisor')
        B = num // 81
        need(B % 27 == rows[-1]['partial']['residue'], 'partial entry formula')
    spec = importlib.util.spec_from_file_location('interacting', EVIDENCE_ROOT / 'carry_lifting/util/interacting.py')
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    reg = mod.regressions()
    cycles = []
    for a, c, x in [(3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 17)]:
        start = x
        orb = []
        while not orb or x != start:
            need(x not in orb, 'control closes at source')
            orb.append(x)
            x = (a * x + c) // 2 if x % 2 else x // 2
            need(len(orb) < 100, 'control bound')
        cycles.append(dict(a=a, c=c, orbit=orb))
    return dict(identity_checks=checks, source_rows=rows, regressions=reg, controls=cycles)
