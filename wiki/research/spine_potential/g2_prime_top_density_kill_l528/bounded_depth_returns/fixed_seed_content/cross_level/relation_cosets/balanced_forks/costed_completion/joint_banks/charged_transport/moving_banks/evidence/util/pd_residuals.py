"""Actual positive completions with full residuals 2^r-3 and global pd anchors."""

import arithmetic as mb


def run():

    def ck(b, s):
        if not b:
            raise AssertionError(s)

    def three_log(target, e):
        L = 0 if target % 3 == 1 else 1
        order = 2
        mod = 3
        for j in range(1, e):
            mod *= 3
            hits = [
                L + t * order
                for t in range(3)
                if pow(2, L + t * order, mod) == target % mod
            ]
            ck(len(hits) == 1, 'ternary log lift')
            L = hits[0]
            order *= 3
        ck(pow(2, L, 3**e) == target % 3**e, 'ternary modular witness')
        return (L, order)

    out = []
    for r in (3, 4):
        m = 2**r - 3
        P = 1
        while pow(2, P, m) != 1:
            P += 1
        word = [1] + [0] * (r + 1) + [1] + [0] * (2 * P) + [1] * (P - 1)
        T = len(word)
        a = 1
        E = 0
        O = 0
        for t, bit in enumerate(word):
            if bit:
                a *= 3
                E *= 3
                O += 1
            else:
                E += 2**t
        target = (E * pow(2, -T, a) - 1) % a
        K, period = three_log(target, O)
        while K < 1 or T + K < O * 2 + 4:
            K += period
        terminal = 2**K + 1
        z = (2**T * terminal - E) // a
        ck(a * z + E == 2**T * terminal and z >= 2, 'positive original seed')
        H = mb.history(z, T + 1)
        X = mb.exits(z, H)
        ck([int(H[t][0] % 2 == 0) for t in range(T)] == word, 'actual finite itinerary')
        tp = mb.bank_tuple(z, X[:3])
        ck(
            tp['g0'] == m and tp['a'] == 3 and (X[1]['a'] == 9),
            'large residual formula',
        )
        anchors = (0, r + 2)
        for anchor in anchors:
            ck(mb.v2(H[anchor][0]) == 1, 'depth one')
            for t in range(anchor, T + 1):
                ck(3 * mb.v2(H[t][0]) - 2 * t <= 3 - 2 * anchor, 'finite pd inequality')
            ck(3 - 2 * (T + K) <= 3 - 2 * anchor, 'infinite cycle tail pd inequality')
        out.append(
            dict(
                r=r,
                m=m,
                P=P,
                T=T,
                O=O,
                E=E,
                a=a,
                K=K,
                K_period=period,
                seed_expression=f'(2^{T}*(2^{K}+1)-{E})/{a}',
                seed_bit_length=z.bit_length(),
                anchors=anchors,
                exits=[e['T'] for e in X[:3]],
                g0=tp['g0'],
                a0=3,
                a1=9,
            )
        )
    return out
