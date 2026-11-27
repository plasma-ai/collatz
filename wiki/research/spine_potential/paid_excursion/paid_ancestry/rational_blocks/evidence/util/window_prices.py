"""Actual-target lifts, weighted source payment, and departure controls.

Receives freshly generated mathematical witnesses, never cached success.
"""

from fractions import Fraction as F
from itertools import product
from math import gcd, lcm

from flint import fmpz_mat

from hankel_paid import (
    as_fraction, hankel, native, need, original, reduce_columns, replay, words,
)


def target_lift(A, y):
    """Small representative of Ab=-Cy; C is the exact least clearing factor."""
    h, k = A.nrows(), A.ncols()
    H, U = A.transpose().hnf(transform=True)
    if H.rank() != h:
        return None
    R = fmpz_mat([[H[i, j] for j in range(h)] for i in range(h)])
    z = R.transpose().inv() * fmpz_mat([[-x] for x in y])
    zz = [as_fraction(z[i, 0]) for i in range(h)]
    C = lcm(*(x.denominator for x in zz))
    b = [sum(int(U[j, i]) * int(C * zz[j]) for j in range(h))
         for i in range(k)]
    kernel = [[int(U[j, i]) for i in range(k)] for j in range(h, k)]
    b = [row[0] for row in reduce_columns([[x] for x in b], kernel)]
    need(gcd(C, *b) == 1, "minimal target denominator lost")
    need(A * fmpz_mat([[x] for x in b]) == fmpz_mat([[-C*x] for x in y]),
         "actual target equation")
    return C, b


def direct_payment(word, source, params, h, k, tau, C, b):
    p, q, r = params
    t = tau + k
    need(t + h <= len(word), "unpaid target endpoint")
    need(tau >= 1, "constant and delayed columns overlap")
    A = hankel(word, h, k)
    y = word[t:t+h]
    need(A*fmpz_mat([[x] for x in b]) == fmpz_mat([[-C*x] for x in y]),
         "target equation before payment")
    vs = replay(source, word[:t+h], p, q, r)
    Z = [(p-q)*v+r for v in vs]
    beta = F(q, p)
    W = sum(abs(b[j])*beta**(t-j-1) for j in range(k))
    S = C*Z[t] + sum(b[j]*Z[j+1] for j in range(k))
    need(S % q**h == 0, "direct integer window divisibility")
    need(all(F(Z[j])*beta**j >= Z[0] and
             F(Z[j])*beta**j < Z[0]+1 for j in range(len(Z))),
         "same-source real envelope")
    need(abs(S) <= (Z[0]+1)*F(p, q)**t*(C+W),
         "weighted source upper bound")
    if W < C and Z[0] > 0:
        need(0 < (C-W)*Z[t] <= S <= (C+W)*Z[t],
             "exact monotone dominance")
    guard = 4*W <= C and Z[0] >= 1
    if guard:
        need(S > 0, "positive direct state evaluation")
        need(q**h <= S <= F(5, 4)*C*(Z[0]+1)*F(p, q)**t,
             "linear paid cost bound")
    return {"C":C, "b":b, "tau":tau, "h":h, "k":k,
            "W_num":W.numerator, "W_den":W.denominator,
            "S":S, "guard":guard, "positive":S>0,
            "source":source, "endpoint":vs[-1]}


def retained_certificates(old):
    tapes = words(320)
    v = 1
    control = []
    for _ in range(320):
        e = (-3*v) % 2
        control.append(e)
        v = (3*v+e)//2
    tapes["positive_three_halves"] = control
    count = 0
    for row in old["certificates"]:
        if not row["covered"]:
            continue
        p, q, r = row["params"]
        h, k, tau = row["m"], row["k"], row["tau"]
        b = [row["Q"][tau+k-1-j] for j in range(k)]
        result = direct_payment(tapes[row["tape"]], row["source"],
                                (p,q,r), h,k,tau,row["C"],b)
        need(result["guard"], "old certificate weighted guard")
        need(row["A"] == q**(tau+k)*result["S"],
             "polynomial/direct evaluation identity")
        Z0 = (p-q)*row["source"]+r
        need(F(row["G"]) > F(q**h, 5)*F(q,p)**(k+1)/(Z0+1),
             "linear bank price, not squared bank price")
        count += 1
    return count


def cyclic_actual_targets(data):
    """A large all-target denominator can coexist with a cost-two actual lift."""
    results = []
    for old in data:
        if not old.get("invertible", True):
            continue
        h = old["m"]
        a = old["period"]
        k, tau = 2*h, 12
        length = tau+k+h
        word = [0] + (a*((length+h-1)//h))[:length-1]
        source = original(word,9,8,0)
        j = (tau+k-1) % h
        b = [0]*k
        b[j] = -1
        out = direct_payment(word,source,(9,8,0),h,k,tau,1,b)
        need(out["guard"], "periodic target has paid sign")
        native(source,word,9,8,0)
        out.update(all_target_C=old["C"], target_cost=2)
        results.append(out)
    return results


def cyclic_departure_targets(data):
    """The first actual departure can require the entire large cyclic C."""
    results = []
    for old in data:
        if not old.get("invertible", True):
            continue
        h, a, C = old["m"],old["period"],old["C"]
        word = [0]+(a*3)
        word[3*h] = 1-word[3*h]
        delta = 1-2*a[-1]
        inv = old["inverse_coefficients"]
        b = [-C*int(i==0)-delta*inv[(1-i)%h] for i in range(h)]+[0]*h
        need(gcd(C,*b)==1,"cyclic departure minimal clearing factor")
        source=original(word,9,8,0)
        out=direct_payment(word,source,(9,8,0),h,2*h,1,C,b)
        need(out["guard"],"cyclic departure dominance")
        native(source,word,9,8,0)
        out["minimal_C"]=C
        out["refutes_linear_uniform_cost"]=(C*81**h>512**h)
        results.append(out)
    return results


def weighted_right_inverse_trials(old):
    tapes=words(320)
    v=1
    control=[]
    for _ in range(320):
        e=(-3*v)%2
        control.append(e)
        v=(3*v+e)//2
    tapes["positive_three_halves"]=control
    results=[]
    for bank in old["banks"]:
        if "B" not in bank:
            continue
        word=tapes[bank["tape"]]
        h,k,C,B=bank["m"],bank["k"],bank["C"],bank["B"]
        A=hankel(word,h,k)
        need(A*fmpz_mat(B)==C*fmpz_mat([[int(i==j) for j in range(h)]
                                        for i in range(h)]),"weighted RI")
        params_list=([(3,2,0)] if bank["tape"]=="positive_three_halves" else
                     [(9,8,0),(2187,2048,0),(243,128,106),(25,8,12)])
        for p,q,r in params_list:
            beta=F(q,p)
            V=sum(beta**(k-1-j)*sum(abs(x) for x in B[j]) for j in range(k))
            Lambda=max(F(C),V)
            tau=1
            while beta**tau*V >= C:
                tau+=1
            need(F(p,q)**tau <= F(p,q)*Lambda/C,"exact delay payment")
            if tau+k+h>len(word):
                continue
            y=word[tau+k:tau+k+h]
            b=[-sum(x*y0 for x,y0 in zip(row,y)) for row in B]
            source=1 if p==3 else original(word,p,q,r)
            native(source,word,p,q,r)
            out=direct_payment(word,source,(p,q,r),h,k,tau,C,b)
            need(out["positive"],"strict weighted dominance")
            Z0=(p-q)*source+r
            need(out["S"] < 2*C*(Z0+1)*F(p,q)**(tau+k),"weighted direct bound")
            need(Lambda > F(q**h,2)*beta**(k+1)/(Z0+1),"weighted linear bank price")
            out.update(tape=bank["tape"],params=[p,q,r],
                       Lambda_num=Lambda.numerator,Lambda_den=Lambda.denominator,
                       old_G=bank["G"])
            results.append(out)
    return results


def actual_target_trials():
    results = []
    tapes = words(320)
    for name in ("thue_morse", "sqrt_two_fractional_bits", "lcg_high_bit"):
        word = tapes[name]
        source = original(word,9,8,0)
        native(source,word,9,8,0)
        for h in (4,8,12,16):
            k = 2*h
            A = hankel(word,h,k)
            for tau in (1,4,8,16,32,64):
                ans = target_lift(A,word[tau+k:tau+k+h])
                if ans is None:
                    continue
                C,b = ans
                out = direct_payment(word,source,(9,8,0),h,k,tau,C,b)
                out["tape"] = name
                out["cost"] = C+sum(abs(x) for x in b)
                results.append(out)
    return results


def departure_checks():
    """First departure from a period yields an integral triangular bank."""
    checked = 0
    worst = []
    # a_i=e_(i+1). a_(i+r)-a_i first differs at i=h-1.
    for h in range(1,7):
        maximum = 0
        for r in range(1,5):
            for a0 in product((0,1),repeat=r):
                a = [a0[i % r] for i in range(r+h-1)]
                a.append(1-a[h-1])
                # All completions are checked for h <= 4; h=5,6 use two ends.
                tails = (product((0,1),repeat=h-1) if h<=4 else
                         ((0,)*(h-1),(1,)*(h-1)))
                for tail in tails:
                    full = a+list(tail)
                    admitted=[0]+full
                    v0=original(admitted,9,8,0)
                    native(v0,admitted,9,8,0)
                    states=replay(v0,admitted,9,8,0)
                    gap=states[r+1]-states[1]
                    need(gap>0 and gap % 8**(h-1)==0,
                         "departure repeated-window source payment")
                    beta=F(8,9)
                    need(8**h*beta**(r+h) < 8*F(9,8)*(v0+1)*beta**h,
                         "departure width barrier with full original")
                    A = hankel([0]+full,h,r+h)
                    V = fmpz_mat([[int(j==i+r)-int(j==i)
                                   for i in range(h)] for j in range(r+h)])
                    Delta = A*V
                    need(abs(int(Delta.det()))==1,"departure unit determinant")
                    inv = Delta.inv()
                    need(all(as_fraction(inv[i,j]).denominator==1
                             for i in range(h) for j in range(h)),
                         "integral departure inverse")
                    B = V*fmpz_mat([[int(inv[i,j]) for j in range(h)]
                                     for i in range(h)])
                    need(A*B==fmpz_mat([[int(i==j) for j in range(h)]
                                        for i in range(h)]),"departure RI")
                    G = 1+sum(abs(int(B[i,j])) for i in range(r+h) for j in range(h))
                    need(G <= 2**(h+1)-1,"complete departure cost")
                    beta=F(8,9)
                    weighted=sum(beta**(r+h-1-i)*sum(abs(int(B[i,j]))
                                 for j in range(h)) for i in range(r+h))
                    need(weighted <= (1+beta**r)*sum((2*beta)**j for j in range(h)),
                         "weighted departure price")
                    maximum=max(maximum,G)
                    checked += 1
        worst.append({"h":h,"max_G":maximum,"bound":2**(h+1)-1})
    return checked,worst


def complement_checks():
    checked = 0
    for params in ((9,8,0),(2187,2048,0),(243,128,106),(25,8,12),(3,2,0)):
        p,q,r=params
        for h in range(1,7):
            for first in product((0,1),repeat=h):
                word=list(first)+[1-x for x in first]
                source=original(word,p,q,r)
                native(source,word,p,q,r)
                vs=replay(source,word,p,q,r)
                Z=[(p-q)*x+r for x in vs]
                need((Z[0]+Z[h]+1)%q**h==0,"complement factor congruence")
                need(q**h <= Z[0]+Z[h]+1 < 2*(Z[0]+1)*F(p,q)**h,
                     "complete positive complement-factor price")
                checked += 1
    return checked


def run(banks, cyclic_data):
    count = retained_certificates(banks)
    cyclic = cyclic_actual_targets(cyclic_data)
    defects = cyclic_departure_targets(cyclic_data)
    weighted = weighted_right_inverse_trials(banks)
    trials = actual_target_trials()
    dep, worst = departure_checks()
    comp = complement_checks()
    return {"direct_paid_certificates": count, "cyclic": cyclic,
            "cyclic_departures": defects, "weighted_RI": weighted,
            "target_trials": trials, "departure_checks": dep,
            "departure_worst": worst, "complement_checks": comp}
