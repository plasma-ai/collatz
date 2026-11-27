"""Complete inverse-basin carry search; exhaustion raises, never certifies."""

from fractions import Fraction as F
from functools import lru_cache
from .core import need, numerator, transport

R = 2 * pow(3, -1, 43) % 43
ORDER = next(k for k in range(1, 43) if pow(R, k, 43) == 1)
POWS = [pow(R, k, 43) for k in range(ORDER)]
LIMIT = 2000000


def search(z, suffix, cap=LIMIT, require_unit=True):
    s = numerator(suffix) - 3 ** sum(suffix)
    rhs = 256 + 2 * s
    calls = 0

    def admissible(i, j, q):
        return -337 * (2**z - 2**j) <= 3 * q <= 81 * (256 - 2**i)

    @lru_cache(maxsize=None)
    def visit(i, j, q, phase, residue):
        nonlocal calls
        calls += 1
        if calls > cap:
            raise RuntimeError('state cap')
        if q == 0 and j == z and (not require_unit or residue == (s - 1) % 43):
            return ()
        if i == 8 and j == z:
            return None
        if q:
            aq = abs(q)
            gaps = 0
            while aq % 2 == 0:
                aq //= 2
                gaps += 1
        else:
            gaps = ORDER - 1
        for gap in range(gaps + 1):
            qq = q * 3**gap // 2**gap
            if not admissible(i, j, qq):
                continue
            pp = (phase + gap + 1) % ORDER
            for di in range(9 - i):
                a = 2**i * (2**di - 1)
                for dj in range(z - j + 1):
                    if not di and (not dj):
                        continue
                    b = 2**j * (2**dj - 1)
                    top = 3 * qq - 81 * a + 337 * b
                    if top % 2:
                        continue
                    nq = top // 2
                    if not admissible(i + di, j + dj, nq):
                        continue
                    nr = (residue + b * POWS[pp]) % 43
                    rest = visit(i + di, j + dj, nq, pp, nr)
                    if rest is not None:
                        return ((gap + 1, di, dj),) + rest
        return None

    for i in range(9):
        for j in range(z + 1):
            a, b = (2**i - 1, 2**j - 1)
            top = rhs - 81 * a + 337 * b
            if top % 2:
                continue
            q = top // 2
            if not admissible(i, j, q):
                continue
            path = visit(i, j, q, 0, b % 43)
            if path is not None:
                events = ((0, i, j),) + path
                n = ii = jj = 0
                Bsum = Asum = F(0)
                for dt, di, dj in events:
                    n += dt
                    Bsum += 2**ii * (2**di - 1) * F(2, 3) ** n
                    Asum += 2**jj * (2**dj - 1) * F(2, 3) ** n
                    ii += di
                    jj += dj
                need(
                    jj == z and ii <= 8 and (81 * Bsum - 337 * Asum == rhs),
                    'exact obligation: jj == z and ii <= 8 and (81 * Bsum - 337 * Asum == rhs)',
                )
                u = -1 - Asum
                t = -1 - Bsum
                al = (F(s) - 128 * u) / 129
                be = al + u
                need(
                    t == u - F(86, 27) * al, 'exact obligation: t == u - F(86, 27) * al'
                )
                if require_unit:
                    need(
                        al.denominator % 43 and be.denominator % 43,
                        'exact obligation: al.denominator % 43 and be.denominator % 43',
                    )
                h = (al, be)
                loops = [a for a in range(2, 81) if transport(h, a)[0] == h]
                cross = [
                    a for a in range(2, 81) if transport(transport(h, 0)[0], a)[0] == h
                ]
                return dict(
                    z=z,
                    suffix=suffix,
                    s=s,
                    events=events,
                    alpha=str(al),
                    beta=str(be),
                    u=str(u),
                    t=str(t),
                    loops=loops,
                    cross=cross,
                    calls=calls,
                )
    return dict(z=z, suffix=suffix, s=s, none=True, calls=calls)
