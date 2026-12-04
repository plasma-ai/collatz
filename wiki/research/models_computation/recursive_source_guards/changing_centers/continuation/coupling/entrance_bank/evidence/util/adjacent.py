"""Native adjacent-exponent donor and exact meeting certificates."""
from .bank import bank_scan, initial, need, rel, source

def test(j, limit):
    A, bits, rows = source(j, limit)
    state = initial(-1, 10)
    C, D, o, p = (-10, -10, 0, 0)
    word = []
    compact = []
    for t in range(limit + 1):
        if state[1] == 0 or state in ((1, -1), (-1, 1)):
            compact.append((t, *state))
        if state == (0, 0):
            need('A + o == A - 1 + p and C == D', A + o == A - 1 + p and C == D)
            old = bank_scan(j, t)
            return dict(j=str(j), hit=t, source_word=''.join(map(str, bits[:t])), donor_word=''.join(map(str, word)), source_odd=o, donor_odd=p, C=str(C), old_hit=old['hit'], events=compact)
        if t == limit:
            break
        bs = bits[t]
        bd = bs ^ state[1] % 2
        word.append(bd)
        if bs:
            C = 3 * C + 2 ** t
            o += 1
        if bd:
            D = 3 * D + 2 ** t
            p += 1
        state = rel(*state, bs)
    return dict(j=str(j), hit=None, limit=limit, events=compact, final=state)
