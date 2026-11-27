from support import require
from core import *
import random

random.seed(1)
TILES = {
    ((2,), 3): [1, 1, 0],
    ((2,), 4): [0, 1, 1],
    ((3,), 2): [0, 1, 1, 1],
    ((3, 3), 2): [1, 0, 1, 0, 1, 1, 1, 1],
    ((4,), 2): [1, 0, 1, 1, 1],
    ((4, 3), 2): [1, 1, 0, 1, 0, 1, 1, 1, 1],
}
ok = True
for (ins, nxt), wout in TILES.items():
    win = depthword([(dd, 1) for dd in ins])
    L, O = (len(win), sum(win))
    require(len(wout) == L and sum(wout) == O, (ins, nxt))
    lhs = A * E(win) + 2**L * BETA[nxt] - 3**O * BETA[ins[0]]
    if lhs != E(wout):
        ok = False
        print('identity fail', ins, nxt, lhs, E(wout))
print('tile identities', ok)


def rand_lang(nblocks):
    seq = [random.choice([2, 3, 4])]
    while len(seq) < nblocks:
        if seq[-1] == 2:
            seq += random.choice([[3], [3, 3], [4], [4, 3]])
        else:
            seq.append(2)
    return seq


cnt = 0
for trial in range(400):
    seq = rand_lang(30)
    w = depthword([(dd, 1) for dd in seq]) + [random.randint(0, 1) for _ in range(40)]
    x0 = seed(w) + 2 ** len(w) * random.randint(1, 2**60)
    x = x0
    i = 0
    while i < len(seq) - 3:
        dd = seq[i]
        if (
            dd != 2
            and seq[i + 1] == 3
            and (i + 2 < len(seq))
            and (seq[i + 2] == 2)
            and (dd == 3)
        ):
            ins, nxt = ((3, 3), 2)
        elif dd == 4 and seq[i + 1] == 3:
            ins, nxt = ((4, 3), 2)
        else:
            ins, nxt = ((dd,), seq[i + 1])
        y = A * (x + 1) + BETA[dd] - 1
        require(y.denominator == 1 and y > 0, ('nonintegral', seq, i))
        y = int(y)
        wout = TILES[ins, nxt]
        require(word(y, len(wout)) == wout, ('word', ins, nxt))
        for _ in range(len(wout)):
            x = T(x)
            y = T(y)
        require(F(y) == A * (x + 1) + BETA[nxt] - 1, 'landing')
        i += len(ins)
        cnt += 1
print('literal tile checks', cnt)
ROWS = [((2,), 3), ((2,), 4), ((3,), 2), ((3, 3), 2), ((4,), 2), ((4, 3), 2)]


def src(n, ins, nxt):
    dd = ins[0]
    h = A * (n + 1) + BETA[dd] - 1
    require(h.denominator == 1, 'graph_tiles: check 52')
    h = int(h)
    k = {
        ((2,), 3): 0,
        ((2,), 4): 1,
        ((3,), 2): 1,
        ((3, 3), 2): 4,
        ((4,), 2): 2,
        ((4, 3), 2): 5,
    }[ins, nxt]
    for _ in range(k):
        h = T(h)
    return h


formulas = {
    ((3, 3), 2): F(387, 1024),
    ((4,), 2): F(129, 256),
    ((4, 3), 2): F(1161, 2048),
}
consts = {
    ((3, 3), 2): F(-821, 1024),
    ((4,), 2): F(-239, 256),
    ((4, 3), 2): F(-1255, 2048),
}
bad = 0
mind = {}
for trial in range(3000):
    ins, nxt = random.choice(ROWS)
    seq = list(ins) + [nxt] + (rand_lang(8) if True else [])
    seq = (
        list(ins)
        + [nxt]
        + [random.choice([[3], [3, 3], [4], [4, 3]]) for _ in range(1)][0]
        + [2, 3, 2]
        if nxt == 2
        else list(ins) + [nxt] + ([2, 3, 2] if nxt == 3 else [2, 4, 2])
    )
    if nxt == 3 and random.random() < 0.5:
        seq = list(ins) + [3, 3, 2, 4, 2]
    w = depthword([(dd, 1) for dd in seq])
    n = seed(w) + 2 ** len(w) * random.randint(0, 2**40)
    if n == 0:
        continue
    m = src(n, ins, nxt)
    if (ins, nxt) in formulas:
        require(
            F(m) == formulas[ins, nxt] * n + consts[ins, nxt], 'graph_tiles: check 68'
        )
    if not (0 < m < n and Jless(m, n, 9)):
        bad += 1
        print('pay fail', ins, nxt, seq, n, m, d(m)) if bad < 5 else None
    if (ins, nxt) != ((4,), 2) and d(m) < d(n):
        bad += 1
    mind[ins, nxt] = min(mind.get((ins, nxt), 99), d(m))
print('source payment failures', bad, 'min source depths', mind)
print(
    '129^89<2*128^89', 129**89 < 2 * 128**89, '129^90<2*128^90', 129**90 < 2 * 128**90
)
for ins, nxt in ROWS:
    seq = list(ins) + [nxt]
    w = depthword([(dd, 1) for dd in seq])
    print((ins, nxt), 'residue mod 2^%d' % len(w), seed(w))
require(ok, 'all six graph identities')
require(bad == 0, 'all sampled original payments')
require(129**89 < 2 * 128**89 and 129**90 > 2 * 128**90, 'price comparison boundary')
