"""Exact paired affine numerators and contextual commutators."""


def need(ok, msg):
    if not ok:
        raise ValueError(msg)


def rho(w):
    n = a = 0
    for e in w:
        n = 3 * n + (1 << a)
        a += e
    return n


BLOCK = {0: [2, 2], 1: [1, 2, 2], 2: [1, 1, 2, 2]}


def word(labels):
    return [e for l in labels for e in BLOCK[l]]


def Dw(w):
    return (1 << sum(w)) - 3 ** len(w)


# ---------------------------------------------------------------- part 1
def commutators(rng, trials=4000):
    const = {}
    for a, b in [(0, 1), (0, 2), (1, 2)]:
        wa, wb = BLOCK[a], BLOCK[b]
        c = Dw(wa) * rho(wb) - Dw(wb) * rho(wa)
        need(rho(wa + wb) - rho(wb + wa) == c, 'block commutator')
        const[f'{a}{b}'] = c
    need(const == {'01': 126, '02': 630, '12': 756}, 'paired constants')
    need(rho([1, 2]) - rho([2, 1]) == -2, 'letter commutator')
    for _ in range(trials):
        P = word([rng.randrange(3) for _ in range(rng.randrange(6))])
        Qw = word([rng.randrange(3) for _ in range(rng.randrange(6))])
        a, b = rng.randrange(3), rng.randrange(3)
        lhs = rho(P + BLOCK[a] + BLOCK[b] + Qw) - rho(P + BLOCK[b] + BLOCK[a] + Qw)
        rhs = (
            (1 << sum(P))
            * 3 ** len(Qw)
            * (Dw(BLOCK[a]) * rho(BLOCK[b]) - Dw(BLOCK[b]) * rho(BLOCK[a]))
        )
        need(lhs == rhs, 'contextual commutator')
    # arbitrary same-multiset block words: telescoping by adjacent swaps
    for _ in range(trials // 4):
        n = rng.randrange(2, 12)
        s = [rng.randrange(3) for _ in range(n)]
        t = s[:]
        rng.shuffle(t)
        cur = s[:]
        acc = 0
        for i in range(n):  # selection by adjacent swaps toward t
            j = cur.index(t[i], i)
            while j > i:
                a, b = cur[j - 1], cur[j]
                pre, suf = word(cur[: j - 1]), word(cur[j + 1 :])
                acc += (
                    (1 << sum(pre))
                    * 3 ** len(suf)
                    * (Dw(BLOCK[a]) * rho(BLOCK[b]) - Dw(BLOCK[b]) * rho(BLOCK[a]))
                )
                cur[j - 1], cur[j] = b, a
                j -= 1
        need(
            cur == t and rho(word(s)) - rho(word(t)) == acc, 'joint exchanges telescope'
        )
    return const
