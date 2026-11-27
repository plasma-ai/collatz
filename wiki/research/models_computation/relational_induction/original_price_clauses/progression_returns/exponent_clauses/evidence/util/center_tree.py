"""Complete finite cylinder classification, with full affine identities."""


def classify(j, depth, epsilon):
    # Each tuple is (residue, x, y, p, q, B, D), at the shared current clock.
    live = [(0, 1, 1, 0, 0, 0, 0)]
    rows = []
    witnesses = []
    for length in range(1, depth + 1):
        old_den = 1 << (length - 1)
        den = 2 * old_den
        nxt = []
        counts = dict(merger=0, lex_return=0, expanding_return=0)
        for r, x, y, p, q, b, d in live:
            for bit in (0, 1):
                rr = r + bit * old_den
                if length == 1 and epsilon == 0 and rr % 2 == 0:
                    continue
                if (
                    length <= 2
                    and epsilon == 1
                    and rr % (1 << length) != 2 % (1 << length)
                ):
                    continue
                xx = x + bit * 3**p
                yy = y + bit * 3 ** (j + q)
                pp, qq, bb, dd = p, q, b, d
                if xx & 1:
                    xx = (3 * xx + 1) // 2
                    pp += 1
                    bb = 3 * b + old_den
                else:
                    xx //= 2
                if yy & 1:
                    yy = (3 * yy + 1) // 2
                    qq += 1
                    dd = 3 * d + old_den
                else:
                    yy //= 2
                ell = j + qq - pp
                dx, dy = 3**pp + bb - den, 3**qq + dd - den
                if ell >= 0:
                    identity = dy == 3**ell * dx
                    a, c = 3**pp, dx
                else:
                    identity = dx == 3 ** (-ell) * dy
                    a, c = 3 ** (j + qq), dy
                least = rr or den
                v_decreases = a <= den and (a - den) * least + c < 0
                jj = abs(ell)
                good = identity and (jj == 0 or jj < j or (jj == j and v_decreases))
                if identity:
                    kind = (
                        'merger'
                        if jj == 0
                        else ('lex_return' if good else 'expanding_return')
                    )
                    counts[kind] += 1
                    if len(witnesses) < 16:
                        witnesses.append(
                            dict(
                                length=length,
                                residue=rr,
                                j=jj,
                                a=a,
                                c=c,
                                den=den,
                                v_decreases=v_decreases,
                                kind=kind,
                            )
                        )
                if not good:
                    nxt.append((rr, xx, yy, pp, qq, bb, dd))
        live = nxt
        rows.append(
            dict(
                length=length,
                live=len(live),
                first=min(z[0] for z in live) if live else None,
                **counts,
            )
        )
    return dict(j=j, depth=depth, epsilon=epsilon, rows=rows, witnesses=witnesses)
