def need(c,m):
    if not c:
        raise ValueError(m)

from fractions import Fraction as F
conjugation_checks = 0
for a in (F(1, 8), F(3, 4), F(9, 16)):
    for b in (F(0), F(1, 8), F(7, 16)):
        for lam in (F(3, 2), F(9, 8), F(27, 16)):
            for c in (F(1), F(5), F(31, 11)):
                cp = (b + c) / a
                for x in (1, 27, 23547):
                    need(a * (lam * x + (lam - 1) * cp) + b == lam * (a * x + b) + (lam - 1) * c, 'exact obligation: a * (lam * x + (lam - 1) * cp) + b == lam * (a * x + b) + (lam - 1) * c')
                    conjugation_checks += 1
need(9 * F(1) + 8 * F(-9, 8) == 0, 'exact obligation: 9 * F(1) + 8 * F(-9, 8) == 0')
need(all((z > 0 for z in (F(2), F(3), F(15, 8)))), 'exact obligation: all((z > 0 for z in (F(2), F(3), F(15, 8))))')
