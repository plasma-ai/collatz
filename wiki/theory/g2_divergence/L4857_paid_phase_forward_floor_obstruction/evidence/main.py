"""Exact certificates for L4857's loop-inserted forward-floor obstruction.

Run from the repository root using the command on the claim card.
Full and --quick check the same fixed words, rational shadows, insertion
threshold 86 and five ordinary finite lifts (q=1,2,10,100,500). Symbolic
convergent completions certify integrality modulo 3^S and a strict size
bound without expanding the huge terminal power of two. Complete input
depths are recomputed from the full eventually periodic tapes. All inputs
are below; no files, caches or prior successful outputs are consumed.
"""

import sys
from fractions import Fraction as F

from tools import Checker, evidence_parser

def need(p, msg):
    if not p:
        raise ValueError(msg)


def step(x, mult=3, sign=1):
    e = x.numerator % 2
    return (mult*x+sign)/2 if e else x/2


def word(x, n, mult=3, sign=1):
    ans = ""
    for _ in range(n):
        ans += str(x.numerator % 2)
        x = step(x, mult, sign)
    return ans, x


def coefficients(w, mult=3, sign=1):
    s, c = 0, 0
    for i, e in enumerate(w):
        if e == "1":
            s += 1
            c = mult*c+sign*2**i
    return F(mult**s, 2**len(w)), F(c, 2**len(w))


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


H = '1111101110001111110011000'
E = '00001001010011100'
V = '11110111000'
CYCLE = '011101'
POLE = '01010000'


def g0(x):
    return (334611*x-565407437)/2**25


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


def shadow(r):
    output = -17-13*F(2048, 2187)**r
    source = (2**25*output+565407437)/334611
    return source, output


def run_checks():
    hp, hc = coefficients(H)
    need((hp, hc+17) == (F(2187, 17)*F(334611, 2**25),
         F(2187, 17)*(F(-565407437, 2**25)+17)), 'complete H affine identity')
    need(word(F(-28720,17),len(E)) == (E,F(-146,17)), 'fixed exit identity')
    need(word(F(-146,17),len(CYCLE)) == (CYCLE,F(-146,17)), 'fixed terminal cycle')
    need(len(H) == 25 and H.count("1") == 16, "original guard")
    need(word(F(-17), len(V)) == (V, F(-17)), "inserted common cycle")
    need(prefix_min(H)[0] == prefix_min(V)[0] == 1, "initial loop floors")
    need(F(3**CYCLE.count("1"), 2**len(CYCLE)) > 1, "terminal loop gain")
    need(prefix_min(CYCLE)[0] == F(1,2) and
         prefix_min(E+CYCLE)[0] == F(3**6,2**18), "exact exit debt")
    r = 86
    need(prefix_min(H+V*r+E+CYCLE)[0] == 1, "fixed insertion count pays the floor")
    for tested_r in (r-1,r):
        need(prefix_min(H+V*tested_r+E+CYCLE)[0] ==
             min(F(1),F(3**(7*tested_r+22),2**(11*tested_r+43))),
             "closed prefix minimum formula")
    root, output = shadow(r)
    pre = H+V*r+E
    output_pre = V*r+POLE
    need(word(root, len(pre)) == (pre, F(-146, 17)), "pumped input shadow")
    need(g0(root) == output, "same original G formula")
    need(word(output, len(output_pre)) == (output_pre, F(-1)), "pumped output pole")
    need(D_periodic(pre, CYCLE) == 15, "pumped full shadow envelope")
    need(prefix_min(H+V*(r-1)+E+CYCLE)[0] < 1, "minimal insertion count")
    rows = []
    for q in (1, 2, 10, 100, 500):
        w = pre+CYCLE*q
        L, s = len(w), w.count("1")
        p, c = coefficients(w)
        carry = c*2**L
        need(carry.denominator == 1, "integer carry")
        carry = int(carry)
        need(prefix_min(w)[0] == 1, "all source multipliers noncontracting")
        residue = -carry*pow(3**s, -1, 2**L) % 2**L
        n = residue+2**L
        m = g0(F(n))
        need(m.denominator == 1 and 0 < 100*m < n, "paid ordinary original")
        need(word(F(n), L)[0] == w, "actual positive input prefix")
        burst = L-25-len(output_pre)
        need(burst == 9+6*q, "clock loss through the inserted loops")
        need(word(m, len(output_pre)+burst)[0] == output_pre+"1"*burst,
             "same original output has pole burst")
        x = F(n)
        for bit in w:
            need(x >= n, "positive source floor throughout actual prefix")
            x = (3*x+1)/2 if bit == "1" else x/2
        need(x >= n, "positive source endpoint floor")
        # No huge integer is expanded: a terminal power of two gives an
        # exact ordinary positive convergent completion and full D = 15.
        modulus = 3**s
        target = carry*pow(2**L, -1, modulus) % modulus
        z = log2_mod3(target, s)
        period = 2*3**(s-1)
        bound = carry+3**s*2**(L+2)
        while z < 1 or L+z <= bound.bit_length():
            z += period
        need(pow(2, L+z, modulus) == carry % modulus,
             "symbolic convergent completion integrality")
        need(L+z > bound.bit_length(), "symbolic completion positivity and size")
        need(D_periodic(w+"0", "10") == 15,
             "full envelope before additional terminal zeros")
        # Extra zeros cannot increase this complete envelope; after them
        # the one-runs have length one and occur after the displayed prefix.
        rows.append(dict(q=q, length=L, output_pole_time=len(output_pre),
                         output_burst=burst, output_D_lower=3*burst-2*len(output_pre),
                         input_D=15, floor_through=L,
                         terminal_zero_length_digits=len(str(z))))
    return rows


def main():
    evidence_parser(__doc__).parse_args()
    checks = Checker()
    try:
        rows = run_checks()
        checks.check('shadows, loop threshold, finite lifts and symbolic completions',
                     len(rows) == 5 and all(row['input_D'] == 15 for row in rows))
        checks.check('largest retained witness has claimed horizon and depth',
                     rows[-1]['floor_through'] == 3988 and
                     rows[-1]['output_D_lower'] == 7119)
        print('q, input floor horizon, full input D, output D lower bound:')
        for row in rows:
            print(row['q'], row['floor_through'], row['input_D'], row['output_D_lower'])
    except (ArithmeticError, RuntimeError, TypeError, ValueError) as error:
        checks.check('exact certificates complete without failure', False, str(error))
    return checks.finish()


if __name__ == '__main__':
    sys.exit(main())
