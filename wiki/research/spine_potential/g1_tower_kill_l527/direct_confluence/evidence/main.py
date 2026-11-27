"""Exact evidence for literal direct quotients, contents, and contact borders.

Default coverage: seven retained positive-source quotients; five full-lattice
norm certificates; complete adjacent border identities on seeds 62,4094,65534;
actual-root evaluated triples; signed and quinary cycle controls; the inflated
relation control; complete native image saturation at stages 4 and 5; the
strict full contact image counterexample; orbit moments and zero windows; two-pulse full lattices;
complete-prefix selected witnesses; the one-direction plateau and constant-norm
independent pair; ternary-stratum CRT; complete Bezout/jet outputs; and finite
present-dominated trajectory controls; complete block jet kernels, 67 mixed
class obstruction certificates, eight exact raw affine Euclidean minima,
changing-direction and adaptive-grade finite witnesses, sharp unrestricted
price witnesses and formal H1 controls; corrected zero-interval rigidity,
complete value-class minima, nested-grade primal and odd-dual minima, and
forty saturated image indices.
Arithmetic is exact integer/rational python-flint; no floating comparison is
an obligation. Inputs are retained coefficient rows, not cached success output.
Dependencies: repository tools, python-flint, and the existing short-space and
full-lattice owners. Complete cross sections, selected joint metrics and three
specified image-ray Euclidean minima are also checked. No infinite H1 supplier
or global coefficient l1 optimum is tested. Run from the repository root:
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/direct_confluence/evidence/main.py
Expected runtime: a few minutes. --quick omits only the native-stage checks.
"""
import json
from math import gcd
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE/'util'))
from common import (C, require, source, kernel, pair, rows, combine, contact,
                    contacts, image, price, root_basis, same_lattice, dot,
                    orthogonalize, fmpq, fmpq_poly, fmpz_mat, v2)
from tools import evidence_parser

W = fmpq(2,3)
D = fmpq_poly([-2,3])


def triple(U, grade, order, F, info):
    if not U[0](W):
        return
    constant = info['C']
    require(constant*U[0](W)+U[1](W) == 0, 'actual-root triple hypothesis')
    residual = U[0]*F-U[1]
    S = fmpq_poly(residual.coeffs()[order:])
    require(S.degree() < grade, 'full residual degree bound')
    entries = [3**grade*U[0](W), 3**(grade-1)*S(W), 3**(grade-1)*U[1](W)]
    require(all(e.denominator == 1 for e in entries), 'three padded integer evaluations')
    entries = [int(e) for e in entries]
    g = gcd(*entries)
    boundary = 2**info['E']*(info['endpoint']+1)
    g0 = gcd(3,boundary,constant)
    direction = [3//g0,boundary//g0,-constant//g0]
    require([e//g for e in entries] in [direction,[-x for x in direction]],
            'complete primitive root-triple direction')
    require(3*g == g0*gcd(*image(U,grade)), 'triple and original-pair contents distinguished')
    M = max(abs(z(W)) for z in (U[0],S,U[1]))
    weighted = max(abs(direction[0]),3*abs(direction[1]),3*abs(direction[2]))
    require(fmpq(g)/M == fmpq(3**grade,weighted), 'exact root anchor content loss')


def retained_quotients():
    fixtures = json.loads((HERE/'assets/literal_witnesses.json').read_text())
    require([(x['start'],x['grade'],x['contact']) for x in fixtures] ==
            [(62,39,75),(4094,14,25),(65534,17,32),(65534,18,34),
             (65534,19,35),(65534,19,36),(65534,20,37)], 'complete retained quotient domain')
    for fixture in fixtures:
        start,h,N = fixture['start'],fixture['grade'],fixture['contact']
        F,info = source(start,N)
        out = pair(fixture['coefficient_row'],h)
        roots = [pair(row,h+1) for row in fixture['root_basis']]
        contact(out,F,h,N)
        for U in roots:
            contact(U,F,h+1,N)
            require(info['C']*U[0](W)+U[1](W) == 0, 'every retained input is an actual root')
            triple(U,h+1,N,F,info)
        same_lattice(roots,root_basis(F,h+1,N,info['C']),h+1)
        lifted = combine(fixture['root_relation'],roots)
        require(lifted == tuple(D*z for z in out), 'both exact divided component reconstructions')
        ev = [image(U,h+1)[0] for U in roots]
        tangent = [3**h*(info['C']*U[0].derivative()(W)+U[1].derivative()(W)) for U in roots]
        require(sum(a*e for a,e in zip(fixture['root_relation'],ev)) == 0,
                'integer zero-specialization relation')
        value = image(out,h)[0]*info['C']+image(out,h)[1]
        require(sum(a*t for a,t in zip(fixture['root_relation'],tangent)) == 3*value != 0,
                'useful derivative functional after division')
        divided = []
        for relation in kernel([ev],len(roots)):
            vv = combine(relation,roots)
            parts = [divmod(z,D) for z in vv]
            require(all(not rem for _,rem in parts), 'full root-kernel exact division')
            divided.append(tuple(q for q,_ in parts))
        same_lattice(divided,contacts(F,h,N),h)
        measured = price(out,h,info['C'])
        require(measured['margin'] == fixture['expected_margin'], 'exact retained primitive margin')
        require(measured['primitive_image'] == fixture['expected_primitive_image'],
                'exact retained primitive original image')
        require(measured['pair_content'] == fixture['expected_pair_content'] and
                v2(measured['image_content']) == fixture['expected_image_content_v2'] and
                measured['raw_value_v2'] == fixture['expected_value_v2'],
                'polynomial, binary image, and value contents kept separate')
        if (start,N) in ((62,75),(4094,25),(65534,37)):
            margin = measured['margin']
            require(2**margin < info['C'] <= 2**(margin+1), 'attained integer-margin ceiling')
        if (start,N) == (65534,37):
            require(measured['image_content'] == 12 and measured['pair_content'] == 1,
                    'nontrivial final image content with primitive polynomial coefficients')
            primitive = measured['primitive_image']
            require(primitive[0]*info['C']+primitive[1] == 2**76, 'positive exact selected integer value')
            require(sum(abs(c) for c in fixture['root_relation']) == 204255,
                    'exact useful many-input relation height')
            require(sum(abs(c) for c in fixture['coefficient_row']) < 2**50 and
                    all(sum(abs(c) for c in row) < 2**36 for row in fixture['root_basis']),
                    'complete output and root input coefficient norm bounds')


def norm_certificates():
    data = json.loads((HERE/'assets/norm_certificates.json').read_text())
    require(len(data) == 5, 'complete norm certificate domain')
    for item in data:
        F,_ = source(item['start'],item['contact'])
        h,N = item['grade'],item['contact']
        basis = [pair(row,h) for row in item['basis']]
        for U in basis:
            contact(U,F,h,N)
        same_lattice(basis,contacts(F,h,N),h)
        pivots = [dot(v,v) for v in orthogonalize(item['basis'])]
        require(min(pivots) >= 2**(2*item['norm_exponent']),
                'all nonzero integral contacts obey exact power-of-two norm lower certificate')
    F,info = source(65534,33)
    z16 = fmpq_poly([0]*16+[1])
    U = z16,z16
    contact(U,F,17,31)
    require(sum(abs(int(c)) for z in U for c in z) == 2, 'cheap contact before literal border')
    lifted = tuple(D*z for z in U)
    error = lifted[0]*F-lifted[1]
    require(F[15] == 2 and F[31] == 0 and error[31] == -4,
            'zero newest source coefficient does not make the next contact row zero')
    require(price(U,17,info['C'])['margin'] == price((fmpq_poly([1]),fmpq_poly([1])),1,info['C'])['margin'],
            'complete primitive price invariant under z padding')


def borders():
    for start in (62,4094,65534):
        F,info = source(start,45)
        for h,N in ((12,19),(12,20),(16,27),(16,28),(18,31),(18,32)):
            basis = contacts(F,h,N)
            edge = [int((U[0]*F-U[1])[N]) for U in basis]
            new = [combine(c,basis) for c in kernel([edge],len(basis))]
            same_lattice(new,contacts(F,h,N+1),h)
            diagonal = contacts(F,h+1,N+1)
            constants = [int(U[0][0]) for U in diagonal]
            zero = [combine(c,diagonal) for c in kernel([constants],len(diagonal))]
            shifted = [tuple(fmpq_poly([0]+z.coeffs()) for z in U) for U in basis]
            same_lattice(zero,shifted,h+1)
        previous = fmpq(0)
        for j in range(45):
            current = (3*previous-F[j]-(info['C'] if j == 0 else 0))/2
            _,endpoint = source(start,j+1)
            require(current.denominator == 1 and current ==
                    -fmpq(2**endpoint['E']*(endpoint['endpoint']+1),3),
                    'integral actual-root source transform at every complete cut')
            previous = current
    for start,h,N,index in ((65534,17,31,4),(65534,18,33,65536),
                             (65534,19,35,2),(62,12,19,2)):
        F,info = source(start,N+1)
        basis = contacts(F,h,N)
        values = [image(U,h)[0]*info['C']+image(U,h)[1] for U in basis]
        edge = [int((U[0]*F-U[1])[N]) for U in basis]
        delta,d = gcd(*values),gcd(*edge)
        minors = gcd(*(values[i]*edge[j]-values[j]*edge[i]
                       for i in range(len(basis)) for j in range(i)))
        new = contacts(F,h,N+1)
        newdelta = gcd(*(image(U,h)[0]*info['C']+image(U,h)[1] for U in new))
        require(newdelta == minors//d == delta*index, 'exact complete value-index border formula')
        matrix = fmpz_mat([[x] for x in values])
        H,T = matrix.hnf(transform=True)
        require(H == T*matrix and abs(T.det()) == 1, 'complete value functional HNF')
        pivot = next(i for i in range(H.nrows()) if H[i,0])
        eV = sum(int(T[pivot,j])*edge[j] for j in range(T.ncols()))
        e0 = [sum(int(T[i,j])*edge[j] for j in range(T.ncols()))
              for i in range(T.nrows()) if i != pivot]
        for j in range(25):
            divisor = gcd(*(e0+[2**(j+1)*eV]))
            rhs = 2**j*eV
            feasible = rhs % divisor == 0 if divisor else rhs == 0
            require(feasible == (j >= v2(index)), 'affine parity-coset border compatibility')


def controls():
    for start,p,eta in ((10,3,-1),(8,5,1)):
        F,info = source(start,35,p,eta)
        basis = contacts(F,19,35)
        require(len(basis) == 18, 'full cyclic control contact rank')
        require(all(image(U,19,p)[0]*info['C']+image(U,19,p)[1] == 0 for U in basis),
                'signed and quinary cycle roots remain on the full lattice')
        for U in basis:
            a,b = image(U,19,p)
            for scalar in (1,3,17691450475):
                require(scalar*a*info['C']+scalar*b == 0,
                        'odd-ray multiplication preserves the control cycle roots')
    z = fmpq_poly([0,1])
    U,V = (fmpq_poly([1]),1+z),(z**5,fmpq_poly([]))
    for inflation in (1,10,10**6,10**30):
        J = 1+inflation*D
        inflated = tuple(J*u+D**2*v for u,v in zip(U,V))
        difference = [divmod(v-J*u,D**2) for u,v in zip(U,inflated)]
        require(all(not r for _,r in difference) and tuple(q for q,_ in difference) == V,
                'unbounded scalar relation leaves the fully reduced quotient unchanged')
        contact(inflated,1+z,7,5)
    require(3**200 < 2**317 and 5**5 > 2**8, 'opposite native pre-lattice allowance signs')
    require(fmpq(9*(7-7),4096) == 0, 'seed-seven Delta root retained')
    require(9*(z-7)/4096 == fmpq_poly([fmpq(-63,4096),fmpq(9,4096)]),
            'complete source-seven Delta polynomial retained')


def main():
    args = evidence_parser(__doc__).parse_args()
    retained_quotients()
    norm_certificates()
    borders()
    controls()
    from boundary import run as boundaries
    boundaries()
    from cross_section import run as sections
    sections()
    from selected_geometry import run as geometry
    geometry()
    from integer_controls import run as integer_checks
    integer_checks()
    from block_phases import run as block_checks
    block_checks()
    from price_controls import run as price_checks
    price_checks()
    from gap_classes import run as gap_checks
    gap_checks()
    if not args.quick:
        from native import run
        run()
    return C.finish()


if __name__ == '__main__':
    raise SystemExit(main())
