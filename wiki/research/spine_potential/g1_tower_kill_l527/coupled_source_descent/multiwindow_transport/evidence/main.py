"""Exact finite controls for the capped run minimum and full bank transport.

Default: every declared range, exact integers/Fractions, no external inputs.
The written proofs supply the all-parameter conclusions. No H1 realization,
eventual conductor growth, or complete uncapped head search is asserted.
"""

from fractions import Fraction as F
from itertools import product
from math import isqrt
from random import Random

from tools import Checker, evidence_parser

CHECKER = Checker(quiet=True)


def require(condition, message):
    if not CHECKER.check(message, bool(condition)):
        raise RuntimeError(message)


def step(x, multiplier=3, offset=1):
    return (multiplier*x+offset)//2 if x & 1 else x//2


def trajectory(x, length):
    out = [x]
    for _ in range(length):
        x = step(x)
        out.append(x)
    return out


def row(letters):
    odds = carry = 0
    for j, bit in enumerate(letters):
        if bit:
            odds += 1
            carry *= 3
        else:
            carry += 2**j
    return odds, carry


def v3(n):
    require(n > 0, "positive valuation input")
    out = 0
    while n % 3 == 0:
        n //= 3
        out += 1
    return out


def carry_and_floor():
    for length in range(9):
        for letters in product((0, 1), repeat=length):
            p, carry = row(letters)
            require(F(carry, 3**p) <= 2**(length-p)-1,
                    "normalized even carry bound")
    nodes = 0
    for d in range(1, 6):
        for m in range(1, 16):
            stack = [(3**d*m, 0, 0, 0)]
            while stack:
                y, length, p, e = stack.pop()
                require(y >= 2**e*(2**p*3**(d-p)*m-1)+1,
                        "full capped source floor")
                require(y >= 2**d*m, "run start minimum")
                require((y == 2**d*m) == (p == d and e == 0),
                        "unique equality word")
                nodes += 1
                if length == d+7:
                    continue
                if p < d and y % 3 == 0:
                    stack.append((2*y//3, length+1, p+1, e))
                stack.append((2*y-1, length+1, p, e+1))
    print(f"Sharp run-floor finite nodes: {nodes}")


def transport(m, mp, D, K, toll, r, c, X):
    require(m % 2 == mp % 2 == 1 and min(m, mp) > 0,
            "positive odd bank inputs")
    require(2**K*mp == 3**D*m+toll, "complete bank equation")
    require(X == F(3)**(-r)*m+c and X > 0,
            "actual companion and whole offset")
    z = c-F(3)**(-r-D)*toll
    q = 0
    actual = X
    shadow = z
    for _ in range(K):
        require(shadow.denominator % 2 == 1, "odd shadow denominator")
        bit = shadow.numerator % 2
        require(bit == actual % 2, "every shared shadow parity")
        q += bit
        shadow = (3*shadow+1)/2 if bit else shadow/2
        actual = step(actual)
    rp = r+D-q
    require(actual == F(3)**(-rp)*mp+shadow, "full next companion state")
    nu = v3(toll)
    if r >= 0 and (F(3)**r*c).denominator == 1 and nu < D:
        require(shadow.denominator == 3**max(r+D-nu-q, 0),
                "exact reduced shadow conductor")
    return rp, shadow, q, actual


def general_resets():
    valuations = set()
    for D, K, m, mp in product(range(1, 5), range(1, 6),
                               (1, 3, 5), (1, 3, 5, 9, 15, 27)):
        toll = 2**K*mp-3**D*m
        if toll <= 0:
            continue
        valuations.add(v3(toll))
        for r, X in product(range(-2, 4), (1, 2, 7, 52)):
            c = F(X)-F(3)**(-r)*m
            transport(m, mp, D, K, toll, r, c, X)
    require({0, 1, 2}.issubset(valuations), "vary reset toll valuation")


def variable_clock_resets():
    rng = Random(3901)
    cases = 0
    for _ in range(400):
        D, K = rng.randrange(1, 6), rng.randrange(1, 7)
        m = 2*rng.randrange(10)+1
        lower = 3**D*m//2**K
        mp = 2*rng.randrange(lower+1, lower+20)+1
        toll = 2**K*mp-3**D*m
        require(toll > 0, "positive variable-clock toll")
        a, r, X = rng.randrange(5), rng.randrange(-2, 6), rng.randrange(1, 1000)
        coefficient = F(2)**a*F(3)**(-r)
        c = F(X)-coefficient*m
        z = c-coefficient*F(toll, 3**D)
        actual, shadow, q = X, z, 0
        nu = v3(toll)
        for h in range(a+K+1):
            next_coefficient = F(2)**(a+K-h)*F(3)**(q-r-D)
            require(actual == next_coefficient*mp+shadow,
                    "full variable-clock state at every available advance")
            if r >= 0 and (3**r*c).denominator == 1 and nu < D:
                require(shadow.denominator == 3**max(r+D-nu-q, 0),
                        "variable-clock exact conductor")
            cases += 1
            bit = shadow.numerator % 2
            if h == a+K:
                require(actual % 2 != bit, "opposite next parity at precision boundary")
                break
            require(actual % 2 == bit, "variable-clock shared parity")
            shadow = (3*shadow+1)/2 if bit else shadow/2
            actual = step(actual)
            q += bit
    require(cases == 2685, "declared variable-clock state range")
    print(f"Variable-clock states, including exact precision boundaries: {cases}")


def realizer(letters):
    odds, carry = row(letters)
    modulus = 2**len(letters)
    Y = (-carry*pow(3, -odds, modulus)) % modulus
    n = (Y-1) % modulus or modulus
    path = trajectory(n, len(letters))
    require([x % 2 for x in path[:-1]] == letters, "literal finite realizer")
    return n, path


def full_bank(depths):
    letters = [bit for d in depths for bit in [1]*d+[0]]
    n, original = realizer(letters)
    require(n > 1, "strictly smaller positive original companion")
    companion = trajectory(n-1, len(letters))
    banks = []
    clock = 0
    for d in depths:
        banks.append((original[clock]+1)//2**d)
        clock += d+1
    clock = depths[0]
    r, c = 1-depths[0], F(-1)
    states = [(r, c, clock)]
    transitions = []
    for i in range(len(depths)-1):
        K = depths[i+1]+1
        r, c, q, actual = transport(banks[i], banks[i+1], depths[i],
                                    K, 1, r, c, companion[clock])
        clock += K
        require(actual == companion[clock], "same original companion throughout")
        require(original[clock]+1 == 3**depths[i+1]*banks[i+1],
                "original run exit")
        require(actual != original[clock], "no merger on tested prefix")
        states.append((r, c, clock))
        transitions.append((depths[i], K, q, r, c))
    return n, original, companion, banks, states, transitions


def schedules():
    ramp = list(range(3, 23))
    _, _, _, _, states, transitions = full_bank(ramp)
    require(states[-1][0] == 80, "ramp final exponent at depth22")
    require(transitions[1] == (4, 6, 4, 0, F(1)),
            "clearance retains the positive offset one")
    require(transitions[2] == (5, 7, 2, 3, F(4, 27)),
            "next good reset adds a new conductor")
    for depths in ([5, 5]+list(range(6, 24)), [3, 6]+list(range(7, 25))):
        full_bank(depths)
    burst = [d for deep in range(3, 18) for d in (deep, 1)]
    _, _, companion, banks, states, _ = full_bank(burst)
    for i in range(0, len(burst)-2, 2):
        r, c, clock = states[i]
        rp, cp, _, actual = transport(banks[i], banks[i+2], burst[i]+1,
                                      burst[i+2]+3, 7, r, c, companion[clock])
        require((rp, cp) == states[i+2][:2], "complete deep-to-deep window")
        require(actual == companion[states[i+2][2]], "grouped window clock")
    print("Full ramp and shallow-burst companion states: pass")


def all_companion_clocks():
    expected = (
        (False, 2, 103, 19), (False, 3, 19559, 36),
        (False, 4, 1952871, 49), (True, 2, 1351, 75),
        (True, 3, 910663, 67), (True, 4, 359523655, 185),
    )
    for burst, blocks, expected_n, orbit_length in expected:
        letters = []
        for j in range(blocks):
            letters.extend([1]*(j+3)+[0])
            if burst:
                letters.extend((1, 0))
        n, original = realizer(letters)
        require(n == expected_n, "declared ordinary finite realizer")
        companion = set()
        x = n-1
        while x not in companion:
            companion.add(x)
            x = step(x)
            require(len(companion) <= orbit_length, "bounded complete companion trace")
        require(len(companion) == orbit_length, "companion first-repeat length")
        require(companion.isdisjoint(original),
                "no prefix merger at any companion clock in the declared example")
    print("Six complete companion orbits against the declared finite prefixes: pass")


def finite_completion_counterexample():
    # Inductively, owner contains the entire forward orbit of every earlier
    # positive source. A suffix already in owner is already fully resolved.
    # A new cycle or an unresolved long trace makes the check fail.
    owner = {1: 1, 2: 1}
    for n in range(3, 216368):
        x, t, s = n, 0, 0
        path = []
        seen = set()
        while x not in owner:
            if x in seen or t >= 20000:
                raise RuntimeError(f"Unresolved lower-source orbit at {n}")
            seen.add(x)
            path.append((x, t, s))
            s += x % 2
            x = step(x)
            t += 1
        require(owner[x] < n, "complete earlier-source suffix")
        if n == 216367:
            require(path[-1] == (578200, 81, 52), "completion-excess witness prefix")
            require((t, x, owner[x]) == (82, 289100, 192733),
                    "first smaller-source entry at the next clock")
            require(step(192733) == 289100, "literal smaller donor")
            excess = F(578201*2**81, 3**52)-216368
            require(excess == F(32869445799558545200218064,
                                6461081889226673298932241) and excess > 5,
                    "completion excess exceeds four before any smaller-source entry")
        for y, _, _ in path:
            owner[y] = n
    require(len(owner) == 343998, "complete declared lower-source union")
    print("Completion-excess counterexample: source216367, first smaller entry82")


def conductor_tail_bounds():
    require(2*1444**2 < 2049**2, "rational certificate for the continuation moment")
    for blocks, expected_K, lower_bound in (
        (2, 191, 93), (3, 254, 2375), (4, 325, 93671),
        (8, 698, 18000000000000),
    ):
        t = sum(j+4 for j in range(blocks))
        s = t-blocks
        numerator, denominator = 8**t, 3**s
        root = isqrt(numerator//denominator)
        if root*root*denominator < numerator:
            root += 1
        require((root-1)**2*denominator < numerator <= root**2*denominator,
                "exact ceiling of the rational square root")
        bound = lambda k: F(root)*F(19, 20)**(s+k)
        require(bound(12) > lower_bound, "finite tail bound is too large at excess12")
        require(bound(expected_K) < F(1, 100) <= bound(expected_K-1),
                "first excess giving the stated rational tail enclosure")
    print("Rational conductor-tail enclosures and their finite thresholds: pass")


def pair(n, u, t, length, expected_slope, expected_offset):
    pn, pu = trajectory(n, t), trajectory(u, length)
    require(pn[-1] == pu[-1], "literal common endpoint")
    sn, cn = row([x % 2 for x in pn[:-1]])
    su, cu = row([x % 2 for x in pu[:-1]])
    slope = F(2)**(length-t)*F(3)**(sn-su)
    offset = (F(2)**(length-t)*cn-cu)/F(3)**su
    require((slope, offset) == (expected_slope, expected_offset),
            "complete original affine price")
    require(slope*(n+1)+offset == u+1, "price at the original integer")


def controls():
    pair(159, 27, 12, 46, F(2**34, 3**23), F(-112770062284, 94143178827))
    pair(108, 111, 28, 1, F(129140163, 134217728), F(956107769, 134217728))
    pair(615, 519, 10, 5, F(27, 32), F(1, 4))
    pair(15, 14, 6, 6, F(1), F(-1))
    for multiplier, offset, scale, shift, start, period in (
        (3, -1, 1, -1, 1, 1), (3, -1, 1, -1, 5, 3),
        (3, -1, 1, -1, 17, 11), (5, 1, 3, 1, 1, 5),
        (5, 1, 3, 1, 13, 7), (5, 1, 3, 1, 17, 7),
    ):
        x = start
        y = scale*x+shift
        for _ in range(period):
            y = multiplier*y//2 if x % 2 else (y+offset)//2
            x = step(x, multiplier, offset)
            require(y == scale*x+shift, "native control chart")
        require(x == start, "native control cycle retained")
    require(F(9*(7-7), 4096) == 0, "seed-seven admissible zero retained")


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    carry_and_floor()
    general_resets()
    variable_clock_resets()
    schedules()
    all_companion_clocks()
    finite_completion_counterexample()
    conductor_tail_bounds()
    controls()
    print("Finite exact controls only; no infinite H1 integer or head supplier.")
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
