"""Exact controls for L2121 and L2122: whole B-block transport and the two coordinate lattices.

All source-bearing scalar examples here change forcing. No unit-source
supplier is tested by treating these examples as unit cycles.
"""

from fractions import Fraction
from itertools import product
from math import gcd
from tools import Checker

P, Q, S, R, K = 3**12, 2**17, 3**10, 2**16, 111031013
CHECKER = Checker(quiet=True)


def need(ok, message):
    if not CHECKER.check(message, bool(ok)):
        raise RuntimeError(message)


def affine(word, coordinate):
    maps = {"W": {"A": (P, K, Q), "B": (S, 0, R)},
            "Y": {"A": (P, 607537, Q), "B": (S, 70025, R)}}[coordinate]
    p, c, q = 1, 0, 1
    for letter in word:
        lp, lc, lq = maps[letter]
        p, c, q = lp*p, lp*c + lc*q, lq*q
    return p, c, q


def cycle(word, coordinate, forcing):
    p, c, q = affine(word, coordinate)
    need(q > p, "positive conductor")
    start = x = Fraction(forcing*c, q-p)
    values = []
    for letter in word:
        values.append(x)
        lp, lc, lq = affine(letter, coordinate)
        x = (lp*x + forcing*lc)/lq
    need(x == start and min(values) > 0, "positive closed rational word")
    return values


def geometric(a, b, n):
    return (a**n-b**n)//(a-b) if n else 0


def blocks(word):
    result = []
    i = 0
    while i < len(word):
        if word[i] != "B":
            i += 1
            continue
        j = i
        while j < len(word) and word[j] == "B":
            j += 1
        k = j
        while k < len(word) and word[k] == "A":
            k += 1
        if k > j:
            result.append((i, j-i, k-j))
        i = k
    return result


def edited(word, runs, choices):
    changed = list(word)
    for (i, ell, k), h in zip(runs, choices):
        changed[i:i+ell+k] = "B"*(ell-h) + "A"*k + "B"*h
    return "".join(changed)


def first_test(coordinate, gaps=(12, 13, 14, 17)):
    word = "".join("A"+"B"*n for n in gaps)
    values = cycle(word, coordinate, 1)
    i = (min(range(len(values)), key=values.__getitem__)-1) % len(word)
    word = word[i:] + word[:i]
    p, c, q = affine(word, coordinate)
    D = q-p
    need(D % 7 == c % 7 == 0, "specified mod-seven source")
    d = D//7
    old = cycle(word, coordinate, d)
    need(all(x.denominator == 1 for x in old), "ordinary changed-forcing source")
    need(old[1] == min(old) and word[:2] == "BA", "cut before minimum")
    runs = blocks(word)
    need(runs[0] == (0, 1, 1), "initial protected B")
    kap = (R-S)*K if coordinate == "W" else 288*K
    defects = []
    for i, ell, k in runs:
        pref = affine(word[:i], coordinate)
        suf = affine(word[i+ell+k:], coordinate)
        defects.append([kap*geometric(P,Q,k)*geometric(R,S,h)
                        *pref[2]*R**(ell-h)*suf[0] for h in range(ell+1)])
    binary_zeros = []
    for choice in product((0,1), repeat=len(runs)):
        difference = sum(ds[h] for ds,h in zip(defects,choice))
        if d*difference % D == 0:
            binary_zeros.append(choice)
    need(binary_zeros == [(0,)*len(runs),(1,)*len(runs)],
         "the one-B complete-run subsets still have only zero and full rotation")
    count = 0
    witnesses = []
    choices_count = 1
    for _, ell, _ in runs[1:]:
        choices_count *= ell+1
    for tail in product(*(range(ell+1) for _, ell, _ in runs[1:])):
        choice = (0,) + tail
        if not any(choice):
            continue
        difference = sum(ds[h] for ds, h in zip(defects, choice))
        changed = edited(word, runs, choice)
        pp, cc, qq = affine(changed, coordinate)
        need((pp, qq) == (p, q) and c-cc == difference > 0,
             "additive multi-B defect")
        if d*difference % D:
            continue
        count += 1
        new = cycle(changed, coordinate, d)
        need(all(x.denominator == 1 for x in new), "all edited phases integral")
        need(new[1] < old[1] and min(new) < min(old), "protected-first-B descent")
        if sum(h != 0 for h in choice) == 1 and sum(choice) <= 3:
            witnesses.append(choice)
    need(choices_count == 2730 and count == 404, "declared complete bounded-choice coverage")
    need(witnesses and all(sum(w) == 3 for w in witnesses),
         "a single three-B transport repairs the mod-seven barrier")
    need(D//gcd(D, d*kap) == 7, "effective modulus exactly seven")
    print(coordinate, "source gaps", gaps, "B-gaps at cut", [ell for _,ell,_ in runs],
          "bounded choices including zero", choices_count,
          "proper descents", count, "smallest single-run repairs", witnesses)


def gap_offset(gaps):
    p, c, q = 1, 0, 1
    for ell in gaps:
        sl, rl = S**ell, R**ell
        lp, lc, lq = P*sl, K*sl, Q*rl
        p, c, q = lp*p, lp*c + lc*q, lq*q
    return p, c, q


def complete_permutation_test():
    # Each 4-A cyclic word has a cut immediately before an A and a unique
    # four-tuple of nonnegative B-gaps at that cut. Enumerate all such cuts.
    best = None
    admitted = 0
    tested = 0
    run_counts = set()
    n = 59
    for a in range(n+1):
        for b in range(n-a+1):
            for c in range(n-a-b+1):
                gaps = (a,b,c,n-a-b-c)
                p, cw, q = gap_offset(gaps)
                D = q-p
                need(D > 0 and D % 7 == 0, "same positive count conductor")
                tested += 1
                if cw % 7:
                    continue
                admitted += 1
                run_counts.add(sum(ell > 0 for ell in gaps))
                if best is None or cw < best[0]:
                    best = (cw, gaps)
    need(tested == 37820 and admitted == 5320 and best is not None,
         "exhaustive weak compositions and integral cuts")
    need(run_counts == {3,4}, "no one-run or two-run integral permutation")
    cw, gaps = best
    word = "".join("A"+"B"*ell for ell in gaps)
    p, cy, q = affine(word,"Y")
    D = q-p
    need(6487*cy == 288*cw+70025*D, "global minimum agrees in W and Y")
    d = D//7
    vals = cycle(word,"Y",d)
    need(all(x.denominator == 1 for x in vals), "global minimizer ordinary")
    need(vals[0] == min(vals), "enumeration minimizes every boundary")
    need(gaps == (0,1,2,56), "declared canonical minimizer")
    print("All permutations: tested", tested, "admitted cuts", admitted,
          "possible A-run counts", sorted(run_counts), "minimum gaps", gaps)
    return word, d


def universal_mod_seven_minimum():
    need(P % 7 == 1 and Q % 7 == 4 and S % 7 == 4 and R % 7 == 2
         and K % 7 == 2, "A=2W+4 and B=2W modulo seven")
    greedy_positions = []
    for residues in product(range(3), repeat=3):
        if (1 + sum(pow(2,-j,7) for j in residues)) % 7:
            continue
        positions = [0]
        for residue in residues:
            j = positions[-1]+1
            j += (residue-j) % 3
            positions.append(j)
        greedy_positions.append(tuple(positions))
    need(set(greedy_positions) == {(0,3,6,7),(0,3,4,6),(0,1,3,6),(0,2,5,8)},
         "all admissible A-position residue patterns")
    least = (0,1,3,6)
    need(all(all(a <= b for a,b in zip(least,other)) for other in greedy_positions),
         "componentwise minimum independent of total B count")
    for n in range(59, 120, 6):
        p,c,q = gap_offset((0,1,2,n-3))
        need(q > p and (q-p) % 7 == c % 7 == 0, "infinite-family first members")
        # Every two-A-run cyclic word is a rotation of A^k B^ell A^(4-k) B^(n-ell).
        for k in range(1,4):
            for ell in range(n+1):
                word = "A"*k+"B"*ell+"A"*(4-k)+"B"*(n-ell)
                need(affine(word,"W")[1] % 7 != 0, "no one/two-A-run target")
    print("Universal mod-seven minimum: four residue patterns, least positions", least)


def physical_source(gaps):
    word = "".join("A"+"B"*ell for ell in gaps)
    p, c, q = affine(word,"Y")
    D = q-p
    need(D % 7 == c % 7 == 0, "physical control finite-field closure")
    d = D//7
    x0 = Fraction(d*c,D)
    need(x0.denominator == 1 and len(word) % 2 == 1, "integer seed and odd orientation count")
    letters = {
        "A": ((2,1,2,1,2,3,1,3,1,1,2,1), (1,1,1,1,1,2,2,1,1,1,1,1)),
        "B": ((2,1,2,1,3,1,1,3,4,1), (1,1,1,1,2,2,1,2,1,1)),
    }
    exps = []
    for i, letter in enumerate(word+word):
        exps.extend(letters[letter][1 if i % 2 == 0 else 0])
    x = int(x0)
    values = []
    for e in exps:
        values.append(x)
        numerator = 3*x+d
        need(numerator % (2**e) == 0 and numerator % (2**(e+1)) != 0,
             "exact physical valuation")
        x = numerator//2**e
    need(x == x0 and min(values) > 0, "positive one-orbit closure")
    need(len(set(values)) == len(values), "primitive physical orbit")
    t = len(exps)//2
    a = sum(exps)//2
    need((len(exps),sum(exps)) == (1276,2024) and a < 2*t, "physical totals and strict half slope")
    U, SU, heights = [], [], []
    for i in range(len(exps)):
        h = sum(exps[(i+j) % len(exps)] for j in range(t))-a
        xi, yi = values[i], values[(i+t) % len(values)]
        xx, yy = (xi, 2**h*yi) if h >= 0 else (2**(-h)*xi, yi)
        U.append(Fraction(xx-yy,d))
        SU.append(Fraction(xx+yy,d))
        heights.append(abs(h))
    need(all(z.denominator == 1 and z != 0 for z in U), "ordinary nonzero unit U")
    need(any(z.denominator != 1 for z in SU), "unit S deliberately absent")
    need((min(heights), max(heights)) == (0, 3), "declared nonconstant half-height range")
    need((min(U), max(U)) == (-5, 5), "declared ordinary unit difference range")
    print("One-source control", gaps, "(K,A)",(len(exps),sum(exps)),
          "H range",(min(heights),max(heights)), "unit U range",(min(U),max(U)),
          "unit S nonintegral",True)


def minimum_has_no_transport(word, d):
    # The complete permutation census already proves no strictly decreasing
    # integer permutation exists. Check the precise bounded-transport gap too.
    word = word[-1:]+word[:-1]
    runs = blocks(word)
    need(runs[0] == (0,1,2), "minimizer protected initial B A^2")
    p,c,q = affine(word,"Y")
    D = q-p
    checked = 0
    for tail in product(*(range(ell+1) for _,ell,_ in runs[1:])):
        choices = (0,)+tail
        if not any(choices):
            continue
        cc = affine(edited(word,runs,choices),"Y")[1]
        need(cc < c and d*cc % D != 0, "every positive protected transport misses the lattice")
        checked += 1
    need(checked == 5, "all nonzero bounded choices at the minimizer")
    print("Minimum representative: all",checked,"positive protected transports nonintegral")


def order(a, modulus):
    value = 1
    for n in range(1, modulus+1):
        value = value*a % modulus
        if value == 1:
            return n
    raise RuntimeError("order not found")


def lattice_checks():
    need(6487 == 13*499 and gcd(6487, K) == 1, "squarefree exceptional factor")
    for prime, expected in ((13,12), (499,166)):
        ratio = Q*pow(P,-1,prime) % prime
        need((R-S) % prime == 0, "B ratio one at exceptional prime")
        need(order(ratio, prime) == expected, "exact order")
        for m in range(1, 333):
            for n in (0, 1, 2, 13*m, 14*m):
                residue = (pow(Q,m,prime)*pow(R,n,prime)
                           -pow(P,m,prime)*pow(S,n,prime)) % prime
                need((residue == 0) == (m % expected == 0), "exceptional count test")
    for m, start, expected in ((12,162,13),(166,2241,499)):
        found = None
        for n in range(start, start+18):
            word = "A"*m + "B"*n
            p, cw, q = affine(word, "W")
            _, cy, _ = affine(word, "Y")
            D = q-p
            if D <= 0:
                continue
            d = D//gcd(D,cw)
            w = Fraction(d*cw,D)
            y = Fraction(d*cy,D)
            need(w.denominator == 1, "scaled W lattice")
            need(6487*y == 288*w+70025*d, "coordinate relation at forcing d")
            if y.denominator == expected:
                found = (m,n,y.denominator,D.bit_length(),gcd(D,6487))
                need(all(x.denominator == 1 for x in cycle(word,"W",d)), "W phases ordinary")
                break
        need(found is not None, "exceptional W/Y counterexample located")
        print("W/Y obstruction: A count / B count / Y denominator / D bits / exceptional gcd", found)


def coprime_controls():
    cases = [(3,-1,5,(2,3)),(3,-1,17,(7,11)),
             (5,1,1,(2,5)),(5,1,13,(3,7)),(5,1,17,(3,7)),
             (3,1,-1,(1,1)),(3,1,-5,(2,3)),(3,1,-17,(7,11))]
    for multiplier, forcing, start, expected in cases:
        x = start
        values = set()
        exps = []
        while x not in values:
            values.add(x)
            numerator = multiplier*x+forcing
            need(numerator != 0, "nonzero control numerator")
            mag = abs(numerator)
            e = (mag & -mag).bit_length()-1
            need(e >= 1, "accelerated odd control step")
            exps.append(e)
            x = numerator//2**e
        totals = (len(exps),sum(exps))
        need(x == start and totals == expected and gcd(*totals) == 1,
             "primitive coprime totals; even-even antecedent absent")
    print("Coprime primitive controls:",[(q,d,x,totals) for q,d,x,totals in cases])
