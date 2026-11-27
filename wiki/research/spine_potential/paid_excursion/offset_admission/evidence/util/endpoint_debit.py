"""Full-state two-endpoint correction and its exact zero-charge failure."""

from fractions import Fraction as F
import sys

sys.set_int_max_str_digits(0)
from source_ledger import child


def need(v, s):
    if not v:
        raise RuntimeError(s)


def run(m, N, B=F(3, 2)):
    x, p, c = m, 1, 0
    L, U = F(0), B
    rows = []
    b = m.bit_length()
    for n in range(N):
        need(p * (m + 1) + c == (1 << n) * (x + 1), 'same original residue identity')
        beta = F(p, 1 << n) * (U - L)
        need(L == F(c, p), 'monotone exact lower endpoint')
        e = x % 2
        nxt = child(x, p, c, n, L, U, e, B)
        if nxt is None:
            break
        other = child(x, p, c, n, L, U, 1 - e, B)
        xx, pp, cc, LL, UU = nxt
        H = 1 / (m + 1 + L) - 1 / (m + 1 + U)
        HH = 1 / (m + 1 + LL) - 1 / (m + 1 + UU)
        need(H >= HH, 'full endpoint telescoping')
        coin = other is None
        if coin:
            need(
                e == 1 and L == LL and U == UU and H == HH,
                'coin leaves both initial endpoints unchanged',
            )
        rec = dict(
            n=n,
            x=str(x),
            p=str(p),
            c=str(c),
            L=str(L),
            U=str(U),
            beta=str(beta),
            parity=e,
            coin=coin,
            after_exhaustion=n >= b,
            reciprocal_mass=str(H),
            loss=str(H - HH),
            scaled_loss=str((m + 1) ** 2 * (H - HH)),
        )
        rows.append(rec)
        x, p, c, L, U = xx, pp, cc, LL, UU
    need(p * (m + 1) + c == (1 << len(rows)) * (x + 1), 'full terminal identity')
    total = sum((F(r['loss']) for r in rows), F(0))
    need(
        total == 1 / F(m + 1) - 1 / (m + 1 + B) - (1 / (m + 1 + L) - 1 / (m + 1 + U)),
        'complete telescoping incl terminal',
    )
    coins = [r['n'] for r in rows if r['coin'] and r['after_exhaustion']]
    result = dict(
        m=str(m),
        bits=b,
        admitted=len(rows),
        terminal=dict(n=len(rows), x=str(x), p=str(p), c=str(c), L=str(L), U=str(U)),
        coins_after_exhaustion=coins,
        total_loss=str(total),
        records=rows,
    )
    return result
