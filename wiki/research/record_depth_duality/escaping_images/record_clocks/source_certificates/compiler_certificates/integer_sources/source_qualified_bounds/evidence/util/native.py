"""Exact positive native cylinder and maximal binary register constructors."""
from .check_support import need

def register(d, taps):
    state, seen, word = (1, set(), [])
    while state not in seen:
        seen.add(state)
        word.append(state & 1)
        bit = sum((state >> i & 1 for i in taps)) % 2
        state = state >> 1 | bit << d - 1
    need(state == 1 and len(seen) == 2 ** d - 1, 'maximal')
    return word

def original(word):
    p, mod = (0, 1)
    for digit in word:
        p = 9 * p + digit * mod
        mod *= 8
    root = -p * pow(9 ** len(word), -1, mod) % mod
    root = root or mod
    vals = [root]
    for digit in word:
        need((9 * vals[-1] + digit) % 8 == 0, 'guard')
        vals.append((9 * vals[-1] + digit) // 8)
    return vals
