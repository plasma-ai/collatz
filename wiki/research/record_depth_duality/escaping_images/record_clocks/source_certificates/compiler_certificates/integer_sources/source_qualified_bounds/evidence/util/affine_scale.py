"""Complete bounded first test of the affine three-shift source cut."""
from .check_support import need, output_path
from fractions import Fraction as F
from .carry_intervals import orbit

def main():
    X = 2 ** 16
    count = 0
    witnesses = {}
    for A in range(1, X):
        a, eta = orbit(A)
        for j in range(1, (len(a) - 1) // 2 + 1):
            y = A + a[j] + a[2 * j] + 1
            G = y
            s = 0
            while G > A:
                if G <= X:
                    count += 1
                    x = F(9, 8) ** j
                    need(x < 3 * G, 'x < 3 * G')
                    need(F(9, 8) ** s < 1 + x + x * x, 'F(9, 8) ** s < 1 + x + x * x')
                    need(F(9, 8) ** s < 1 + 3 * G + 9 * G * G, 'F(9, 8) ** s < 1 + 3 * G + 9 * G * G')
                    if s <= 2 * j:
                        D = G - a[2 * j - s]
                        need(D >= 2, 'D >= 2')
                    else:
                        g, e = orbit(G)
                        D = g[s - 2 * j] - A
                        need(D >= 2, 'D >= 2')
                    witnesses.setdefault(s <= 2 * j, (A, G, j, s))
                pred = [(8 * G - e) // 9 for e in (0, 1) if (8 * G - e) % 9 == 0 and 8 * G - e > 0]
                if not pred:
                    break
                need(len(pred) == 1, 'len(pred) == 1')
                G = pred[0]
                s += 1
    need(count > 0, 'count > 0')
    need(count == 1708, 'complete affine scale count')
