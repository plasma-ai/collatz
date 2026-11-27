"""Telescoped Smith class of the two-run A^k B^l seed returns .
A(Y)=(aY+c)/d, B(Y)=(bY+c')/d'.  For the fixed point of B^l A^k:
  Delta_Y = d^k d'^l - a^k b^l,  Num = b^l c (d^k-a^k)/(d-a) + d^k c' (d'^l-b^l)/(d'-b),
  Num (d-a)(d'-b) == b^l (d^k-a^k) kappa  (mod Delta_Y),  kappa = c(d'-b) - c'(d-a)."""
from fractions import Fraction as F
from tools import Checker
checker = Checker(quiet=True)

def need(condition, label):
    if not checker.check(label, bool(condition)):
        raise ValueError(label)

def main():
    a, c, d = (3 ** 12, 607537, 2 ** 17)
    b, cp, dp = (3 ** 10, 70025, 2 ** 16)
    kappa = c * (dp - b) - cp * (d - a)
    print('kappa =', kappa, '; d-a =', d - a, '; dp-b =', dp - b)
    cnt = excl = 0
    for k in range(1, 6):
        for l in range(1, 120):
            if (k + l) % 2 == 0:
                continue
            DY = d ** k * dp ** l - a ** k * b ** l
            if DY <= 0:
                continue
            Num = b ** l * c * (d ** k - a ** k) // (d - a) + d ** k * cp * (dp ** l - b ** l) // (dp - b)
            Y = F(Num, DY)
            Z = Y
            for _ in range(k):
                Z = (a * Z + c) / F(d)
            for _ in range(l):
                Z = (b * Z + cp) / F(dp)
            need(Z == Y, 'Z == Y')
            need((Num * (d - a) * (dp - b) - b ** l * (d ** k - a ** k) * kappa) % DY == 0, '(Num * (d - a) * (dp - b) - b ** l * (d ** k - a ** k) * kappa) % DY == 0')
            cnt += 1
            small = abs((d ** k - a ** k) * kappa) < DY
            if small:
                excl += 1
            need(Y.denominator > 1, 'Y.denominator > 1')
            if not small:
                print('   bound not yet active at (k,l)=', (k, l), '; Y nonintegral directly')
    print('checked', cnt, 'contracting odd (k,l), k<=5, l<120; telescoped bound |(d^k-a^k) kappa| < Delta_Y excludes', excl)
    need(cnt == 198 and excl == 198, 'complete contracting odd two-run sample')
    return checker.finish()
