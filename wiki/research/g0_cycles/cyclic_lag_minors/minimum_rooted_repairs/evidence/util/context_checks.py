"""Mixed products, quotient targets and descent-guarded polynomials."""
from fractions import Fraction as F
from itertools import product
from math import factorial, gcd
from pathlib import Path
import json
from common import (cycle_of, rotate_to_min, prefix_S, first_contraction,
                    L2171, need, norm)
ASSETS = Path(__file__).resolve().parents[1] / "assets"

def translation(w, mu=3):
    s, b = 0, 0
    for e in w:
        s = mu*s + 2**b
        b += e
    return s, b


def context_class(w, k, h, lag, mu=3, c=1):
    past = [w[(k+i) % len(w)] for i in range(-h, 0)]
    future = [w[(k+i) % len(w)] for i in range(lag)]
    sp, bp = translation(past, mu)
    sf, bf = translation(future, mu)
    mp, mf = mu**h, 2**(bf+1)
    rp = (c*sp*pow(2**bp, -1, mp)) % mp if mp > 1 else 0
    rf = ((2**bf-c*sf)*pow(mu**lag, -1, mf)) % mf
    r = rf + mf*((rp-rf)*pow(mf, -1, mp) % mp) if mp > 1 else rf
    return r, mp*mf


def positive_lift_window(w, at, mu=3, c=1):
    s, b = translation(w, mu)
    modulus = 2**(b+1)
    first = ((2**b-c*s)*pow(mu**len(w), -1, modulus)) % modulus
    sp, bp = translation(w[:at], mu)
    r = F(mu**at*first+c*sp, 2**bp)
    step = F(mu**at*modulus, 2**bp)
    need(r.denominator == step.denominator == 1, "designated class integral")
    # The direct full-window lift has the same class; reduce designated root.
    return int(r) % int(step), int(step)


def mixed_circuits():
    count = 0
    examples = []
    # One preceding row p and r expanding e=1 rows, followed by q,1.
    # Primitive two-product leading coefficient cancellation is exact.
    for mu, c, p, r, q in product((3, 5), (1, -1, 5, 7), range(1, 5), range(1, 10), (2, 3)):
        word = [p]+[1]*r+[q, 1]
        m0, delta = positive_lift_window(word, 1, mu, c)
        for s in range(1, min(p, r)+1):
            for j in range(s, r+1):
                lam = mu**(s-1)*2**(p-s)
                aa = (2**p*(F(mu, 2)**s-1)/(mu-2)-F(mu, 2)**j)/mu
                bb = -(F(mu, 2)**j-1)/(mu*(mu-2))
                for t in (0, 1):
                    m = m0+t*delta
                    prev = F(2**p*m-c, mu)
                    xj = F(mu, 2)**j*m+c*(F(mu, 2)**j-1)/(mu-2)
                    xk = F(mu, 2)**(j-s)*m+c*(F(mu, 2)**(j-s)-1)/(mu-2)
                    raw = prev*xj-lam*m*xk
                    need(raw == c*(aa*m+c*bb), "mixed product affine identity")
                    need(raw.denominator == 1, "ordinary mixed product integral")
                    if raw:
                        need(norm(raw) >= 1, "native integral product floor")
                count += 1
                if (mu, c, p, r, q, s, j) == (3, 1, 2, 5, 2, 2, 4):
                    value, inc = aa*m0+bb, aa*delta
                    need(value.denominator == inc.denominator == 1, "fixed divisor inputs")
                    g = gcd(int(value), int(inc))
                    need((aa, bb, m0, delta, g) == (F(-1, 48), F(-65, 48), 1471, 1536, 32),
                         "eight-row member with exact content")
                    examples.append(dict(p=p, r=r, q=q, s=s, j=j, coefficient=lam,
                                         alpha=str(aa), beta=str(bb), residue=m0,
                                         modulus=delta, fixed_divisor=g, threshold=1471))
    return dict(identities=count, parameter_domain="mu=3,5; c=1,-1,5,7; p=1..4; r=1..9; q=2,3; s<=min(p,r); s<=j<=r", examples=examples)


def odd_orbit(x, steps, mu=3, c=1):
    xs, w = [x], []
    for _ in range(steps):
        n = mu*x+c
        need(n > 0, "positive open orbit")
        e = (n & -n).bit_length()-1
        x = n >> e
        w.append(e)
        xs.append(x)
    return xs, w


def quotient_tests():
    count, changes, bounded = 0, [], 0
    max_shift = 4
    # Ordinary unit paths, not a census of closed unit cycles.
    for seed in range(1, 1001, 2):
        xs, w = odd_orbit(seed, 18)
        for h, lag in ((0, 1), (1, 1), (2, 3)):
            for i in range(h, len(w)-lag):
                r, d = context_class(w, i, h, lag)
                rn, dn = context_class(w, i+1, h, lag)
                t, tn = F(xs[i]-r, d), F(xs[i+1]-rn, dn)
                need(t.denominator == tn.denominator == 1 and t >= 0 and tn >= 0,
                     "ordinary nonnegative context quotients")
                e = w[i+lag]
                carry = 2**e*tn-3*t
                need(carry.denominator == 1 and -2**e < carry < 3, "unit carry bounds")
                z, zn = 2*t+1, 2*tn+1
                forcing = 2*carry+2**e-3
                need(2**e*zn == 3*z+forcing, "odd quotient literal forcing")
                val = int(3*z+1)
                natural = (val & -val).bit_length()-1
                if F(val, 2**natural) == zn and natural != e:
                    need(zn == 1, "changed exponent forces one")
                    if len(changes) < 4:
                        changes.append(dict(seed=seed, phase=i, h=h, lag=lag, source=xs[i],
                                            r=r, delta=d, old_exponent=e, new_exponent=natural,
                                            z=int(z), next_z=int(zn)))
                # The formula is symbolic for all bounded shifts; this tests
                # the endpoint choices, which maximize the carry interval.
                for shift, shiftn in product((-max_shift, 0, max_shift), repeat=2):
                    zz, zz_next = z+2*shift, zn+2*shiftn
                    if zz <= 0 or zz_next <= 0:
                        continue
                    value = int(3*zz+1)
                    ee = (value & -value).bit_length()-1
                    if F(value, 2**ee) == zz_next and ee != e:
                        need(zz_next <= 7*max_shift+2, "bounded-shift changed exponent guard")
                    bounded += 1
                count += 1
    need(changes, "changed-exponent trivial-target examples exist")
    controls = []
    cases = [("unit", [2], 3, 1), ("minus5", [1, 2], 3, -1),
             ("minus17", [1,1,1,2,1,1,4], 3, -1),
             ("negative5", [1,2], 3, 1),
             ("five13", [1,1,5], 5, 1), ("five17", [1,3,3], 5, 1),
             ("offset5", [1,1,3], 3, 5), ("offset7", [1,3], 3, 7)]
    for name, w, mu, c in cases:
        _, _, xs = cycle_of(w, mu, c)
        for h, lag in ((0,1), (1,1), (2,2)):
            rs = [context_class(w, i, h, lag, mu, c) for i in range(len(w))]
            ts = [F(x-r,d) for x,(r,d) in zip(xs,rs)]
            js = []
            for i, t in enumerate(ts):
                nxt = (i+1) % len(w)
                e = w[(i+lag) % len(w)]
                carry = 2**e*ts[nxt]-mu*t
                need(carry.denominator == 1, "native closed carry including seam")
                need(2**e*(2*ts[nxt]+1) == mu*(2*t+1)+2*carry+2**e-mu,
                     "native odd quotient forcing retains multiplier")
                js.append(int(carry))
            controls.append(dict(name=name, h=h, lag=lag, multiplier=mu, forcing=c,
                                 quotient=list(map(str, ts)), carries=js))
    return dict(open_paths=500, rows=count, bounded_shift_rows=bounded, max_shift=max_shift,
                changed_exponent_examples=changes, closed_controls=controls)


def product_polynomial(t, c, degree):
    result = 1
    for j in range(degree):
        result *= t-c*j
    return result


def factorial_content(c, degree):
    g = factorial(degree)
    # Remove from d! every prime dividing c, without needing factorization.
    while (d := gcd(g, c)) > 1:
        g //= d
    return g


def root_repair():
    r, delta = 1471, 1536
    descents = [descent(r+delta*j) for j in range(16)]
    need(all("failure" not in d for d in descents), "sixteen ordinary roots strictly descend")
    for row in descents:
        s, b = translation(row["word"])
        need(3**row["odd_steps"]*row["seed"]+s == 2**b*row["endpoint"],
             "independent affine replay of the descent witness")
        need(row["endpoint"] < row["seed"], "strict minimum violation at each root")
        need(2**b > 3**row["odd_steps"], "a positive-unit descent prefix contracts")
        row["index_modulus"] = str(2**max(0,b-8))
        for multiple in (1, 2):
            larger = row["seed"]+delta*int(row["index_modulus"])*multiple
            xs, ww = odd_orbit(larger,row["odd_steps"])
            need(ww == row["word"] and xs[-1] < larger,
                 "descent root lifts to an infinite progression by the proved slope")
    dmax = 16
    valuations = 0
    for degree in range(1, dmax+1):
        for c in (-7, -5, -1, 1, 5, 7, 25, 35):
            # Finite differences determine the full fixed divisor exactly:
            # for an integer polynomial of degree d, gcd of d+1 consecutive
            # integer values is its fixed divisor.
            g = 0
            for t in range(degree+1):
                g = gcd(g, product_polynomial(t,c,degree))
            need(g == factorial_content(c,degree), "literal-forcing factorial fixed divisor")
            valuations += 1
        # Exact interior samples supplement (do not replace) the written
        # uniform interval proof. Every allowed integral root is listed.
        for i in range(-9, 10*degree):
            t = F(i,10)
            z = F(product_polynomial(t,1,degree),factorial(degree))
            need(abs(z) < 1, "falling factorial strict bound on (-1,d)")
    # A concrete clearing failure, and the charged correction.
    c, degree, t = 5, 5, 1
    raw = product_polynomial(t,c,degree)
    g = factorial_content(c,degree)
    need(F(raw,factorial(degree)).denominator == 5, "unchanged factorial division fails under c=5")
    need(raw % g == 0, "changed forcing removes precisely the five factor")
    m_offset = c*r+delta*t
    _, word_offset = odd_orbit(m_offset,7,c=c)
    need(m_offset == 8891 and word_offset == [1,1,1,1,1,2,1]
         and F(4*m_offset-c,3).denominator == 1,
         "factorial counterexample is an actual ordinary offset context")
    forcing_counterexample = dict(c=c, degree=degree, t=t, raw_product=raw,
                                 naive_divisor=120, charged_divisor=g,
                                 naive_value=str(F(raw,120)), ordinary_label=m_offset,
                                 word=word_offset, preceding_exponent=2)
    # Actual rational 306 control and its exact clearing.
    w, m = rotate_to_min(list(L2171))
    q = m.denominator
    rows = []
    for degree in (1,2,4,5,8,16):
        tunit = (m-r)/delta
        punit = F(product_polynomial(tunit,1,degree),factorial(degree))
        need(punit and abs(punit) < 1, "nonzero rational test value")
        need(norm(punit) <= abs(punit), "integer-valued polynomial has no 2,3 denominator")
        tclear = F(q*m-q*r,delta)
        need(tclear.denominator == 1, "literal cleared context coordinate")
        gclear = factorial_content(q,degree)
        pclear = F(product_polynomial(tclear,q,degree),gclear)
        need(pclear == q**degree*factorial(degree)*punit/gclear, "full degree and factorial clearing")
        need(pclear.denominator == 1 and norm(pclear) >= 1, "cleared polynomial integral norm floor")
        rows.append(dict(degree=degree, unit_abs=str(abs(punit)), unit_norm=str(norm(punit)),
                         exclusion_upper=r+degree*delta, clearing_factorial_loss=factorial(degree)//gclear,
                         cleared_norm=str(norm(pclear))))
    return dict(residue=r, modulus=delta, degree=dmax, upper_exclusive=r+dmax*delta,
                polynomial_degree=dmax, raw_homogeneous_degree=dmax,
                common_denominator=str(factorial(dmax)*delta**dmax),
                highest_root=r+(dmax-1)*delta, fixed_divisor_cases=valuations,
                coefficient_l1_bound=str((1+5*(r+(dmax-1)*delta))**dmax),
                descents=descents, forcing_counterexample=forcing_counterexample,
                rational_checks=rows)


def closed_root_test():
    """First test beyond the original 1471 local ceiling, still seam-only.

    This is the L2171 minimum rotation with the two exact adjacent transfers
    at indices 301 and 303. No word search is used as a premise.
    """
    w, _ = rotate_to_min(list(L2171))
    original = w.copy()
    fixture = json.loads((ASSETS / "modified_cycle.json").read_text())
    need(fixture["transfers"] == [301,303], "declared adjacent transfers")
    for i in (301,303):
        w[i] += 1
        w[i+1] -= 1
    need(w == fixture["word"], "full retained modified closed word")
    D,S,xs = cycle_of(fixture["word"])
    m = xs[0]
    need(m == min(xs), "modified closed source still minimum-rooted")
    need(len(set(xs)) == len(xs), "modified rational cycle is primitive")
    need(first_contraction(w) == (306,485), "height first supplied at closing seam")
    need([w[i % len(w)] for i in range(-1,7)] == [2,1,1,1,1,1,2,1],
         "same eight-row context across its backward seam")
    need(1487 < m < 1488, "new fixture enclosure beyond the local-lift ceiling")
    Q = xs[-1]*xs[4]-3*xs[0]*xs[2]
    P = F(m-1471,1536)
    raw = 2207*xs[0]-1471*xs[1]
    need(norm(Q) == (m+65)/1536 > 1, "old quadratic no longer gives subunit norm")
    need(raw/768 == P and 0 < norm(P) <= P < 1, "charged affine root certificate")
    # Conditional source nonvanishing follows from the proved 1471 descent,
    # not merely from the actual rational value.
    need(descent(1471)["endpoint"] == 797, "exception root is not a cycle minimum")
    q = m.denominator
    need((q*P).denominator == 1 and norm(q*P) >= 1, "degree-one clearing floor")
    return dict(word=w, original_last_ten=original[-10:], transfers=[301,303],
                K=len(w), A=sum(w), D=str(D), S=str(S), minimum=str(m), q=str(q),
                minimum_decimal=float(m), old_quadratic_norm=str(norm(Q)),
                repaired_value=str(P), repaired_norm=str(norm(P)),
                raw_coefficients=[2207,-1471], context_divisor=768,
                first_contraction=306, cleared_norm=str(norm(q*P)))


def delayed_roots():
    """A fixed descent horizon cannot cover this entire context class.

    This tests the natural repair before declaring a uniform root supplier.
    It is an open-path control, not a counterexample to a closed-source rule.
    """
    result = []
    prefix = [1]*5+[2,1]
    for run in (1,8,32,128):
        word = prefix+[1]*run
        s,b = translation(word)
        power = 2**(b+1)
        rf = ((2**b-s)*pow(3**len(word),-1,power)) % power
        m = rf+power*((1-rf)*pow(power,-1,3) % 3)
        need(m % 1536 == 1471, "same short two-sided context")
        xs, actual = odd_orbit(m,len(word))
        need(actual == word, "exact appended long expanding run")
        need(all(x > m for x in xs[1:]), "no descent in any tested prescribed prefix")
        need(F(4*m-1,3).denominator == 1 and F(4*m-1,3) > m,
             "preceding row retains the designated strict local minimum")
        result.append(dict(run=run, seed=str(m), quotient_j=str((m-1471)//1536),
                           odd_steps_without_descent=len(word), final_label=str(xs[-1])))
    return result


def descent(n):
    """Replay a retained exact word; this is not a bounded discovery search."""
    data = json.loads((ASSETS / "root_guards.json").read_text())
    rows = data["context_roots"] + data["small_minima"]
    witness = next((row for row in rows if row["seed"] == n), None)
    need(witness is not None, "a required descent witness is present")
    x, path = n, [n]
    for e in witness["word"]:
        need(isinstance(e,int) and e >= 1, "descent exponent domain")
        value = 3*x+1
        need(value % (2**(e+1)) == 2**e, "retained exact exponent")
        x = value // 2**e
        path.append(x)
    need(x == witness["endpoint"] and 0 < x < n, "literal strict descent")
    return dict(seed=n, word=witness["word"], endpoint=x,
                odd_steps=len(witness["word"]), maximum=max(path))


def small_minimum_tests():
    data = json.loads((ASSETS / "root_guards.json").read_text())
    need(sorted(r["seed"] for r in data["small_minima"]) == list(range(3,33,2)),
         "complete odd minimum domain from three through thirty-one")
    return [descent(n) for n in range(3,33,2)]
