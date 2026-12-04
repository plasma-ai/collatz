"""Refute the free-forcing relaxation, preserving a genuine native prefix.

The continuation after that prefix is deliberately NOT a native history:
its reconstructed binary label is negative. It cannot refute a native floor.
"""

from __future__ import annotations

from fractions import Fraction as F

from util.newton import inverse_root
from util.normal_form import arc_step, block, original, replay, require


def run():
    p, q, h, Q = 243, 128, 115, 7
    b = 1
    while True:
        k = q**Q * b
        if (q * k) % h == 106 and b % q != 0 and len(inverse_root(p, q, k, 0)) == 1:
            break
        b += 1
        require(b < 100000, 'finite source construction')
    native = [(k, 0)]
    for _ in range(Q):
        nx = arc_step(p, q, *native[-1])
        require(nx is not None and nx[1] == 0, 'actual homogeneous native prefix')
        require(
            replay(original('ge', *native[-1]), block('ge', 0)) == original('ge', *nx),
            'native guard',
        )
        native.append(nx)
    A, cs, saved = k, [], [k]
    first_zero = None
    length = 2048
    for B in range(length):
        Ap = h * A // q
        c = q * Ap - h * A
        require(q * Ap == h * A + c and abs(c) <= 2**B, 'integer forcing bound')
        if B < Q:
            require(c == 0, 'genuine initial differences')
        if B <= Q:
            cs.append(c)
        if B < Q + 5:
            saved.append(Ap)
        if Ap == 0 and first_zero is None:
            first_zero = B + 1
        A = Ap
    require(A == 0 and first_zero is not None, 'relaxed contraction reaches zero')
    require(cs[:Q] == [0] * Q and cs[Q] < 0, 'first reconstructed label is not binary')
    theta = F(7 * q, 16)
    Gamma = F(k**5, q**length) * theta**length * 2**length
    require(Gamma < 1, 'even maximal permitted switch credit has no relaxed floor')
    return {
        'p': p,
        'q': q,
        'b': b,
        'actual_root': [k, 0],
        'original_native_prefix': [original('ge', *v) for v in native],
        'native_prefix': native,
        'first_carries': saved,
        'first_forcings': cs,
        'first_nonbinary_reconstructed_label': {'index': Q + 1, 'value': cs[Q]},
        'first_zero_carry_depth': first_zero,
        'relaxed_final_depth': length,
        'relaxed_final_Gamma_with_r_equal_B': str(Gamma),
        'scope': 'Counterexample only to independent integer forcing with |c_B|<=2^B; the binary reconstruction fails explicitly.',
    }
