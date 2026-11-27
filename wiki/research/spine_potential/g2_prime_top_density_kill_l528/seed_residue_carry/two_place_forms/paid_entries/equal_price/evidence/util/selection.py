"""Finite entry banks, critical-word guards and unchanged-source tests."""

from fractions import Fraction as F

from .words import first_meeting, history, odd_word, require, v2


def forcing_bounds():
    upper = F(0)
    rows = []
    for k in range(1, 40):
        i = k-1
        upper += F(2**((3**i).bit_length()-1), 3**(i+1))
        allowance = upper-1+F(2, 3)**k
        rows.append(dict(k=k, upper=str(upper), allowance=str(allowance)))
    require(F(rows[19]['allowance']) < 4 < F(rows[20]['allowance']),
            'exact entry threshold at twenty and twenty-one')
    return rows


def compositions(total, count, prefix=()):
    if count == 1:
        if total >= 1:
            yield prefix+(total,)
        return
    for a in range(1, total-count+2):
        yield from compositions(total-a, count-1, prefix+(a,))


def complete_entries(fixtures):
    rows = []
    for f in fixtures:
        n, v = int(f['n']), int(f['v'])
        k, length = len(f['entry']), sum(f['entry'])
        head = 36*v+31
        require(odd_word(n, k) == (head, f['entry']), 'unchanged actual entry')
        trials = 0
        smaller = []
        for scale in range(length-k+1):
            for shift in range((287*2**scale-1)//115+1):
                if (shift % 2 == 0) != (scale == 0):
                    continue
                y = 2**scale*head+shift
                for word in compositions(length-scale, k):
                    cost = 0
                    deposit = 0
                    for a in word:
                        deposit = 3*deposit+2**cost
                        cost += a
                    trials += 1
                    numerator = 2**cost*y-deposit
                    if numerator <= 0 or numerator % 3**k:
                        continue
                    m = numerator//3**k
                    if m % 2 == 0:
                        continue
                    target, actual = odd_word(m, k)
                    require(target == y and tuple(actual) == word, 'literal entry candidate')
                    if m < n:
                        smaller.append(dict(m=m, scale=scale, shift=shift, word=word))
        require(not smaller, 'no smaller integral source in complete entry bank')
        rows.append(dict(K=f['K'], original=n, entry_odd=k, entry_steps=length,
                         algebra_trials=trials, smaller=smaller))
    require([r['algebra_trials'] for r in rows] == [12, 3988, 8], 'declared bank coverage')
    return rows


def unchanged_histories(fixtures):
    inherited = []
    translations = []
    for f, expected_ratio in zip(fixtures, ('8/27', '8192/59049', '2/3')):
        n, v = int(f['n']), int(f['v'])
        head = 36*v+31
        a = 32*v+27
        original, _, positions = history(n)
        require(positions.get(1) == f['first_one'], 'complete original first one')
        entry = positions[head]
        require(entry == sum(f['entry']), 'full original entry time')
        competitor, _, apos = history(a)
        require(odd_word(a, 2) == (head, [1, 2]), 'known head predecessor')
        # All r share the first nine bits 111111110.
        required = (1,)*8+(0,)
        require(tuple(x % 2 for x, _, _ in original[:9]) != required,
                'unchanged original misses every W_r')
        require(tuple(x % 2 for x, _, _ in competitor[:9]) != required,
                'known predecessor misses every W_r')
        for blocks in (0, 1, 2, 4, f['K']//2, f['K']):
            value, price, _ = original[entry+7*blocks]
            other_time = apos[value]
            gain = competitor[other_time][1]
            require(gain/price == F(expected_ratio), 'entire inherited price')
            inherited.append(dict(K=f['K'], blocks=blocks, source=a,
                                  original_time=entry+7*blocks,
                                  competitor_time=other_time, ratio=str(gain/price)))
        for drop in (4, 8, 12):
            row = first_meeting(n, n-drop)
            require(F(row['ratio']) < 1, 'declared fixed translation is underpaid')
            require(row['original_steps'] > entry+7*f['K'], 'meeting is beyond retained GE')
            row.update(K=f['K'], drop=drop, GE_end=entry+7*f['K'])
            translations.append(row)
    expected = [(-77, -122), (-142, -225), (-142, -225),
                (-412, -653), (-412, -653), (-412, -653),
                (-277, -439), (-277, -439), (-224, -355)]
    require([(r['odd_excess'], r['time_excess']) for r in translations] == expected,
            'exact full-price translation exponents')
    require(len(inherited) == 18, 'all eighteen inherited witnesses')
    return dict(inherited=inherited, translations=translations)


def critical_word(k, drop):
    costs = [(3**i).bit_length()-1 for i in range(k+1)]
    deposit = 0
    for cost in costs[:-1]:
        deposit = 3*deposit+2**cost
    remainder = deposit-drop*3**k
    previous = -1
    for i in range(k):
        if remainder <= 0:
            return None
        cost = v2(remainder)
        if (i == 0 and cost != 0) or cost <= previous or (i and 2**cost >= 3**i):
            return None
        previous = cost
        remainder -= 3**(k-1-i)*2**cost
    return remainder == 0 and costs[-1] > previous


def critical_guards(inputs):
    finite = []
    for k in range(21, 65):
        for drop in range(4, 4*(k//16+1), 4):
            require(not critical_word(k, drop), 'declared critical word has no positive-prefix translation')
            finite.append([k, drop])
    require(len(finite) == 95, 'complete declared critical-word bank')
    guards = []
    for f in inputs:
        modulus = 2**f['bits']
        residue = 0
        i = 0
        while (3**i).bit_length()-1 < f['bits']:
            cost = (3**i).bit_length()-1
            residue = (residue-2**cost*pow(3**(i+1), -1, modulus)) % modulus
            i += 1
        require(residue == int(f['residue']) and i == f['terms'], 'exact critical cylinder')
        n = (residue+f['drop']) % modulus
        value = n
        cost = 0
        exponents = []
        for k in range(1, 101):
            value, word = odd_word(value, 1)
            cost += word[0]
            exponents += word
            if 3**k < 2**cost:
                break
        else:
            raise ValueError('critical contracting prefix was not found')
        require((k, cost) == (f['odd'], f['halvings']) and cost < f['bits'],
                'strictly certified contracting prefix within known bits')
        # Shorter critical words are excluded by the same forcing bound.
        upper = F(0)
        for j in range(1, f['terms']):
            upper += F(2**((3**(j-1)).bit_length()-1), 3**j)
            require(upper-1+F(2, 3)**j < f['drop'], 'shorter-word forcing exclusion')
        guards.append(dict(**f, representative=n, exponents=exponents,
                           price=str(F(3**k, 2**cost))))
    return dict(finite_trials=finite, all_length_guards=guards)


def prefix_scan():
    bank = {}
    states = 0
    longest = (0, 0)
    for n in range(3, 200001, 4):
        value = n
        cost = 0
        for k in range(1, 257):
            value, word = odd_word(value, 1)
            cost += word[0]
            if 3**k <= 2**cost:
                break
            states += 1
            key = (value, k, cost)
            previous = bank.get(key)
            require(previous is None or previous == n, 'declared finite no-collision domain')
            bank[key] = n
        else:
            raise ValueError('prefix scan horizon unresolved')
        if k > longest[0]:
            longest = (k, n)
    require(states == 247812 and longest == (85, 35655), 'finite prefix scan coverage')
    # A literal equal-price pair without the positive-prefix restriction.
    x, wx = odd_word(483, 2)
    y, wy = odd_word(469, 2)
    require(x == y == 17 and wx == [1, 7] and wy == [7, 1], 'contracting tie control')
    return dict(source_limit=200000, sources=50000, retained_states=states,
                longest=list(longest), equal_price_collisions=0)
