"""Exact local audits and a first test of signed return-center carries.

These are author checks. No finite test supplies AF or a divergent source.
The owning entry point runs all checks; generated output is not an input.
"""
from fractions import Fraction as F
from math import gcd, log2
import json
from pathlib import Path

OUT = Path(__file__).resolve().parents[1]/'output'
OUT.mkdir(exist_ok=True)
N = 59718906902231428199135911


def val(p, a):
    if a == 0:
        raise ValueError("valuation at zero")
    a = abs(a)
    j = 0
    while a % p == 0:
        a //= p
        j += 1
    return j


def core(a):
    a = abs(a)
    if not a:
        raise ValueError("core at zero")
    return a // (2**val(2, a) * 3**val(3, a))


def step(x):
    return (3*x+1)//2 if x % 2 else x//2


def data(n, length):
    xs = [n]
    ss = [0]
    for _ in range(length):
        ss.append(ss[-1] + xs[-1] % 2)
        xs.append(step(xs[-1]))
    return xs, ss


def check(condition, message):
    if not condition:
        raise RuntimeError(message)


def encode(x):
    if isinstance(x, F):
        return [x.numerator, x.denominator]
    raise TypeError(type(x))


xs, ss = data(N, 150)
report = {"source": N, "pairs": 0, "shift_summary": []}

# Exhaust the fixture windows in the stated domain, including the complete
# leading and terminal payment tests.  No guesses about valuations are used.
for shift in [F(0), F(1), F(5), F(23, 11), F(7, 5), F(19, 5)]:
    b, h = shift.denominator, shift.numerator
    zs = [b*x+h for x in xs]
    counts = dict(nonzero=0, native_defect=0, negative=0,
                  small_nonzero_carry=0, paid=0, paid_with_terminal=0)
    best = None
    best_small = None
    for t in range(149):
        for u in range(t+1, min(t+120, 149)+1):
            L, O = u-t, ss[u]-ss[t]
            A, B = 3**O * zs[t], 2**L * zs[u]
            D = B-A
            # Independent recurrence for the shift's forced carry.
            carry = F(0)
            for j in range(t, u):
                carry = (3*carry + 1-shift)/2 if xs[j] % 2 else (carry+shift)/2
            check(carry == F(D, b*2**L), "general shift carry identity")
            if D == 0:
                continue
            counts["nonzero"] += 1
            counts["negative"] += D < 0
            counts["small_nonzero_carry"] += abs(carry) < F(1,2)
            g = gcd(A, B)
            g0 = gcd(core(zs[t]), core(zs[u]))
            I = core(zs[t]) * core(zs[u]) // g0**2
            CS = core(A//g)*core(B//g)*core(D//g)
            H = max(A, B, abs(D))//g
            J = F(g*CS, b*2**L)
            check(CS*g0**3 == core(zs[t])*core(zs[u])*core(D), "core identity")
            if gcd(abs(D)//g, 6) == 1:
                counts["native_defect"] += 1
                check(J == abs(carry)*I, "signed-carry price factorization")
            if shift == 1:
                check(carry >= F(1,2), "positive even carry floor")
                check(val(2,D) == val(2,zs[t]), "plus-one first injection valuation")
                if 2*A >= B and 2*CS < H:
                    check(val(3,A) > val(3,B), "plus-one price coloring")
                    check(J == carry*I, "plus-one exact product price")
            old = F(A, b*2**L)
            new = F(zs[u], b)
            Y = max(old,new)
            X = xs[u]
            body = (old > 0 and new > 0 and Y <= 2*X and 2*Y >= X
                    and old.denominator**2 <= X**3
                    and new.denominator**2 <= X**3)
            price = J.numerator**16 <= X**15 * J.denominator**16
            terminal_value = F(zs[u], b) * F(3**(ss[u+1]-ss[u]), 2)
            terminal = (0 < terminal_value <= 2*xs[u+1]
                        and terminal_value.denominator**2 <= xs[u+1]**3)
            counts["paid"] += body and price
            counts["paid_with_terminal"] += body and price and terminal
            row = dict(t=t,u=u,shift=shift,carry=carry,I=I,J=J,
                       g0=g0,A=A,B=B,D=D,old=old,new=new,
                       price=price,body=body,terminal=terminal,
                       saving=(log2(X)-log2(J.numerator)+log2(J.denominator))/log2(X))
            if best is None or row["saving"] > best["saving"]:
                best = row
            if abs(carry) < F(1,2) and (best_small is None or row["saving"] > best_small["saving"]):
                best_small = row
            report["pairs"] += 1
    report["shift_summary"].append(dict(shift=shift,counts=counts,best=best,best_small=best_small))

# A pd anchor with a large 3-adic valuation need not be created by a long odd
# run.  Certify the full future on an ordinary orbit by reaching the 1,2 cycle.
controls = []
for k in (2,4,6,8,10,12,16,20,24,32):
    n = 2*3**k-1
    orbit = [n]
    while orbit[-1] != 1 and len(orbit) <= 100000:
        orbit.append(step(orbit[-1]))
    if orbit[-1] != 1:
        controls.append(dict(k=k,source=n,converged=False))
        continue
    depths = [val(2,x+1) for x in orbit]
    D0 = max(3*d-2*i for i,d in enumerate(depths))
    controls.append(dict(k=k,source=n,converged=True,steps=len(orbit)-1,
                         initial_depth=depths[0],full_pd=(D0 == 3*depths[0]),
                         envelope=D0,max_odd_run=max(depths),
                         initial_v3=val(3,n+1),predecessor_even=2*n))
report["three_adic_controls"] = controls

# The run identity uses odd parts, not non6 cores.  This is a complete
# convergent depth-two example with one intervening even step.
orbit, _ = data(11, 3)
check(orbit == [11,17,26,13], "run example")
d, e = val(2,12), val(2,14)
check(3**d*(12//2**d)-2**(e+1)*(14//2**e) == -1, "odd parts")
check(3**d*core(12)-2**(e+1)*core(14) == -19, "core counterexample")
report["run_core_counterexample"] = dict(orbit=orbit,odd_part_lhs=-1,core_lhs=-19)
report["shift_control"] = dict(three_plus=dict(source=1,shift=5,D=-4),
                              three_minus=dict(source=5,shift=1,D=-2),
                              five_plus=dict(source=7,shift=1,D=-2))

check(report['pairs']==64098,'exact nonzero comparison domain')
check(all(r['counts']['paid']==0 and r['counts']['paid_with_terminal']==0
          for r in report['shift_summary']),'scoped shifted-birth absence')
control16=next(c for c in controls if c['k']==16)
check(control16['converged'] and control16['full_pd']
      and control16['max_odd_run']==6,'ordinary full-pd ternary-content control')
path = OUT / "price_audit.json"
path.write_text(json.dumps(report,default=encode,indent=2)+"\n")
print("Exact fixture pair checks:", report["pairs"])
for r in report["shift_summary"]:
    print("shift", r["shift"], r["counts"], "best saving",r["best"]["saving"],
          "best small carry",None if r["best_small"] is None else (r["best_small"]["t"],r["best_small"]["u"],r["best_small"]["carry"]))
print("Full-H2 3-adic controls:", controls)
print("Wrote", path)
