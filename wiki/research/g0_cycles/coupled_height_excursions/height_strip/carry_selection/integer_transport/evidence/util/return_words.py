"""Exact paired words and signed recurrences for the return-envelope checks."""
import json
from pathlib import Path
from fractions import Fraction as F
from .model import rho, profile

DATA = json.loads((Path(__file__).resolve().parents[1] / 'assets/return_envelopes.json').read_text())
def pair(name):
    return tuple(tuple(w) for w in DATA[name])
PRE, EXP, MID, SUF, BPAIR, NEUTRAL = (pair(n) for n in ('PRE','EXP','MID','SUF','BPAIR','NEUTRAL'))
LOOPS = {k: tuple(tuple(w) for w in v) for k,v in DATA['LOOPS'].items()}
PREFIXES = [tuple(tuple(w) for w in p) for p in DATA['prefixes']]
A0, B0, C0 = 213629996032, -1219657095, 14693280768
R, Q = 5106041, 588665
K0, K1, K2, K3 = 268583465849810265, 1853475047260291072, -160232976986997969, 18472931454731985
UNIT = 44079842304

def signed_check(e, v, need):
    need(len(e) == len(v) and all(x > 0 for x in e+v), 'positive paired half words')
    h, U, crossings = 3, 1, 0
    for x,y in zip(e,v):
        h1 = h+y-x
        alpha = x-max(-h1,0)+max(-h,0)
        need(alpha >= 1, 'positive signed exponent')
        num = 3*U+2**max(-h,0)-2**max(h,0)
        need(num % 2**alpha == 0, 'integer signed edge')
        U1 = num//2**alpha
        need((U1 % 2 == 1) == (h1 != 0), 'signed phase parity')
        crossings += U*U1 < 0
        h,U = h1,U1
    need((h,U) == (-3,-1) and crossings == 1, 'antiperiodic one-crossing seam')

def paircheck(words, need, first=False):
    need(len(words[0]) == len(words[1]), 'paired loop lengths')
    h,u = 3,-5
    for i,(e,v) in enumerate(zip(*words)):
        hn = h+v-e
        alpha = e-max(-hn,0)+max(-h,0)
        need(alpha > 0, 'positive loop exponent')
        num = 3*u+2**max(-h,0)-2**max(h,0)
        need(num % 2**alpha == 0, 'integer loop edge')
        u,h = num//2**alpha,hn
        need(u < 0 and (u % 2 == 1) == (h != 0), 'negative loop and exact phase parity')
        if first and i+1 < len(words[0]):
            need((h,u) != (3,-5), 'no earlier return to the base state')
    need((h,u) == (3,-5), 'same signed loop endpoint')
