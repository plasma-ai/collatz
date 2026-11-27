"""Finite, original-source parity-rank acquisition and its literal controls."""

from fractions import Fraction as F
import math
from util.projective_envelope import ck
from util.endpoint_refresh import make_bank
from util.exact_offset import native_data


def rank_columns(e, b, Q):
    pivots = {}
    cols = []
    for j in range(1, Q - b + 1):
        original = sum((e[j + i] << i for i in range(b)))
        cols.append(original)
        v = original
        while v:
            k = v.bit_length() - 1
            if k in pivots:
                v ^= pivots[k]
            else:
                pivots[k] = v
                break
    return (len(pivots), cols)


def audit(n, a, offset, b):
    H = n.bit_length()
    Q = 3 * 2 ** (b - 1) + 3 * b + H + 2 if a == 3 else 4 * 2 ** (b - 1) + 4 * b + H + 2
    data = native_data(n, a, offset, Q + 2)
    e = data['e']
    x = data['x']
    rank, cols = rank_columns(e, b, Q)
    rec = dict(source=n, map=[a, offset], b=b, Q=Q, rank=rank)
    if rank == b:
        return rec
    rel = next(
        (v for v in range(1, 2**b) if all(((v & c).bit_count() % 2 == 0 for c in cols)))
    )
    ell = rel.bit_length() - 1
    if ell == 0:
        s, p = (1, 1)
    else:
        bits = list(e[1 : 1 + ell])
        seen = {}
        j = 0
        while True:
            state = tuple(bits[j : j + ell])
            if state in seen:
                mu = seen[state]
                p = j - mu
                s = 1 + mu
                break
            seen[state] = j
            nxt = sum(((rel >> i & 1) * bits[j + i] for i in range(ell))) % 2
            bits.append(nxt)
            j += 1
    ck(s <= b and p <= 2 ** (b - 1), 'finite-field preperiod and period bounds')
    last = Q - b + ell
    h = last - s + 1
    copies = h // p
    ck(
        all((e[j] == e[s + (j - s) % p] for j in range(s, last + 1))),
        'whole retained prefix has the proposed periodic word',
    )
    B = 0
    r = 0
    for j, bit in enumerate(e[s : s + p]):
        if bit:
            B = a * B + offset * 2**j
            r += 1
    D = 2**p - a**r
    C = D * x[s] - B
    ck(C % 2 ** (copies * p) == 0, 'entire fixed-source repeated-block divisibility')
    ck(abs(C) <= 2 * a**p * (x[s] + 1), 'complete ordinary endpoint coefficient bound')
    ck(
        2 ** (copies * p) > 2 * a**p * (x[s] + 1),
        'acquisition cut exceeds the nonzero integer allowance',
    )
    ck(C == 0 and x[s + p] == x[s], 'rank failure produces an actual early cycle')
    rec.update(start=s, period=p, relation=rel, repetitions=copies, source_C=str(C))
    return rec


def growing_offset_control(K=4, H=3, m=160):
    modulus = 2**K * 3**H
    x = [2**K - 1]
    offsets = []
    for j in range(m):
        old = x[-1]
        candidates = [1, 1 + modulus]
        choices = [bb for bb in candidates if ((3 * old + bb) // 2 + 1) % 2**K == 0]
        ck(len(choices) == 1, 'unique bounded offset retains the fixed odd class')
        bb = choices[0]
        new = (3 * old + bb) // 2
        ck(
            new > old and new % 2 and ((bb - 1) % modulus == 0),
            'same positive original and exact guards',
        )
        offsets.append(bb)
        x.append(new)
    ck(len(set(x)) == len(x), 'fixed ordinary modified path is divergent')
    t = [F(2**j * xj, 3**j) for j, xj in enumerate(x)]
    ck(t[-1] <= x[0] + 1 + modulus, 'bounded positive real completion')
    rank, cols = rank_columns([1] * m, 3, 40)
    ck(
        rank == 1,
        'constant parity defeats rank acquisition without the literal unit offset',
    )
    return dict(
        source=x[0],
        K=K,
        H=H,
        offsets=sorted(set(offsets)),
        rank=rank,
        endpoint=str(x[-1]),
        completion=str(t[-1]),
    )


def run():
    rows = []
    for n in list(range(1, 129)) + [871, 63728127]:
        for b in range(1, 9):
            rows.append(audit(n, 3, 1, b))
    for n, a, off in [(5, 3, -1), (17, 3, -1), (13, 5, 1), (17, 5, 1)]:
        for b in range(1, 9):
            rows.append(audit(n, a, off, b))
    acquired = []
    for n in [27, 871, 63728127]:
        for b in range(1, 7):
            H = n.bit_length()
            Q = 3 * 2**b + 3 * (b + 1) + H + 2
            data = native_data(n, 3, 1, Q + 2)
            bank = make_bank(data, b, b + 1, Q - 1)
            if bank:
                ck(bank[1] <= Q, 'quantitatively acquired entire endpoint bank')
                acquired.append(dict(source=n, b=b, bound=Q, actual=bank[1]))
            else:
                ck(
                    len(set(data['x'][: b + 3])) < b + 3,
                    'only an acquired early cycle can prevent this bank',
                )
    out = dict(ranks=rows, banks=acquired, offset_control=growing_offset_control())
    return out
