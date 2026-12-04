"""Exact shortcut arithmetic and optimization-immune guards."""
from tools import Checker
checks = Checker(quiet=True)

def require(ok, message):
    if not checks.check(message, bool(ok)):
        raise RuntimeError(message)

def info(word):
    carry = odd = 0
    for j, bit in enumerate(word):
        require(bit in "01", "binary word")
        if bit == "1":
            carry = 3 * carry + 2**j
            odd += 1
    return len(word), odd, carry

def source(word):
    length, odd, carry = info(word)
    residue = -carry * pow(3, -odd, 2**length) % 2**length
    return residue or 2**length

def T(x, sign=1, multiplier=3):
    return (multiplier*x+sign)//2 if x % 2 else x//2

def replay(x, word, sign=1, multiplier=3):
    require(x > 0, "positive source")
    for bit in word:
        require(x % 2 == int(bit), "literal parity")
        x = T(x, sign, multiplier)
    return x
