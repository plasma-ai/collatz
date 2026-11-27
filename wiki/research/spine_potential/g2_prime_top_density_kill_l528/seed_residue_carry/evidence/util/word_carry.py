"""Exact word-dependent inverse banks and complete original-source certificates.
Finite banks and searches do not assert infinite source exhaustion."""
from __future__ import annotations
from .checks import require as check
from fractions import Fraction
from collections import deque

def history(n, a=3, b=1, cap=32):
    x, p, B, L, k = (n, 1, 0, 0, 0)
    out = []
    for _ in range(cap):
        for d in (2, 3):
            aa, cc, ell = (a ** d, b * (a ** d - 2 ** d) // (a - 2), d + 1)
            if (aa * x + cc) % 2 ** ell:
                continue
            y = x
            for bit in (1,) * d + (0,):
                check(y % 2 == bit, 'y % 2 == bit')
                y = (a * y + b) // 2 if bit else y // 2
            x, B, p, L, k = (y, aa * B + cc * 2 ** L, aa * p, L + ell, k + d)
            check(2 ** L * x == p * n + B, '2 ** L * x == p * n + B')
            out.append(dict(d=d, x=x, p=p, B=B, L=L, k=k))
            break
        else:
            break
    return out

def inverse_search(y, n, maxk, a=3, b=1, nodecap=1500000):
    """Exhaust finite depth using the exact all-exponents-one lower bound."""
    nodes = 0
    reached_cap = False
    failed = set()

    def visit(x, rem, path):
        nonlocal nodes, reached_cap
        nodes += 1
        if nodes > nodecap:
            reached_cap = True
            return None
        if 0 < x < n:
            return (x, path)
        if rem == 0 or (x, rem) in failed:
            return None
        ar = a ** rem
        if 2 ** rem * ((a - 2) * x + b) - b * ar >= (a - 2) * n * ar:
            return None
        e = 1
        while True:
            num = 2 ** e * x - b
            optimistic = 2 ** (rem - 1) * ((a - 2) * num + b * a) - b * ar
            if optimistic >= (a - 2) * n * ar:
                break
            if num % a == 0 and num > 0:
                result = visit(num // a, rem - 1, path + (e,))
                if result is not None or reached_cap:
                    return result
            e += 1
        failed.add((x, rem))
        return None
    ans = visit(y, maxk, ())
    return dict(answer=ans, nodes=nodes, exhausted=not reached_cap, max_odd_steps=maxk)

def certificate(n, end, answer, a=3, b=1):
    m, path = answer
    x, D, E, j = (end['x'], 0, 0, 0)
    for e in path:
        check((2 ** e * x - b) % a == 0, '(2 ** e * x - b) % a == 0')
        x = (2 ** e * x - b) // a
        check(x > 0 and x % 2 == 1, 'x > 0 and x % 2 == 1')
        D = 2 ** e * D + b * a ** j
        E += e
        j += 1
    check(x == m and 0 < m < n, 'x == m and 0 < m < n')
    alpha = Fraction(2 ** E * end['p'], 2 ** end['L'] * a ** j)
    beta = Fraction(2 ** E * end['B'] - 2 ** end['L'] * D, 2 ** end['L'] * a ** j)
    check(alpha * n + beta == m, 'alpha * n + beta == m')
    return dict(n=n, endpoint=end, smaller=m, exponents=path, inverse_odd_steps=j, inverse_twos=E, extra_odd_steps=j - end['k'], extra_twos=E - end['L'], affine_slope=str(alpha), affine_constant=str(beta))

def block_next(state, d, cap, multiplier=3, offset=1):
    states = {state: ()}
    for a in (2,) + (1,) * (d - 1):
        new = {}
        for (s, K), path in states.items():
            for e in range(1, cap - s + a + 1):
                sp = s + e - a
                if sp < 0:
                    continue
                v = 2 ** e * K + offset * (2 ** sp - 1)
                if v % multiplier == 0:
                    new[sp, v // multiplier] = path + (e,)
        states = new
    return states

def word_bank(word, cap, multiplier=3, offset=1):
    states = {(0, 0): ()}
    for d in reversed(word):
        new = {}
        for st, path in states.items():
            for sp, pp in block_next(st, d, cap, multiplier, offset).items():
                new[sp] = path + pp
        states = new
    return states

def carry_closure(cap):
    todo = deque([(0, 0)])
    seen = {(0, 0)}
    while todo:
        st = todo.popleft()
        for d in (2, 3):
            for sp in block_next(st, d, cap):
                if sp not in seen:
                    seen.add(sp)
                    todo.append(sp)
    return seen

def propagate(states, word, cap):
    states = set(states)
    for d in reversed(word):
        states = set().union(*(set(block_next(st, d, cap)) for st in states))
    return states

def cylinders(states, extra):
    """Sufficient exact source congruences with slope strictly below one."""
    found = {}
    for r in range(1, extra + 1):
        mod = 3 ** r
        for s, K in sorted(states):
            maxE = (mod - 1).bit_length() - 1 - s
            if maxE < r:
                continue

            def visit(j, E, D, path):
                if j == r:
                    coef = 2 ** (s + E)
                    C = 2 ** E * K - D
                    residue = -C * pow(coef, -1, mod) % mod
                    if any(((h, residue % 3 ** h) in found for h in range(1, r + 1))):
                        return
                    found[r, residue] = dict(state=(s, K), extension=path, coefficient=coef, constant=C, denominator=mod, threshold=max(1, -C // coef + 1, C // (mod - coef) + 1))
                    return
                for e in range(1, maxE - E - (r - j - 1) + 1):
                    visit(j + 1, E + e, 2 ** e * D + 3 ** j, path + (e,))
            visit(0, 0, 0, ())
    return found

def contains(bank, n):
    return any(((r, n % 3 ** r) in bank for r in range(1, 13)))

def synchronization_test(cap, max_depth=16):
    """Exhaust the pair automaton through a fixed length; retain its scope."""
    universe = carry_closure(cap)
    edges = {(z, d): set(block_next(z, d, cap)) for z in universe for d in (2, 3)}

    def step(states, d):
        return frozenset().union(*(edges[z, d] for z in states))
    pairs = {(frozenset({(0, 0)}), frozenset(universe)): ()}
    rows = []
    for length in range(1, max_depth + 1):
        nxt = {}
        for (lo, hi), word in pairs.items():
            for d in (2, 3):
                low, high = (step(lo, d), step(hi, d))
                if low != high:
                    nxt[low, high] = (d,) + word
        rows.append((length, len(nxt)))
        pairs = nxt
        if not pairs:
            break
    return dict(cap=cap, states=len(universe), unsaturated_pairs=rows, sample_word=next(iter(pairs.values()), None))

def word_endpoint(word, a=3, b=1):
    p, B, L, k = (1, 0, 0, 0)
    for d in word:
        B = a ** d * B + b * (a ** d - 2 ** d) // (a - 2) * 2 ** L
        p *= a ** d
        L += d + 1
        k += d
    residue = -B * pow(p, -1, 2 ** L) % 2 ** L
    return dict(p=p, B=B, L=L, k=k, residue=residue)

def run():
    report = {'searches': [], 'certificates': [], 'banks': []}
    for n in (16324603, 39):
        hh = history(n)
        for length in sorted(set((1, 2, len(hh)))):
            end = hh[length - 1]
            for extra in (10, 14, 18, 22, 26):
                r = inverse_search(end['x'], n, end['k'] + extra)
                rr = dict(n=n, block=length, extra_allowance=extra, **r)
                report['searches'].append(rr)
                print(rr, flush=True)
                if r['answer']:
                    report['certificates'].append(certificate(n, end, r['answer']))
                    break
                if not r['exhausted']:
                    break
    for n in (16324603, 1644539, 188629308582567):
        hh = history(n)
        word = []
        prev = set()
        for length, end in enumerate(hh, 1):
            word.append(end['d'])
            bb = word_bank(word, 8)
            check(prev <= set(bb), 'prev <= set(bb)')
            additions = sorted(set(bb) - prev)
            row = dict(n=n, block=length, count=len(bb), additions=additions)
            report['banks'].append(row)
            prev = set(bb)
        print('bank', n, [(r['block'], r['count']) for r in report['banks'] if r['n'] == n], flush=True)
    universe = carry_closure(8)
    check(len(universe) == 163, 'len(universe) == 163')
    check(len(report['searches']) == 25, "len(report['searches']) == 25")
    check(all((r['answer'] is None and r['exhausted'] for r in report['searches'])), "all((r['answer'] is None and r['exhausted'] for r in report['searches']))")
    report['saturation'] = []
    for n in (16324603, 1644539, 188629308582567):
        word = [r['d'] for r in history(n)]
        for k in range(1, len(word) + 1):
            base = set(word_bank(word[:k], 8))
            upper = propagate(universe, word[:k], 8)
            check(base <= upper, 'base <= upper')
            if k >= 7:
                check(base == upper, 'base == upper')
                check(len(base) == (52 if n == 188629308582567 else 61), 'len(base) == (52 if n == 188629308582567 else 61)')
            report['saturation'].append(dict(n=n, blocks=k, base=len(base), upper=len(upper), equal=base == upper))
        print('saturation', n, [(r['blocks'], r['base'], r['upper']) for r in report['saturation'] if r['n'] == n], flush=True)
    common = set.intersection(*(set(word_bank(w, 8)) for w in ((2, 2), (2, 3), (3, 2), (3, 3))))
    check(len(common) == 17 and (4, 17) not in common, 'len(common) == 17 and (4, 17) not in common')
    uni = cylinders(common, 12)
    word = (2, 2, 2, 3, 2, 2, 2)
    specific = word_bank(word, 8)
    cyl = cylinders(specific, 12)
    mod = 3 ** 12

    def count(cc):
        return sum((3 ** (12 - r) for r, _ in cc))
    report['word_cover'] = dict(word=word, states=len(specific), universal=count(uni), specific=count(cyl), modulus=mod, universal_threshold=max((c['threshold'] for c in uni.values())), specific_threshold=max((c['threshold'] for c in cyl.values())))
    check((count(uni), count(cyl)) == (268710, 269530), '(count(uni), count(cyl)) == (268710, 269530)')
    check((report['word_cover']['universal_threshold'], report['word_cover']['specific_threshold']) == (3, 88), "(report['word_cover']['universal_threshold'], report['word_cover']['specific_threshold']) == (3, 88)")
    for ww in ((2, 2, 2), (2, 2, 3), (2, 3, 2), (2, 3, 3)):
        check((4, 17) in word_bank(ww, 8), '(4, 17) in word_bank(ww, 8)')
    small_n = 753147
    small_hh = history(small_n, cap=3)
    check([row['d'] for row in small_hh] == [2, 2, 2], "[row['d'] for row in small_hh] == [2, 2, 2]")
    small_path = word_bank((2, 2, 2), 8)[4, 17] + (1,) * 7
    report['short_word_certificate'] = certificate(small_n, small_hh[-1], (705279, small_path))
    end = word_endpoint(word)
    for (r, res), cert in sorted(cyl.items()):
        if any(((h, res % 3 ** h) in uni for h in range(1, r + 1))):
            continue
        step = 3 ** r
        for phase in range(res, mod, step):
            if contains(uni, phase):
                continue
            q = 2 ** end['L']
            n = end['residue'] + q * ((phase - end['residue']) * pow(q, -1, mod) % mod)
            if n < cert['threshold']:
                n += q * mod * ((cert['threshold'] - n + q * mod - 1) // (q * mod))
            hh = history(n, cap=len(word))
            check([z['d'] for z in hh] == list(word), "[z['d'] for z in hh] == list(word)")
            path = specific[tuple(cert['state'])] + cert['extension']
            m = (cert['coefficient'] * n + cert['constant']) // cert['denominator']
            c = certificate(n, hh[-1], (m, path))
            check(not contains(uni, n), 'not contains(uni, n)')
            report['word_cover']['new_certificate'] = c
            report['word_cover']['phase_certificate'] = cert
            break
        if 'new_certificate' in report['word_cover']:
            break
    witness = report['word_cover']['new_certificate']
    check((witness['n'], witness['smaller'], witness['endpoint']['x']) ==
          (619468888059, 580097065727, 2119231573150),
          'literal word-specific source and endpoint')
    check((witness['extra_odd_steps'], witness['extra_twos']) == (7, 11),
          'literal word-specific full inverse cost')
    print('word_cover', report['word_cover'], flush=True)
    report['synchronization'] = [synchronization_test(cap) for cap in range(2, 10)]
    for row, expected in zip(report['synchronization'], (2, 2, 3, 4, 7)):
        check(row['unsaturated_pairs'][-1] == (expected, 0), "row['unsaturated_pairs'][-1] == (expected, 0)")
    B5 = set(word_bank((3,) * 5, 7))
    check(len(B5) == 25, 'len(B5) == 25')
    check(propagate(B5, (3,), 7) == B5 and (7, 219) not in B5, 'propagate(B5, (3,), 7) == B5 and (7, 219) not in B5')
    check(block_next((7, 219), 3, 7)[7, 219] == (1, 2, 1), 'block_next((7, 219), 3, 7)[7, 219] == (1, 2, 1)')
    reach_word = (2, 3, 2, 2)
    reach_bank = word_bank(reach_word, 7)
    check((7, 219) in reach_bank, '(7, 219) in reach_bank')
    report['nonuniform_horizon'] = dict(cap=7, stable_base_count=len(B5), omitted_state=(7, 219), fixed_inverse_exponents=(1, 2, 1), exposing_suffix=reach_word, exposing_path=reach_bank[7, 219])
    check(Fraction(19, 27) / (1 - Fraction(16, 27)) == Fraction(19, 11), 'Fraction(19, 27) / (1 - Fraction(16, 27)) == Fraction(19, 11)')
    report['controls'] = []
    for a, b in ((3, 1), (3, -1), (5, 1)):
        end = word_endpoint((2, 2, 2, 3, 2, 2, 2), a, b)
        n = end['residue']
        hh = history(n, a, b, cap=7)
        check([r['d'] for r in hh] == [2, 2, 2, 3, 2, 2, 2], "[r['d'] for r in hh] == [2, 2, 2, 3, 2, 2, 2]")
        bank = word_bank((2, 2, 2, 3, 2, 2, 2), 8, a, b)
        for (s, K), path in bank.items():
            z = hh[-1]['x']
            for e in path:
                check((2 ** e * z - b) % a == 0, '(2 ** e * z - b) % a == 0')
                z = (2 ** e * z - b) // a
                check(z > 0 and z % 2 == 1, 'z > 0 and z % 2 == 1')
            check(z == 2 ** s * n + K, 'z == 2 ** s * n + K')
            check(len(path) == hh[-1]['k'], "len(path) == hh[-1]['k']")
            check(sum(path) == hh[-1]['L'] + s, "sum(path) == hh[-1]['L'] + s")
        report['controls'].append(dict(a=a, b=b, n=n, word='2223222', endpoint=hh[-1]['x'], checked_states=len(bank)))
    signed = history(5, 3, -1, cap=12)
    check(all((r['d'] == 2 and r['x'] == 5 for r in signed)), "all((r['d'] == 2 and r['x'] == 5 for r in signed))")
    control_search = inverse_search(5, 5, 30, 3, -1)
    check(control_search['exhausted'] and control_search['answer'] is None, "control_search['exhausted'] and control_search['answer'] is None")
    report['signed_cycle'] = control_search
    return report
