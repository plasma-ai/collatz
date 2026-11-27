"""Consume the compiled certificates independently of the head search."""
from fractions import Fraction as F
from pathlib import Path
import json


def require(ok, message):
    if not ok:
        raise ValueError(message)


AB = {'o': (1, 1), 'u': (1, 2), 'p': (0, 2),
      'V': (1, 1), 'U': (1, 2), 'P': (0, 2)}


def counts(word):
    return tuple(sum(AB[c][i] for c in word) for i in (0, 1))


def formal(v, word):
    for c in word:
        if c == 'o':
            v *= F(3, 2)
        elif c == 'u':
            v = (3*v-1)/4
        else:
            require(c == 'p', 'forward letter')
            v = (v-1)/4
    return v


def dyadic(v, word):
    for c in word:
        a, b = v.numerator, v.denominator
        require(b & (b-1) == 0, 'dyadic input')
        if c == 'P':
            v = 4*v+1
        elif c == 'U':
            require((4*a+b) % 3 == 0, 'dyadic U guard')
            v = (4*v+1)/3
        else:
            require(c == 'V' and a % 3 == 0, 'dyadic V guard')
            v *= F(2, 3)
    return v


def literal_tail(x, word):
    for c in word:
        actual = 'o' if x % 2 else 'u' if x % 4 == 0 else 'p'
        require(c == actual, 'literal tail guard')
        x = (3*x+1)//2 if c == 'o' else 3*x//4 if c == 'u' else (x-2)//4
    return x


def main():
    data = json.loads((Path(__file__).resolve().parents[1] / 'assets/coverage_10.json').read_text())
    keys = set()
    measure = F(0)
    for row in data['classes']:
        g, H, J = row['g'], row['H'], row['J']
        ag, bg = counts(g)
        aH, bH = counts(H)
        aJ, bJ = counts(J)
        d = (bH-aH)-(bg-ag)
        require((ag, bg, aH, bH, d) == (row['ag'], row['bg'], row['aH'], row['bH'], row['d']), 'counts')
        require(dyadic(formal(F(0), g), H) == 0, 'zero head')
        require(dyadic(F(2)**(d+1), J) == 2, 'finishing head')
        change = 2*d+2*bJ-3*aJ
        require(change == row['change'] < 0, 'strict weight change')
        require(bg <= 20 and 19+3+ag-aH >= 0 and 2**19 >= aJ, 'uniform reserve')
        require(1+d+bJ >= 0, 'binary exponent nonnegative')
        for t in (max(0, aH-ag), max(0, aH-ag)+1, 64):
            G = H+'V'*(t+ag-aH)+J
            require(dyadic(formal(F(2), 'o'*t+g), G) == 2, 'compiled shadow replay')
        cl = row['class']
        require(cl['bits'] == bg, 'guard precision')
        modulus = 2**bg
        r = cl['guard']
        literal_tail(r+modulus, g)
        literal_tail(r+2*modulus, g)
        B = 1
        for j in range(1, bg-1):
            B = B*(1+2**(j+1)*B) % modulus
        require(B == cl['Bmod'], 'full cofactor residue')
        period = cl['h_period']
        require(period == 2**(bg-2), 'exponent period')
        require(pow(3, period, modulus) == 1, 'period check')
        h0 = cl['h_residue']
        require((pow(3, h0+3, modulus)*B-1) % modulus == r, 'class guard')
        e = period.bit_length()-1
        key = (e, h0)
        require(key not in keys, 'duplicate class')
        keys.add(key)
        measure += F(1, period)
    for e, r in keys:
        require(all((j, r % 2**j) not in keys for j in range(e)), 'disjoint class antichain')
    require(len(keys) == 524 and measure == F(5669, 65536), 'catalogue total')
    print(json.dumps(dict(checked_classes=len(keys), dyadic_measure=str(measure),
                          uniform_h_min=19, independent_search=False), indent=2))


if __name__ == '__main__':
    main()
