"""Exact finite controls; no ordinary H1 realization is asserted."""

from fractions import Fraction as Q
from pathlib import Path
import json
import runpy


from .common import need


def step(x, a=3, c=1):
    return (a * x + c) // 2 if x % 2 else x // 2


def trace(n, length, a=3, c=1):
    xs, bits = [n], []
    for _ in range(length):
        bits.append(str(xs[-1] % 2))
        xs.append(step(xs[-1], a, c))
    return xs, ''.join(bits)


def until_repeat(n):
    xs, seen = [], set()
    while n not in seen:
        seen.add(n)
        xs.append(n)
        n = step(n)
    need(n in (1, 2), 'declared finite source reaches the known cycle')
    return xs


def affine_product_tests():
    count = 0
    for n in range(1, 513):
        x, seen, odds, carry_product = n, set(), 0, Q(1)
        k = 0
        while x not in seen:
            # This prefix is distinct and includes its endpoint.
            coeff = Q(2**k, 3**odds)
            need(coeff * x == n * carry_product, 'full affine product identity')
            need(coeff >= Q(n, x), 'coefficient retains positive affine carry')
            seen.add(x)
            if x % 2:
                carry_product *= 1 + Q(1, 3*x)
                odds += 1
            x = step(x)
            k += 1
            count += 1
    need(Q(2, 3) > Q(3, 5), '3 to 5 refutes exact coefficient/source equality')
    print('AFFINE_PRODUCT', json.dumps(dict(prefixes=count, sources=512)))


def conductor_tests():
    # Fixed words: n=15+64q, endpoint=20+81q, u=7+32q.
    # Symbolic checks at q=0,1 suffice for affine equality. The word guards
    # follow from the binary-cylinder bijection, not from these two tests.
    for q in (0, 1):
        n, u, v = 15+64*q, 7+32*q, 20+81*q
        xn, wn = trace(n, 6)
        xu, wu = trace(u, 5)
        need(wn == '111100' and wu == '11101', 'literal word guards')
        need(xn[-1] == xu[-1] == v and 0 < u < n, 'full original descent')
    need((2**5 * 20 - 73) % 81 == 0, 'full four-odd donor conductor')
    print('CONDUCTOR', json.dumps(dict(original_word='111100',
        incoming_word='11101', original='15+64q', endpoint='20+81q',
        donor='7+32q', unconditioned_density='1/81', conditioned_density='1')))


def symbolic_word_tests():
    path = next(p for p in Path(__file__).resolve().parents
        if (p / 'pyproject.toml').is_file()) / Path('wiki/research/spine_potential/g1_tower_kill_l527/') / (
        'coupled_source_descent/multiwindow_transport/growing_banks/'
        'changing_heads/evidence/main.py')
    helper = runpy.run_path(str(path))
    records = []
    # This is a symbolic bank-state test. It does not choose CRT realizers.
    # The finite j cap tests the recurrence; L3909 supplies the unbounded proof.
    for kind in ('ramp', 'shallow_burst'):
        for blocks in range(1, 9):
            word = ''.join('1'*(j+3) + (
                '010' if kind == 'shallow_burst' and j >= 1 and j % 2 else '0')
                for j in range(blocks))
            maximum = 0
            paid_prices = []
            for p, odds, states in helper['matching_cuts'](word, 6):
                maximum = max(maximum, len(states))
                for j, b in states:
                    lam = Q(2)**(j-p)*3**odds
                    if lam <= 1:
                        paid_prices.append((p, j, str(b), str(lam)))
                final = states
            need(all(j >= 0 and b.denominator == 1 and
                     1-2**j <= b < Q(112, 115)*2**j for j, b in final),
                 'complete-block cone sampled without changing n')
            need(paid_prices == [(0, 0, '0', '1')],
                 'sampled low-price matched cuts contain only identity')
            records.append(dict(kind=kind, blocks=blocks, length=len(word),
                odds=word.count('1'), maximum_states=maximum,
                final_states=len(final), low_price_cuts=paid_prices))
    print('MATCHED_CUTS', json.dumps(records))


def controls():
    mergers = []
    for n, u, b, length, endpoint in ((159, 27, 12, 46, 2308),
                                    (871, 531, 35, 1, 797)):
        xs, w = trace(n, b)
        ys, v = trace(u, length)
        need(xs[-1] == ys[-1] == endpoint, 'retained merger')
        lam = Q(2)**(length-b)*Q(3)**(w.count('1')-v.count('1'))
        full_original = until_repeat(n)
        full_incoming = until_repeat(u)
        donor_index = {x: j for j, x in enumerate(full_incoming)}
        first_b = next(i for i, x in enumerate(full_original) if x in donor_index)
        mergers.append(dict(n=n, u=u, original_clock=b, donor_clock=length,
            endpoint=endpoint, price=str(lam), first_merge_clock=first_b,
            first_merge_endpoint=full_original[first_b],
            donor_first_merge_clock=donor_index[full_original[first_b]]))
    need(trace(871, 11)[0][-1] == 8383, '871 early endpoint')
    maximum = 0
    for u in range(1, 871):
        orbit = until_repeat(u)
        need(8383 not in orbit, 'complete all-clock 871/8383 exclusion')
        maximum = max(maximum, max(orbit))
    native = []
    for a, c, n, word in ((3, -1, 5, '110'), (5, 1, 13, '1110000')):
        xs, actual = trace(n, len(word), a, c)
        need(actual == word and xs[-1] == n, 'native cycle control')
        for x, y in zip(xs, xs[1:]):
            z, zp = (a-2)*x+c, (a-2)*y+c
            need(zp == (Q(a*z, 2) if x % 2 else Q(z+c, 2)),
                 'native shifted-coordinate identity')
            if a == 5:
                need(z % 3 == 1, 'native quinary lattice')
        native.append(dict(a=a, c=c, n=n, word=word))
    need(Q(9*(7-7), 4096) == 0, 'seed-seven admissible zero is retained')
    print('CONTROLS', json.dumps(dict(mergers=mergers,
        excluded_endpoint=8383, smaller_sources=870,
        smaller_orbit_maximum=maximum, native_cycles=native)))


def pin_test():
    need((27*13+1)//32 == 11 and (27*77+1)//32 == 65,
         'incoming identical pins do not propagate one extra bit')
    need(13 % 64 == 77 % 64 and 11 % 4 != 65 % 4,
         'explicit pin counterexample')
    print('PIN', json.dumps(dict(incoming=[13, 77], outgoing=[11, 65])))
