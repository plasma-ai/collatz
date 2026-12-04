"""Explicit product (pass-through) corrections for the unit-gap stair, fully priced.

For c_s=t^floor(s^2/4) write Q_(2k)=a_(2k) t^(-k^2), Q_(2k+1)=a_(2k+1) t^(-k^2-k),
A(Y)=sum a_j Y^j=E(Y^2)+Y B(Y^2), tau A(Y)=sum a_j t^(-floor(j/2)) Y^j.  Then
    sum_j Q_j c_(2i-j)   = c_(2i)   A(t^-i),
    sum_j Q_j c_(2i+1-j) = c_(2i+1) (tau A)(t^-i),
and tau(E(Y^2) G)=E(Y^2/t) tau G.  Modes:
  even    A=prod_(s in window)(1-t^s Y^2)                         degree 2r
  lin_even A=prod_(even s)(1-t^(s/2) Y) * prod_(odd s)(1-t^s Y^2)   degree ~3r/2
  lin_odd  A=prod_(even s)(1-t^s Y^2) * tau^-1 prod_(odd s)(1-t^((s-1)/2) Y)
Every Q is priced by pade_checks.case on an actual one-source stair prefix.
"""
from fractions import Fraction as F
from pathlib import Path
import contextlib, io, json, math, sys
HERE = Path(__file__).resolve().parent
from support import OUTPUT, FIXTURES, need
sys.path.insert(0, str(HERE))
import word_forms


def mul(A, Bp):
    out = [F(0)]*(len(A)+len(Bp)-1)
    for i, a in enumerate(A):
        if a:
            for j, b in enumerate(Bp):
                out[i+j] += a*b
    return out


def explicit_A(m, r, mode, t):
    win = range(m, m+r)
    ev = [s for s in win if s % 2 == 0]
    od = [s for s in win if s % 2 == 1]
    A = [F(1)]
    if mode == "even":
        for s in win:
            A = mul(A, [F(1), F(0), -t**s])
    elif mode == "lin_even":
        for s in ev:
            A = mul(A, [F(1), -t**(s//2)])
        for s in od:
            A = mul(A, [F(1), F(0), -t**s])
    elif mode == "lin_odd":
        G = [F(1)]
        for s in od:
            G = mul(G, [F(1), -t**((s-1)//2)])
        G = [g*t**(j//2) for j, g in enumerate(G)]  # tau^-1
        for s in ev:
            A = mul(A, [F(1), F(0), -t**s])
        A = mul(A, G)
    else:
        raise ValueError(mode)
    return A


def explicit_Q(m, r, mode, q=3):
    t = F(2, q)
    A = explicit_A(m, r, mode, t)
    return [a*t**(-((j//2)**2 + (j//2)*(j % 2))) for j, a in enumerate(A)]
