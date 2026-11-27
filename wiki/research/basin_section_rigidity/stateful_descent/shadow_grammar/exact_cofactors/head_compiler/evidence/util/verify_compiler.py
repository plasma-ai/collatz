"""Independent literal replay of the new variable-run capture productions."""
from fractions import Fraction as F
import json


def require(ok, message):
    if not ok:
        raise ValueError(message)


def S(x):
    return (3*x+1)//2 if x % 2 else 3*x//4 if x % 4 == 0 else (x-2)//4


def inv(x, c):
    if c == 'P':
        y = 4*x+2
    elif c == 'U':
        require(x % 3 == 0, 'actual U guard')
        y = 4*x//3
    else:
        require(c == 'V' and x % 3 == 2, 'actual V guard')
        y = (2*x-1)//3
    require(y >= 0 and S(y) == x, 'literal inverse edge')
    return y


def valuation(x, p):
    require(x > 0, 'valuation domain')
    k = 0
    while x % p == 0:
        x //= p
        k += 1
    return k


def literal(x, word):
    for c in word:
        actual = 'o' if x % 2 else 'u' if x % 4 == 0 else 'p'
        require(c == actual, ('actual forward guard', c, actual, x))
        x = S(x)
    return x


def run_inverse(x, word):
    for c in word:
        x = inv(x, c)
    return x


def matrix(word):
    a, b = F(1), F(0)
    formulas = {'o': (F(3, 2), F(1, 2)), 'u': (F(3, 4), F(0)),
                'p': (F(1, 4), F(-1, 2)), 'P': (F(4), F(2)),
                'U': (F(4, 3), F(0)), 'V': (F(2, 3), F(-1, 3))}
    for c in word:
        aa, bb = formulas[c]
        a, b = aa*a, aa*b+bb
    return a, b


def crt_q(t, K, guard):
    q0 = ((guard+1)*pow(3**t, -1, 512)) % 512
    modulus = 3**(K+1)
    q1 = ((3**K-1)*pow(2**(t-1), -1, modulus)) % modulus
    q = q0+512*((q1-q0)*pow(512, -1, modulus) % modulus)
    require(q > 0 and q % 2, 'odd positive unit')
    return q


def main():
    rows = [('uoppu', 'PVUVVU', 'PV', 2, 236, 1, (F(2, 3), F(-1))),
            ('poppu', 'PVUVVU', 'P', 3, 198, 0, (F(1, 2), F(-3, 2)))]
    checked = 0
    examples = []
    for g, H, J, offset, guard, aJ, expected in rows:
        for t in range(offset, 33):
            G = H+'V'*(t-offset)+J
            require(matrix('o'*t+g+G) == expected, 'full affine identity')
            for K in range(aJ, 21):
                q = crt_q(t, K, guard)
                x = 2**t*q-1
                require(valuation(x+3, 2) == 1 and valuation(x+3, 3) == K,
                        'original boundary address')
                r = K//2
                original = (x+3)//9**r*8**r-3
                require(literal(original, 'ou'*r) == x, 'original packet')
                meeting = literal(x, 'o'*t+g)
                end = run_inverse(meeting, G)
                require(end+3 == expected[0]*(x+3), 'shifted endpoint')
                Knew = K-aJ
                tail = 'UV'*(Knew//2)
                owner = run_inverse(end, tail)
                require(0 <= owner < original, 'unchanged-original payment')
                y = owner
                for _ in G+tail:
                    y = S(y)
                require(y == meeting, 'common future independently replayed')
                checked += 1
                if t in (offset, 32) and K in (aJ, 20):
                    examples.append(dict(g=g, t=t, K=K, original=original,
                                         owner=owner, ratio=str(F(owner+3, original+3))))
    # The native controls fail the literal + section identity at UV(6)=5.
    def basin(x, a, c):
        seen = {}
        values = []
        while x not in seen:
            require(len(values) < 10000, 'unresolved control orbit')
            seen[x] = len(values)
            values.append(x)
            x = x//2 if x % 2 == 0 else (a*x+c)//2
        return min(values[seen[x]:])
    require(run_inverse(6, 'UV') == 5, 'plus section identity')
    native = {'minus': [basin(20, 3, -1), basin(17, 3, -1)],
              'five': [basin(20, 5, 1), basin(17, 5, 1)]}
    require(native == {'minus': [5, 17], 'five': [13, 17]}, 'literal control split')
    # Literal calibration fixtures are unchanged and retain one original throughout.
    for j in range(1001):
        n = 6+9*j
        owner = run_inverse(n, 'UV')
        require(owner == (8*n-3)//9 and owner < n, '6 mod 9 fixture')
    require(run_inverse(135, 'UUUV') == 213, '135 fixture')
    require(run_inverse(1215, 'UUUUUVV') == 2275, '1215 fixture')
    require(S(inv(3, 'U')) == 3, '3 to 4 to 3 cancellation')
    x = 135135
    runs = 0
    was_odd = False
    for _ in range(117):
        odd = bool(x % 2)
        if odd and not was_odd:
            runs += 1
        was_odd = odd
        x = S(x)
    y = 84717
    for _ in range(3):
        y = S(y)
    require(x == y == 142961 and runs == 28, 'complete-union fixture')
    require(literal(93, 'ouop') == 39, 'unchanged original 93')
    print(json.dumps(dict(literal_certificates=checked, examples=examples,
                         native_controls=native,
                         original_fixture=dict(n=135135, forward=117, owner=84717,
                                               inverse=3, meeting=x, odd_runs=runs)), indent=2))


if __name__ == '__main__':
    main()
