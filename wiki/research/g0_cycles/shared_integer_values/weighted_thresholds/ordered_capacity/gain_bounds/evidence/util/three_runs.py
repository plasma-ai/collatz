"""Exact finite box for the open three-ascent positive-residue estimate."""

from fractions import Fraction as Q
from .common import need, numerator, path


def least_source(a,b,c,e,f):
    modulus = 1 << (b+c+e+f)
    constant = 3**(b+1)*((1 << (e-1))-1)+((1 << (f-1))-1)*(1 << (b+e))
    v = -constant*pow(3**(a+b+2),-1,modulus) % modulus
    need(v % 2 == 1, 'odd least cofactor')
    return (v << (a+1))-1


def check_box():
    powers = [3**j for j in range(195)]
    maximum, maximum_cost = (0,1), (0,1)
    witness = cost_witness = None
    count = 0
    for e in range(2,7):
        for f in range(2,7):
            for a in range(1,65):
                for b in range(1,65):
                    modulus = 1 << (b+64+e+f)
                    constant = powers[b+1]*((1 << (e-1))-1)
                    constant += ((1 << (f-1))-1)*(1 << (b+e))
                    full = -constant*pow(powers[a+b+2],-1,modulus) % modulus
                    for c in range(1,65):
                        v = full % (1 << (b+c+e+f))
                        n = (v << (a+1))-1
                        length = a+b+c
                        num, den = powers[length+2], (1 << (length+e+f))*n*n
                        need(num <= 6*den, 'three-run gain in finite box')
                        if num*maximum[1] > maximum[0]*den:
                            maximum, witness = (num,den), (a,b,c,e,f,n)
                        delta = b+c-2*a
                        if delta > 0:
                            cn, cd = powers[delta], (1 << delta)*v*v
                            need(cn <= cd, 'open residue bound in finite box')
                            if cn*maximum_cost[1] > maximum_cost[0]*cd:
                                maximum_cost, cost_witness = (cn,cd), (a,b,c,e,f,v,n)
                        count += 1
    need(count == 6553600, 'exact finite box coverage')
    need(Q(*maximum) == Q(19683,11214848) and witness == (3,1,5,2,2,111),
         'finite gain maximum and witness')
    need(Q(*maximum_cost) == Q(27,4232) and cost_witness == (1,2,3,2,2,23,91),
         'finite residue-cost maximum and witness')
    samples = [(a,b,c,e,f) for a in (1,2,7,31,64) for b in (1,11,64)
               for c in (1,9,64) for e,f in ((2,2),(2,6),(6,2),(6,6),(3,5))]
    need(len(samples) == 225, 'exact literal sample coverage')
    for a,b,c,e,f in samples+[witness[:5]]:
        n = least_source(a,b,c,e,f)
        word = [1]*a+[e]+[1]*b+[f]+[1]*c
        _values, gain, peak = path(n,word)
        total = sum(word)
        residue = ((1 << total)-numerator(word))*pow(3**len(word),-1,1 << (total+1)) % (1 << (total+1))
        need(residue == n, 'independent unshifted source class')
        need(gain == Q(3**len(word),1 << total) and peak <= 6*n*n,
             'literal path gain first test')
