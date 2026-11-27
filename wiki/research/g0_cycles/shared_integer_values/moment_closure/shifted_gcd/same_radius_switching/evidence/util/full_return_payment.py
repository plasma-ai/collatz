"""Every landing and every coefficient of the retained induced return."""

import json
from fractions import Fraction as F
from pathlib import Path

from util.checks import require
from util.contexts import K


def valuation(z):
    require(z != 0, 'nonzero valuation input')
    z = abs(z)
    return (z & -z).bit_length() - 1


def check_all():
    owner = Path(__file__).resolve().parents[2]
    witness = json.loads((owner/'evidence/assets/induced_return_source.json').read_text())
    a, b = 3**266, 2**422
    E = 3*a-2*b
    require(E > 0 and E % 2 == 1, 'positive odd return lattice modulus')
    future = tuple(map(int, witness['future']))
    Z = [int(witness['source'])]
    for x in future:
        z = Z[-1]
        require(valuation(z) == 422+x and z % 5 == 0, 'original valuation and five filter')
        Z.append(a*3**x*(z >> (422+x))+K)
    require(valuation(Z[-1]) == 1, 'finite fixture ends outside the allowed inputs')
    landings = [i+1 for i, x in enumerate(future) if x == 0]
    require(landings == [5, 8, 14, 15, 16], 'all landings, including the skipped one')
    for d, zs in ((K, Z), (K//5, [z//5 for z in Z])):
        coordinates = []
        for i in landings:
            num = E*zs[i]+2*b*d
            require(num % a == 0, 'integral landing coordinate')
            p = num//a
            require((p-3*d) % E == 0 and p > 3*d, 'positive ordinary reconstruction guard')
            coordinates.append(p)
        for row in range(len(landings)-1):
            i, j = landings[row:row+2]
            k = j-i-1
            require(future[i:j] == (1,)*k+(0,), 'complete consecutive-landing return')
            p = coordinates[row]
            exponent = 422+423*k
            require(valuation(p) == exponent, 'full induced next-input valuation')
            require(3**(266+267*k)*(p >> exponent)+d == coordinates[row+1],
                    'full induced return at fixed offset')
    alpha, beta = F(a, b), F(3*a, 2*b)
    kappa, translation = F(a, E), F(2*b, E)
    W = [z+translation*K for z in Z]
    debt = alpha*kappa*K
    require(debt == F(a*a*K, b*E), 'transported intermediate landing debt')
    require(W[14] == alpha*beta**5*W[8]+kappa*K, 'first full row of B^5 A^2')
    require(W[15] == alpha*W[14]+kappa*K, 'second full row of B^5 A^2')
    require(W[15] == alpha**2*beta**5*W[8]+kappa*(1+alpha)*K,
            'complete composed affine term')
    require(2*(Z[14]-K) > 3*(Z[0]-K), 'intermediate landing lies outside the low section')
    erased = F(Z[15])-debt
    require(valuation(erased.numerator)-valuation(erased.denominator) == -422,
            'erased-debt endpoint is not an integer input')
    print('All induced coefficients, both K/C scalings and original parity guards: PASS', flush=True)
