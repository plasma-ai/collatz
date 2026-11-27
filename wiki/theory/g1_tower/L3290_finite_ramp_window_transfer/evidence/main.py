"""Exact finite checks of mixed-grid jet stability and full prefix pullback.

Rebuilds the canonical pencils; no stored success output is used. The
all-order warrant is the owning proof, not these finite domains.
"""

import importlib.util
from fractions import Fraction
from math import comb, gcd, lcm
from pathlib import Path

from flint import fmpq, fmpq_mat

from tools import Checker, evidence_parser


CANONICAL = (
    Path(__file__).resolve().parents[2]
    / 'L3335_three_phase_mixed_grid_supplier/evidence/main.py'
)
SPEC = importlib.util.spec_from_file_location('mixed_grid_evidence', CANONICAL)
if SPEC is None or SPEC.loader is None:
    raise ImportError(CANONICAL)
C = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(C)


def require(checker, label, condition):
    if not checker.check(label, bool(condition)):
        raise ArithmeticError(label)


def lower_value(r, d):
    return ((r**3-r)//6+(d+1)*(5*r*r-3*r)//2
            +r*C.phi(r)-sum(C.phi(j) for j in range(r)))


def evaluate(cs, x, modulus=None):
    result = 0
    for c in reversed(cs):
        result = result*x+int(c)
        if modulus is not None:
            result %= modulus
    return result


def prefix_pullback(checker, cs, bank, d, value):
    """Construct a real mixed-parity prefix ending at the finite ramp bank."""
    local = (1 << d)*bank-1
    initial = local
    for _ in range(8):
        predecessor = (2*initial-1)//3
        if (2*initial-1)%3 == 0 and predecessor > 0 and predecessor%2:
            initial = predecessor
        else:
            initial *= 2
    x, slope, carry = initial, 1, 0
    for s in range(8):
        if x%2:
            x = (3*x+1)//2
            slope *= 3
            carry = 3*carry+(1 << s)
        else:
            x //= 2
        require(checker, 'exact actual affine prefix',
                (1 << (s+1))*x == slope*initial+carry)
        require(checker, 'uniform prefix carry bound',
                0 <= carry <= 3**(s+1)-2**(s+1))
    require(checker, 'prefix reaches the specified local seed', x == local)
    constant, power, n = carry+2**8, 8+d, len(cs)-1
    require(checker, 'original-seed bank identity',
            slope*initial+constant == (1 << power)*bank)
    transported = [
        sum(cs[k]*comb(k,j)*slope**j*constant**(k-j)
            *2**(power*(n-k)) for k in range(j,n+1))
        for j in range(n+1)
    ]
    local_value, original_value = evaluate(cs,bank), evaluate(transported,initial)
    require(checker, 'exact polynomial pullback at the same original integer',
            original_value == (1 << (n*power))*local_value)
    require(checker, 'transported nonzero value and valuation',
            original_value != 0 and C.vp(original_value,2) == n*power+value)
    require(checker, 'full prefix coefficient norm bound',
            sum(map(abs,transported)) <= sum(map(abs,cs))
            *max(1 << power,slope+constant)**n)
    content = gcd(*transported)
    primitive = [c//content for c in transported]
    require(checker, 'complete transported content and root retained',
            gcd(*primitive) == 1
            and evaluate(primitive,initial)*content == original_value)


def check_pencil(checker, n, d, a=3, eta=1):
    cs, content, denominator, _, _, _ = C.pencil(n,a,d,eta)
    alpha = C.vp(denominator,2)-C.vp(content,2)-2*d*n*(n-1)
    value = lower_value(n,d)+alpha
    require(checker, 'canonical value normalization',
            lower_value(n,d) == C.raw_value(n,d)+2*d*n*(n-1))
    threshold = lower_value(n,d)-lower_value(n-1,d)+C.phi(4*n-4)
    window = 5*n
    clock = (d+1)*window+C.phi(window)
    require(checker, 'exact finite-window excess',
            clock-threshold == 6*(n//3)**2+19*(n//3)-1+4*(d+1) > 0)
    precision = max(value+64,clock+64,threshold+64)
    rho, omitted = C.residue(a,d,eta,precision)
    require(checker, 'compatible bank precision', omitted >= precision)
    modulus = 1 << precision
    for k in range(n+1):
        jet = [comb(j,k)*cs[j] for j in range(k,n+1)]
        result = evaluate(jet,rho,modulus)
        lower = alpha+lower_value(n-k,d)-k*C.phi(4*n-4)
        require(checker, 'resolved Hasse lower-bound precision', lower < precision)
        require(checker, f'n={n},d={d},a={a},eta={eta},k={k}: Hasse bound',
                result == 0 or C.vp(result,2) >= lower)
        if k == 0:
            require(checker, 'exact nonzero constant jet',
                    result != 0 and C.vp(result,2) == value)
    for shift in (-7,-1,1,3,11):
        result = evaluate(cs,rho+shift*2**(threshold+1),modulus)
        require(checker, 'jet-radius perturbation preserves the exact value',
                result != 0 and C.vp(result,2) == value)
    for shift in (-3,1,5):
        result = evaluate(cs,rho+shift*2**(clock+1),modulus)
        require(checker, 'finite-prefix cylinder preserves the exact value',
                result != 0 and C.vp(result,2) == value)
    if a == 3:
        realizer = rho%(1 << (clock+1))
        bank = realizer
        for j in range(window):
            current_depth, next_depth = d+(j+2)//3, d+(j+3)//3
            numerator = a**current_depth*bank+eta
            require(checker, 'actual finite reset has the exact division exponent',
                    numerator != 0 and C.vp(numerator,2) == 1+next_depth)
            bank = numerator//(1 << (1+next_depth))
            require(checker, 'actual finite bank is a positive odd integer',
                    bank > 0 and bank%2 == 1)
        exact = evaluate(cs,realizer)
        require(checker, 'actual finite integer polynomial value is nonzero',
                exact != 0 and C.vp(exact,2) == value)
        require(checker, 'finite realizer pays its integer-height cost',
                abs(exact) <= sum(map(abs,cs))*realizer**n)
        if eta == 1:
            prefix_pullback(checker,cs,realizer,d,value)
    else:
        require(checker, 'multiplier-five finite example has no positive margin',
                value < sum(map(abs,cs)).bit_length())


def check_word_controls(checker):
    def depth(j):
        return 1+(j+2)//3+j.bit_count()%2

    for start in range(512):
        base = depth(start)
        require(checker, 'Thue perturbation has no seven-depth ramp',
                any(depth(start+j) != base+(j+2)//3 for j in range(7)))
    for a, eta, x, expected in ((3,1,1,(1,1,1)),
                                (3,-1,5,(2,1,2)),
                                (5,1,1,(2,3,2)),
                                (3,1,7,(3,1,1))):
        depth0 = C.vp((a-2)*x+eta,2)
        for _ in range(depth0):
            require(checker, 'control odd-run parity', x%2 == 1)
            x = (a*x+eta)//2
        gap = 0
        while x%2 == 0:
            x //= 2
            gap += 1
        next_depth = C.vp((a-2)*x+eta,2)
        require(checker, 'control reset data retained',
                (depth0,gap,next_depth) == expected)
        require(checker, 'cyclic and seed-seven controls fail the ramp hypothesis',
                gap != 1 or next_depth != depth0+1)
    bank = 1
    seed = 8*bank-1
    require(checker, 'exact seed-seven determinant root retained',
            Fraction(9*(seed-7),4096) == 0)


def check_internal_defects(checker):
    """One internal reset error does not preserve the periodic content bound."""
    for n, expected in ((9,(70,1071,1098)), (12,(156,2332,2501))):
        location, q = 2*n, fmpq(3,2)
        phase = lambda j: C.phi(j)+int(j >= location)
        aa, bb = [fmpq(-3)], [fmpq(-1)]
        for j in range(1,4*n-3):
            step = q**(1+phase(j)-phase(j-1))
            aa.append(step*aa[-1])
            bb.append(step*bb[-1]-2**j)
        A = fmpq_mat([[aa[3*i+j] for j in range(n)] for i in range(n)])
        B = fmpq_mat([[bb[3*i+j] for j in range(n)] for i in range(n)])
        polynomial = (-A.solve(B)).charpoly()*A.det()
        require(checker, 'defect pencil retains its original bank',
                polynomial(1) == (A+B).det())
        denominator = lcm(*(int(c.q) for c in polynomial))
        integers = [int(c*denominator) for c in polynomial]
        content = gcd(*integers)
        primitive = [c//content for c in integers]
        height = sum(map(abs,primitive)).bit_length()
        precision = 2*height+512
        modulus, rho, j = 1 << precision, 0, 0
        while 2*j+phase(j) < precision:
            rho -= (1 << (2*j+phase(j)))*pow(3,-j-phase(j)-1,modulus)
            j += 1
        result = evaluate(primitive,rho%modulus,modulus)
        require(checker, 'defect polynomial has a resolved nonzero value', result != 0)
        actual = (C.vp(content,3),C.vp(result,2),height)
        require(checker, 'complete one-defect content and primitive fixture',
                actual == expected and denominator == 1 << C.vp(denominator,2))
        require(checker, 'one defect refutes literal periodic content transfer',
                actual[0] < C.qbound(n,1))


def check_sparse_windows(checker):
    require(checker, 'exact positive transferred-rate certificate',
            3**5 < 2**8
            and Fraction(1,45)-Fraction(12,5)*Fraction(1,20)**2
            -Fraction(3,5)*Fraction(1,100) == Fraction(23,2250))
    for m in range(1,7):
        start = 64**m+2
        n, d = 9*start, 1+start//3
        time = 2*start+C.phi(start-1)+m
        require(checker, 'sparse-error block has the correct phase and no defect',
                start%3 == 0 and n%3 == 0 and start+5*n < 64**(m+1))
        require(checker, 'sparse-error window meets both explicit ratios',
                20*d <= n and 100*time <= n*n)
        if m <= 2:
            defects = {64**k for k in range(1,m+1)}
            direct = sum(2+(j+2)//3+int(j in defects) for j in range(start))
            require(checker, 'independent sparse-prefix clock', direct == time)


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker(quiet=True)
    for n in (3,6,9,12):
        for d in (1,2,5):
            check_pencil(checker,n,d)
    check_pencil(checker,6,2,5)
    check_pencil(checker,6,2,3,-1)
    check_word_controls(checker)
    check_internal_defects(checker)
    check_sparse_windows(checker)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
