"""Exact checks of guarded arithmetic, finite masks and recurrent labels."""
from itertools import product


def check(ok, message):
    if not ok:
        raise RuntimeError(message)


def T(n):
    return (3 * n + 1) // 2 if n & 1 else n // 2


def value(n):
    return n if n % 8 == 7 and n % 3 else 0


table = {1: 4, 2: 3, 4: 6, 5: 3, 7: 4, 8: 5}
for y in range(1, 200001):
    if y % 3 == 0:
        continue
    j = table[y % 9]
    n, rem = divmod(2**j * y - 1, 3)
    check(rem == 0 and n % 8 == 5 and n % 3, (y, j, n))
    x = n
    for _ in range(j):
        check(x % 8 != 7 and x >= y, (y, j, x))
        x = T(x)
    check(x == y, (y, j, x))
print('G1: selected J=3..6 verified for all nonmultiples of 3 up to 200000')

for j in range(1, 31):
    for z in range(1, 129):
        n = 2 ** (3 * j) * z - 5
        x = n
        for i in range(j):
            expected = [
                9**i * 2 ** (3 * (j-i)) * z - 5,
                3 * 9**i * 2 ** (3 * (j-i)-1) * z - 7,
                9 ** (i+1) * 2 ** (3 * (j-i)-2) * z - 10,
            ]
            for k, a in enumerate(expected):
                check(x == a and x % 8 != 7 and x % 2 == (k < 2), (j,z,i,k,x,a))
                x = T(x)
        check(x == 9**j*z-5, (j,z,x))
        if j % 6 == 0:
            check((n << (j//6)) < x + 5, (j,z,n,x))
print('G2: all three intermediate formulas and the exact bit-gain inequality verified')

for n in range(2, 200001):
    if n % 8 == 7:
        continue
    # f_q R: q=n/2 mod16. q=7 or15 iff n=14 or30 mod32.
    if n % 2 == 0 and (n//2) % 16 in (7, 15):
        continue
    check(value(T(n)) <= value(n), (n,T(n),value(n),value(T(n))))
for ell in range(3, 100, 2):
    n = 2**ell-1
    check(value(n) == n, (ell,n))
print('Staged-growth counterexample: weak on reduced map, exponential on odd-length all-one numerals')

def hit7(n,h):
    for _ in range(h+1):
        if n % 8 == 7:
            return True
        n = T(n)
    return False

for h in range(9):
    mod = 2**(h+3)
    for n in range(1, 2*mod):
        check(hit7(n,h) == hit7(n+mod,h), ('residue',h,n))
        if n % 8 != 7 and hit7(n,h):
            check(hit7(T(n),h), ('forward',h,n))
print('Mask repair: finite-residue description and guarded forward-closure checked for h<=8')

U, W = '10110110', '10110110110'
def affine(s):
    a=gamma=0
    for i,b in enumerate(s):
        if b == '1':
            a+=1
            gamma=3*gamma+2**i
    return a,gamma
check(affine(U)==(5,421) and affine(W)==(7,5069), 'block formulas')
check(affine(U+W)[1]-affine(W+U)[1]==2**9*3**5, 'swap constant')
words = set()
labels = set()
for bs in product((U,W),repeat=4):
    s=''.join(bs)
    for i in range(len(s)-6):
        w=s[i:i+7]
        words.add(w)
        a,g=affine(w)
        n=(-g*pow(3**a,-1,128))%128
        check('111' not in w, ('guard',w))
        labels.add(('fR', (n//2)%16) if n%2==0 else
                   ({1:'fftR',3:'fttR',5:'tftR'}[n%8], (n//8)%16))
check(labels=={('fR',9),('fR',11),('fftR',4),('fftR',7),('fftR',15),('fttR',13),('fttR',15)},labels)
print('Family: exact swap constant and seven recurrent mod16 dynamic labels verified')
