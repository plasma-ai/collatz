"""Original price and the entire native affine expenditure."""

from fractions import Fraction as F

from util.common import full_guard, need, original, step


def reverse_budget(root, word, A, a=3, b=1):
    x, lam = root, A
    R0 = F((a-2)*x+b)/lam
    R, toll = R0, F(0)
    for bit in reversed(word):
        if bit == '1':
            need((2*x-b) % a == 0, 'budget retains odd conductor')
            y, new_lam = (2*x-b)//a, F(2, a)*lam
            need(y > 0 and y % 2 == 1, 'positive native odd predecessor')
            new_R = F((a-2)*y+b)/new_lam
            need(new_R == R, 'odd inverse preserves normalized source')
        else:
            y, new_lam = 2*x, 2*lam
            new_R = F((a-2)*y+b)/new_lam
            need(new_R == R-F(b, 2)/lam, 'even inverse exact expenditure')
            toll += F(b, 2)/lam
        need(step(y, a, b) == x, 'native inverse budget replay')
        x, lam, R = y, new_lam, new_R
    need(R == R0-toll, 'full affine expenditure telescopes')
    return x, lam, R, toll


def examine(n, t, u, word, a=3, b=1):
    price = full_guard(n, t, u, word, a, b)
    root, orig, A = original(n, t, a, b)
    canon, canon_price, canon_R, canon_toll = reverse_budget(root, orig, A, a, b)
    Y, U = (a-2)*n+b, (a-2)*u+b
    need((canon, canon_price, canon_R) == (n, 1, Y), 'complete original budget')
    got, lam, R, toll = reverse_budget(root, word, A, a, b)
    R0 = F((a-2)*root+b)/A
    need((got, lam, lam*R) == (u, price, U), 'source recovery at original price')
    slack = toll-(R0-F(Y)/lam)
    need((slack > 0) == (u < n), 'exact original descent equivalence')
    sufficient = lam < 1 and toll >= canon_toll and Y > 0
    if sufficient:
        need(u < n, 'equal-expenditure sufficient criterion')
    return dict(price=lam, R=R, toll=toll, surplus=toll-canon_toll,
                slack=slack, sufficient=sufficient, descent=u < n)


def checks(witnesses):
    rows = []
    count = 0
    for record in witnesses:
        n, t, u, word = (record[k] for k in ('n', 't', 'u', 'word'))
        base = examine(n, t, u, word)
        rows.append(base)
        x, _, _ = original(n, t)
        for k in range(1, 33):
            word += str(x % 2)
            x = step(x)
            ext = examine(n, t+k, u, word)
            for key in ('price', 'R', 'surplus', 'slack'):
                need(base[key] == ext[key], 'common suffix preserves original budget')
            count += 1
    need(count == 224, 'all seven witnesses and 32 suffix extensions')
    need(rows[1]['descent'] and not rows[1]['sufficient'],
         '871 to 531 defeats necessity of equal expenditure')
    bad = examine(108, 28, 111, '1')
    need(bad['price'] < 1 and not bad['descent'], 'price alone is not numerical descent')
    signed = examine(5, 0, 5, '110', 3, -1)
    need((signed['price'], signed['toll'], signed['slack']) == (F(8, 9), F(-1, 2), 0),
         'signed cycle keeps its negative native toll')
    quinary = examine(13, 0, 13, '1110000', 5, 1)
    need((quinary['price'], quinary['toll'], quinary['slack']) == (F(128, 125), F(15, 16), 0),
         'quinary native coordinate keeps the cycle')
    print('AFFINE_BUDGET seven guarded heads; 224 suffix extensions; native cycles')
