"""Complete bounded-DDC decision and exact ancillary source-transfer tests."""

import itertools
import json
import math
from fractions import Fraction as Q

from bounded_ddc import decide
from residual_helpers import EV, forms, least_odd, primitive, require, source, vals


def brute_decision(w, p=3, c=1):
    D, ns, _ = source(w, p, c)
    candidates = itertools.chain(
        (((1, i), (-1, j)) for i, j in itertools.combinations(range(len(ns)), 2)),
        forms(len(ns)),
    )
    for terms in candidates:
        N = sum(v * ns[i] for v, i in terms)
        if not N:
            continue
        a, b, _ = vals(N, p)
        S = sum(abs(v) * ns[i] for v, i in terms)
        if S < D * (1 << a) * p**b:
            return True
    return False


def run():
    original = json.loads((EV / 'assets/local_word.json').read_text())[0]['word']
    mountain = json.loads((EV / 'assets/mountain_word.json').read_text())['word']
    native = [
        (3, -1, [1, 2]),
        (3, -1, [1, 1, 1, 2, 1, 1, 4]),
        (5, 1, [1, 1, 5]),
        (5, 1, [1, 3, 3]),
        (3, 1, [2]),
        (3, 1, [2, 2, 2]),
    ]
    for p, c, w in native:
        require(not decide(w, p, c)['success'], 'native bounded-DDC obstruction')
        require(not brute_decision(w, p, c), 'native direct comparison')
    require(decide(original)['success'], 'original positive bucket calibration')
    # A separately enumerated family tests the residue compression itself.
    compared = 0
    for K in range(1, 5):
        for w in itertools.product(range(1, 4), repeat=K):
            if (1 << sum(w)) <= 3**K:
                continue
            require(
                decide(w)['success'] == brute_decision(w), 'bucket/direct agreement'
            )
            compared += 1
    require(primitive(mountain), 'complete word is primitive')
    K = len(mountain)
    A = sum(mountain)
    require((K, A) == (971, 1539) and 4 * A < 7 * K, 'thin word parameters')
    print('bounded-DDC exhaustive decision on the 971-letter source', flush=True)
    r = decide(mountain)
    D, ns, labels = r['D'], r['ns'], r['ls']
    n = len(ns)
    require(not r['success'], 'bounded-DDC supplier counterexample')
    require(D == (1 << 1539) - 3**971 and D > 0, 'original denominator')
    require(math.gcd(D, ns[0]) == 1, 'source denominator is unreduced')
    require(n == 1380 and n - K == 409, 'complete rotation and block list')
    require(min(ns[:K]) > 2033 * D and min(ns[K:]) > 6 * D, 'positive heights')
    require(math.comb(n, 2) == 951510, 'all unordered pairs counted')
    require(
        n + 2 * n * (n - 1) + 16 * math.comb(n, 3) == 6996771580,
        'all odd forms represented by compressed exhaustion',
    )
    require(r['zeros'] == 0 and r['ps'] > 2 * D, 'nonzero pair norm lower bound')
    require(r['pairbest'][0] > 2 * D * r['pairbest'][1], 'pair crude lower bound')
    require(
        r['max_e'] == 103 and r['checks'] == 282312896, 'complete depth and pair count'
    )
    terms = [(1, 'q970'), (-1, 'x11'), (1, 'x968')]
    N = sum(v * ns[labels.index(lab)] for v, lab in terms)
    S = sum(abs(v) * ns[labels.index(lab)] for v, lab in terms)
    a, b, s = vals(N)
    require(N < 0 and (a, b) == (0, 3) and 0 < s < D, 'surviving odd norm witness')
    require(S > 1600 * 27 * D, 'crude estimate loses actual cancellation')
    m = pow(27, -1, D)
    if 2 * m > D:
        m -= D
    k = (27 * m - 1) // D
    require(27 * m - 1 == k * D, 'centered modular inverse')
    h = mountain.index(1)
    v = {h: -3 * (1 + k * s), (h + 1) % K: 2 * (1 + k * s)}
    for c, lab in terms:
        i = labels.index(lab)
        v[i] = v.get(i, 0) + m * c  # N<0: use the positive orientation -F.
    v = {i: c for i, c in v.items() if c}
    require(sum(v.values()) % 2 == 0, 'literal even coefficient sum')
    require(sum(c * ns[i] for i, c in v.items()) == D - s, 'literal numerator D-s')
    require(sum(abs(c) for c in v.values()) < 1 << 1531, 'literal mass bound')
    require(
        max(abs(c) for c in v.values()) < 1 << 1530 and len(v) == 5,
        'literal height and support',
    )
    # Native complete winding retains its exact image and the integer obstruction.
    for p, c, w in native:
        dc, nn, _ = source(w, p, c)
        x = Q(nn[0], dc)
        P, T = p ** len(w), 1 << sum(w)
        R = (T - P) * x
        require(x.denominator == R.denominator == 1, 'native integral return')
        H, C = 1, -2
        F = H * x + C
        if not F:
            H, C, F = 1, 0, x
        a, b, _ = vals(F.numerator, p)
        M = 2**a * p**b
        require(abs(F) >= M, 'native image norm')
        for j in range(5):
            G = (T**j - P**j) // (T - P)
            Hn, Cn = H * P**j, C * T**j + H * int(R) * G
            require(Hn * x + Cn == T**j * F, 'native winding identity')
            require((abs(Hn) * x + abs(Cn)) >= T**j * M, 'native winding obstruction')
    # Matching windows use the actual coupled recurrence, not independent residues.
    for name, w, expected in [
        ('original', original, 0),
        ('mountain', mountain, 0),
        ('shadow20', [1, 2] * 19 + [1, 6], 374),
    ]:
        dc, nn, _ = source(w)
        kk = len(w)
        hits = 0
        for i, j in itertools.combinations(range(kk), 2):
            fwd, Sf = 0, 0
            while fwd < kk and w[(i + fwd) % kk] == w[(j + fwd) % kk]:
                Sf += w[(i + fwd) % kk]
                fwd += 1
            require(fwd < kk, 'primitive distinct forward codes')
            ex = Sf + min(w[(i + fwd) % kk], w[(j + fwd) % kk])
            back = 0
            while back < kk and w[(i - back - 1) % kk] == w[(j - back - 1) % kk]:
                back += 1
            require(nn[i] != nn[j], 'primitive distinct rotations')
            a, b, _ = vals(nn[i] - nn[j])
            require(a == ex and b >= back, 'matching-window valuations')
            hits += nn[i] + nn[j] < dc * (1 << ex) * 3**back
        require(hits == expected, 'complete matching-window count')
        print(name, 'matching-window hits', hits, flush=True)
    dc, nn, ll = source(original)
    i = ll.index('q12')
    rep = least_odd(nn[i], dc, 3**11)
    require(rep == 148777 and abs(rep) * dc > nn[i], 'local odd realization failure')
    t = rep - 3**11
    require(
        t == -28370 and nn[i] + abs(t) * dc < 3**11 * dc,
        'affine local-realization consumer',
    )
    print(
        'verified bounded-DDC counterexample, compiler, native winding and windows;',
        compared,
        'direct/bucket calibrations',
        flush=True,
    )
