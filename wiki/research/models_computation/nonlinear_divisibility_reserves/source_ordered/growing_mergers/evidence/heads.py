"""Native odd roots and the source-dependent loop head."""
from arithmetic import require, step, vp, replay


def root(n):
    require(n >= 1 and n % 3, 'n >= 1 and n % 3')
    if n == 1:
        return (1, 0)
    p = vp(n + 1, 3)
    a = 2 ** p * ((n + 1) // 3 ** p) - 1
    if a == 1 or a % 3 == 0:
        p -= 1
        a = 2 ** p * ((n + 1) // 3 ** p) - 1
    require(a > 1 and a % 3, 'a > 1 and a % 3')
    return (a, p)

def head(n):
    require(n > 1 and n % 3, 'n > 1 and n % 3')
    a, p = root(n)
    best = (a, '1' * p, 'odd_root', 0, p)
    if n % 3 == 1:
        d = vp(n - 1, 3)
        u = (n - 1) // 3 ** d
        z = 1 + 4 ** d * u
        if z % 3:
            b, e = root(z)
            word = '1' * e + '10' * d
            replay(b, word, n)
            if b < a:
                best = (b, word, 'growing_head', d, e)
    return best

def merger(n):
    x, fword = (n, '')
    old, new, descent = (None, None, None)
    window = 2 * n.bit_length() ** 2 + (9 if n == 27 else 0)
    for j in range(window + 1):
        if x == 1:
            descent = j
            break
        a, p = root(x)
        if old is None and a < n:
            old = j
        b, word, kind, d, e = head(x)
        if new is None and b < n:
            replay(n, fword, x)
            replay(b, word, x)
            new = {'j': j, 'head': b, 'endpoint': x, 'forward_word': fword, 'incoming_word': word, 'kind': kind, 'D': d, 'p': e}
        if x < n:
            descent = j
            break
        fword += str(x % 2)
        x = step(x)
    return {'n': n, 'height': n.bit_length(), 'window': window, 'old_odd_root_merger': old, 'new_merger': new, 'descent': descent}
