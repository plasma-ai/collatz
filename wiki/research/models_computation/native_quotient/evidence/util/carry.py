"""Finite instances of the unbounded zero-defect carry construction."""
from .common import ASSETS, ROOT, need

from fractions import Fraction as F
import json

from .core import step



def run():
    rows = []
    for d in range(1, 65):
        z = 3**(d+2)-1
        e, c = d, 10*3**d-1
        t, evens = 0, 0
        while evens < d:
            need(t < 100000, "finite instance exceeded its check allowance")
            need((1+c)%2 == z%2, "native companion of the fixed source -1")
            evens += (z%2 == 0)
            z = (3*z+1)//2 if z%2 else z//2
            e,c = step(e,c,1)
            t += 1
            need(e == d-evens, "defect counts only companion even steps")
        need(e == 0 and c == z+1, "zero-defect native carry")
        need(t >= d and F(c) >= 9*F(3,2)**t >= 9*F(3,2)**d,
             "unbounded lower bound")
        rows.append(dict(d=d,t=t,c=c,c_bits=c.bit_length()))
    data = dict(rows=rows)
    return data
