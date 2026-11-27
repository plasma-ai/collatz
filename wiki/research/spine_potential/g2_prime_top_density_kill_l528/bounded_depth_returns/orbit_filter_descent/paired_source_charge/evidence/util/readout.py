"""Exact tests of source readout and frozen ordinary continuations.

No computed window is claimed to be an infinite H1/H2 witness.
"""


def step(x, q=3, sign=1):
    return (q * x + sign) // 2 if x & 1 else x // 2


def depth(x):
    z = x + 1
    if not z > 0:
        raise ValueError('exact evidence obligation failed')
    return (z & -z).bit_length() - 1


def order(x):
    d = depth(x)
    return (x + 1 >> d, d)


def readout(tape, q=3, sign=1):
    """R is the endpoint of the least nonnegative source lift r."""
    r, R, P, c = (0, 0, 1, 0)
    digits, residues = ([], [])
    for t, e in enumerate(tape):
        if not 0 <= R < P:
            raise ValueError('exact evidence obligation failed')
        if not (R == c * pow(2**t, -1, P) % P if P > 1 else R == 0):
            raise ValueError('exact evidence obligation failed')
        b = e ^ R & 1
        residues.append(R)
        digits.append(b)
        r += b << t
        R = step(R + b * P, q, sign)
        c = q * c + sign * (1 << t) if e else c
        P *= q if e else 1
        if not P * r + c == R << t + 1:
            raise ValueError('exact evidence obligation failed')
    return (r, digits, residues)


def ordinary_test(n, horizon, q=3, sign=1):
    x, tape = (n, [])
    for _ in range(horizon):
        tape.append(x & 1)
        x = step(x, q, sign)
    r, digits, residues = readout(tape, q, sign)
    if not r == n % (1 << horizon):
        raise ValueError('exact evidence obligation failed')
    if not digits == [n >> t & 1 for t in range(horizon)]:
        raise ValueError('exact evidence obligation failed')
    h = (n - 1) // 2
    if n & 1:
        y, ytape = (h, [])
        for _ in range(horizon):
            ytape.append(y & 1)
            y = step(y, q, sign)
        _, hdigits, _ = readout(ytape, q, sign)
        if not hdigits[:-1] == digits[1:]:
            raise ValueError('exact evidence obligation failed')
    for t in range(n.bit_length(), horizon):
        if not residues[t] < q ** sum(tape[:t]):
            raise ValueError('exact evidence obligation failed')


def frozen_test(tape, cut):
    n, _, _ = readout(tape[:cut])
    if not (n > 1 and n & 1):
        raise ValueError('exact evidence obligation failed')
    x, y = (n, (n - 1) // 2)
    floor = order(n)
    failure = None
    first_floor = None
    first_small_y = None
    for t in range(12 * cut):
        if t < len(tape) and failure is None and (x & 1 != tape[t]):
            failure = t
        if first_floor is None and order(x) < floor:
            first_floor = t
        if t >= cut and first_small_y is None and (y <= 2):
            first_small_y = t
        x, y = (step(x), step(y))
    _, bits, _ = readout(tape)
    predicted = next((t for t in range(cut, len(bits)) if bits[t]), None)
    if not failure == predicted:
        raise ValueError('exact evidence obligation failed')
    return dict(
        cut=cut,
        bits=n.bit_length(),
        first_readout_failure=failure,
        first_forward_floor_failure=first_floor,
        first_small_companion=first_small_y,
        horizon=12 * cut,
    )
