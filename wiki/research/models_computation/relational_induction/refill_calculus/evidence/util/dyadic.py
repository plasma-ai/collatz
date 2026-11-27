"""Complete dyadic unit-band decoding before integer-anchor clearance."""

from .common import V, affine, crt_w, follow, native_residue, require, word_from_residue

B = 'EO' + V * 5


def dyadic_images(P, b, p):
    k, c, d = affine(P)
    D = 2**d
    N = 17 * 3**k - c
    t0 = (native_residue(P) + 17) % D
    out = []
    for q in range(d - b + 1):
        numer = (pow(3, k - q, D) * t0 - p) % D
        if numer % 2**b:
            continue
        Q = word_from_residue(numer // 2**b, d - b)
        qq, cq, _ = affine(Q)
        if qq == q and 3**q * p - 2**b * cq == N:
            out.append({'b': b, 'p': p, 'q': q, 'j': k - q, 'Q': Q})
    return out


def replay_dyadic(P, r, h):
    w = crt_w(P, r)
    n = (2 ** (11 * r + 3) * w - 47) // 3
    numerator = 3 ** (7 * r + 1 + h['j']) * w - h['p']
    require(numerator % 2 ** h['b'] == 0, "dyadic: numerator % 2 ** h['b'] == 0")
    head = numerator // 2 ** h['b']
    require(
        follow(head, h['Q']) == follow(3 ** (7 * r + 1) * w - 17, P),
        "dyadic: follow(head, h['Q']) == follow(3 ** (7 * r + 1) * w - 17, P)",
    )
    return (head, n)


def unit_interval_images(P, band=0):
    """All heads in (band,band+1) before binary denominator clearance.

    After L=d-b inverse letters the odd numerator p is uniquely determined
    in that band by 3**q*p=N mod 2**b. The exact carry test remains essential.
    """
    k, c, d = affine(P)
    D = 2**d
    N = 17 * 3**k - c
    t0 = (native_residue(P) + 17) % D
    out = []
    for q in range(d):
        aq = pow(3, -q, D) * N % D
        for b in range(1, d - q + 1):
            p = band * 2**b + aq % 2**b
            if p == 0:
                continue
            residue = (aq - p) % D // 2**b
            Q = word_from_residue(residue, d - b)
            qq, cq, _ = affine(Q)
            if qq == q and 3**q * p - 2**b * cq == N:
                out.append({'b': b, 'p': p, 'q': q, 'j': k - q, 'Q': Q})
    return out
