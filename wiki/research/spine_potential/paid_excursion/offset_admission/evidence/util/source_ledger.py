"""Coincidence-ledger (CL) test: exact cylinders, free/forced steps, source exhaustion.

Window (0,B) for every offset t_k (B=3/2 is the forced class).  Odd step needs
t_k<2B/3 (t_{k+1}=3t_k/2<B); even step needs t_k>1 (t_{k+1}=(t_k-1)/2>0).
The t_0-cylinder J=(L,U) is the exact intersection of all constraints so far.
A step is FREE when both parities have nonempty child cylinders, COIN
(coincidence) when exactly one has.  b=bitlength(m) is the true source-bit
exhaustion time (2^b>m).  CL asks  coin([b,n)) <= free([0,b)) + C.
All comparisons are exact integer comparisons.
"""

import sys
from fractions import Fraction as F

sys.set_int_max_str_digits(0)


def child(x, p, c, n, L, U, e, B):
    """Child of the actual-or-hypothetical parity e from state at time n.

    Returns (x', p', c', L', U') or None when the cylinder empties.
    x must already have parity e (caller adds the source bit).
    """
    if e:
        x2, p2, c2 = (3 * x + 1) // 2, 3 * p, 3 * c
    else:
        x2, p2, c2 = x // 2, p, c + (1 << n)
    # t_{n+1}=(p2 t0-c2)/2^(n+1) in (0,B)  <=>  t0 in (c2/p2, (c2+B 2^(n+1))/p2)
    lo = F(c2, p2)
    hi = F(c2, p2) + B * F(1 << (n + 1), p2)
    L2, U2 = max(L, lo), min(U, hi)
    if L2 >= U2:
        return None
    return x2, p2, c2, L2, U2


def ledger(m, maxn, B=F(3, 2), word=None):
    """Follow the unchanged positive original m. Returns exact ledger."""
    x, p, c, n = m, 1, 0, 0
    L, U = F(0), F(B)
    b = m.bit_length()
    flags = []
    while n < maxn:
        e = x % 2
        if word is not None and n < len(word):
            if word[n] != e:
                raise RuntimeError(f'word mismatch at {n}')
        mine = child(x, p, c, n, L, U, e, B)
        # the other parity's cylinder (hypothetical source flip, same t-range)
        other = child(x, p, c, n, L, U, 1 - e, B)
        # other uses the same arithmetic on t; integer part irrelevant for emptiness
        if mine is None:
            break
        flags.append('F' if other is not None else 'C')
        x, p, c, L, U = mine
        n += 1
    pre = flags[:b]
    post = flags[b:]
    return dict(
        m_bits=b,
        admitted=n,
        free_pre=pre.count('F'),
        coin_pre=pre.count('C'),
        free_post=post.count('F'),
        coin_post=post.count('C'),
        deficit=post.count('C') - pre.count('F'),
        qs_slack=2 * b + 4 - n,  # >=0 is implied by 16 m^2>=2^n roughly
        flags=''.join(flags),
    )


def other_parity_child(x, p, c, n, L, U, e, B):
    # Emptiness of a parity child depends only on (p,c,n,L,U,e); x is unused.
    return child(x + (0 if (x % 2) == e else 1), p, c, n, L, U, e, B)
