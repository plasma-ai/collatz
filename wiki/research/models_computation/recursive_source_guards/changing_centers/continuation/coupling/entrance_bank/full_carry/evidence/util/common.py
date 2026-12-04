"""Shared exact constants and optimization-safe author checks."""
from tools import Checker

CHECKER=Checker(quiet=True)
A0,DA=121033243190,125524238436
N0,DN=181549864782,188286357654
FIXED=326211293769454532
D=3**23

def need(name,condition):
    if not CHECKER.check(name,bool(condition)):
        raise ValueError(name)

def v3(z):
    need('nonzero valuation input',z!=0)
    r=0
    while z%3==0:
        z//=3
        r+=1
    return r
