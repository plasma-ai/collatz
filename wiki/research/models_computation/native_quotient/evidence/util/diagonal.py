"""Retain source-dependent numerical diagonal guards and actual head clocks."""
from .common import ASSETS, ROOT, need

from fractions import Fraction as F
import json

from .core import step



def T(n):
    return (3*n+1)//2 if n%2 else n//2


def numerical(e, c, t, o, C, Y):
    delta = 3**max(-e,0)-3**max(e,0)
    if delta == 0:
        return c == 0
    return (1<<t)*c-delta*C == delta*3**o*Y


def power_numerical(e, c, t, o, C, A):
    delta = 3**max(-e,0)-3**max(e,0)
    if not delta:
        return c == 0
    candidate = F((1<<t)*c-delta*C, delta*3**o)
    if candidate.denominator != 1 or candidate <= 0:
        return False
    y, a = candidate.numerator, 0
    while y%3 == 0:
        a += 1
        y //= 3
    return y == 1 and a == A


def check_pair(x, z, e, steps, Y=None, C=0, A=None):
    X, Z = x, z
    Y = x if Y is None else Y
    c = 3**max(-e,0)*z-3**max(e,0)*x
    o = 0
    first = None
    previous = None
    for t in range(steps+1):
        need(numerical(e,c,t,o,C,Y) == (x == z), "literal diagonal equivalence")
        if A is not None:
            need(power_numerical(e,c,t,o,C,A) == (x == z), "symbolic power diagonal equivalence")
        if x == z and first is None:
            first = dict(t=t,e=e,c=c,value=x)
            if t:
                xp,zp = previous
                need(zp == 3*xp+1 if xp%2 else xp == 3*zp+1,
                     "every first literal meeting uses a genuine numeric gate")
        need((x%2+c)%2 == z%2, "native bit for general entry")
        need((3**o*Y+C) == (1<<t)*x, "unchanged source coordinate")
        previous = (x,z)
        if x%2:
            C = 3*C+(1<<t)
            o += 1
        e,c = step(e,c,x%2)
        x,z = T(x),T(z)
    return dict(source=X,donor=Z,first=first)


def run():
    for x in range(1,32):
        for z in range(1,32):
            for e in range(-3,4):
                check_pair(x,z,e,40)
    power_rows = []
    for A in range(3,13):
        for d in range(-2,4):
            if A+d < 1:
                continue
            row = check_pair(3**A-10,3**(A+d)-1,d,300,
                             Y=3**A,C=-10,A=A)
            row.update(A=A,d=d)
            if row["first"] is not None and row["first"]["e"]:
                power_rows.append(row)
    five_one = check_pair(5,1,0,8)
    need(five_one["first"] == dict(t=3,e=1,c=-4,value=2), "first repaired positive case")
    # A literal 59/0 witness and its price-preserving even-alias alignment.
    x = 27
    for _ in range(59):
        x = T(x)
    need(x == 23, "physical source clock 59")
    aligned = check_pair(27,23*(1<<59),0,59)
    need(aligned["first"]["t"] == 57 and aligned["first"]["value"] == 92,
         "even alias first meets two steps before the selected witness")
    need(T(T(92)) == 23, "the aligned meeting retains the 59/0 witness")
    need(aligned["first"]["e"] != 0, "formal-only test loses the aligned witness")
    data = dict(five_one=five_one, aligned_27=aligned,
                power_nonformal_examples=power_rows)
    return data
