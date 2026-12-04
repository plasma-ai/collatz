"""Ordinary positive pd-to-pd segments with unbounded affine centers.

The source changes with n. This is a counterexample to a uniform fixed strip
at bounded pd depth, never an infinite H2 counterexample.
"""

from fractions import Fraction as Q
import json

from straightening_check import HERE, state, need


def valuation(z):
    need(z > 0, "positive valuation input")
    return (z & -z).bit_length() - 1


def pd_check(z):
    depth = valuation(z)
    lhs, rhs, horizon = z**3, 2**(3*depth), 0
    while lhs >= rhs:
        lhs *= 27
        rhs *= 32
        horizon += 1
    x = z - 1
    for s in range(horizon):
        need(3*valuation(x+1)-2*s <= 3*depth, "complete finite pd guard")
        x = (3*x+1)//2 if x % 2 else x//2
    return horizon


def witness(n, backward_word):
    j,k,c = state(backward_word)
    need((j,k) == (6*n,4*n), "equal total counts")
    m = 3*k+3
    end_mod = 2**(m+1)
    end_phase = ((2+2**m)*pow(3,-1,end_mod)) % end_mod
    source_mod = 2**j * end_mod
    y = ((2**j*end_phase-c)*pow(3**k,-1,source_mod)) % source_mod
    # The encoded word contains a three, so the possible tiny depth-one seed
    # y=2 (the fixed anchor) cannot realize it. No extra positive lift is used.
    need(4 <= y < source_mod, "least positive ordinary source")
    numer = 3**k*y+c
    need(numer % 2**j == 0, "source CRT")
    p = numer//2**j
    actual = y
    for d in reversed(backward_word):
        need(valuation(actual) == d, "literal unit-gap depth word")
        num = 3**d*actual+2**d
        need(num % 2**(d+1) == 0, "integer block")
        actual = num//2**(d+1)
    need(actual == p and p > y, "literal growing segment")
    need(valuation(p) == 1, "shallow pd endpoint")
    need(valuation(3*p-2) == m, "prescribed long halving tail")
    t = (3*p-2)//2**m
    need(t > 0 and t % 2 == 1 and t+1 <= 8*3**k, "ordinary terminal size bound")
    need((t+1)**3 <= 2**(2*m+3), "global pd tail certificate")
    need(Q(c,2**j) < Q(3**k,4), "deposit bound used in the construction")
    hx = Q(c,3**k-2**j)
    hy, hp = pd_check(y), pd_check(p)
    return dict(n=n,backward_word=backward_word,J=j,K=k,C=c,source=y,endpoint=p,
                source_depth=valuation(y),endpoint_depth=valuation(p),
                tail_odd_value=t,halving_time=m,pd_horizons=[hy,hp],center=str(hx),
                inverse_deposit=str(Q(c,3**k)))


def main():
    results=[]
    for n in (2,3,4,8,16,32):
        a=witness(n,(1,)*n+(3,)*n)
        b=witness(n,(3,)*n+(1,)*n)
        delta=Q(b["C"]-a["C"],3**(4*n))
        need(delta == Q(30,11)*((Q(4,3))**n-1)*(1-Q(16,27)**n), "unbounded fixed-count interval width")
        need(delta > 0, "nonzero order variation")
        results.extend((a,b))
        print(json.dumps(dict(n=n,source_bits=[a["source"].bit_length(),b["source"].bit_length()],
                              endpoint_depths=[a["endpoint_depth"],b["endpoint_depth"]],
                              center_low=a["center"],center_high=b["center"],
                              inverse_width=str(delta))),flush=True)
    (HERE/"pd_strip_result.json").write_text(json.dumps(dict(witnesses=results,
        standing="Exact finite checks of the parametric author proof. Sources vary; no infinite H2 orbit is constructed."),indent=2)+"\n")


if __name__ == "__main__":
    main()
