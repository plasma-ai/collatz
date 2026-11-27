"""Exact evidence for L4858 and the linked primitive half-source continuation.

Run from the repository root using the command on the claim card.
Full and --quick check identical identities, the complete A input/output
cylinders, 32 variable odd runs and signed/quinary controls. Continuation
support checks 999 actual first exits, 3992 two-step branch instances,
complete histories of 27 and 23547, seven terminal-family inputs and four
symbolic ordinary convergent pole completions. The universal claim is the
written proof, not these samples. All words and inputs are encoded here;
no private artifact, cache, external asset or discovery search is used.
All guards are explicit exceptions and remain active under Python -O.
"""

import sys
from fractions import Fraction as F

from tools import Checker, evidence_parser

def need(p, msg):
    if not p:
        raise ValueError(msg)


def log2_mod3(target, e):
    """Ternary digit lifting with incremental powers, not repeated powering."""
    modulus = 3**e
    j = 0 if target % 3 == 1 else 1
    value, factor, period, level_modulus = 2**j, 4, 2, 3
    for _ in range(1, e):
        level_modulus *= 3
        for digit in range(3):
            if value % level_modulus == target % level_modulus:
                break
            value = value*factor % modulus
            j += period
        else:
            raise ValueError("ternary logarithm failed")
        factor = factor**3 % modulus
        period *= 3
    need(pow(2, j, modulus) == target % modulus, "lifted ternary logarithm")
    return j


def prefix_min(w):
    value, minimum, at = F(1), F(1), 0
    for t, bit in enumerate(w, 1):
        value *= F(3 if bit == "1" else 1, 2)
        if value < minimum:
            minimum, at = value, t
    return minimum, at


def D_periodic(pre, per):
    # Exact maximum over prefix and one periodic run boundary. There is a
    # zero in per, so later complete periods only reduce the score.
    if "0" not in per:
        return None
    tape = pre + per*3
    d, ans = 0, 0
    for t in range(len(tape)-1, -1, -1):
        d = d+1 if tape[t] == "1" else 0
        if t < len(pre)+len(per):
            ans = max(ans, 3*d-2*t)
    return ans


A = "11111011100011111100"
J = "111110111000"
P = "1111101"


def coeff(w, multiplier=3, sign=1):
    p, c = F(1), F(0)
    for bit in w:
        if bit == "1":
            p, c = multiplier*p/2, (multiplier*c+sign)/2
        else:
            p, c = p/2, c/2
    return p, c


def residue(w, multiplier=3, sign=1):
    p, c = coeff(w, multiplier, sign)
    mod = 2**len(w)
    return -int(c*mod)*pow(int(p*mod), -1, mod) % mod


def replay(n, length, multiplier=3, sign=1):
    bits = []
    for _ in range(length):
        bit = n % 2
        bits.append(str(bit))
        n = (multiplier*n+sign)//2 if bit else n//2
    return "".join(bits), n


def val2(n):
    need(n > 0, "positive valuation input")
    return (n & -n).bit_length()-1


def history(n):
    values, seen = [], set()
    while n not in seen:
        need(len(values) < 100000, "complete-history cap")
        seen.add(n)
        values.append(n)
        n = (3*n+1)//2 if n % 2 else n//2
    return values, values.index(n)


def run_checks():
    # The entire input cylinder and output cylinder are verified from their
    # affine formulas, independently of the sampled positive replays.
    a, b = F(6561, 8192), F(2817, 8192)
    pa, ca = coeff(A)
    pp, cp = coeff(P)
    need((pp*a, pp*b+cp) == (pa, ca), "symbolic shorter-prefix identity")
    rho = residue(A)
    need(rho == 1026719, "A cylinder")
    h0 = a*rho+b
    step_h = a*2**len(A)
    need(h0.denominator == step_h.denominator == 1, "all-cylinder integrality")
    need(int(h0) % 2**len(P) == residue(P), "base output cylinder")
    need(int(step_h) % 2**len(P) == 0, "entire output cylinder")
    need((1-a)*rho-b > 0 and h0 > 0, "entire-cylinder price")
    guard_rows = []
    for j in (0, 1, 2, 10, 100, 1000):
        n = rho+j*2**20
        h = a*n+b
        need(h.denominator == 1 and 0 < h < n, "ordinary source price")
        input_word, endpoint = replay(n, 20)
        output_word, output_endpoint = replay(int(h), 7)
        need(input_word == A and output_word == P and endpoint == output_endpoint,
             "literal common future")
        need(int(h) % 9 == 0 and int(h) % 27 != 0, "output source ternary valuation")
        need(val2(n+1) == val2(int(h)+1) == 5, "equal original depths")
        input_height = 2**5*((n+1)//2**5)**9
        output_height = 2**5*((int(h)+1)//2**5)**9
        need(output_height < input_height and
             F(output_height,input_height) == F(int(h)+1,n+1)**9,
             "proper original height payment")
        guard_rows.append(dict(n=n, h=int(h), common_future=endpoint))

    # Variable-length version: the fixed twelve-bit prefix is followed by
    # any nonempty odd run and two even bits. Keep the same original h.
    variable_tests = 0
    for r in range(1, 33):
        u, v = "1"*r+"00", "1"*(r-1)+"01"
        pu, cu = coeff(u)
        pv, cv = coeff(v)
        need((pv/2, cv-pv/2) == (pu, cu), "generic half-pole merger")
        w = J+u
        n = residue(w)+2**len(w)
        h = a*n+b
        need(h.denominator == 1 and 0 < h < n, "variable-run original price")
        need(replay(n, len(w))[0] == w, "variable-run input guard")
        need(replay(int(h), len(v)) == (v, replay(n, len(w))[1]),
             "variable-run actual common future")
        variable_tests += 1
        # The signed version has h=(x+1)/2 and a changed input cylinder.
        x = residue(u, 3, -1)+2**len(u)
        signed_h = (x+1)//2
        need(replay(x, len(u), 3, -1)[0] == u, "signed input guard")
        need(replay(signed_h, len(v), 3, -1) ==
             (v, replay(x, len(u), 3, -1)[1]), "signed merger control")
        # Keeping h=(x-1)/2 for multiplier five fails formally.
        p5u, c5u = coeff(u, 5)
        p5v, c5v = coeff(v, 5)
        residual = c5v-p5v/2-c5u
        need(p5v/2 == p5u and residual == F(2*(2**r-5**r),3*2**(r+2))
             and residual != 0, "quinary residual")

    # The surviving first-exit branch uses one fixed original half-source,
    # with the clocks explicitly offset by one.
    merges, surviving = 0, 0
    for n in range(3, 2000, 2):
        h = (n-1)//2
        r = val2(n+1)
        z = replay(h, r)[1]
        X = replay(n, r+1)[1]
        need(X == 3*z+1, "first-exit aligned relation")
        if z % 2:
            need(replay(n,r+2)[1] == replay(h,r+1)[1], "first-exit merge")
            merges += 1
        else:
            surviving += 1
    compression_tests = 0
    for exponent in range(1, 9):
        for z in range(2, 1000, 2):
            X = 3**exponent*z+1
            if z % 4 == 0:
                bx, xx = replay(X, 2)
                bz, zz = replay(z, 2)
                need((bx,bz) == ("10","00") and xx == 3**(exponent+1)*zz+1,
                     "actual two-zero compression")
            else:
                bx, xx = replay(X, 2)
                bz, zz = replay(z, 2)
                need((bx,bz) == ("11","01") and
                     xx == 3**(exponent+1)*zz+(7-3**(exponent+1))//2,
                     "actual odd-core boundary")
            compression_tests += 1

    # Every failed whole-prefix pullback after an odd step has a ternary
    # denominator. An explicit late-entry price failure is ordinary too.
    original, late = 684479, 1026719
    need(replay(original,1)[1] == late, "late actual entry")
    donor = a*late+b
    pullback = (2*donor-1)/3
    need(original < donor < late and pullback.denominator == 3,
         "late price and integrality counterexample")
    controls = []
    for n in (27,23547):
        vals, cycle_at = history(n)
        sigma = next(t for t,x in enumerate(vals) if x < n)
        priced = []
        for t,x in enumerate(vals[:sigma]):
            if x % 2 == 0 or not (0 < (x-1)//2 < n):
                continue
            r = val2(x+1)
            bits, _ = replay(x, r+2)
            if bits == "1"*r+"00":
                h = (x-1)//2
                need(replay(h,r+1)[1] == replay(n,t+r+2)[1], "control merger")
                need(t+r+2 >= sigma, "unexpected pre-descent smaller-source arrival")
                priced.append(dict(t=t, h=h, merge_time=t+r+2))
        controls.append(dict(n=n, first_descent=sigma, complete_history=len(vals),
                             cycle_at=cycle_at, priced_mergers=priced))
    need("00" not in replay(5,90,3,-1)[0], "minus cycle false exclusion")
    # A source-preserving first test beyond the two-zero merger: the
    # primitive half-source can finish while the input is still large.
    hard_rows = []
    for j in range(7):
        g = 6*j+3
        n = (2**(g+5)-13)//9
        need((2**(g+5)-13) % 9 == 0, "hard-family original integrality")
        h = (n-1)//2
        wu, wv = "110"+"1"*(g+2), "1001"+"0"*g
        need(replay(n,len(wu)) == (wu,3**(g+2)-1), "hard-family input endpoint")
        need(replay(h,len(wv)) == (wv,1), "hard-family same-output convergence")
        need(prefix_min(wu)[0] == 1, "hard-family forward source floor")
        hard_rows.append(dict(j=j,g=g,n=n,h=h,input_endpoint=3**(g+2)-1,
                              input_time=len(wu),output_one_time=len(wv)))
    # The one-source continuation is open; a uniform same-cut D bound is
    # already false even for the primitive half-source and noncontracting
    # input prefixes. Each completion below is one ordinary convergent n.
    half_pole_rows = []
    for q in (2,3,10,50):
        w = "110"*q
        L, s = len(w), 2*q
        p,c = coeff(w)
        carry = int(c*2**L)
        n = residue(w)+2**L
        h = (n-1)//2
        burst = L-4
        need(replay(h,L-1)[0] == "100"+"1"*burst, "primitive paid pole burst")
        need(prefix_min(w)[0] == 1, "primitive pole-family floor")
        modulus = 3**s
        target = carry*pow(2**L,-1,modulus) % modulus
        z = log2_mod3(target,s)
        period = 2*3**(s-1)
        bound = carry+3**s*2**(L+2)
        while z < 1 or L+z <= bound.bit_length():
            z += period
        need(pow(2,L+z,modulus) == carry % modulus and L+z > bound.bit_length(),
             "primitive convergent completion")
        need(D_periodic(w+"0","10") == 6, "primitive complete input envelope")
        half_pole_rows.append(dict(q=q,input_D=6,output_D_lower=9*q-18,
                                   floor_through=L))
    result = dict(guard_residue=rho, guard_modulus=2**20,
                  input_word=A, output_word=P,
                  donor="(6561*n+2817)/8192", actual_guard_examples=guard_rows,
                  variable_run_tests=variable_tests, generic_first_exit_merges=merges,
                  generic_first_exit_survivors=surviving,
                  actual_compression_tests=compression_tests,
                  late_price_counterexample=dict(n=original, x=late,
                                                donor=int(donor), pullback=str(pullback)),
                  complete_history_controls=controls,
                  primitive_half_hard_family=hard_rows,
                  primitive_half_pole_family=half_pole_rows)
    return result


def main():
    evidence_parser(__doc__).parse_args()
    checks = Checker()
    try:
        result = run_checks()
        checks.check('entire A cylinder, variable-run mergers and map controls',
                     result['guard_residue'] == 1026719 and
                     result['variable_run_tests'] == 32)
        checks.check('late original price and pullback counterexample',
                     result['late_price_counterexample']['donor'] == 822303 and
                     result['late_price_counterexample']['pullback'] == '1644605/3')
        checks.check('actual half-source branches',
                     result['generic_first_exit_merges'] == 500 and
                     result['generic_first_exit_survivors'] == 499 and
                     result['actual_compression_tests'] == 3992)
        controls = result['complete_history_controls']
        checks.check('complete 27 and 23547 controls',
                     [row['first_descent'] for row in controls] == [59, 18] and
                     not controls[0]['priced_mergers'] and
                     [row['h'] for row in controls[1]['priced_mergers']] == [14145, 21218])
        checks.check('terminal and complete-envelope continuation controls',
                     len(result['primitive_half_hard_family']) == 7 and
                     len(result['primitive_half_pole_family']) == 4)
        print('Minimum A source, smaller original, common endpoint:',
              result['actual_guard_examples'][0])
        print('Late-price control:', result['late_price_counterexample'])
    except (ArithmeticError, RuntimeError, TypeError, ValueError) as error:
        checks.check('exact certificates complete without failure', False, str(error))
    return checks.finish()


if __name__ == '__main__':
    sys.exit(main())
