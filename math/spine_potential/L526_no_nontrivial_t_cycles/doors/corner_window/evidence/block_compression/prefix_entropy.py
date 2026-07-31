"""Horn 2 pricing input: the entropy of band-admissible parity prefixes.

A prefix of a corner cycle word must satisfy the exact budget bound
    B_i = sum_{j<i, eta_j=0} 2^j / 3^{f_j}  <=  H_0  <=  (X*+1)/T = 1.53391691...
(B increases along the word and ends at H_0), which is L619's inequality shape at
every depth.  P(n) = #{admissible words of length n}.  A mode-5b (parity-cylinder)
leaf pins one class mod 2^n, and by L118(A) classes mod 2^n <-> parity words of
length n, so P(n) is a floor on the number of such leaves at depth n.

Counted here by exact-rational DFS with monotone pruning (B only grows), so the
enumeration cost equals the count.
"""
from fractions import Fraction

CAP = Fraction(153391691602650261472, 10**20)  # (X*+1)/T


def count(n: int) -> int:
    total = 0
    # state: (i, f, b) with B = b / 3^f exact; step even adds 2^i/3^f
    stack = [(0, 0, Fraction(0))]
    while stack:
        i, f, b = stack.pop()
        if i == n:
            total += 1
            continue
        stack.append((i + 1, f + 1, b))            # odd symbol: B unchanged
        nb = b + Fraction(1 << i, 3**f)            # even symbol
        if nb <= CAP:
            stack.append((i + 1, f, nb))
    return total


prev = None
for n in range(4, 33, 2):
    p = count(n)
    rate = (p.bit_length() - 1) / n
    growth = f", growth vs n-2: {p / prev:.4f}" if prev else ""
    print(f"n={n:3d}: P(n)={p:12d} ~ 2^{p.bit_length() - 1:2d}, "
          f"bits/letter={rate:.4f}{growth}", flush=True)
    prev = p
