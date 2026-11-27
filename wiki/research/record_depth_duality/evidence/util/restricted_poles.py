"""First test: all-periodic-pole local drift inside expanding F(5,4).

The word b c^N followed by an excluded all-even block has a unique
positive seed modulo 2^(5N+10). The reset stays inside F(5,4) until
its prescribed exit; a finite pole catalogue is used only to test the
general agreement-length proof, never as the infinite supremum.
"""

from __future__ import annotations

from .fixed_blocks import affine, blocks, step
from .native import require


def v2(n):
    require(n, 'n')
    return (abs(n) & -abs(n)).bit_length() - 1


def run():
    bs = blocks(5, 4)
    b, c = bs[0][0], bs[4][0]
    require(
        b == (1, 1, 1, 1, 0) and c == (0, 1, 1, 1, 1),
        'b==(1,1,1,1,0) and c==(0,1,1,1,1)',
    )
    poles = []
    constants = [0]
    P, Q = 1, 1
    for j in range(1, 7):
        constants = [81 * r + rb * Q for r in constants for _, rb, _ in bs]
        P, Q = P * 81, Q * 32
        poles.extend((j, P - Q, r) for r in constants)
    report = []
    for N in [1, 2, 3, 4, 5, 8, 12, 24]:
        word = b + c * N + (0,) * 5
        p, r, q = affine(word)
        n = (-r * pow(p, -1, q)) % q
        require(n > 0, 'n>0')
        x = n
        for bit in b:
            require(x % 2 == bit, 'x%2==bit')
            x = step(x)
        next_state = x
        for bit in c * N + (0,) * 5:
            require(x % 2 == bit, 'x%2==bit')
            x = step(x)
        for j, D, rw in poles:
            value = v2(D * n + rw)
            bound = 5 * j if j <= N else 5 * (N + 1) + 1
            require(value <= bound, (N, j, value, bound))
        # c-period pole is -130/49.
        terminal_v = v2(49 * next_state + 130)
        require(terminal_v >= 5 * N, 'terminal_v>=5*N')
        row = dict(
            N=N,
            seed=n,
            next_state=next_state,
            terminal_c_pole_v2=terminal_v,
            penalties=[],
        )
        for beta in [1, 2, 4, 5, 6]:
            initial_bound = max(5 - beta, (5 - beta) * N, (5 - beta) * (N + 1) + 1)
            observed = max(v2(D * n + rw) - beta * j for j, D, rw in poles)
            require(observed <= initial_bound, 'observed<=initial_bound')
            row['penalties'].append(
                dict(
                    beta=beta,
                    all_periods_initial_upper=initial_bound,
                    finite_catalogue_value=observed,
                    terminal_lower=5 * N - beta,
                    drift_lower=5 * N - beta - initial_bound,
                )
            )
        report.append(row)
    output = dict(poles_tested=len(poles), maximum_period_blocks=6, rows=report)
    return output
