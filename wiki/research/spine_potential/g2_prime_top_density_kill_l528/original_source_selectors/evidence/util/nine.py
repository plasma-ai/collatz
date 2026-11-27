"""Exact first tests for nine originally paid companions and a priced repair."""
from fractions import Fraction
from .common import T, depth, J, need, envelope
from .common import minus_to_one
A = 305021877
M = 1003833
R = 59049
T0 = 151
WORD = '111111010100110'
TIMES = [101, 101, 63, 128, 147, 63, 185, 63, 101]

def rat_depth(x):
    z = x + 1
    need(z != 0, 'nonpole rational centre')
    a = abs(z.numerator)
    b = z.denominator
    return (a & -a).bit_length() - (b & -b).bit_length()

def centre_record():
    x = Fraction(1213 - 2048 * A, 4131)
    P = 0
    scores = []
    ds = []
    word = ''
    for t in range(T0 + 7):
        ds.append(rat_depth(x))
        scores.append(3 * ds[-1] - 2 * t)
        if t == T0:
            need(x == Fraction(16, 17), 'exact entry to slow cycle')
            p0 = P
        b = x.numerator % 2
        word += str(b)
        P += b
        x = (3 * x + 1) / 2 if b else x / 2
    need(x == Fraction(16, 17), 'seven-step centre cycle')
    need(P - p0 == 2, 'two odd steps per slow cycle')
    need(max(scores) == 15 and ds[0] == 5, 'full finite centre score and input depth')
    need(max(ds[T0:]) <= 1, 'cycle depth ceiling')
    need(3 ** 6 < 2 ** 10, 'slow-cycle real margin')
    return dict(prefix=word[:T0], cycle=word[T0:], p0=p0, max_depth=max(ds[:T0]), score=max(scores), ds=ds)

def source_family(H):
    c = pow(2, -H, M)
    if c % 2 == 0:
        c += M
    q = (c << H) - A
    h = (q - 143356) // M
    need(q - 143356 == M * h and h >= 0, 'all original source guards')
    n = 71071 + 497664 * h
    m = (272 * n - 419) // 243
    need(243 * m == 272 * n - 419, 'source integrality')
    return (c, q, n, m)

def main():
    rec = centre_record()
    words = []
    for i, t in enumerate(TIMES):
        word = minus_to_one(A - R * i)
        need(word is not None and len(word) == t, 'literal negative-offset itinerary')
        words.append(word)
    need(A + 143356 == 304 * M + 1, 'common conductor guard')
    need(9 ** 9 < 4 * 8 ** 9, 'fixed-bank factor64 payment')
    need(5 ** 9 < 8 * 4 ** 9, 'adaptive-bank factor32 payment')
    need(8 * 4131 < 2048 * 32, 'source-size lower margin')
    fixtures = []
    for H in [1024, 1025, 1056, 2048]:
        c, q, n, m = source_family(H)
        need(c % 2 == 1 and c < 2 * M, 'bounded odd binary-lift coefficient')
        need(depth(n) == 5 and n % 3 == 1, 'minimum-compatible initial arithmetic')
        need(n + 1 > 1 << H - 2 and n > 1 << 40, 'uniform price lower bound')
        need((3 * m - 1) // 2 % 2 == 0 and (5 * m + 1) // 2 % 2 == 0, 'native-word signed and quinary controls')
        Dn, _, cn = envelope(n)
        need(Dn == 15, 'complete input envelope')
        L = T0 + 7 * ((H - T0) // 7)
        k = (L - T0) // 7
        need(H + 11 - T0 > rec['max_depth'], 'preperiod shadow precision')
        need(H + 11 - L > 1, 'entire cycle shadow precision')
        xl = Fraction(16, 17) + Fraction(c * (1 << H + 11 - L) * 3 ** (rec['p0'] + 2 * k), 4131)
        need(xl.denominator == 1 and xl > 0, 'literal integer shadow endpoint')
        need((xl + 1) ** 3 <= 1 << 2 * L + 15, 'complete future cutoff')
        need(3 * (rec['p0'] * 2 + 28) + 10 * k <= 2 * L + 15, 'uniform coarse cutoff bound')
        out = []
        for i, t in enumerate(TIMES):
            mi = m + (1 << 15) * i
            need(mi > 0 and depth(mi) == 6 and (64 * J(mi) < J(n)), 'every original source paid')
            y = mi
            word = ''
            for _ in range(15):
                word += str(y % 2)
                y = T(y)
            need(word == WORD and y == q + R * i, 'same literal output clock')
            o = words[i].count('1')
            endpoint = c * 3 ** o * (1 << H - t) - 1
            yy = y
            for ch in words[i]:
                need(yy % 2 == int(ch), 'negative shadow word is literally positive')
                yy = T(yy)
            need(yy == endpoint and depth(yy) == H - t, 'exact high-depth output witness')
            Dy, _, _ = envelope(y)
            need(Dy >= 3 * H - 5 * t, 'full output lower bound')
            out.append(dict(i=i, current_depth=depth(y), D=Dy, lower=3 * H - 5 * t))
        K = H - 20
        i = A * pow(R, -1, 1 << K) % (1 << K)
        mi = m + (1 << 15) * i
        y = q + R * i
        need(32 * J(mi) < J(n) and depth(mi) == 6, 'adaptive source fully paid')
        need(y % (1 << K) == 0 and y > 0, 'exact high-valuation output')
        u = y >> K
        need(0 < u < (c << 20) + R and u + 1 < 1 << 42, 'bounded odd-head remainder')
        need((u + 1) ** 3 <= 1 << 2 * K, 'all-future even-head certificate')
        Drepair, _, _ = envelope(y)
        need(Drepair == 0, 'repaired full envelope')
        fixtures.append(dict(H=H, c=c, n_bits=n.bit_length(), input_D=Dn, input_cut=cn, cycle_cut=L, outputs=out, repair=dict(index_bits=i.bit_length(), tail=u, D=Drepair, payment='less than J(n)/32')))
    data = dict(constants=dict(A=A, M=M, R=R, T0=T0, times=TIMES, original_output_word=WORD), centre=rec, negative_words=words, fixtures=fixtures, scope='nine fixed original companions have unbounded minimum full D despite input D15; a source-dependent paid companion has D0 on each family member; no cofinal fixed-original supply')
    return data
