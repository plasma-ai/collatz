"""Exact finite scope tests for repetition, balance, and rational paths."""
from fractions import Fraction as F
from math import gcd, isqrt, log2
from flint import fmpz_mat, fmpq_mat
from util.common import need, kernel


def ordinary_realizer(w):
    B = S = 0
    a = 0
    for j, e in enumerate(w):
        mod = 2 ** (j + 1)
        a = (e * 2 ** j - B) * pow(3 ** S, -1, mod) % mod
        B = 3 ** e * B + e * 2 ** j
        S += e
    seed = a or 2 ** len(w)
    states = [seed]
    bank = odds = 0
    for j, e in enumerate(w):
        need(states[-1] % 2 == e, 'Exact obligation: states[-1] % 2 == e')
        states.append((3 * states[-1] + 1) // 2 if e else states[-1] // 2)
        bank = 3 ** e * bank + e * 2 ** j
        odds += e
        need(2 ** (j + 1) * states[-1] == 3 ** odds * seed + bank, 'Exact obligation: 2 ** (j + 1) * states[-1] == 3 ** odds * seed + bank')
    return (seed, states)

def sturmian():
    out = []
    for m in (16, 32, 64, 128):
        floors = [(isqrt(2 * j * j) + 1) // 2 for j in range(3 * m + 3)]
        w = [floors[j + 1] - floors[j] for j in range(len(floors) - 1)]
        seen = {}
        found = None
        for j in range(m + 2):
            v = tuple(w[j:j + m])
            if v in seen:
                found = (seen[v], j)
                break
            seen[v] = j
        need(found is not None, 'Exact obligation: found is not None')
        i, j = found
        seed, states = ordinary_realizer(w[:j + m])
        delta = states[j] - states[i]
        need(delta and delta % 2 ** m == 0, 'Exact obligation: delta and delta % 2 ** m == 0')
        need(2 ** m <= abs(delta) < F(3, 2) ** j * (seed + 1), 'Exact obligation: 2 ** m <= abs(delta) < F(3, 2) ** j * (seed + 1)')
        out.append(dict(m=m, i=i, j=j, seed=str(seed), prefix=''.join(map(str, w[:j + m])), lower_log2_source=m - j * log2(1.5), actual_log2_source=log2(seed + 1), difference=str(delta)))
    return out

def chart_realizer(p, q, c, word, coset=None):
    B = 0
    for j, e in enumerate(word):
        B = p * B + e * q ** j
    Q = q ** len(word)
    y = -c * B * pow(p ** len(word), -1, Q) % Q
    if coset is not None:
        mod, a = coset
        y += Q * ((a - y) * pow(Q, -1, mod) % mod)
    if not y:
        y = Q * (coset[0] if coset else 1)
    ys = [y]
    for e in word:
        v = p * ys[-1] + c * e
        need(v % q == 0, 'Exact obligation: v % q == 0')
        ys.append(v // q)
    return (y, ys)

def balance_tests():
    eper = [0, 0, 1, 1]
    N = 8
    L = 3 * N // 4
    b = N + 1
    negative = []
    for p, q in ((9, 8), (243, 128), (2187, 2048)):
        c = p - q
        B = sum((e * p ** (3 - j) * q ** j for j, e in enumerate(eper)))
        y0 = F(-c * B, p ** 4 - q ** 4)
        ys = [y0]
        es = []
        for j in range(N + L + 2):
            e = eper[j % 4]
            es.append(e)
            ys.append((p * ys[-1] + c * e) / q)
        need(ys[4] == y0 and all((-1 < y < 0 for y in ys)), 'Exact obligation: ys[4] == y0 and all((-1 < y < 0 for y in ys))')
        T, K = kernel(es[1:N + L + 1], N)
        R = fmpq_mat([[int(T[j, i]) for i in range(b)] for j in range(L)] + [[str(ys[b - i]) for i in range(b)]])
        need(R.rank() == T.rank(), 'Exact obligation: R.rank() == T.rank()')
        negative.append(dict(p=p, q=q, c=c, y0=str(y0), rank=T.rank(), row_image=True, balanced=False, positive=False))
    word = eper * 5
    y0, ys = chart_realizer(243, 128, 115, word, (115, 106))
    need(y0 % 115 == 106, 'Exact obligation: y0 % 115 == 106')
    x0 = (36 * y0 - 251) // 115
    need(115 * x0 + 251 == 36 * y0 and x0 > 0 and x0 % 2, 'Exact obligation: 115 * x0 + 251 == 36 * y0 and x0 > 0 and x0 % 2')
    x = x0
    bank = odds = t = 0
    parity = []
    for e, y in zip(word, ys[1:]):
        expected = '1101110' if e else '1110110'
        block = ''
        for _ in range(7):
            bit = x % 2
            block += str(bit)
            parity.append(bit)
            x = (3 * x + 1) // 2 if bit else x // 2
            bank = 3 ** bit * bank + bit * 2 ** t
            odds += bit
            t += 1
            need(2 ** t * x == 3 ** odds * x0 + bank, 'Exact obligation: 2 ** t * x == 3 ** odds * x0 + bank')
        need(block == expected and 115 * x + 251 == 36 * y, 'Exact obligation: block == expected and 115 * x + 251 == 36 * y')
    T, K = kernel(word[1:N + L + 1], N)
    R = fmpz_mat([[int(T[j, i]) for i in range(b)] for j in range(L)] + [[ys[b - i] for i in range(b)]])
    need(R.rank() > T.rank(), 'Exact obligation: R.rank() > T.rank()')
    return dict(periodic_row_images=negative, positive_GE=dict(y0=str(y0), x0=str(x0), digits=''.join(map(str, word)), parity=''.join(map(str, parity)), steps=t, balanced=False, row_image=False, bank=str(bank)))

def rational_tests():
    out = []
    for p, q in ((9, 8), (243, 128), (2187, 2048), (3, 2)):
        c = p - q
        counts = {}
        longest = -1
        longest_source = None
        limit = max(64, 4 * q)
        for D in range(1, 32, 2):
            for a in range(-limit, limit + 1):
                if gcd(a, D) != 1:
                    continue
                x = a
                seen = {}
                trace = []
                status = 'cutoff'
                for j in range(64):
                    if x in seen:
                        status = 'cycle'
                        break
                    seen[x] = j
                    opts = [e for e in (0, 1) if (p * x + c * D * e) % q == 0]
                    need(len(opts) <= 1, 'Exact obligation: len(opts) <= 1')
                    if not opts:
                        status = 'escape'
                        break
                    e = opts[0]
                    trace.append(e)
                    x = (p * x + c * D * e) // q
                key = ('positive_' if a > 0 else 'nonpositive_') + status
                counts[key] = counts.get(key, 0) + 1
                if a > 0 and len(trace) > longest:
                    longest = len(trace)
                    longest_source = (a, D, status, trace)
        out.append(dict(p=p, q=q, c=c, counts=counts, max_positive_steps=longest, longest_source=longest_source, finite_scope=f'reduced |a|<={limit}, odd D<=31, cutoff64'))
    return out

def retained_ge():
    y0 = 42320696565383753730142410189463477631
    need(y0 % 115 == 106, 'Exact obligation: y0 % 115 == 106')
    x0 = (36 * y0 - 251) // 115
    need(115 * x0 + 251 == 36 * y0 and x0 > 0 and x0 % 2, 'Exact obligation: 115 * x0 + 251 == 36 * y0 and x0 > 0 and x0 % 2')
    y = y0
    x = x0
    digits = []
    bank = odds = t = 0
    for j in range(64):
        opts = [e for e in (0, 1) if (243 * y + 115 * e) % 128 == 0]
        if not opts:
            break
        e = opts[0]
        digits.append(e)
        y = (243 * y + 115 * e) // 128
        block = ''
        for _ in range(7):
            bit = x % 2
            block += str(bit)
            x = (3 * x + 1) // 2 if bit else x // 2
            bank = 3 ** bit * bank + bit * 2 ** t
            odds += bit
            t += 1
            need(2 ** t * x == 3 ** odds * x0 + bank, 'Exact obligation: 2 ** t * x == 3 ** odds * x0 + bank')
        need(block == ('1101110' if e else '1110110'), "Exact obligation: block == ('1101110' if e else '1110110')")
        need(115 * x + 251 == 36 * y, 'Exact obligation: 115 * x + 251 == 36 * y')
    need(len(digits) >= 20, 'Exact obligation: len(digits) >= 20')
    return dict(y0=str(y0), x0=str(x0), legal_blocks=len(digits), digits=''.join(map(str, digits)), first_illegal_y=str(y), logarithmic_height=log2(y0), scope='retained twenty-step source replayed; no minimality re-proved')
