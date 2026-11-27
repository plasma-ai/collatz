"""Every large original B-source cylinder has a paid full-D-zero finite output."""
from .common import T, J, depth, need, envelope
R = 59049
STEP = 497664
N0 = 71071
WORD = '111111010100110'

def select(n):
    need(n >= 1 << 55 and (n - N0) % STEP == 0, 'selector original domain')
    q = (4131 * n - 1213) // 2048
    need((4131 * n - 1213) % 2048 == 0, 'original endpoint integer')
    m = (272 * n - 419) // 243
    K = n.bit_length() - 1 - 20
    i = -q * pow(R, -1, 1 << K) % (1 << K)
    mi = m + (1 << 15) * i
    y = q + R * i
    need(K >= 35 and i < 1 << K, 'finite residue selector')
    need(depth(n) == 5 and depth(mi) == 6, 'original and selected depth')
    need(32 * J(mi) < J(n), 'entire selected source price')
    x = mi
    word = ''
    for _ in range(15):
        word += str(x % 2)
        x = T(x)
    need(word == WORD and x == y, 'literal selected output')
    need(y > 0 and y % (1 << K) == 0, 'cleared endpoint')
    u = y >> K
    need(0 < u < 1 << 23 and (u + 1) ** 3 <= 1 << 2 * K, 'uniform all-future certificate')
    Dy, _, cut = envelope(y)
    need(Dy == 0, 'independent full D recognition')
    return dict(n=n, m=mi, K=K, i=i, tail=u, D=Dy, cut=cut)

def main():
    results = []
    for bits in [55, 56, 64, 96, 128, 256]:
        lower = 1 << bits
        h = (lower - N0 + STEP - 1) // STEP
        results.append(select(N0 + STEP * h))
    data = dict(theorem_domain='n>=2^55, n=71071 mod497664', results=results, scope='one originally paid literal output with full D0; no output divergence, cofinal exits or same-source unbounded output statement')
    return data
