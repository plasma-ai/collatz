"""Exact power-basis arithmetic and portable paths for representative checks."""
from pathlib import Path
import json
import sys
from flint import fmpz_poly

EVIDENCE=Path(__file__).resolve().parents[1]
CORE=Path(__file__).resolve().parents[3]/'evidence/util'
CORE_ASSETS=CORE.parent/'assets'
ASSETS=EVIDENCE/'assets'
OUTPUT=EVIDENCE/'output'
OUTPUT.mkdir(exist_ok=True)
sys.path.insert(0,str(CORE))
from jet_replay import field, multiply_gamma, precision
from support import require, controls, floor_log2, unit_word


def read(path):return json.loads(path.read_text())


def shift(values,e,p=2):
    n=len(values);out=[0]*n
    for i,x in enumerate(values):
        a,j=divmod(i+e,n)
        if a>=0:out[j]=x*p**a
        else:
            require(x%p**(-a)==0,'exact uniformizer division')
            out[j]=x//p**(-a)
    return out


def gamma(data,q):
    return multiply_gamma(q,data['shift'],data['factor'],data['constant'],data['p'])


def norm(values,p=2):
    n=len(values)
    return abs(int(fmpz_poly([-p]+[0]*(n-1)+[1]).resultant(fmpz_poly(values))))


def val(value,p=2):
    if not value:return 10**12
    value=abs(value)
    if p==2:return (value&-value).bit_length()-1
    e=0
    while value%p==0:e+=1;value//=p
    return e
