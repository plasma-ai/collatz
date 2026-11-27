"""Compact shared-root tests for the actual residual pencil.

Geometric sums and modular powers avoid materializing the long lane word.
The exceptional geometric-sum roots are handled separately in the proof.
"""
from pathlib import Path
import sys
import json
from flint import nmod_poly

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "output"
OUT.mkdir(exist_ok=True)
sys.path.insert(0, str(HERE))
from lane_carries import A, evolve, require
from uniform_shadows import constants, iroot


def pow_sum(x, length, modulus):
    one = nmod_poly([1], modulus.modulus())
    zero = nmod_poly([], modulus.modulus())
    power, total, block, subtotal = one, zero, x % modulus, one
    while length:
        if length & 1:
            total = (total + power*subtotal) % modulus
            power = power*block % modulus
        subtotal = subtotal*(one+block) % modulus
        block = block*block % modulus
        length //= 2
    return power, total


def root_test(prime, ell, marks, correction, eps, hb):
    x = nmod_poly([0, 1], prime)
    cc = nmod_poly([int(v) for v in correction], prime)
    aa, bb = pow(3, 17, prime), pow(2, 27, prime)
    unit = bb*pow(aa, -1, prime) % prime
    k = 51*ell
    fp = (pow(x, k+1, cc) - 3*pow(bb, 3*ell, prime)) % cc
    candidate = cc.gcd(fp)
    require(pow(unit, ell, prime) == 1, "order divides second period")
    require(pow(unit, 3, prime) != 1 or unit == 1,
            "geometric exceptional-root regime")
    pb = nmod_poly([int(v) for v in A.polynomial([1]*17, eps)], prime)
    T = A.ALGEBRA.prefixes(eps)
    ci = pow(2, T[1], prime)*x**15
    cj = pow(2, T[15], prime)*x
    if candidate.degree() > 0:
        z = pow(x, 17, candidate)
        w = z*pow(bb, -1, prime)
        g3 = (z*z + bb*z + bb*bb) % candidate
        _, geom = pow_sum(w, ell, candidate)
        gell = pow(bb, ell-1, prime)*geom % candidate
        vv = nmod_poly([], prime)
        for mark in marks:
            vv = (vv + pow(bb, mark, prime)*pow(z, ell-1-mark, candidate)) % candidate
        r0 = ((pb*g3+ci*bb*bb)*gell + cj*vv*g3) % candidate
        common = candidate.gcd(r0)
    else:
        common = candidate
    # At X=3, G_ell=0 and the remaining term must be nonzero.
    g3_at_three = (aa*aa+aa*bb+bb*bb) % prime
    vv_at_three = sum(pow(bb, mark, prime)*pow(aa, ell-1-mark, prime)
                      for mark in marks) % prime
    true_residue = int(cj(3))*vv_at_three*g3_at_three % prime
    require(true_residue != 0, "exceptional true root does not enter pencil")
    return dict(prime=prime, ell=ell, K=k, marks=list(marks),
                candidate=[int(v) for v in candidate],
                common=[int(v) for v in common],
                common_degree=common.degree(), true_residue=true_residue)


def five_marks(t, eps, hb):
    mod = 5**(t+1)
    period = 5**t
    ell = 13*period
    unit = pow(2, 27, mod)*pow(pow(3, 17, mod), -1, mod) % mod
    zeta = iroot(mod)
    eta0 = constants(-3, ell, mod, hb, eps)[0]
    eta1 = constants(3*zeta, ell, mod, hb, eps)[1]
    kb = pow(zeta, -3, mod)
    U = (eta1+kb*eta0)*pow(1+kb, -1, mod) % mod
    V = (U-eta0) % mod
    from lane_carries import L
    a = L.lifted_log(unit, U, t)
    b = L.lifted_log(unit, V, t)
    a += period*((-a) % 4)
    b += period*((3-b) % 4)
    return ell, (a, b)


def main():
    eps = A.balanced(17, 27)
    _, _, hb = evolve(161, [2]*17, eps, True)
    correction = A.polynomial([2-v for v in hb], eps)
    rows = []
    for t in range(1, 9):
        ell, marks = five_marks(t, eps, hb)
        row = root_test(5, ell, marks, correction, eps, hb)
        row['t'] = t
        rows.append(row)
    for ell, marks in [(1645, (64, 565)), (1547945, (58344, 843745))]:
        rows.append(root_test(941, ell, marks, correction, eps, hb))
    result = dict(correction=[int(v) for v in correction], rows=rows)
    (OUT/'compact_pencils.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2), flush=True)

    return result


if __name__ == '__main__':
    main()
