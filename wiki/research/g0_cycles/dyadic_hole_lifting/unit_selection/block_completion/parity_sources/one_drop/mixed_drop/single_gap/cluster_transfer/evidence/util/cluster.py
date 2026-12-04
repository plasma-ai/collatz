"""Test the local two-cluster margin and its transfer to the actual gap slope."""
from itertools import combinations
from collections import Counter
from math import gcd
from pathlib import Path
import json
import sys
import gmpy2 as g
from gmpy2 import mpz
import source as sgr

HERE=Path(__file__).resolve().parent


def cluster(src,T,labs):
    f,l=min(labs),max(labs)
    Phi=sgr.esum(src,f,l) if f!=l else 0
    M=sum(c*mpz(3)**(m-f)*(mpz(1)<<(Phi-(sgr.esum(src,f,m) if m!=f else 0)))
          for m,c in T.items() if m in labs)
    return M,l-f,Phi
