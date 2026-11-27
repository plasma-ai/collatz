"""Exact arbitrary-length Dyck capture and original-preserving packet lifts.

This is a guarded instance of the existing packet-to-odd reset, not a
universal coverage theorem. All words are in chronological order.
"""
from fractions import Fraction as F
import json

def need(test, reason):
    if not test:
        raise RuntimeError(reason)

def forward(word, x, literal=False):
    for c in word:
        if literal:
            need(x.denominator == 1 and x >= 0, 'nonnegative integer')
            need(x.numerator % 2 == 1 if c == 'o' else x.numerator % 4 == 0, ('binary guard', c, x))
        x = (3 * x + 1) / 2 if c == 'o' else 3 * x / 4
    return x

def inverse(word, x):
    for c in word:
        need(x.denominator == 1 and x >= 0, 'inverse integer state')
        if c == 'P':
            x = 4 * x + 2
        elif c == 'U':
            need(x.numerator % 3 == 0, 'U guard')
            x = 4 * x / 3
        else:
            need(x.numerator % 3 == 2, 'V guard')
            x = (2 * x - 1) / 3
    need(x.denominator == 1 and x >= 0, 'inverse integer endpoint')
    return x

def rational_inverse(word, x):
    for c in word:
        x = 4 * x + 2 if c == 'P' else 4 * x / 3 if c == 'U' else (2 * x - 1) / 3
    return x

def parameter(a):
    binary = -37 * pow(pow(9, a + 1, 32768), -1, 32768) % 32768
    ternary = 43 * pow(pow(8, a + 1, 27), -1, 27) % 27
    q = binary + 32768 * ((ternary - binary) * pow(32768, -1, 27) % 27)
    need(q > 0, 'positive CRT parameter')
    return q
H0 = 'PVVPUPVUU'
g = 'uuu' + 'ou' * 3
for x in [F(-3), F(0), F(1), F(7, 11)]:
    need(rational_inverse(H0, forward(g, x)) == 27 * x + 80, 'fixed cross-center bridge')
parameters = list(range(5, 101)) + [128, 256, 1000]
samples = 0
for a in parameters:
    f = 'ooo' + 'ou' * a + g
    G = H0 + 'V' * (2 * a + 3)
    need((len(f), sum((1 if c == 'o' else 2 for c in f))) == (2 * a + 12, 3 * a + 18), 'forward counts')
    need((sum((c != 'P' for c in G)), sum((1 if c == 'V' else 2 for c in G))) == (2 * a + 9, 2 * a + 18), 'inverse counts')
    for x in [F(-3), F(0), F(1)]:
        need(rational_inverse(G, forward(f, x)) + 1 == (27 * x + 43) / 2 ** a, 'family affine identity')
    shadow = F(-3)
    slope = F(1)
    bank = 0
    for c in f:
        bank += 1 if c == 'o' else -1
        shadow = forward(c, shadow)
        slope *= F(3, 2) if c == 'o' else F(3, 4)
        need(bank >= 0 and shadow <= -3 and (slope >= 1), 'prefix invariants')
    need(bank == 0, 'balanced Dyck family')
    for j in range(3):
        q = parameter(a) + 27 * 32768 * j
        num = 8 ** (a + 1) * q - 43
        need(num % 27 == 0, 'original integrality')
        n = num // 27
        need(n > 0 and (q * pow(9, a + 1, 32768) + 37) % 32768 == 0, 'tail binary guard')
        z = forward(f, F(n), True)
        m = inverse(G, z)
        need(m == F(27 * n + 43, 2 ** a) - 1 == 2 ** (2 * a + 3) * q - 1, 'exact smaller endpoint')
        need(0 <= m < n, 'strict original comparison')
        samples += 1
base = (8 ** 6 * parameter(5) - 43) // 27
need(base == 4505099983, 'minimal counterexample cylinder')
lifts = 0
for r in range(1, 41):
    a = r + 5
    f = 'ooo' + 'ou' * a + g
    G = H0 + 'V' * (2 * a + 3)
    n0 = (8 ** (a + 1) * parameter(a) - 43) // 27
    modulus = 2 ** (3 * a + 18)
    s0 = (n0 + 3) * pow(pow(9, r, modulus), -1, modulus) % modulus
    for j in range(3):
        s = s0 + modulus * j
        N = s * 8 ** r - 3
        X = s * 9 ** r - 3
        need(N > 0 and forward('ou' * r, F(N), True) == X, 'initial packet')
        m = inverse(G, forward(f, F(X), True))
        need(m == F(27 * s * 9 ** r - 38, 2 ** a) - 1 and 0 <= m < N, 'packet lift retains original')
        lifts += 1
for q in (12, 60):
    for r in range(1, 101):
        need((q * 9 ** r - 3) % 8 == 1, 'excluded coefficient cannot begin o^3')
delayed = 0
rejected_delayed = None
for a in list(range(5, 31)) + [1000]:
    qb = -37 * pow(pow(9, a + 1, 32768), -1, 32768) % 32768
    qt = 1258 * pow(pow(8, a + 1, 2187), -1, 2187) % 2187
    q = qb + 32768 * ((qt - qb) * pow(32768, -1, 2187) % 2187)
    n = (8 ** (a + 1) * q - 43) // 27
    need(n % 81 == 45, 'delayed-stem congruence')
    t = (64 * n - 45) // 81
    need(t > 0 and forward('oouu', F(t), True) == n, 'literal delayed stem')
    f = 'ooo' + 'ou' * a + g
    G = H0 + 'V' * (2 * a + 3)
    m = inverse(G, forward(f, F(n), True))
    if a == 5:
        need(t < m < n, 'a5 cannot pay against the earlier original')
        rejected_delayed = dict(a=a, earlier_original=t, packet_source=n, endpoint=m.numerator)
    else:
        need(0 <= m < t, 'delayed capture keeps the earlier original')
        delayed += 1
print(json.dumps(dict(parameter_values=len(parameters), largest_parameter=max(parameters), literal_family_samples=samples, original_preserving_packet_lifts=lifts, a5_binary_residue=base, a5_binary_modulus=2 ** 33, inverse_head=H0, forward_tail=g, guarded_family='F_a=o^3(ou)^a u^3(ou)^3; G_a=H0 V^(2a+3)', endpoint='(27*n+43)/2^a-1', automatic_coverage_claim=False, excluded_coefficients=[12, 60], delayed_stem_samples=delayed, a5_rejected_delayed_stem=rejected_delayed), indent=2))
