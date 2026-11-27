"""Exact affine words, native guards, integer anchors and CRT replays."""

from fractions import Fraction
from pathlib import Path

from tools import Checker

CHECK = Checker(quiet=True)
OUT = Path(__file__).resolve().parents[1] / 'output'


def require(ok, name):
    """Reject failed obligations even when Python assertions are disabled."""
    if not CHECK.check(name, bool(ok)):
        raise ValueError(name)


V = 'OOOOEOOOEEE'


def T(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2


def S(x):
    return (3 * x - 1) // 2 if x % 2 else x // 2


def affine(word, sign=1):
    k = c = 0
    for i, ch in enumerate(word):
        if ch == 'O':
            c = 3 * c + sign * 2**i
            k += 1
    return (k, c, len(word))


def native_residue(word):
    """Unique input class modulo 2**len(word), built without enumeration."""
    r = c = k = 0
    for i, ch in enumerate(word):
        parity = 3**k * r + c >> i & 1
        if parity != (ch == 'O'):
            r += 2**i
        if ch == 'O':
            c = 3 * c + 2**i
            k += 1
    return r


def follow(x, word):
    for ch in word:
        if (x % 2 == 1) != (ch == 'O'):
            raise AssertionError((x, ch, word))
        x = T(x)
    return x


def word_from_residue(x, length):
    word = []
    for _ in range(length):
        word.append('O' if x % 2 else 'E')
        x = T(x)
    return ''.join(word)


def singular_scan(P, r=15):
    """Complete coefficient-priced anchor-1 scan for a given post-exit P.

    At z=3**K*w-17, P fixes w modulo 2**d. Any formal inverse path
    reaching anchor 1 can exhaust its remaining 3-power via inverse O.
    The resulting head is h=2**b*w-1. Price gives 0<=b<=11*r+1.
    Its native word has length b+d and K+k(P) odd steps. Its first b
    letters are O; the following d are determined by the source guard.
    """
    K = 7 * r + 1
    k, c, d = affine(P)
    D = 2**d
    target_B = c - 17 * 3**k
    t0 = (native_residue(P) + 17) % D
    hits = []
    for j in range(max(-K, k - d), min(4 * r, k) + 1):
        q0 = (pow(3, j, D) * t0 - 1) % D
        Q = word_from_residue(q0, d)
        q, cq, _ = affine(Q)
        if j + q == k and cq - 3**q == target_B:
            hits.append({'j': j, 'b': K + j, 'q': q, 'Q': Q})
    return hits


def anchor(P, initial=17):
    k, c, d = affine(P)
    return Fraction(initial * 3**k - c, 2**d)


def crt_w(P, r, ternary_power=2, zero_direction=False):
    K = 7 * r + 1
    d = len(P)
    mod2 = 2**d
    w2 = (native_residue(P) + 17) * pow(3**K, -1, mod2) % mod2
    mod3 = 3**ternary_power
    if zero_direction:
        w3 = 47 * pow(2 ** (11 * r + 3), -1, mod3) % mod3
    else:
        require(ternary_power == 2, 'common: ternary_power == 2')
        w3 = 47 * pow(2 ** (11 * r + 3), -1, mod3) % mod3
    w = w2 + mod2 * ((w3 - w2) * pow(mod2, -1, mod3) % mod3)
    if w == 0:
        w += mod2 * mod3
    require(
        w % 2 and (2 ** (11 * r + 3) * w - 47) % 9 == 0,
        'common: w % 2 and (2 ** (11 * r + 3) * w - 47) % 9 == 0',
    )
    return w


def replay(P, r, hit, w=None):
    if w is None:
        w = crt_w(P, r)
    n = (2 ** (11 * r + 3) * w - 47) // 3
    z = follow(n, 'OOE' + V * r)
    y = follow(z, P)
    h = 2 ** hit['b'] * w - 1
    require(0 < h < n, 'common: 0 < h < n')
    require(
        follow(h, 'O' * hit['b'] + hit['Q']) == y,
        "common: follow(h, 'O' * hit['b'] + hit['Q']) == y",
    )
    return {
        'n': str(n),
        'w': str(w),
        'h': str(h),
        'endpoint': str(y),
        'n_bits': n.bit_length(),
    }


CYCLE5 = [5, 7, 10]
CYCLE17 = [17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34]


def cycle_scan(P, r=15, which='5'):
    """All uniformly paying heads normalized at the chosen integer cycles."""
    K = 7 * r + 1
    k, c, d = affine(P)
    D = 2**d
    target_B = c - 17 * 3**k
    t0 = (native_residue(P) + 17) % D
    w0 = t0 * pow(3**K, -1, D) % D
    heads = []
    ps, gs = (CYCLE5, range(2)) if which == '5' else (CYCLE17, range(7))
    for p in ps:
        for g in gs:
            pp = p
            u = 0
            b = 0
            while 3 ** (g + 1) * 2**b < 2 ** (11 * r + 3):
                q_needed = K + k - g - u
                if 0 <= q_needed <= d:
                    q0 = (pow(3, g + u, D) * w0 - pp) % D
                    Q = word_from_residue(q0, d)
                    q, cq, _ = affine(Q)
                    if q == q_needed and cq - 3**q * pp == target_B:
                        heads.append({'p': p, 'g': g, 'b': b, 'Q': Q, 'q': q})
                u += pp % 2
                pp = S(pp)
                b += 1
    return heads


def cycle_replay(P, r, hit, w=None):
    if w is None:
        w = crt_w(P, r)
    n = (2 ** (11 * r + 3) * w - 47) // 3
    h = 2 ** hit['b'] * 3 ** hit['g'] * w - hit['p']
    pp = hit['p']
    prefix = ''
    for _ in range(hit['b']):
        prefix += 'O' if pp % 2 else 'E'
        pp = S(pp)
    require(0 < h < n, 'common: 0 < h < n')
    require(
        follow(h, prefix + hit['Q']) == follow(n, 'OOE' + V * r + P),
        "common: follow(h, prefix + hit['Q']) == follow(n, 'OOE' + V * r + P)",
    )
    return {'n': str(n), 'h': str(h), 'w': str(w), 'prefix': prefix}


def integer_anchor_images(P, anchors):
    k, c, d = affine(P)
    D = 2**d
    B = c - 17 * 3**k
    t0 = (native_residue(P) + 17) % D
    hits = []
    for p in anchors:
        for q in range(d + 1):
            j = k - q
            Q = word_from_residue((pow(3, j, D) * t0 - p) % D, d)
            qq, cq, _ = affine(Q)
            if qq == q and cq - p * 3**q == B:
                hits.append({'anchor': p, 'q': q, 'j': j, 'Q': Q})
    return hits
