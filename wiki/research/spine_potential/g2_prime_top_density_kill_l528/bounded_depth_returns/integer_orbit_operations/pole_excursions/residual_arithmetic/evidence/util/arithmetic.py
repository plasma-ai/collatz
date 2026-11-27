"""Integer and rational arithmetic shared by the residual evidence."""
from fractions import Fraction as F
from pathlib import Path
from tools import Checker

HERE = Path(__file__).resolve().parents[1]
OUT = HERE / 'output'
CHECKER = Checker(quiet=True)

def need(ok, label):
    if not CHECKER.check(label, bool(ok)):
        raise RuntimeError(label)

def data(word):
    c = 0
    for i, bit in enumerate(word):
        need(bit in '01', 'binary word')
        if bit == '1':
            c = 3*c + 2**i
    return len(word), word.count('1'), c

def residue(word):
    length, odd, c = data(word)
    return -c*pow(3**odd, -1, 2**length) % 2**length

def step(x):
    return (3*x+1)//2 if x % 2 else x//2

def val(n, p):
    need(n != 0, 'finite valuation')
    n = abs(n)
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v

def p3(j):
    return F(3**j) if j >= 0 else F(1, 3**(-j))

def full_trace(n):
    xs, odd = [n], [0]
    while xs[-1] != 1:
        need(len(xs) < 200000, 'finite fixture trajectory ceiling')
        odd.append(odd[-1]+xs[-1]%2)
        xs.append(step(xs[-1]))
    ds = [0]*len(xs)
    ds[-1] = 3
    for i in range(len(xs)-2, -1, -1):
        ds[i] = max(3*val(xs[i]+1,2), ds[i+1]-2)
    return xs, odd, ds

def min_product(word):
    odd = 0
    value = F(1)
    for i, bit in enumerate(word, 1):
        odd += int(bit)
        value = min(value, F(3**odd, 2**i))
    return value

B = '111111111111010010101001001110111000'
U = '11110111000'
EI = '1100011111010101111111111011010101000101001110110001001010011110011000'
GAMMA = F(9,206)*F(3**23,2**36)

def A(x):
    need((x+17)%206 == 0, 'original A division')
    return -17+9*((x+17)//206)
