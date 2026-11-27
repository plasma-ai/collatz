"""First test of a shared-root repair for the explicit residual pair.

All inputs are the literal lane and its actual least carry.  No result here
asserts that the gcd of separate resultants uses a common residue root.
"""
from pathlib import Path
import sys
import json
from math import gcd, isqrt, prod
from flint import fmpz, nmod_poly

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "output"
OUT.mkdir(exist_ok=True)
sys.path.insert(0, str(HERE))
from lane_carries import A, evolve, require


def main():
    aa, bb = 3**17, 2**27
    prime = bb*bb + aa*bb + aa*aa
    prime_factors = [(2, 3), (3, 4), (71, 1), (1609, 1), (702778303, 1)]
    require(prod(p**v for p, v in prime_factors) == prime-1, "complete order factorization")
    for p, _ in prime_factors:
        require(all(p % d for d in range(2, isqrt(p)+1)), "trial-certified factor prime")
    lucas = next(a for a in range(2, 100)
                 if pow(a, prime-1, prime) == 1 and
                 all(gcd(pow(a, (prime-1)//p, prime)-1, prime) == 1
                     for p, _ in prime_factors))
    require(fmpz(prime).is_prime(), "redundant primality check")
    eps = A.balanced(17, 27)
    _, us, hb = evolve(161, [2]*17, eps, True)
    correction = A.polynomial([2-v for v in hb], eps)
    cc = nmod_poly([int(v) for v in correction], prime)
    x = nmod_poly([0, 1], prime)
    yy = x * pow(3, -1, prime)
    unit, factors = cc.factor()
    rows = []
    product = nmod_poly([int(unit)], prime)
    for ff, exponent in factors:
        product *= ff**exponent
        degree = ff.degree()
        size = prime**degree - 1
        valuation = 0
        while size % 3 == 0:
            valuation += 1
            size //= 3
        remainder = pow(yy, size, ff)
        require(pow(yy, prime**degree-1, ff) == 1, "all roots in the claimed finite field")
        require(remainder.degree() == 0 and remainder != 1,
                "every root has a nontrivial three-primary order")
        free = remainder == 1
        rows.append(dict(degree=degree, multiplicity=exponent,
                         coefficients=[int(v) for v in ff],
                         field_order_three_valuation=valuation,
                         order_prime_to_three=free,
                         reduced_power=[int(v) for v in remainder]))
    require(sum(r['degree']*r['multiplicity'] for r in rows) == 16,
            "all correction roots covered")
    require(product == cc, "exact correction factorization")
    # This proof uses only factor identities and modular powers, and does not
    # require the finite-field factorization routine's irreducibility verdict.
    cfive = nmod_poly([int(v) for v in correction], 5)
    xf = nmod_poly([0, 1], 5)
    fives = []
    five_product = nmod_poly([1], 5)
    for ff, exponent in cfive.factor()[1]:
        five_product *= ff**exponent
        degree = ff.degree()
        require(pow(xf*2, 5**degree-1, ff) == 1, "five-primary finite field membership")
        classes = []
        for t in range(degree):
            n = 663*5**t+1
            common = ff.gcd(pow(xf*2, n, ff)-1)
            classes.append([int(v) for v in common])
        if degree > 1:
            require(all(v == [1] for v in classes), "all t classes miss this correction factor")
        fives.append(dict(factor=[int(v) for v in ff], multiplicity=exponent,
                          degree=degree, common_by_t_mod_degree=classes))
    require(five_product == cfive, "exact correction factorization modulo five")
    result = dict(A=aa, B=bb, cubic_factor=prime,
                  correction=[int(v) for v in correction],
                  correction_at_three=int(correction(3)),
                  prime_certificate=dict(lucas_base=lucas, factors=prime_factors),
                  factorization_unit=int(unit), factors=rows,
                  five_factors=fives,
                  no_three_free_correction_root=not any(
                      r['order_prime_to_three'] for r in rows))
    (OUT/'fixed_root_algebra.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2), flush=True)

    return result


if __name__ == '__main__':
    main()
