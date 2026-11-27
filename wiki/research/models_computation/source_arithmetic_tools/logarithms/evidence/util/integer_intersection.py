"""Exact finite native cylinders and the residual first-exit valuation."""
import bisect
import json
from fractions import Fraction as F
from pathlib import Path
from checks import require

def subsets(coefficients, modulus):
    result=[0]
    for c in coefficients:result += [(a+c) % modulus for a in result]
    return result


def cylinder(level):
    q,p,R=128,243,115
    modulus=R*q**level
    base=q**level*(106*pow(q**level,-1,R) % R)
    coeff=[(-R*q**k*pow(p,-k-1,modulus)) % modulus for k in range(level)]
    half=level//2
    left=subsets(coeff[:half],modulus)
    right=sorted(subsets(coeff[half:],modulus))
    X=64**level
    least=modulus
    count=0
    for a in left:
        target=(-base-a) % modulus
        idx=bisect.bisect_left(right,target)
        b=right[idx] if idx<len(right) else right[0]
        least=min(least,(base+a+b) % modulus)
        upper=target+X
        if upper<modulus:
            count+=bisect.bisect_right(right,upper)-bisect.bisect_left(right,target)
        else:
            count+=len(right)-bisect.bisect_left(right,target)+bisect.bisect_right(right,upper-modulus)
    y=least;digits=[]
    for _ in range(level):
        residue=y % q
        if residue not in (0,q-1):raise RuntimeError('minimum left cylinder')
        e=int(residue==q-1);digits.append(e);y=(p*y+R*e)//q
    if least %R!=106 or least<=0:raise RuntimeError('minimum left original class')
    return {'level':level,'minimum':least,'minimum_bits':least.bit_length(),
            'count_up_to_64_power':count,'digits':digits,'endpoint':y}


def v2(value):
    require(value != 0, 'only nonzero exit numerators are valued')
    return (abs(value) & -abs(value)).bit_length()-1


def main():
    samples = 0
    for t0 in range(1, 20001):
        y = 115*t0-9
        length = 0
        while y % 128 in (0, 127):
            bit = int(y % 128 == 127)
            y = (243*y+115*bit)//128
            length += 1
            require(length <= 100, 'finite exit-check domain terminates')
        tail = max(v2(y), v2(y+1))
        require(1 <= tail <= 6, 'residual exit precision is one through six')
        actual = max(v2(x.numerator)-v2(x.denominator) for x in (F(y), F(y)+F(115,243)))
        require(actual == tail, 'two explicit tails attain the exact exit distance')
        samples += 1
    x = F(1,371)
    require(243*x-128*(-x) == 1 and abs(x) <= F(1,243), 'alternating formal error recurrence and arc')
    source = -F(115,243)*F(128,243)/(1-F(128,243)**2)
    require(source == -F(128,371) and source.denominator > 1, 'formal errors fail the ordinary integer source')
    saved = json.loads((Path(__file__).resolve().parents[1]/'assets/cylinder_minima.json').read_text())
    require([row['level'] for row in saved] == [4,8,12,16,20,24,28,30,32,36], 'entire finite cylinder domain')
    rows = []
    for expected in saved:
        actual = cylinder(expected['level'])
        require(actual == expected, 'complete exact cylinder minimum and count recomputed')
        require(actual['count_up_to_64_power'] == 0, 'finite short-interval count is zero')
        rows.append(actual)
    return {'originals':samples, 'alternating_source':str(source), 'cylinders':rows}
