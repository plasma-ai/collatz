"""Exact first tests of two-sided congruences, signed arcs and native controls."""
import json
import sys
from pathlib import Path
from itertools import product
from fractions import Fraction as F
from math import log2
from flint import fmpz_mat, ctx
ctx.threads = 1
EV = Path(__file__).resolve().parents[3] / 'evidence'
from util.native import native, paired_realizer, kernel_row, lift
from util.checks import need
P, Q, R = (243, 128, 115)

def crt(a, m, b, n):
    return (a + m * ((b - a) * pow(m, -1, n) % n)) % (m * n)

def carry(word):
    acc, qpow = (0, 1)
    for bit in word:
        acc = P * acc + bit * qpow
        qpow *= Q
    return acc

def realizer(word):
    mod = Q ** len(word)
    res = -R * carry(word) * pow(P ** len(word), -1, mod) % mod
    return crt(res, mod, 106, R)

def replay(y, word):
    states = [y]
    for bit in word:
        need((y + bit) % Q == 0, '(y + bit) % Q == 0')
        need(y % R == 106, 'y % R == 106')
        need((P * y + R * bit) % Q == 0, '(P * y + R * bit) % Q == 0')
        y = (P * y + R * bit) // Q
        states.append(y)
    return states

def arc_check(word, states):
    lam = F(Q, P)
    tail = F(R, P) * lam / (1 - lam ** 2)
    C = states[0] + F(R, P) * sum((bit * lam ** j for j, bit in enumerate(word))) + lam ** len(word) * tail
    eta = C / Q
    for j, bit in enumerate(word):
        M = F(states[j] + bit, Q)
        need(M.denominator == 1, 'M.denominator == 1')
        delta = eta * (1 / lam) ** j - M
        need(0 < abs(delta) < F(1, P), '0 < abs(delta) < F(1, P)')
        need((delta < 0) == bool(bit), '(delta < 0) == bool(bit)')
        need(M % R == (79 if bit else 17), 'M % R == (79 if bit else 17)')

def debruijn(k):
    a = [0] * (2 * k)
    out = []

    def rec(t, period):
        if t > k:
            if k % period == 0:
                out.extend(a[1:period + 1])
            return
        a[t] = a[t - period]
        rec(t + 1, period)
        for j in range(a[t - period] + 1, 2):
            a[t] = j
            rec(t + 1, t)
    rec(1, 1)
    return out + out[:k - 1]

def main():
    summary = {}
    data27 = native(27, 20)
    coeffs = [-255, 9, 3, 162, -201, 27, 94]
    residuals = [sum((coeffs[i] * data27[3][j + i] for i in range(7))) for j in range(14)]
    need(residuals[:6] == [0] * 6 and residuals[6] != 0, 'residuals[:6] == [0] * 6 and residuals[6] != 0')
    need(F(abs(coeffs[0]), abs(coeffs[-1])) == F(3 * 5 * 17, 2 * 47), 'F(abs(coeffs[0]), abs(coeffs[-1])) == F(3 * 5 * 17, 2 * 47)')
    summary['companion_27'] = dict(coefficients=coeffs, determinant='255/94', first_failure=residuals[6])
    assets = json.loads((EV / 'assets/two_functionals.json').read_text())
    held = []
    for item in assets:
        if 'row' not in item:
            continue
        seed, N = (int(item['seed']), item['N'])
        mult, c = (item.get('m', 3), item.get('c', 1))
        data = native(seed, N + 3 * N // 4 + 2, mult, c)
        price, lower = kernel_row(item['row'], data, N, 3 * N // 4, mult)
        full = lift(seed, item['row'], data, mult)
        held.append(dict(seed=str(seed), N=N, gamma_nonzero=bool(full['gamma']), price=str(price), lower=str(lower)))
    summary['held_rows_replayed'] = held

    def vp(n, p):
        v = 0
        while n % p == 0:
            n //= p
            v += 1
        return v
    runs_checked = 0
    for seed in (1, 27, 837799, 2 ** 127 - 1, 3832445420437052149982714874822651, 74402956057151348434456331992187273211):
        runs = []
        state = seed
        for _ in range(16):
            k = vp(state + 1, 2)
            v = (state + 1) // 2 ** k
            numer = 3 ** k * v - 1
            e = vp(numer, 2)
            runs.append((k, e, v))
            state = numer // 2 ** e
        for r in (2, 4, 8, 16):
            ks, es, vs = zip(*runs[:r])
            nn = sum(ks[:-1])
            dd = sum(ks[1:]) + sum(es[:-1])
            X = 3 ** nn * vs[0]
            U = [(2 ** es[j] - 1) * 2 ** (sum(ks[1:j + 1]) + sum(es[:j])) * 3 ** sum(ks[j + 1:r - 1]) for j in range(r - 1)]
            need(X + sum(U) == 2 ** dd * vs[-1], 'X + sum(U) == 2 ** dd * vs[-1]')
            for h in range(1, r - 1):
                need(vp(X + sum(U[:h]), 2) == sum(ks[1:h + 1]) + sum(es[:h]), 'vp(X + sum(U[:h]), 2) == sum(ks[1:h + 1]) + sum(es[:h])')
            actual = F(vs[0], 3 ** vp(vs[0], 3) * 2 ** dd)
            for e in es[:-1]:
                actual *= F(2 ** e - 1, 3 ** vp(2 ** e - 1, 3))
            need(actual <= F(vs[0], 2 ** sum(ks[1:])), 'actual <= F(vs[0], 2 ** sum(ks[1:]))')
            runs_checked += 1
    summary['exact_multirun_product_cases'] = runs_checked
    floors = []
    for k in range(1, 13):
        best = None
        bestword = None
        for word in product((0, 1), repeat=k):
            y = realizer(word)
            states = replay(y, word)
            if best is None or y < best:
                best, bestword = (y, word)
            if k <= 6:
                arc_check(word, states)
                original, ys, _ = paired_realizer(word)
                need(ys == states, 'ys == states')
                literal = native(original, 7 * k)
                expected = [v for bit in word for v in ((1, 1, 0, 1, 1, 1, 0) if bit else (1, 1, 1, 0, 1, 1, 0))]
                need(literal[4] == expected, 'literal[4] == expected')
        floors.append(dict(k=k, h=str(best), word=''.join(map(str, bestword)), log2_h=log2(best)))
    need(all((int(x['h']) <= int(y['h']) for x, y in zip(floors, floors[1:]))), "all((int(x['h']) <= int(y['h']) for x, y in zip(floors, floors[1:])))")
    summary['finite_source_floors'] = floors
    tested = 0
    for k in range(1, 6):
        for word in product((0, 1), repeat=2 * k):
            y0 = realizer(word)
            states = replay(y0, word)
            a = R * carry(word[:k]) * pow(Q ** k, -1, P ** k) % P ** k
            b = -R * carry(word[k:]) * pow(P ** k, -1, Q ** k) % Q ** k
            central = crt(a, P ** k, b, Q ** k)
            central = crt(central, (P * Q) ** k, 106, R)
            need(central == states[k], 'central == states[k]')
            need(Q ** k * central == P ** k * y0 + R * carry(word[:k]), 'Q ** k * central == P ** k * y0 + R * carry(word[:k])')
            tested += 1
    summary['central_CRT_exact_cases'] = tested
    word = debruijn(4)
    y0 = realizer(word)
    states = replay(y0, word)
    arc_check(word, states)
    need(len({tuple(word[j:j + 4]) for j in range(len(word) - 3)}) == 16, 'len({tuple(word[j:j + 4]) for j in range(len(word) - 3)}) == 16')
    summary['full_binary_local_language'] = dict(word=''.join(map(str, word)), y0=str(y0), factors4=16)
    controls = []
    for seed, mult, carry0 in ((5, 3, -1), (17, 3, -1), (13, 5, 1), (17, 5, 1), (1, 3, 1), (2 ** 255 - 1, 3, 1)):
        N, L = (80, 60)
        data = native(seed, N + L + 2, mult, carry0)
        ns, gs, ys, ds = data[:4]
        T = [[ds[k - i] for i in range(N + 1)] for k in range(N + 1, N + 1 + L)]
        rank = fmpz_mat(T + [list(reversed(gs[1:N + 2])), list(reversed(ys[1:N + 2]))]).rank() - fmpz_mat(T).rank()
        controls.append(dict(seed=str(seed), multiplier=mult, carry=carry0, N=N, joint_rank=rank))
        need(rank == (1 if seed == 2 ** 255 - 1 else 0), 'rank == (1 if seed == 2 ** 255 - 1 else 0)')
    summary['native_controls'] = controls
    affine_controls = []
    for mult, c, b0, delta in ((3, 1, 251, 36), (3, -1, 251, 36), (5, 1, 1087, 100)):
        p0, q0, count = (mult ** 5, 128, 0)
        r0 = p0 - q0
        for word in product((0, 1), repeat=4):
            bits = [v for bit in word + (0,) for v in ((1, 1, 0, 1, 1, 1, 0) if bit else (1, 1, 1, 0, 1, 1, 0))]
            bank, odd = (0, 0)
            for j, bit in enumerate(bits):
                if bit:
                    bank = mult * bank + c * 2 ** j
                    odd += 1
            modulus = 2 ** len(bits)
            original = -bank * pow(mult ** odd, -1, modulus) % modulus or modulus
            data = native(original, len(bits), mult, c)
            need(data[4] == bits, 'data[4] == bits')
            for j, bit in enumerate(word):
                x0, x1 = (data[0][7 * j], data[0][7 * (j + 1)])
                need(q0 * x1 == p0 * x0 + c * (b0 + delta * bit), 'q0 * x1 == p0 * x0 + c * (b0 + delta * bit)')
                if j:
                    y0, y1 = (F(r0 * x0 + c * b0, delta), F(r0 * x1 + c * b0, delta))
                    need(y0.denominator == 1, 'y0.denominator == 1')
                    need(q0 * y1 == p0 * y0 + c * r0 * bit, 'q0 * y1 == p0 * y0 + c * r0 * bit')
                    need(y1.denominator == 1, 'y1.denominator == 1')
                    if mult == 3 and c == 1:
                        need(y0 % 115 == 106 and y0 % 128 == -bit % 128, 'y0 % 115 == 106 and y0 % 128 == -bit % 128')
                    elif mult == 3:
                        need(y0 % 115 == 9 and y0 % 128 == bit, 'y0 % 115 == 9 and y0 % 128 == bit')
                    else:
                        need(y0 % 2997 == 880 and y0 % 128 == -bit % 128, 'y0 % 2997 == 880 and y0 % 128 == -bit % 128')
            count += 1
        affine_controls.append(dict(multiplier=mult, carry=c, p=p0, q=q0, paired_carry=c * r0, words4=count))
    summary['full_affine_macro_controls'] = affine_controls
    tm = [j.bit_count() % 2 for j in range(256)]
    for m in range(1, 7):
        k = 2 ** m
        need(tm[:k] == tm[3 * k:4 * k], 'tm[:k] == tm[3 * k:4 * k]')
        need(Q ** k > F(P, Q) ** (3 * k), 'Q ** k > F(P, Q) ** (3 * k)')
    summary['thue_morse_early_repetition_checked_m'] = list(range(1, 7))
    summary['thue_morse_rate_Q_gt_r_cubed'] = Q ** 4 > P ** 3
    return summary
