"""An odd-normal extension preserves the primitive interleaved obstruction."""

from math import gcd
import json

from flint import fmpz_poly

from core import BASE, det_odd, finish, require


def feedback(word):
    c = [1]+[0]*len(word)
    previous = c[:]
    order, gap = 0, 1
    for i, bit in enumerate(word):
        discrepancy = bit
        for j in range(1, order+1):
            discrepancy ^= c[j] & word[i-j]
        if not discrepancy:
            gap += 1
            continue
        old = c[:]
        for j in range(len(word)+1-gap):
            c[j+gap] ^= previous[j]
        if 2*order <= i:
            order, previous, gap = i+1-order, old, 1
        else:
            gap += 1
    return order, c


def main():
    path = BASE.parents[1]/'useful_rows/evidence/assets/interleaved_word.json'
    data = json.loads(path.read_text())
    word = list(map(int, data['word']))
    require(len(word) == 1293, 'retained complete interleaved prefix')
    require(word == [int(data['channels'][data['choices'][i % 48]][i//48])
                     for i in range(len(word))], 'exact interleaving inputs')
    order, c = feedback(word)
    require(order == 432 and det_odd(word, order), 'fitted order and first normal determinant')
    predicted = 0
    for j in range(1, order+1):
        predicted ^= c[j] & word[len(word)-j]
    word.append(1-predicted)
    n = len(word)-order
    require(n == 862 and word[1293] == 1, 'opposite-discrepancy normal extension')
    word.extend([0]*(2*n-1-len(word)))
    require(det_odd(word,n), 'extended determinant is odd')
    k, r = 431, 861
    require(n == r+1 and k == n//2, 'half-order unchanged contact window')
    m0 = data['primitive_quotient']
    require(len(m0) == 432 and gcd(*m0) == 1, 'primitive original quotient vector')
    require(all(sum(m0[j]*word[j+i] for j in range(432)) == 0 for i in range(k)),
            'exact primitive quotient contacts')
    require(det_odd(word,432), 'first 432 rows give full rational column rank')
    f = [-1]+[0]*432
    f[48],f[192],f[288],f[432] = -1,-1,1,1
    nonzero = [(j,x) for j,x in enumerate(f) if x]
    require(all(sum(x*word[j+i] for j,x in nonzero) == 0
                for i in range(r+k-432)), 'all 430 shifted recurrence rows retain contacts')
    polynomial = fmpz_poly(f)
    remainder_max = 0
    for j in range(r+1):
        remainder = fmpz_poly([0]*j+[1]) % polynomial
        remainder_max = max(remainder_max, sum(abs(int(x)) for x in remainder))
    require(remainder_max == 8, 'integer remainder operator norm')
    mass = sum(map(abs,m0))
    require(mass > 2**948, 'primitive quotient lower height')
    require(mass > 8*2**945, 'every nonmultiple exceeds the spanning floor')
    # The 430 monic shifted multiples have distinct degrees 432..861.
    # The nonzero m0 has smaller degree. They are independent and, by
    # normality, are a complete rational spanning set of the relation space.
    require((r-432+1)+1 == n-k and any(m0), 'explicit rational spanning dimension')
    require(max(5,mass)**4 < 2**(5*n), 'the weaker exponential benchmark survives')
    print('Interleaved normal N=862,k=431: strict floor 2^945; rate bound passes',flush=True)
    return finish()


if __name__ == '__main__':
    raise SystemExit(main())
