"""Certify log inequalities without constructing enormous integer powers."""
from fractions import Fraction as F
from pathlib import Path
from functools import lru_cache
import json
ROOT=Path(__file__).resolve().parents[1]/"assets"
A,B=3**40,2**63

from common import need as require

def log_unit(x, terms=72):
    z=(x-1)/(x+1)
    require(0<=z<=F(1,3),'unit range')
    s=F(0); v=z
    for k in range(terms):
        s+=2*v/(2*k+1); v*=z*z
    err=2*v/((2*terms+1)*(1-z*z))
    return s,s+err
L2=log_unit(F(2))
@lru_cache(None)
def log_interval(x):
    x=F(x)
    require(x>0,'positive log')
    if x<1:
        lo,hi=log_interval(1/x)
        return -hi,-lo
    e=x.numerator.bit_length()-x.denominator.bit_length()
    if x<2**e: e-=1
    m=x/F(2**e)
    lo,hi=log_unit(m)
    return lo+e*L2[0],hi+e*L2[1]

def difference(terms):
    lo=F(0);hi=F(0)
    for k,x in terms:
        l,h=log_interval(F(x))
        lo+=k*(l if k>=0 else h)
        hi+=k*(h if k>=0 else l)
    return lo,hi

def check(w,s,T,p,H):
    # log pigeonhole surplus and log arithmetic surplus above source 2^H.
    coll=difference([(s,T+1),(-w,s*T+1)])
    gain=difference([(63*w-H,2),(1,1-F(B,A)**p),(-1,T),
                     (-p*(s-1),F(A,B)),(-1,7*(A-B))])
    return {'w':w,'s':s,'T':T,'p':p,'source_bits':H,
            'dominance':(T+1)*B**p<A**p,
            'collision_lower':float(coll[0]),'collision_upper':float(coll[1]),
            'collision_certified':coll[0]>0,'collision_refuted':coll[1]<=0,
            'gain_lower_bits':float(gain[0]/L2[1]),'gain_upper_bits':float(gain[1]/L2[0]),
            'gain_certified':gain[0]>0}

parameters=json.loads((ROOT/'selector_parameters.json').read_text())
require(len(parameters)==7,'seven exact selector tuples')
require(parameters[0]=={'w':2**55,'s':1392829514098321040,'T':2,'p':4,'source_bits':49000000000000000},'stated large tuple')
require([r['source_bits'] for r in parameters[1:]]==[100,1000,10000,100000,1000000,10000000],'finite table domains')
for row in parameters:
    result=check(row['w'],row['s'],row['T'],row['p'],row['source_bits'])
    require(all(result[k] for k in ('dominance','collision_certified','gain_certified')),'rational interval selector certificate')
print('Seven rational-interval finite selectors passed.')
