"""Exact literal replays for the shadow-cover correction and exit repair."""
import json
from fractions import Fraction as F
from pathlib import Path


def require(ok, message):
    if not ok:
        raise ValueError(message)


def letter(x):
    return 'o' if x % 2 else ('u' if x % 4 == 0 else 'p')


def forward(x, c):
    return {'o': lambda: (3*x+1)/2,
            'u': lambda: 3*x/4,
            'p': lambda: (x-2)/4}[c]()


def step(x):
    c = letter(x)
    return (3*x+1)//2 if c == 'o' else (3*x//4 if c == 'u' else (x-2)//4)


def inverse(x, c):
    r = x.numerator * pow(x.denominator, -1, 3) % 3
    require(c == 'P' or (c == 'U' and r == 0) or (c == 'V' and r == 2),
            ('inverse guard', x, c))
    return {'P': lambda: 4*x+2,
            'U': lambda: 4*x/3,
            'V': lambda: (2*x-1)/3}[c]()


def all_first_integers(z):
    stack = [(z, '', 0, 0)]
    out = []
    while stack:
        x, w, e, f = stack.pop()
        if x.denominator == 1:
            if x in (-1, -3, -4):
                out.append((int(x), w, e, f))
            continue
        # No pruning: denominator reduction alone makes this test finite.
        r = x.numerator * pow(x.denominator, -1, 3) % 3
        opts = ['P'] + (['U'] if r == 0 else ['V'] if r == 2 else [])
        for c in opts:
            y = inverse(x, c)
            require(y.denominator < x.denominator, 'denominator did not decrease')
            stack.append((y, w+c, e+(1 if c == 'V' else 2), f+(c != 'P')))
    return out


def repair(q, t, H):
    n = q*8**t-3
    x = n
    for _ in range(2*t):
        x = step(x)
    require(x == q*9**t-3, 'packet')
    word = 'p'+'o'*H+'p'
    gamma = F(-3)
    for c in word:
        require(letter(x) == c, ('forward guard', q, t, H, c, x))
        x = step(x)
        gamma = forward(gamma, c)
    W = 'U'+'V'*(H-1)+'UPV'+'UV'*(t-1)
    y, z = F(x), gamma
    for c in W:
        y, z = inverse(y, c), inverse(z, c)
        require(y.denominator == 1 and y >= 0, 'literal endpoint')
    expected = q*8**t//2-3
    require(z == -3 and y == expected and 0 <= y < n, 'repair endpoint')
    replay = int(y)
    for _ in W:
        replay = step(replay)
    require(replay == x, 'repair meeting')
    return dict(q=str(q), t=t, H=H, forward=2*t+len(word), inverse=len(W))


def main():
    chain = []
    for j in range(19):
        z = -1-F(3**j, 2**(j+2))
        paths = all_first_integers(z)
        for target, w, e, f in paths:
            require(target != -1, 'unexpected A return')
            if target == -4:
                w, e, f = w+'V', e+1, f+1
            rho = F(2**e, 3**f)*F(3**j, 2**(j+2))
            require(rho*F(9,8)**(-((j-f)//2)) >= 1, 'unexpected B surplus')
        chain.append(dict(j=j, first_target_paths=len(paths)))
    # Every t=0 residue cylinder has the displayed bad prefix.
    for K in range(1, 50):
        require(pow(9, 2**K, 2**(K+4)) == 1+2**(K+3), '9 order')
    repaired = []
    # Realize every H without pretending that t=2**H is a small integer.
    for H in range(1, 101):
        A = pow(3, 1-H, 4)  # 3**H*A = 3 mod 4
        modulus = 2**(H+4)
        for t in (1, 2, 3, 7):
            q = ((1+2**(H+2)*A)*pow(9, -t, modulus)) % modulus
            repaired.append(repair(q, t, H))
    for h in range(0, 13, 2):
        repaired.append(repair(1, 2**h, h+1))
    delayed = []
    for H in range(1, 21):
        A = pow(3, 1-H, 4)
        modulus = 2**(H+4)
        for t in (1, 2, 3):
            q0 = ((1+2**(H+2)*A)*pow(9, -t, modulus)) % modulus
            q3 = 48*pow(8, -t, 81) % 81
            q = q0+modulus*((q3-q0)*pow(modulus, -1, 81) % 81)
            x = q*8**t-3
            require((64*x-45) % 81 == 0, 'delayed integer')
            N = (64*x-45)//81
            current = N
            for c in 'oouu':
                require(letter(current) == c, 'delayed guard')
                current = step(current)
            require(current == x, 'delayed endpoint')
            row = repair(q, t, H)
            m = (x-3)//2
            require(0 <= m < N, 'original delayed threshold')
            row['earlier_original'] = str(N)
            delayed.append(row)
    # One unchanged finite original and a complete known common future.
    x, y = 135135, 84717
    odd_runs, previous_odd = 0, False
    for _ in range(117):
        now_odd = bool(x % 2)
        odd_runs += now_odd and not previous_odd
        previous_odd = now_odd
        x = step(x)
    for _ in range(3):
        y = step(y)
    require(x == y == 142961, 'large calibration')
    require(odd_runs == 28, 'large calibration odd runs')
    require(inverse(F(3), 'U') == 4 and step(4) == 3, 'cancellation fixture')
    require(step(3) == 5 and inverse(F(5), 'V') == 3, 'second cancellation fixture')
    for n, W, expected in ((6, 'UV', 5), (135, 'UUUV', 213),
                           (1215, 'UUUUUVV', 2275)):
        z = F(n)
        for c in W:
            z = inverse(z, c)
        require(z == expected, 'inverse calibration')
    controls = []
    for a, c, expected in ((3, -1, (5, 17)), (5, 1, (13, 17))):
        minima = []
        for start in (20, 17):
            seen, values, z = {}, [], start
            while z not in seen:
                require(len(values) < 10000, 'uncompleted native control')
                seen[z] = len(values)
                values.append(z)
                z = z//2 if z % 2 == 0 else (a*z+c)//2
            minima.append(min(values[seen[z]:]))
        require(tuple(minima) == expected, 'native control separation')
        controls.append(dict(a=a, c=c, minima=minima))
    out = dict(chain=chain, repaired_count=len(repaired), repaired=repaired,
               delayed=delayed, controls=controls, calibration=True)
    (Path(__file__).resolve().parents[1] / 'output' / 'first_tests.json').write_text(json.dumps(out, indent=2)+'\n')
    print('passed: unpruned chain j<=18; 407 packet and 60 delayed repairs; calibrations and native controls')


if __name__ == '__main__':
    main()
