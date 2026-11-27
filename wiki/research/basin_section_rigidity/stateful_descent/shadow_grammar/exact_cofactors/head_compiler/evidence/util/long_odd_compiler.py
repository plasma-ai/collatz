"""Find an unbounded-in-t cycle-head compiler after o^t.

If H g(0)=0 in v=-(x+1), d=(bH-aH)-(bg-ag), and J takes
2^(d+1) to 2, then H V^(t+ag-aH) J returns f(-3) to -3 for f=o^t g.
The weight change is 2d+ch(J), independent of t.
"""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import importlib.util
import json
import sys

UTIL = Path(__file__).resolve().parents[3] / 'evidence/util/exact_heads.py'
spec = importlib.util.spec_from_file_location('exact_heads', UTIL)
E = importlib.util.module_from_spec(spec)
spec.loader.exec_module(E)


def require(ok, message):
    if not ok:
        raise ValueError(message)


def counts(w):
    return tuple(sum(E.AB[c][i] for c in w) for i in (0, 1))


def guard(g):
    a = b = c = r = 0
    for letter in g:
        s = 1 if letter == 'o' else 2
        wanted = {'o': 1, 'u': 0, 'p': 2}[letter]
        r = ((wanted*2**b-c)*pow(3**a, -1, 2**(b+s))) % 2**(b+s)
        if letter == 'o':
            c = 3*c+2**b
            a += 1
        elif letter == 'u':
            c *= 3
            a += 1
        else:
            c -= 2**(b+1)
        b += s
    return r, b


def dlog3(target, bits):
    require(bits >= 3, 'dlog modulus')
    target %= 2**bits
    if target % 8 not in (1, 3):
        return None
    e = 0 if target % 8 == 1 else 1
    for b in range(3, bits):
        options = [ee for ee in (e, e+2**(b-2))
                   if pow(3, ee, 2**(b+1)) == target % 2**(b+1)]
        require(len(options) == 1, 'unique exponent lift')
        e = options[0]
    return e


def actual_class(r):
    residue, bits = guard(r['g'])
    if bits < 3:
        return None
    h = bits-1
    modulus = 2**bits
    Bmod = ((pow(3, 2**h, 2**(h+2+bits))-1)//2**(h+2)) % modulus
    require(Bmod % 2 == 1, 'odd full cofactor')
    target = (residue+1)*pow(Bmod, -1, modulus) % modulus
    e = dlog3(target, bits)
    if e is None:
        return None
    period = 2**(bits-2)
    return dict(guard=residue, bits=bits, Bmod=Bmod,
                h_residue=(e-3) % period, h_period=period,
                h_min=max(1, bits-1, r['min_t']-3))


def tail_candidates(depth):
    found = []
    first_algebraic = None
    for length in range(1, depth+1):
        for first in 'up':
            for rest in product('oup', repeat=length-1):
                g = first+''.join(rest)
                v = Q(0)
                for c in g:
                    v = E.F[c](v)
                ag, bg = counts(g)
                for aH, H in E.zero_spectrum(v.numerator, v.denominator.bit_length()-1):
                    _, bH = counts(H)
                    d = (bH-aH)-(bg-ag)
                    if d >= 0:
                        continue
                    start = Q(2)**(d+1)
                    J = E.head(start.numerator, start.denominator.bit_length()-1, -2*d-1)
                    if J is None:
                        continue
                    require(E.replay(v, H) == 0, 'zero head')
                    require(E.replay(start, J) == 2, 'finishing head')
                    change = 2*d+sum(E.C[c] for c in J)
                    require(change < 0, 'payment')
                    row = dict(g=g, H=H, J=J, ag=ag, bg=bg, aH=aH, bH=bH,
                               d=d, change=change, min_t=max(0, aH-ag))
                    # Replay symbolic shadows for many independent t, including
                    # beyond the discovery word length.
                    for t in (max(0, aH-ag), max(0, aH-ag)+1, 40, 100):
                        G = H+'V'*(t+ag-aH)+J
                        require(E.replay(E.state('o'*t+g), G) == 2, 'compiler identity')
                    if first_algebraic is None:
                        first_algebraic = length
                    cl = actual_class(row)
                    if cl:
                        row['class'] = cl
                        found.append(row)
        if found:
            return dict(first_algebraic_length=first_algebraic,
                        first_guarded_length=length, candidates=found)
    return dict(first_length=None, searched_through=depth, candidates=[])


def actual_tail(h, tail):
    # For large h, the already proved odd-run formula makes it unnecessary
    # to compute at h binary digits. The cofactor recurrence stabilizes at
    # the tail's precision and gives the exact residue of the actual peak.
    if h > 512:
        bits = sum(E.AB[c][1] for c in tail)
        modulus = 2**bits
        B = 1
        for j in range(1, min(h, bits-1)):
            B = B*(1+2**(j+1)*B) % modulus
        x = (pow(3, h+3, modulus)*B-1) % modulus
        for c in tail:
            literal = 'o' if x % 2 else 'u' if x % 4 == 0 else 'p'
            if literal != c:
                return False
            if c == 'o':
                x = (3*x+1)//2
                bits -= 1
            elif c == 'u':
                x = 3*x//4
                bits -= 2
            else:
                x = (x-2)//4
                bits -= 2
            x %= 2**bits
        return True
    # Independent direct modular replay at manageable h.
    t = h+3
    bits = t+sum(E.AB[c][1] for c in tail)+3
    x = (2*pow(3, 2**h, 2**bits)-3) % 2**bits
    for c in 'o'*t+tail:
        literal = 'o' if x % 2 else 'u' if x % 4 == 0 else 'p'
        if literal != c:
            return False
        if c == 'o':
            x = (3*x+1)//2
            bits -= 1
        elif c == 'u':
            x = 3*x//4
            bits -= 2
        else:
            x = (x-2)//4
            bits -= 2
        x %= 2**bits
    return True


if __name__ == '__main__':
    result = tail_candidates(int(sys.argv[1]))
    for r in result['candidates']:
        r['actual_h_through_512'] = [h for h in range(1, 513)
                                     if h+3 >= r['min_t'] and actual_tail(h, r['g'])]
    print(json.dumps(result, indent=2))
