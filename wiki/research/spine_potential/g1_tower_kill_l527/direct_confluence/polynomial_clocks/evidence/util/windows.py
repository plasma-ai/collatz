"""Exact shifted polynomial prices on one fixed sparse perturbation source."""
from .checks import perturbed_residue, perturbed_states, poly_price, require
from flint import fmpz_mod_ctx

def fast_residue(bits, epsilon):
    ctx = fmpz_mod_ctx(2**(bits+1))
    q = ctx(64) / ctx(243)
    ts = []
    for x in [ctx(2**15)/ctx(3**13), ctx(2**13)/ctx(3**12)]:
        term = qp = ctx(1)
        total = ctx(0)
        for n in range(bits):
            total += term
            term *= x*qp
            qp *= q
            if 3*(n+1)**2+10*(n+1) > bits+1:
                break
        ts.append(total)
    root = int(ctx(1)-4*ts[0]+3*ts[1]) // 2
    ctx = fmpz_mod_ctx(2**bits)
    root = ctx(root)
    term = ctx(2**13)/ctx(3**13)
    ratio = ctx(2**21)/ctx(3**18)
    q = ctx(64)/ctx(243)
    for k in range(bits):
        if epsilon(k+1):
            root -= term
        term *= ratio
        ratio *= q
        if 3*(k+1)**2+18*(k+1)+13 >= bits:
            break
    return int(root)


def run():
    epsilon = lambda i: int(i & (i - 1) == 0)
    bits = 400000
    require(fast_residue(8192, epsilon) == perturbed_residue(8192, epsilon),
            'fast exact modular residue agrees with rational implementation')
    root = fast_residue(bits, epsilon)
    states = perturbed_states(100, epsilon)
    results = []
    for m, h in [(8, 4), (16, 8), (32, 16)]:
        for offset in [0, h // 2, h]:
            j = m + 1 + offset
            row = poly_price(j, h, states, root, bits, base=False)
            row.update(previous_swap=m, next_swap=2*m, offset=offset,
                       no_internal_reset=(j-1+2*h-2 < 2*m))
            results.append(row)
    return results
