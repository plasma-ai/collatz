"""Exact finite evidence helpers; domains and limitations are on the owning page."""
from fractions import Fraction
from fractions import Fraction as F
from pathlib import Path
import itertools
import random
import runpy


def need(condition, message):
    if not condition:
        raise ValueError(message)

def T(n, sign=1):
    return (3 * n + sign) // 2 if n % 2 else n // 2

def advance(n, length):
    values, word = ([n], '')
    for _ in range(length):
        word += str(n % 2)
        n = T(n)
        values.append(n)
    return (values, word)

def clearing(q):
    p = q - 1
    numerator, denominator = (1 - 7 * 3 ** p, 3 ** p)
    word = ''
    while denominator > 1:
        bit = numerator % 2
        word += str(bit)
        if bit:
            numerator = (numerator + denominator // 3) // 2
            denominator //= 3
        else:
            numerator //= 2
        need(len(word) < 100000, 'Exact obligation: len(word) < 100000')
    need(word.count('1') == p, "Exact obligation: word.count('1') == p")
    need((abs(numerator) + 1) * 2 ** p < 8 * 3 ** p, 'Exact obligation: (abs(numerator) + 1) * 2 ** p < 8 * 3 ** p')
    return (numerator, word)

def original_witness(r, q):
    M, w = clearing(q)
    d, ell = (3 * q + 2, len(w))
    b2, b3 = (2 ** ell, 3 ** r)
    r2 = pow(3, -d, b2)
    r3 = 9 * pow(2, -d - 3, b3) % b3
    v = r2 + b2 * ((r3 - r2) * pow(b2, -1, b3) % b3)
    Y = 2 ** d * v - 1
    u = (8 * Y - 1) // 3 ** r
    n = 2 ** r * u - 1
    need((8 * Y - 1) % 3 ** r == 0 and u > 0 and u % 2, 'Exact obligation: (8 * Y - 1) % 3 ** r == 0 and u > 0 and u % 2')
    nx, wx = advance(n, r + 3)
    hy, wy = advance((n - 1) // 2, r + 2)
    need(wx == '1' * r + '011' and nx[-1] == 9 * Y - 1 and (hy[-1] == Y), "Exact obligation: wx == '1' * r + '011' and nx[-1] == 9 * Y - 1 and (hy[-1] == Y)")
    x, y, a = (nx[-1], Y, 2)
    xrun, yrun, floor = ('', '', min(nx) >= n)
    for _ in range(d + ell):
        ex, ey = (x % 2, y % 2)
        xrun += str(ex)
        yrun += str(ey)
        a += ex - ey
        x, y = (T(x), T(y))
        floor &= x >= n
    need(yrun == '1' * d + '0' * ell, "Exact obligation: yrun == '1' * d + '0' * ell")
    need(xrun == '011' * q + '01' + w, "Exact obligation: xrun == '011' * q + '01' + w")
    need(x - y == M and a == 0, 'Exact obligation: x - y == M and a == 0')
    need(abs(M) < n, 'Exact obligation: abs(M) < n')
    need((abs(M) + 1) ** 3 < 2 ** (d + 3) <= 3 ** r * u + 9 < (n + 1) ** 3, 'Exact obligation: (abs(M) + 1) ** 3 < 2 ** (d + 3) <= 3 ** r * u + 9 < (n + 1) ** 3')
    return dict(r=r, q=q, n=str(n), n_bits=n.bit_length(), trigger_depth=d, clearing_length=ell, clearing_word=w, signed_difference=M, maximum_input_one_run=max(map(len, xrun.split('0'))), endpoint_lag=a, whole_input_floor=floor, common_future=M == 0, endpoint_x=str(x), endpoint_y=str(y))

def run_checks():
    rows = [original_witness(r,q) for r in (2,3,10)
            for q in (2,3,4,5,8,16,32,64,128,256,512,1000)]
    for q in (3,5,7,15,31,63):
        d=3*q+2
        n=2**(d+5)-5
        _,word=clearing(q)
        nx,wx=advance(n,5+d)
        hy,wy=advance((n-1)//2,4+d)
        need(wx=='11011'+'011'*q+'01','whole original input prefix')
        need(wy=='1001'+'1'*d,'same half-source trigger')
        need(hy[-1]==3**(d+2)-1 and hy[-1]%4==2,'exactly one clearing zero')
        need(len(word)>=q-1>1,'clearing word exceeds available zeros')
        need(min(nx)>=n,'complete displayed forward floor')
    expected={2:(3,-2),3:(4,-3),4:(8,0),8:(12,0),16:(23,10),256:(525,880)}
    for q,(ell,M) in expected.items():
        actual,word=clearing(q)
        need((len(word),actual)==(ell,M),'exact clearing table')
    for q in (4,8):
        row=next(r for r in rows if r['r']==10 and r['q']==q)
        need(row['whole_input_floor'] and row['common_future'],'paid full-floor merger')
    need([T(z,-1) for z in (5,7,10)]==[7,10,5],'signed control cycle')
    need((9-8)*5-5==0,'signed inverse numerator')
    return len(rows)
