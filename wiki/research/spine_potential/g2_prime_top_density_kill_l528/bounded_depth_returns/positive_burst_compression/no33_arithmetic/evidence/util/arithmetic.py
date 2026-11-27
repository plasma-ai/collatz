"""Direct congruence-coded accelerated transitions and recurrence debts."""
from collections import defaultdict
from fractions import Fraction as F
from math import gcd
from checks import require
SIGNS = {2: 1, 3: -1}

def val2(x):
    require(x != 0, 'x != 0')
    return (x & -x).bit_length() - 1


def itinerary(u, eps=1, limit=200):
    values, word = ([u], [])
    for _ in range(limit):
        if u % 16 == (15 if eps == 1 else 1):
            k = 2
        elif u % 32 == (3 if eps == 1 else 29):
            k = 3
        else:
            break
        if word and word[-1] == k == 3:
            break
        q, rem = divmod(3 ** k * u + eps * SIGNS[k], 2 ** (k + 1))
        require(rem == 0 and q % 2 == 1, 'rem == 0 and q % 2 == 1')
        word.append(k)
        values.append(q)
        u = q
    return (word, values)


def data(word):
    L, N, E = ([0], [0], [0])
    for k in word:
        E.append(3 ** k * E[-1] + SIGNS[k] * 2 ** L[-1])
        L.append(L[-1] + k + 1)
        N.append(N[-1] + k)
    return (L, N, E)


def least_source(word):
    L, N, E = data(word)
    modulus = 2 ** (L[-1] + 1)
    u = (2 ** L[-1] - E[-1]) * pow(3 ** N[-1], -1, modulus) % modulus
    require(u % 2 == 1, 'u % 2 == 1')
    return u


def b_checks(rows):
    trans = {1: 0, -1: 0}
    converse = {1: 0, -1: 0}
    for eps in (1, -1):
        sources = list(range(1, 2 ** 18, 2))
        if eps == 1:
            sources += [r[1] for r in rows]
        for u in sources:
            word, us = itinerary(u, eps)
            at3 = [i for i, k in enumerate(word) if k == 3]
            if len(at3) < 2:
                continue
            prod, partial = (F(1), F(0))
            for i, j in zip(at3, at3[1:]):
                b = F(9 * us[i] + 5 * eps, 4)
                b1 = F(9 * us[j] + 5 * eps, 4)
                require(b.denominator == b1.denominator == 1, 'b.denominator == b1.denominator == 1')
                b, b1 = (int(b), int(b1))
                m = j - i - 1
                require(m >= 1 and all((k == 2 for k in word[i + 1:j])), 'm >= 1 and all((k == 2 for k in word[i + 1:j]))')
                d, e = (3 * m + 4, 2 * m + 3)
                require(val2(b) == d, 'val2(b) == d')
                require(b1 == 3 ** e * (b // 2 ** d) - eps, 'b1 == 3 ** e * (b // 2 ** d) - eps')
                prod *= F(2 ** d, 3 ** e)
                partial += eps * prod
                trans[eps] += 1
            bfirst = F(9 * us[at3[0]] + 5 * eps, 4)
            require(bfirst == partial + prod * b1, 'bfirst == partial + prod * b1')
        for m in range(1, 6):
            d, e = (3 * m + 4, 2 * m + 3)
            for beta in range(1, 2 ** 16, 2):
                b1 = 3 ** e * beta - eps
                v = val2(b1)
                if v < 7 or (v - 4) % 3:
                    continue
                u1 = F(4 * b1 - 5 * eps, 9)
                require(u1.denominator == 1 and u1 > 0, 'u1.denominator == 1 and u1 > 0')
                u1 = int(u1)
                require(u1 % 32 == (3 if eps == 1 else 29), 'u1 % 32 == (3 if eps == 1 else 29)')
                m1 = (v - 4) // 3
                w, _ = itinerary(u1, eps, 1 + m1)
                require(w == [3] + [2] * m1, 'w == [3] + [2] * m1')
                converse[eps] += 1
    return {'transitions': trans, 'converse_inputs': converse}


def recurrences(rows):
    matches = realchecks = pastchecks = triplechecks = 0
    gcd_examples = []
    debt_examples = []
    for _, u0, prefix in rows:
        word, us = itinerary(u0)
        require(''.join(map(str, word[:len(prefix)])) == prefix, "''.join(map(str, word[:len(prefix)])) == prefix")
        L, N, E = data(word)
        tails = [F(0)] * (len(word) + 1)
        tails[-1] = F(1)
        for i in range(len(word) - 1, -1, -1):
            k = word[i]
            tails[i] = F(SIGNS[k], 3 ** k) + F(2 ** (k + 1), 3 ** k) * tails[i + 1]
        require(all((F(7, 115) <= t <= 1 for t in tails)), 'all((F(7, 115) <= t <= 1 for t in tails))')
        theta = u0 + tails[0]
        As = [F(3 ** n, 2 ** l) for n, l in zip(N, L)]
        require(all((As[i] * theta - tails[i] == us[i] for i in range(len(us)))), 'all((As[i] * theta - tails[i] == us[i] for i in range(len(us))))')
        for i in range(len(word)):
            for j in range(i + 1, len(word)):
                ell = 0
                while j + ell < len(word) and word[i + ell] == word[j + ell]:
                    ell += 1
                if not ell:
                    continue
                lc, nc = (L[j + ell] - L[j], N[j + ell] - N[j])
                modulus = 2 ** (lc + 1)
                diff = us[j] - us[i]
                require(diff > 0 and diff % modulus == 0, 'diff > 0 and diff % modulus == 0')
                q = diff // modulus
                matches += 1
                require(modulus < us[j], 'modulus < us[j]')
                require(F(us[j] + 1) <= (u0 + 1) * As[j], 'F(us[j] + 1) <= (u0 + 1) * As[j]')
                err = abs(theta * (As[j] - As[i]) / modulus - q)
                require(err <= F(54, 115 * 3 ** nc), 'err <= F(54, 115 * 3 ** nc)')
                realchecks += 1
                if q % 3 and len(debt_examples) < 5:
                    debt_examples.append({'u0': u0, 'i': i, 'j': j, 'factor': word[j:j + ell], 'q': q})
                past = 0
                while past < i and word[i - past - 1] == word[j - past - 1]:
                    past += 1
                if past:
                    lp, np = (L[j] - L[j - past], N[j] - N[j - past])
                    require(diff % (modulus * 3 ** np) == 0, 'diff % (modulus * 3 ** np) == 0')
                    both = (lc + 1 + L[j], np - N[j])
                    shifted = (lp + lc + 1 + L[j - past], -N[j - past])
                    require(both == shifted, 'both == shifted')
                    pastchecks += 1
        for ell in (1, 2, 3, 4):
            groups = defaultdict(list)
            for i in range(len(word) - ell + 1):
                groups[tuple(word[i:i + ell])].append(i)
            for c, positions in groups.items():
                if len(positions) < 3:
                    continue
                modulus = 2 ** (sum((k + 1 for k in c)) + 1)
                debts = [(us[j] - us[positions[0]]) // modulus for j in positions[1:]]
                common = 0
                for q in debts:
                    common = gcd(common, q)
                if common == 1 and len(gcd_examples) < 5:
                    gcd_examples.append({'u0': u0, 'factor': c, 'positions': positions, 'debts': debts})
                i, j, k = positions[:3]
                require((us[k] - us[i]) // modulus == (us[j] - us[i]) // modulus + (us[k] - us[j]) // modulus, '(us[k] - us[i]) // modulus == (us[j] - us[i]) // modulus + (us[k] - us[j]) // modulus')
                triplechecks += 1
    return {'pairs': matches, 'real_place': realchecks, 'two_sided': pastchecks, 'triples': triplechecks, 'debt_not_divisible_by_3': debt_examples, 'gcd_one_debts': gcd_examples}


def finite_filters():
    answers = {}
    for q in (5, 23, 5 * 23, 7 * 13, 5 * 23 * 7 * 13):
        x, seen = (0, {})
        while x not in seen:
            seen[x] = len(seen)
            x = (243 * x + 7) * pow(128, -1, q) % q
        require(seen[x] == 0, 'seen[x] == 0')
        answers[q] = len(seen)
    sources = []
    for r in (2, 8, 32, 128):
        u = 2 ** (3 * r + 1) - 1
        w, _ = itinerary(u, limit=r)
        require(w == [2] * r, 'w == [2] * r')
        sources.append({'r': r, 'source_bits': u.bit_length()})
    return {'odd_modulus_32_cycles': answers, 'all_two_positive_lifts': sources}


def cycle(n, mult, offset):
    start = n
    out = []
    while True:
        odds = evens = 0
        while n % 2:
            n = (mult * n + offset) // 2
            odds += 1
            if n == start:
                return out + [(odds, 0)]
        while n % 2 == 0:
            n //= 2
            evens += 1
        out.append((odds, evens))
        if n == start:
            return out
        require(len(out) < 30, 'len(out) < 30')
