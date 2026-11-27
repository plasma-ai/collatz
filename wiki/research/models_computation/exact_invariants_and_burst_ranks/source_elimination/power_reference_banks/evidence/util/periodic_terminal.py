"""All preload and repetition counts for four fixed inverse motifs.

At each specified actual head test E^a W^m for every a>=0 and m>=1.
The motifs have negative fixed points -5,-7,-10,-17. Hensel growth,
not a search ceiling, must close every no-payer verdict.
"""
import json
import time
from fractions import Fraction as F
from pathlib import Path
from head_terminal import N, THETA, power2, sign, need

HERE=Path(__file__).resolve().parent.parent/'output'
HERE.mkdir(parents=True,exist_ok=True)


def block(word):
    C = o = 0
    for letter in word:
        C *= 2
        if letter == 'O':
            C += 3**o
            o += 1
        else:
            need(letter == 'E', 'declared inverse alphabet')
    l = len(word)
    Q = 3**o-2**l
    need(Q > 0 and C % 3 != 0, 'contracting motif with a ternary unit constant')
    return l, o, C, Q


def solve(A, B, k, word):
    D = 3**k
    l, o, C, Q = block(word)
    c = F(C, Q)
    need(sign(F(A, D)-THETA, F(B, D)+F(400, 729)) >= 0, 'head at least n+1')
    need(sign(F(A, D), F(B, D)-3*c) >= 0, 'head at least three times fixed-point magnitude')
    precision = N.bit_length()*2//3+64
    modulus = 3**precision
    raw = (A*power2(precision+k)+B) % (modulus*D)
    need(raw % D == 0, 'head integral at full precision')
    y = raw//D
    price_tests = []
    payers = []

    def price(a, m):
        v = o*m
        need((Q*pow(2, a, 3**v)*(y % 3**v)+C) % 3**v == 0,
             'entire repeated inverse word native')
        qa = F(2**(a+l*m)*A, D*3**v)
        qb = (F(2**(l*m), 3**v)*(F(2**a*B, D)+c)-c)
        relation = sign(qa-THETA, qb+F(1129, 729))
        row = {'a': a, 'm': m, 'v': v, 'relation_q_to_n': relation}
        price_tests.append(row)
        if relation < 0:
            payers.append(row)

    # With no preload, all repeats are native exactly up to floor(V/o).
    z0 = (Q*y+C) % modulus
    need(z0 != 0, 'unresolved zero residue is not a valuation verdict')
    V = 0
    while z0 % 3 == 0:
        z0 //= 3
        V += 1
    if V >= o:
        price(0, V//o)
    if y % 3 == 0:
        return {'word': word, 'A': A, 'B': B, 'k': k, 'fixed_point': str(-c),
                'complete': True, 'closed': {'reason': '3 divides y but not C'},
                'price_tests': price_tests, 'payers': payers}

    # q<n implies a<o*m and m<N+bit_length(Q+C). The least positive
    # admissible a grows monotonically, so it suffices that it reaches
    # o*(N+bit_length(Q+C)). Every other solution a is larger.
    cutoff = o*(N+(Q+C).bit_length())
    target = (-C*pow(Q*y, -1, 3)) % 3
    a = 1 if target == 2 else 2
    period = 2
    power = 3
    z = Q*y*pow(2, a, modulus) % modulus
    g = 4
    digits = []
    checkpoints = []
    closed = None
    for v in range(1, precision+1):
        need((z+C) % power == 0 and 1 <= a <= period, 'least positive preload exponent')
        if a >= cutoff:
            closed = {'v': v, 'a_bits': a.bit_length(),
                      'reason': 'least a reaches the exact global price cutoff'}
            break
        if v % o == 0 and a < v:
            price(a, v//o)
        if v <= 6 or v % 1000 == 0:
            direct_raw = (A*power2(v+k)+B) % (power*D)
            need(direct_raw % D == 0 and
                 (Q*pow(2, a, power)*(direct_raw//D)+C) % power == 0,
                 'independent complete guard replay')
            checkpoints.append({'v': v, 'a_bits': a.bit_length()})
        if v == precision:
            break
        nextpower = 3*power
        choices = [digit for digit in range(3)
                   if ((z % nextpower)*pow(g, digit, nextpower)+C) % nextpower == 0]
        need(len(choices) == 1, 'unique ternary Hensel digit')
        digit = choices[0]
        digits.append(digit)
        a += digit*period
        z = z*pow(g, digit, modulus) % modulus
        g = pow(g, 3, modulus)
        period *= 3
        power = nextpower
    need(closed is not None, 'precision ceiling without proof of all-parameter closure')
    direct_raw = (A*power2(v+k)+B) % (power*D)
    need(direct_raw % D == 0 and
         (Q*pow(2, a, power)*(direct_raw//D)+C) % power == 0,
         'final independent guard replay')
    return {'word': word, 'A': A, 'B': B, 'k': k, 'fixed_point': str(-c),
            'complete': True, 'closed': closed, 'lift_digits': digits,
            'price_tests': price_tests, 'payers': payers, 'checkpoints': checkpoints}


def literal_controls(words):
    checked = positive = 0
    for word in words:
        l, o, C, Q = block(word)
        for y in range(1, 101):
            for a in range(4):
                for m in range(1, 4):
                    x = 2**a*y
                    native = True
                    for letter in word*m:
                        if letter == 'E':
                            x *= 2
                        elif x % 3 == 2:
                            x = (2*x-1)//3
                        else:
                            native = False
                            break
                    guard = (Q*2**a*y+C) % 3**(o*m) == 0
                    need(guard == native, 'literal native guard equivalence')
                    if native:
                        value = F(2**(l*m), 3**(o*m))*(2**a*y+F(C,Q))-F(C,Q)
                        need(value == x and x >= 1, 'literal repeated affine value')
                        positive += 1
                    checked += 1
    return {'panels': checked, 'native_panels': positive}


if __name__ == '__main__':
    started = time.monotonic()
    words = ['EOO', 'OEO', 'OOE', 'EEEOOOEOOOO']
    controls = literal_controls(words)
    data = json.loads((HERE/'integer_heads.json').read_text())
    bases = set()
    for row in data['rows']:
        A, B = row['A'], row['B']
        while A % 2 == 0 and B % 2 == 0:
            A //= 2
            B //= 2
        bases.add((A, B))
    rows = []
    for A, B in sorted(bases):
        for word in words:
            row = solve(A, B, 7, word)
            rows.append(row)
            print(json.dumps({'case': len(rows), 'word': word, 'A': A, 'B': B,
                              'closed': row['closed'], 'price_tests': row['price_tests'],
                              'payers': row['payers'], 'seconds': time.monotonic()-started}), flush=True)
    result = {'scope': 'all a>=0,m>=1 for E^a W^m at the stated finite head panel and four motifs',
              'controls': controls, 'rows': rows, 'seconds': time.monotonic()-started}
    (HERE/'periodic_terminal.json').write_text(json.dumps(result, indent=2)+'\n')
