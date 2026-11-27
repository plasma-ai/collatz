"""Exact finite checks; see the owning evidence page for scope."""

def need(condition, message):
    if not condition:
        raise ValueError(message)

from fractions import Fraction as F

def step(n, b):
    return (b * n + 1) / 2 if n.numerator % 2 else n / 2

def case(n, t, b):
    h = (n - 1) // 2
    X, Y = (F(n), F(h))
    sx, sy = (0, 0)
    for _ in range(t + 1):
        sx += X.numerator % 2
        X = step(X, b)
    for _ in range(t):
        sy += Y.numerator % 2
        Y = step(Y, b)
    a = sx - sy
    c = Y - X / b ** a
    need(0 < c < 1 and a > 0, 'exact obligation: 0 < c < 1 and a > 0')
    z, w = (c, '')
    d = 0
    den = c.denominator
    while den > 1:
        need(den % b == 0, 'exact obligation: den % b == 0')
        den //= b
        d += 1
    while z.denominator > 1:
        w += str(z.numerator % 2)
        z = step(z, b)
        need(len(w) < 100 * a + 100, 'exact obligation: len(w) < 100 * a + 100')
    need(w.count('1') == d <= a, "exact obligation: w.count('1') == d <= a")
    return dict(n=n, h=h, t=t, multiplier=b, X=int(X), Y=int(Y), a=a, c=str(c), conductor=d, clearing_word=w, M=int(z), crude_bound_over_original_plus_one=str(F(b, 2) ** a * (c + 1) / (n + 1)))
rows = [case(27, 45, 3), case(5, 9, 5)]
need(rows[0]['c'] == '529133/531441', "exact obligation: rows[0]['c'] == '529133/531441'")
need(rows[0]['M'] < 27, "exact obligation: rows[0]['M'] < 27")
need(rows[1]['c'] == '17/25' and rows[1]['clearing_word'] == '11', "exact obligation: rows[1]['c'] == '17/25' and rows[1]['clearing_word'] == '11'")
need(rows[1]['M'] == 6 > 5, "exact obligation: rows[1]['M'] == 6 > 5")

z = F(3**42+1, 2*3**42)
odd_steps = 0
while z.denominator > 1:
    odd_steps += z.numerator % 2
    z = step(z, 3)
need(odd_steps == 42 and z == 412, 'M_a<=a is false at a=42')
