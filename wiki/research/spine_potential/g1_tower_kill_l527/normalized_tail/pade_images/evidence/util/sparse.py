"""An explicit q-product denominator, with all pullback costs retained."""

from checks import require
from flint import fmpq
from pade import sparse, phi, val2, pullback


def run(h, m, l):
    require(l >= h * m, 'sparse:10: l >= h * m')
    P, Q = sparse(l, m, h)
    q = fmpq(3, 2)
    order = l + m + 1

    def coefficient(j):
        return sum(
            (Q[i] * q ** (-phi(j - i, h)) for i in range(min(j, len(Q) - 1) + 1))
        )

    for j in range(l, order + 2 * h + 4):
        product = q ** (-phi(j, h))
        for s in range(l + 1, l + m + 1):
            product *= 1 - q ** (j - s)
        require(coefficient(j) == product, 'sparse:20: coefficient(j) == product')
        if j >= order:
            require(
                val2(product) == phi(j, h) - m * j + m * l + m * (m + 1) // 2,
                'sparse:22: val2(product) == phi(j, h) - m * j + m * l + m * (m + 1) // 2',
            )
    lower_k = m - 1 - (order + 1 + h - 1) // h
    tests = [pullback(P, Q, k, h) for k in range(lower_k, 3 * m + 4)]
    return dict(
        h=h,
        m=m,
        l=l,
        order=order,
        lower_k=lower_k,
        best=max(tests, key=lambda z: z['margin']),
        tests=tests,
    )
