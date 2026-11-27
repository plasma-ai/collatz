"""The positive zero fixtures, complete reset, and native controls."""
from fractions import Fraction as F
from math import gcd
from checks import require
import ge

GAMMA = (-21884509439, -10950369203, -1940841847, 12838803096,
         46344884148, 8292690286, 26805459550, 9230180655, -39356694626,
         -23297673840, 103093708, 36239570644, -14015085231)
V0 = 389961010600340513669297705657816
X0 = 14038596381612258492094717403681371
Z0 = X0 + 1
WORD = tuple(map(int, '111100000010110001'))


def main():
    p, q, R = 243, 128, 115
    root, _, ys, word = ge.history(173654016)
    require(word == [0, 0, 1], 'simple fixture full word')
    require(128 * ys[1] - 243 * ys[0] == 0, 'positive evaluation at a formal root')
    require(-243 * word[1] + 128 * word[2] == 128, 'next residual and its seven-bit valuation')
    require(X0 == 36 * V0 - 5 and (115 * Z0 + 136) % 36 == 0,
            'full native chart denominators')
    vs, C = [V0], [0]
    for i, e in enumerate(WORD):
        num = p * vs[-1] - 9 + e
        require(num % q == 0 and num > 0, 'actual positive integer clock step')
        vs.append(num // q)
        C.append(p * C[-1] + (e - 9) * q**i)
    for i in range(len(vs)):
        require(q**i * vs[i] == p**i * V0 + C[i], 'complete source identity')
    windows = [tuple(WORD[j:j + 6]) for j in range(13)]
    require(len(set(windows)) == 13, 'distinct literal six-letter windows')
    sums = [sum(g * WORD[i + j] for i, g in enumerate(GAMMA)) for j in range(6)]
    require(sums == [-35848908916] * 6, 'all six gamma window constraints')
    src = sum(g * p**i * q**(12 - i) for i, g in enumerate(GAMMA))
    require(src == 1, 'weighted source coefficient is exactly one')
    A = R * src
    B = R * sum(g * C[i] * q**(12 - i) for i, g in enumerate(GAMMA))
    B += (sums[0] - 9 * sum(GAMMA)) * q**12
    require(A == 115 and B == -115 * V0 and gcd(A, B) == 115,
            'entire clock-chart primitive content')
    require(A * V0 + B == 0, 'nonconstant clock form vanishes at its positive source')
    zs = [Z0]
    E = [0]
    bits = [1 - e for e in WORD]
    for i, bit in enumerate(bits):
        num = p * zs[-1] + 172 - 36 * bit
        require(num % q == 0, 'unchanged zeta source and native denominators')
        zs.append(num // q)
        E.append(p * E[-1] + (172 - 36 * bit) * q**i)
    t = sum(GAMMA) - sums[0]
    Bz = R * sum(g * E[i] * q**(12 - i) for i, g in enumerate(GAMMA))
    Bz += (172 * sum(GAMMA) - 36 * t) * q**12
    content = gcd(A, Bz)
    require((A // content, Bz // content) == (1, -Z0), 'primitive zeta zero line')
    require(7 * 18 - ge.v2(content) == 126, 'precision after the complete content')
    x = X0
    for e in WORD:
        for bit in ('1110110' if e == 0 else '1101110'):
            require(x > 1 and x % 2 == int(bit), 'each physical native prefix')
            x = (3 * x + 1) // 2 if x % 2 else x // 2
    x, steps = X0, 0
    while x != 1 and steps < 1000:
        x = (3 * x + 1) // 2 if x % 2 else x // 2
        steps += 1
    require(x == 1 and steps == 887, 'fixture is a finite positive source')
    for mult, toll, start, length in ((3, -1, 5, 3), (3, -1, 17, 11),
                                      (5, 1, 13, 7), (5, 1, 17, 7)):
        x, odd = start, 0
        for j in range(length):
            odd += x % 2
            x = (mult * x + toll) // 2 if x % 2 else x // 2
            require((x == start) == (j == length - 1), 'complete control cycle')
        require((mult**odd < 2**length) == (mult == 5), 'control sign or multiplier')
    horizon = 40
    d = [6 + j + (j.bit_count() % 2) for j in range(horizon + 1)]
    S = [0]
    for j in range(horizon):
        S.append(S[-1] + d[j])
    T = [S[j] + j + d[j] - 6 for j in range(horizon + 1)]
    E = [0]
    for j in range(horizon):
        E.append(3**d[j] * E[-1] + 2**T[j])
    modulus = 2**T[-1]
    source = -E[-1] * pow(3**S[-1], -1, modulus) % modulus
    endpoints = []
    for i in range(horizon + 1):
        terms = [2**T[j] * 3**(S[i] - S[j + 1]) for j in range(i)]
        require(sum(terms) == E[i], 'every growing reset term retained')
        value = 3**S[i] * source + E[i]
        require(value % 2**T[i] == 0, 'complete reset endpoint divisibility')
        endpoints.append(value // 2**T[i])
        require(endpoints[-1] > 1 and gcd(endpoints[-1], 6) == 1,
                'reset endpoint is a nonunit coprime to six')
    for j in range(horizon):
        require(2**(d[j + 1] + 1) * endpoints[j + 1] == 3**d[j] * endpoints[j] + 1,
                'reset one-step identity')
    require(S[-1] == 1040 and T[-1] == 1120, 'full forty-step reset horizon')
    return dict(gamma=GAMMA, clock_source=V0, zeta_source=Z0, precision=126,
                reset_source=str(source), reset_endpoint=str(endpoints[-1]),
                reset_terms=horizon, positive_source_steps_to_one=steps)
