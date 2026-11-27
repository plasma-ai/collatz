"""Exact arithmetic for the guarded index map. Words act left to right."""
from paths import OUT, ASSETS
from fractions import Fraction as F
AB = {'o': (1, 1), 'u': (1, 2), 'p': (0, 2)}

def step(x):
    if x % 2:
        return ((3 * x + 1) // 2, 'o')
    if x % 4 == 0:
        return (3 * x // 4, 'u')
    return ((x - 2) // 4, 'p')

def inverse(y, word):
    for ch in word:
        if ch == 'P':
            z = 4 * y + 2
        elif ch == 'U':
            if y % 3:
                return None
            z = 4 * y // 3
        else:
            if y % 3 != 2:
                return None
            z = (2 * y - 1) // 3
        if not step(z)[0] == y:
            raise RuntimeError('step(z)[0] == y')
        y = z
    return y

def counts(word):
    return tuple((sum((AB[c][i] for c in word)) for i in (0, 1)))

def affine(word):
    a, b = counts(word)
    z = F(0)
    for ch in word:
        if ch == 'o':
            z = 3 * z / 2
        elif ch == 'u':
            z = (3 * z + 1) / 4
        else:
            z = (z + 1) / 4
    return (F(3 ** a, 2 ** b), z)

def address(x):
    z = x + 3
    if not z > 0:
        raise RuntimeError('z > 0')
    l = (z & -z).bit_length() - 1
    z >>= l
    k = 0
    while z % 3 == 0:
        z //= 3
        k += 1
    return (z, l, k)

def trajectory(n, cap=100000):
    x = n
    word = ''
    seen = set()
    while x and len(word) < cap:
        if x in seen:
            return (word, x, 'cycle')
        seen.add(x)
        x, ch = step(x)
        word += ch
    return (word, x, 'zero' if x == 0 else 'cap')
