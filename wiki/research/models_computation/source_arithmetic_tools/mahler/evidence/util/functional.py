"""Finite functional identities and hypothesis-boundary controls."""

from fractions import Fraction as F

from .checks import require
from .quadratic import C0, C1, Q, R, Z0, Z1, comb, thue


def run():
    eps = thue(256)
    cumulative, total = [], 0
    for e in eps:
        total += e
        cumulative.append(total)
    for m in range(64):
        require(cumulative[2*m] == m + eps[m] and cumulative[2*m+1] == m+1,
                'cumulative Thue decimation')
        require(eps[2*m] == eps[m] and eps[2*m+1] == 1-eps[m], 'Thue decimation')
    for k in range(128):
        m = k // 2
        if k % 2:
            coeff, power, sign = R**(m+1), 4*comb(m)+3*m, -(-1)**eps[m]
        else:
            coeff = ((1+R)/2 + (1-R)/2*(-1)**eps[m])*R**m
            power, sign = 4*comb(m)+m, (-1)**eps[m]
        require(coeff == R**cumulative[k] and power == comb(k), 'full F decimation coefficient')
        require(sign == (-1)**eps[k], 'D decimation coefficient')
    for depth in range(1, 9):
        exponents = {0}
        for lev in range(depth):
            exponents = {choice*4**lev+2*a for a in exponents for choice in (1, 3)}
        expected = {2**(depth-1)*(2**depth-1+2*j) for j in range(2**depth)}
        require(exponents == expected and len(exponents) == 2**depth, 'exact branching argument set')
    qq, zz = F(8, 9), F(2, 3)
    for n in [1, 2, 4, 8, 16]:
        value = sum(qq**comb(k)*zz**k*(1-zz*qq**k) for k in range(n))
        require(value == 1-qq**comb(n)*zz**n, 'resonant positive-deposit telescoping control')
    require(3**17 < 2**27, 'exact logarithm upper bound for paid margin')
    require(3**13 < 2**21 and 2056*27 < 3290*17, 'constant-calibration strict margins')
    previous = None
    for k in range(12):
        e = cumulative[k]
        position = 8*comb(k)+30*k+e+15
        numerator = (-51*3**(3*k+15)*2**(10*comb(k)+38*k+e)
                     + 7*2**(10*comb(k)+43*k+e+28))
        require(numerator % 5 == 0 and numerator > 0, 'positive integral sparse coefficient')
        deposit = Q**comb(k)*R**e*(C0*Z0**k+C1*Z1**k)
        require(F(numerator//5, 3**position) == deposit, 'full sparse deposit identity')
        if previous is not None:
            require(position-previous == 8*(k-1)+30+eps[k], 'actual growing support gap')
        previous = position
    ff, gg = [F(1, 3)], [F(1, 5)]
    for k in range(1, 49):
        fv = sum(ff[i]*ff[k-1-i] for i in range(k))
        gv = sum(gg[i]*gg[k-1-i] for i in range(k))
        if (k-1) % 2 == 0:
            fv += gg[(k-1)//2]
            gv += ff[(k-1)//2]
        ff.append(fv)
        gg.append(gv)
        require(15**(k+1) % fv.denominator == 0, 'regular nonlinear f denominator')
        require(15**(k+1) % gv.denominator == 0, 'regular nonlinear g denominator')
    for k in range(1, 33):
        coefficient = Q**comb(k)
        require(coefficient == Q**(k-1)*Q**comb(k-1), 'degree-one theta identity')
        require(coefficient.denominator == 3**(8*comb(k)), 'degree-one quadratic denominator')
    # Full nonunit reset endpoint, with every deposited summand retained.
    length = 120
    run = [6+k+eps[k] for k in range(length+2)]
    sums = [0]
    for d in run:
        sums.append(sums[-1]+d)
    clock = [sums[k]+k+run[k]-6 for k in range(length+1)]
    offsets = [0]
    for k in range(length):
        offsets.append(3**run[k]*offsets[-1]+2**clock[k])
        deposit = F(2**clock[k], 3**sums[k+1])
        require(deposit == F(1, 64)*R**6*(2*R**7)**k*R**comb(k)*R**cumulative[k],
                'reset source sign and scale before original conversion')
    require((sums[40], clock[40]) == (1040, 1120), 'complete reset endpoint clock')
    for k in range(1, length):
        require(offsets[k] == sum(3**(sums[k]-sums[j+1])*2**clock[j] for j in range(k)),
                'all reset endpoint summands')
    return {'decimation_coefficients': 128, 'argument_depths': 8,
            'nonlinear_coefficients': 49, 'theta_boundary_coefficients': 32,
            'reset_deposits': 120}
