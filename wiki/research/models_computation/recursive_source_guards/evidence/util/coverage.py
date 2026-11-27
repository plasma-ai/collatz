"""Exact checks for changed-source coverage suppliers and their stated limits.

No search cap is an absence certificate. Large originals are represented by
proved affine identities and modular powers, not materialized giant integers.
"""

import json
from collections import Counter, deque
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from pathlib import Path

from tools import Checker

CHECKER = Checker(quiet=True)
ASSETS = Path(__file__).resolve().parents[1] / "assets"
S23 = "EOEOOOOOOOEOEOEOEEOEOEO"
U23 = "EOOEEEOOEEEOOOEOEOEEOEE"
S38 = "EOEEEEEOEEOOEEOOEOEOEEOEEOEEEOEOEOEEEO"
U38 = "EOEEOOEEOEOOOOOEOEEEOOEEEEOEOEOEOEOOEE"
S20 = "EOEEE" + "EOEEOE" + "OOE" * 3
U20 = "EOEEO" + "O" * 15
S22 = "OOOOEOEOEEEOEEOOEOOOEO"
U22 = "EOEOEOEOOEEEOEOEEOOOEE"
N0, PERIOD = 181549864782, 188286357654


def require(ok, label):
    if not CHECKER.check(label, bool(ok)):
        raise RuntimeError(label)


def val(n, p):
    require(n != 0, "finite valuation has nonzero argument")
    s = 0
    while n % p == 0:
        n //= p
        s += 1
    return s


def rho(x):
    require(x > 0, "rank of a positive integer")
    x //= x & -x
    s = val(x + 1, 3)
    return (x + 1) // 3**s * 2**s


def step(x):
    return (3*x + 1)//2 if x % 2 else x//2


def orbit(x, length):
    values, word = [x], ""
    for _ in range(length):
        word += "O" if x % 2 else "E"
        x = step(x)
        values.append(x)
    return values, word


def complete(x):
    values = [x]
    while x != 1:
        require(len(values) < 10000, "complete-orbit safety bound not reached")
        x = step(x)
        values.append(x)
    return values


def affine(a, b, word):
    a, b = F(a), F(b)
    rows = [(a, b)]
    for letter in word:
        a, b = ((3*a/2, (3*b+1)/2) if letter == "O" else (a/2, b/2))
        rows.append((a, b))
    return rows


def cylinder(a, b, word, residue):
    rows = affine(a, b, word)
    for (aa, bb), letter in zip(rows, word):
        value = aa*residue + bb
        require(value.denominator == 1 and value % 2 == (letter == "O"),
                "complete native parity cylinder")
        require((aa*2**len(word)).denominator == 1 and aa*2**len(word) % 2 == 0,
                "cylinder displacement preserves every proper-prefix parity")
    return rows


def merger(n, m, sw, mw):
    xs, actual_s = orbit(n, len(sw))
    ys, actual_m = orbit(m, len(mw))
    require(actual_s == sw and actual_m == mw, "literal full original words")
    require(xs[-1] == ys[-1] and 0 < rho(m) < rho(n), "eligible literal merger")
    occupation = Counter(xs[:-1])
    occupation.subtract(ys[:-1])
    boundary = Counter(occupation)
    for x, weight in occupation.items():
        boundary[step(x)] -= weight
    expected = Counter({n: 1})
    expected[m] -= 1
    require(+boundary == +expected and -boundary == -expected,
            "signed boundary retains the same original atom")
    return xs


def controls():
    cycles = [
        (3, -1, [5, 7, 10]),
        (3, -1, [17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34]),
        (5, 1, [13, 33, 83, 208, 104, 52, 26]),
        (5, 1, [17, 43, 108, 54, 27, 68, 34]),
    ]
    for a, b, cycle in cycles:
        images = [(a*x+b)//2 if x % 2 else x//2 for x in cycle]
        require(images == cycle[1:] + cycle[:1], "complete native positive control cycle")
        require(Counter(images) == Counter(cycle), "positive cycle mass is preserved")
        require((a*3+b)//2 % 2 == 0, "control fails the literal original OO guard")


def check_clock():
    require(len(S23) == len(U23) == 23, "clock59 tail lengths")
    require(S23.count("O") == 14 and U23.count("O") == 10, "clock59 odd counts")
    rows = cylinder(1, -5, S23, 3662167)
    other = cylinder(81, -1, U23, 3662167)
    require(rows[-1] == other[-1] == (F(3**14, 2**23), F(3027169, 2**23)),
            "uniform packet affine identity")
    require(S23[-1] == "O", "every premeeting even point reaches a checked odd point")
    for (a, b), letter in zip(rows, S23):
        if letter == "O":
            s = val((b+1).numerator, 3)
            require(s < 24 + val(a.numerator, 3), "ell12 stable ternary valuation")
            slope = F(2, 3)**s*a*9**12 - 8**12
            intercept = F(2, 3)**s*(b+1) + 4
            require(slope > 0 and slope+intercept >= 0, "all-ell rank base inequalities")
    for ell in list(range(5, 26)) + [32, 64, 100]:
        r = 3662167*pow(9**ell, -1, 2**23) % 2**23
        K = next(r+2**23*j for j in range(3) if (r+2**23*j) % 3 == 2*(-1)**ell % 3)
        n, m = 8**ell*K-5, 2**(2*ell+4)*K-1
        xs = merger(n, m, "OOE"*ell+S23, "O"*(2*ell+4)+U23)
        require(rho(n) == n+1 and rho(m) == m+1, "original rank formulas")
        if ell >= 12:
            require(all(rho(x) >= n+1 for x in xs[:-1]), "no strictly earlier rank decrease")
    require(9**12*5523767 % 2**23 == 3662167, "clock59 original progression")
    require(2**36*5523767-5 == 379590377851584507, "original intercept")
    require(2**28*5523767-1 == 1482774913482751, "companion intercept")
    require(805175+3*2**19*3 == 5523767, "old j3 cylinder is the new progression")
    require(2845774708859980 % 16 == 12 and 3**33 % 16 == 3, "old X guard pullback")


def original(ell, h, residue, bits):
    mod3, mod2 = 3**(2*ell+1), 2**bits
    ur = (3**(2*ell)*(2*(-1)**ell % 3)-3)*pow(2**(h+1), -1, mod3) % mod3
    ub = residue*pow(3**(h-4), -1, mod2) % mod2
    u = ur + mod3*((ub-ur)*pow(mod3, -1, mod2) % mod2)
    K, remainder = divmod(3+2**(h+1)*u, 9**ell)
    require(remainder == 0 and K > 0 and K % 2 and val(u, 3) == 1, "actual integral CRT original")
    n = 8**ell*K-5
    require(n % 3 == 0, "original ternary guard")
    return K, u, n, (n-35)//8


def check_double():
    rows = cylinder(81, -1, S38, 67948220347)
    other = cylinder(1, -1, U38, 67948220347)
    require(len(S38) == len(U38) == 38, "double-packet tail lengths")
    require(S38.count("O") == 14 and U38.count("O") == 18, "double-packet odd counts")
    require(rows[-1] == other[-1] == (F(3**18, 2**38), F(202343848109, 2**38)),
            "double-packet affine merger")
    require(affine(F(1, 9), -5, "EOOEE")[-1] == (F(1, 32), F(-35, 32)),
            "changed-companion prefix identity")
    require(F(8, 9)**10 <= F(1, 3), "all-ell pre-tail rank bound")
    for (a, b), letter in zip(rows, S38):
        if letter == "O":
            s = val((b+1).numerator, 3)
            require(s < 23+val(a.numerator, 3), "h27 stable valuation")
            slope = F(2, 3)**s*a*3**23-F(8, 9)**10*2**28
            intercept = F(2, 3)**s*(b+1)-3*F(8, 9)**10+4
            require(slope >= 0 and slope+intercept >= 0, "two-parameter rank base inequalities")
    require(S38[-1] == "O", "no unguarded trailing even rank assertion")
    for ell, h in [(2, 5), (10, 12), (10, 27), (10, 40), (20, 160), (40, 260), (100, 300)]:
        K, u, n, m = original(ell, h, 67948220347, 38)
        xs = merger(n, m, "OOE"*ell+"E"+"O"*h+S38,
                    "OOE"*(ell-1)+"EOOEE"+"O"*(h-4)+U38)
        require(rho(m) <= F(n-27, 12) < rho(n) == n+1, "unchanged-original eligibility")
        if ell >= 10 and h >= 27:
            require(all(rho(x) >= n+1 for x in xs[:-1]), "all tested source ranks before meeting")
    factor = F(3**13, 2**20)
    require(cylinder(81, -1, S20, -5)[-1] == (factor, 5*factor-5), "source return adapter")
    require(cylinder(1, -1, U20, -5)[-1] == (81*factor, 405*factor-1), "companion return adapter")
    vres = (-5 + 2**20*(3662167*pow(3**13, -1, 2**23) % 2**23)) % 2**43
    require(vres == 4620828016635, "composed return guard")
    inputs = json.loads((ASSETS/"coverage_inputs.json").read_text())
    for key, sw, mw, clocks, drop in [
        ("double_packet_witness", S38, U38, (259, 256), 803),
        ("adapter_witness", S20+S23, U20+U23, (264, 261), None),
    ]:
        r = inputs[key]
        ell, h, K, u = (r[k] for k in ("ell", "h", "K", "u"))
        require(9**ell*K == 3+2**(h+1)*u, "retained positive witness equation")
        n, m = 8**ell*K-5, 8**(ell-1)*K-5
        source, companion = "OOE"*ell+"E"+"O"*h+sw, "OOE"*(ell-1)+"EOOEE"+"O"*(h-4)+mw
        require((len(source), len(companion)) == clocks, "literal witness clocks")
        xs = merger(n, m, source, companion)
        require(all(rho(x) >= n+1 for x in xs[:-1]), "witness is earlier than rank payment")
        if drop is not None:
            whole = complete(n)
            require(next(i for i, x in enumerate(whole) if rho(x) < n+1) == drop,
                    "retained first rank decrease")


def check_terminal():
    mod = 3**24
    require(PERIOD == 2*3**23 and pow(2, PERIOD, mod) == 1, "ternary progression period")
    require(pow(2, N0, mod) == 122091935041, "compressed original ternary residue")
    require((pow(2, N0+6, mod)+17) % mod == 2*3**23, "K integer and K2 modulo3")
    require(N0 % 54 == 0 and N0 % 162 != 0 and PERIOD % 162 == 0, "exact ternary exponent valuation")
    coefficient, constant = F(2**36, 3**23), F(17*2**30, 3**23)-4
    require(coefficient < 1 and constant < 0, "R below2^N")
    require((coefficient-F(1, 8))*2**10 > 4, "R above2^(N-3)")
    require(affine(1, 0, "EOO")[-1] == (F(9, 8), F(5, 4)), "negative-ten native cycle map")
    require(affine(9, -10, "EOO")[-1] == (F(81, 8), F(-10)), "source head at deadline family")
    require(affine(F(1, 9), F(-10, 9), "EOO")[-1] == (F(1, 8), F(0)), "power-of-two companion head")
    for q in range(1, 20, 2):
        B, A = 3*q, 2*q+4
        z = 81*2**B-10
        xs, w = orbit(z, B)
        require(w == "EOO"*q and xs[-1] == 3**A-10, "symbolic cycle formula finite instances")
        require(36*9**q-4 > 8**(q+1), "last odd rank base and growth inequality")
    A0, DA = 2*N0//3+2, 2*PERIOD//3
    require(val(DA, 2) == 2, "original j to exponent guard is bijective")
    A = A0+18*DA
    require(A % 2**20 == 688446 and pow(3, A, 2**22) == 2488121, "broad terminal guard")
    rows = cylinder(1, -10, S22, 2488121)
    other = cylinder(27, -1, U22, 2488121)
    require(len(S22) == len(U22) == 22, "terminal tail length")
    require(rows[-1] == other[-1] == (F(3**13, 2**22), F(3522821, 2**22)),
            "changed terminal companion affine merger")
    early_A = A0+262162*DA
    early_y = pow(3, early_A, 2**23)
    require(early_A % 2**21 == 1737022 and early_y == 6682425, "strong odd-endpoint guard")
    require((rows[-1][0]*early_y+rows[-1][1]) % 2 == 1, "meeting endpoint is odd on stronger guard")
    require(pow(3, 2**20, 2**22) == 1 and pow(3, 2**19, 2**22) != 1,
            "exact power-of-three binary period")
    require(pow(3, early_A+DA*2**19, 2**23) == early_y, "strong original guard preserved")
    require(A0+3 < N0-3 and DA < PERIOD, "new original companion rank bound for all j")
    for i, (a, b) in enumerate(rows):
        if i < 22 and S22[i] != "O":
            continue
        c, o = int(b*2**i), val(int(a*2**i), 3)
        s = val(c+2**i, 3)
        require(802+o > s, "stable terminal odd-checkpoint valuation")
        C, E = F(3**(o+2)*2**s, 2**i*3**s), F((c+2**i)*2**s, 2**i*3**s)
        require(C*9**400 >= 8**400 and C*9**400+E > 8**400,
                "uniform all-M terminal rank coefficient inequality")
    require(N0//3 > 400 and S22[-1] == "O", "no omitted small-M or even-prefix exception")


@lru_cache(None)
def grammar(t, c):
    """Return one witness for each possible odd count; exhaustive recursion."""
    if t == 0:
        return {0: ""} if c == -1 else {}
    maximum = -1 if t == 1 else 3**(t-1)-2**t
    if c % 3 == 0 or c < -2**t or c > maximum:
        return {}
    out = {p: word+"E" for p, word in grammar(t-1, c).items()}
    if (c-2**(t-1)) % 3 == 0:
        for p, word in grammar(t-1, (c-2**(t-1))//3).items():
            out.setdefault(p+1, word+"O")
    return out


def check_compiler():
    # A separate enumeration validates the complete recurrence on small words.
    for t in range(8):
        expected = {}
        for letters in product("EO", repeat=t):
            word, c = "".join(letters), -1
            for i, letter in enumerate(word):
                if letter == "O":
                    c = 3*c+2**i
            expected.setdefault(c, set()).add(word.count("O"))
        for c in range(-2**t-1, max(expected)+2):
            require(set(grammar(t, c)) == expected.get(c, set()), "complete finite word-constant grammar")
    # Integrality is exactly the native cylinder, checked independently by residues.
    for t in range(1, 8):
        for letters in product("EO", repeat=t):
            word = "".join(letters)
            a, b = affine(1, 0, word)[-1]
            c, power = int(b*2**t), int(a*2**t)
            residue = -c*pow(power, -1, 2**t) % 2**t
            for lift in (1, 2):
                x = residue+lift*2**t
                xs, actual = orbit(x, t)
                require(actual == word and xs[-1] == a*x+b, "integral word is fully native")
    for lift, first_above, final in [(0, 35, 46), (18, 17, 22)]:
        N, A = N0+PERIOD*lift, 2*(N0+PERIOD*lift)//3+2
        y = pow(3, A, 2**64)
        o, c, sw, above = 0, -10, "", None
        for t in range(1, final+1):
            numerator = 3**o*y+c
            require(numerator % 2**(t-1) == 0, "actual source prefix is integral")
            odd = (numerator//2**(t-1)) % 2
            sw += "O" if odd else "E"
            if odd:
                c, o = 3*c+2**(t-1), o+1
            if c >= -2**t and above is None:
                above = t
            grammar.cache_clear()
            found = grammar(t, c)
            require(grammar.cache_info().currsize < 20000, "retained complete grammar stays within checked scale")
            if lift == 0 or t < 22:
                require(not found, "complete fixed-clock compiler exclusion")
            else:
                require(9 in found and 10 in found, "both terminal companion exponents are constructed")
                require(found[9] == "EEEOEOEOOEEEOEOEEOOOEE", "retained nine-odd grammar witness")
                for p, word in found.items():
                    d = o-p
                    require(1 <= A+d < N-3, "every retained compiler witness is originally eligible")
                    require(affine(F(3)**d, -1, word)[-1] == affine(1, -10, sw)[-1],
                            "compiled affine identity")
                    cylinder(F(3)**d, -1, word, y % 2**t)
            if lift == 0 and t in (35, 38):
                require(c == {35: -28501252859, 38: 51935194895}[t], "sign-crossing counterexample constant")
        require(above == first_above, "first admissible-offset clock")


def first_meeting(xs, ys):
    where = {x: i for i, x in reversed(list(enumerate(ys)))}
    return next((i, where[x], x) for i, x in enumerate(xs) if x in where)


def check_obstructions():
    inputs = json.loads((ASSETS/"coverage_inputs.json").read_text())
    for r, sigmas, drop, meeting, J, earliest in zip(
        inputs["phase_originals"], [(511, 408), (1620, 1433)], [162, 770],
        [(563, 457, 20), (1773, 1583, 62)], [27, 159], [509, 1761]
    ):
        ell, h, K, u = (r[k] for k in ("ell", "h", "K", "u"))
        n, m, V = 8**ell*K-5, 8**(ell-1)*K-5, 3**(h-4)*u
        R = rho(n)
        require(9**ell*K == 3+2**(h+1)*u and R == n+1, "fixed-pair original guards")
        xs, ys = complete(n), complete(m)
        require((xs[3*ell+h+1], ys[3*ell+h-2]) == (81*V-1, V-1), "actual fixed-pair entry clocks")
        require((len(xs)-2-3*ell-h, len(ys)+1-3*ell-h) == sigmas, "opposite terminal phases")
        require((sigmas[0]-sigmas[1]) % 2 == 1, "all synchronized clocks excluded")
        require(next(i for i, x in enumerate(xs) if rho(x) < R) == drop, "first source rank payment")
        require(first_meeting(xs, ys) == meeting, "first unequal-time meeting")
        for shortening in range(1, ell):
            b = 8**(ell-shortening)*K-5
            require(0 < rho(b) < R, "every shortening remains eligible")
            require(first_meeting(xs, complete(b))[0] > drop, "no shortening pays before rank drop")
        v = u//3
        require(u == 3*v and v % 2 and v % 3, "primitive core is prime to six")
        require(2**J*v < R <= 2**(J+1)*v, "complete eligible same-core range")
        meetings = []
        for j in range(1, J+1):
            b = 2*3**(j-1)*v-1
            require(rho(b) == 2**j*v < R, "exact same-core rank")
            meetings.append(first_meeting(xs, complete(b))[0])
        require(min(meetings) == earliest > drop, "complete same-core counterexample")
        # This test is deliberately bounded; it asserts nothing after depth22.
        nodes = 0
        for z in xs[3*ell+h+1:drop]:
            queue, seen = deque([(z, 0)]), {z}
            while queue:
                x, depth = queue.popleft()
                nodes += 1
                require(not (x % 2 and rho(x) < R), "bounded native inverse panel has no early repair")
                if depth == 22:
                    continue
                predecessors = [2*x]
                if x % 3 == 2:
                    predecessors.append((2*x-1)//3)
                for y in predecessors:
                    if y > 0 and y not in seen:
                        seen.add(y)
                        queue.append((y, depth+1))
        require(nodes == {10: 451212, 20: 2402028}[ell], "bounded panel covers its entire declared domain")
    for r, expected in [(1, {F(-1)}), (2, {F(-1)}), (3, {F(-5), F(-7), F(-10)}),
                        (4, {F(0)}), (5, {F(1), F(2)})]:
        x, seen, values = F(3, 9**r)-5, {}, []
        while x not in seen:
            require(len(values) < 100, "rational reference cycle completes")
            seen[x] = len(values)
            values.append(x)
            x = (3*x+1)/2 if x.numerator % 2 else x/2
        require(set(values[seen[x]:]) == expected, "packet-shortening reference is not always minus-one")
    # A literal high-value eligible companion invalidates value-based pruning.
    n, m, R = 100003559, 10391797313, 66669040
    xs = merger(n, m, "OOOEOOOEOOEEOOOOOOOOOOOOOOEE", "OEO")
    require(rho(n) == R and rho(m) == 53395456 and xs[-1] == 11690771978,
            "actual pruning counterexample")
    require(min(map(rho, xs)) >= R and F(2, 3)**3*xs[-1] > R, "false value prune loses early merger")
    cap20 = max(2*3**(j-1)*(19//2**j)-1 for j in range(1, 5))
    require(cap20 == 53 and rho(53) == 16 and step(53) == 80, "safe rank-envelope small witness")
    # Cofactor descent is neither equivalent to rank descent nor automatic.
    n = inputs["cofactor_original"]
    xs, _ = orbit(n, 59)
    K, Knew = (n+5)//8**12, (xs[-1]+5)//2**72
    require(val(xs[-1]+5, 2) == 72 and Knew < K and min(map(rho, xs)) >= rho(n) and rho(xs[-1]) > rho(n),
            "cofactor decrease with no source rank decrease")
    for t in (0, 1, 10):
        K = 10933626059+12884901888*t
        Knew = (9**10*K+5)//2**31
        n = 8**10*K-5
        xs, word = orbit(n, 31)
        require(word == "OOE"*10+"E" and xs[-1] == 8**10*Knew-5,
                "same-depth expanding return")
        require(Knew > K and min(map(rho, xs)) >= rho(n), "unconditional cofactor rank fails")
        D = 9**10-2**31
        require(2**31*(D*Knew+5) == 9**10*(D*K+5), "fixed-depth precision is spent")
    K = inputs["precision_switch_K"]
    Knew = (9**10*K+5)//2**34
    n = 8**10*K-5
    xs, word = orbit(n, 31)
    require(word == "OOE"*10+"E" and xs[-1] == 8**11*Knew-5, "changed-depth native precision switch")
    require(val((9**10-2**31)*K+5, 2) == 31 and val((9**11-2**34)*Knew+5, 2) == 100,
            "precision is renewed by an actual source switch")
    require(min(map(rho, xs)) >= rho(n), "renewal occurs before rank payment")
    for r in inputs["reserve_certificates"]:
        na, nb = r["original_stride"], r["original_intercept"]
        ma, mb = r["companion_stride"], r["companion_intercept"]
        sr = cylinder(na, nb, r["source_word"], 0)
        mr = cylinder(ma, mb, r["companion_word"], 0)
        require(sr[-1] == mr[-1], "retained positive affine certificate")
        # Here the parameter is arbitrary, so require even prefix slopes directly.
        require(all(a.denominator == 1 and a % 2 == 0 for a, _ in sr[:-1]+mr[:-1]),
                "certificate native for every nonnegative parameter")
        require(ma <= na and mb+1 < nb+1, "companion value already below original rank")
        require(na % 3 == nb % 3 == 0 and na % 2 == 0 and nb % 2 == 1,
                "all source labels in the progression have rank n+1")
        for t in (0, 1, 3):
            merger(na*t+nb, ma*t+mb, r["source_word"], r["companion_word"])
    # The j1 progression is already paid by ordinary forward rank reduction.
    na, nb = 3*2**59, 2**36*(805175+3*2**19)-5
    _, word = orbit(nb, 57)
    rows = cylinder(na, nb, word, 0)
    a, b = rows[-1]
    require(all(x.denominator == 1 and x % 2 == 0 for x, _ in rows), "whole j1 progression native")
    require(val(int(a), 3) > 1 and val(int(b+1), 3) == 1 and b % 2 == 1,
            "whole j1 rank valuation is one")
    require(F(2, 3)*a-na == -528625174534277496 and F(2, 3)*(b+1)-nb-1 == -49952319519691412,
            "whole j1 class has already paid its original rank")
    # Preserve the failed finite adapter first test with its exact target modes.
    for lift in (0, 1, 2, 10, 13, 18, 21):
        A = 2*(N0+PERIOD*lift)//3+2
        y = pow(3, A, 2**129)
        source = (F(1), F(-10))
        companions = {d: (F(3)**d, F(-1)) for d in range(-12, 13)}
        modes = {"G": [(1, -1), (27, -28)], "J": [(9, -1), (9, -2)],
                 "K": [(9, -1), (27, -5)], "Q": [(3, -2), (9, -7)],
                 "H": [(1, -3), (3, -7)], "F3": [(27, -1), (81, -7)]}
        for clock in range(129):
            if clock:
                for targets in modes.values():
                    matches = [(a*source[0], a*source[1]+b) in companions.values() for a, b in targets]
                    require(not all(matches), "no adapter in the stated finite old-mode panel")
            if clock == 128:
                break
            def advance(pair):
                a, b = pair
                value = a*y+b
                require(value.denominator % 2 == 1, "native modular rational prefix")
                return affine(a, b, "O" if value.numerator % 2 else "E")[-1]
            source = advance(source)
            companions = {d: advance(pair) for d, pair in companions.items()}


def run(which):
    checks = {"clock": check_clock, "double": check_double, "terminal": check_terminal,
              "compiler": check_compiler, "obstructions": check_obstructions}
    checks[which]()
    if which == "double":
        check_obstructions()
    controls()
    print("Exact coverage checks:", which)
    return CHECKER.finish()
