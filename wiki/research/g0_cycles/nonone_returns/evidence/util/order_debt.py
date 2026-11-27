"""Native integer debt rows and their exact inverse branches."""


def choices(d, L):
    """States Y=2**d X+L, X,Y odd; positive-debt branches only.

    A current left residue modulo eight suffices to decide both native
    exponents. Existence of a residue is sufficient for finite path lifting:
    past ternary conditions and future dyadic conditions are coprime.
    """
    out = set()
    for x in (1, 3, 7):
        aa = 2 if x == 1 else 1
        y = (2**d * x + L) % 8
        bb = 2 if y == 1 else (1 if y in (3, 7) else 0)
        if not bb:
            continue
        dd = d + aa - bb
        if dd < 0:
            continue
        num = 3 * L + 1 - 2**d
        if num % 2**bb:
            raise ValueError('nonintegral debt transition')
        LL = num // 2**bb
        if (LL % 2) != (0 if dd == 0 else 1):
            raise ValueError('incompatible pair parity')
        out.add((dd, LL, aa, bb))
    return sorted(out)


def predecessors(d, L, allow_zero=False):
    out = []
    for aa in (1, 2):
        for bb in (1, 2):
            dd = d - aa + bb
            if dd < 0 or (dd == 0 and not allow_zero):
                continue
            num = 2**bb * L - 1 + 2**dd
            if num % 3:
                continue
            LL = num // 3
            if LL % 2 != (0 if dd == 0 else 1):
                continue
            if (d, L, aa, bb) in choices(dd, LL):
                out.append((dd, LL, aa, bb))
    return out
