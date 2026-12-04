"""Exact cylinder and split-sum minima for the native binary language."""

from bisect import bisect_left

P, Q, R = 243, 128, 115


def need(ok, message):
    if not ok:
        raise AssertionError(message)


def replay(y, word):
    need(y > 0 and y % R == 106, 'positive native source')
    for digit in word:
        e = int(digit)
        need(e in (0, 1), 'binary phase')
        need(y % Q == (Q - 1 if e else 0), 'exact legal phase residue')
        y = (P * y + R * e) // Q
        need(y % R == 106, 'native coset preserved')
    return y


def least_native(r, modulus, phase):
    target = ((106 + phase) * pow(Q, -1, R)) % R
    k = r + modulus * (((target - r) * pow(modulus, -1, R)) % R)
    if Q * k - phase <= 0:
        k += R * modulus
    return k


def cylinder_minima(max_signed=16):
    # residue, endpoint at that residue, first phase, current phase, word
    states = [(0, 0, e, e, str(e)) for e in (0, 1)]
    modulus = power = 1
    rows = []
    for t in range(max_signed + 1):
        need(len(states) == 2 ** (t + 1), 'all phase-labelled cylinders')
        candidates = []
        for r, kt, first, last, word in states:
            k = least_native(r, modulus, first)
            candidates.append((k, Q * k - first, word))
        k, y, word = min(candidates)
        replay(y, word)
        rows.append({'signed_steps': t, 'y_steps': t + 1,
                     'least_k': k, 'least_y': y, 'delta_word': word})
        if t == max_signed:
            break
        next_states = []
        inverse = pow(P * power, -1, Q)
        for r, kt, first, last, word in states:
            for nxt in (0, 1):
                d = nxt - last
                a = -(P * kt + d) * inverse % Q
                numerator = P * (kt + power * a) + d
                need(numerator % Q == 0, 'exact lifted endpoint')
                next_states.append((r + modulus * a, numerator // Q,
                                    first, nxt, word + str(nxt)))
        states = next_states
        modulus *= Q
        power *= P
    return rows


def minimum(n):
    """Minimize all 2**n binary words using two complete half tables."""
    need(n >= 1, 'positive y-step length')
    modulus = Q ** n
    constant = -106 * pow(R, -1, modulus) % modulus
    inverse = pow(P, -1, modulus)
    multiplier = Q * inverse % modulus
    coefficients = [-inverse % modulus]
    for _ in range(n - 1):
        coefficients.append(coefficients[-1] * multiplier % modulus)
    split = n // 2
    second = [0]
    for coefficient in coefficients[split:]:
        second += [(value + coefficient) % modulus for value in second]
    order = sorted((value, i) for i, value in enumerate(second))
    del second
    need(len(order) == 2 ** (n - split), 'complete second-half table')
    values = [value for value, _ in order]
    best, witness = modulus, None
    first = gray = 0
    for i in range(1 << split):
        if i:
            newgray = i ^ (i >> 1)
            bit = (gray ^ newgray).bit_length() - 1
            sign = 1 if (newgray >> bit) & 1 else -1
            first = (first + sign * coefficients[bit]) % modulus
            gray = newgray
        target = (-constant - first) % modulus
        pos = bisect_left(values, target)
        if pos == len(order):
            pos = 0
        second, bits = order[pos]
        candidate = (constant + first + second) % modulus
        if candidate < best:
            best, witness = candidate, gray | (bits << split)
    need(witness is not None, 'a minimizing word exists')
    y = 106 + R * best
    word = ''.join(str((witness >> i) & 1) for i in range(n))
    replay(y, word)
    k = (y + int(word[0])) // Q
    return {'signed_steps': n - 1, 'y_steps': n,
            'least_y': y, 'least_k': k, 'delta_word': word}


def check(fixtures, quick):
    need([r['signed_steps'] for r in fixtures] == list(range(42)),
         'retained fixture coverage is exactly t=0..41')
    cylinders = cylinder_minima()
    end = 17 if quick else 42
    for n in range(1, end + 1):
        row = minimum(n)
        need(row == fixtures[n - 1], f'recomputed exact minimum at N={n}')
        need(row['least_k'] >= 64 ** (n - 1), f'finite GH at t={n - 1}')
        if n <= 17:
            need(row == cylinders[n - 1], 'independent cylinder cross-check')
    for row in fixtures[:2]:
        survivors = []
        for y in range(106, row['least_y'] + 1, R):
            z = y
            for _ in range(row['y_steps']):
                if z % Q not in (0, Q - 1):
                    break
                e = int(z % Q == Q - 1)
                z = (P * z + R * e) // Q
            else:
                survivors.append(y)
        need(survivors == [row['least_y']], 'direct first-two-minima scan')
    k = 20377265366375274246235853441979
    word = '101101010100001000'
    replay(Q * k - 1, word)
    need(k < Q ** 15 and len(word) == 18, 'two-zero-lift witness')
    need(all(k % Q ** t == k for t in (15, 16, 17)),
         'successive zero digits after exposing the source')
    need(Q * 112 - P * 59 == -1 and 59 < 64,
         'relaxed-coset height counterexample')
    need((Q * 59 - 1) % R != 106, 'relaxed witness is outside native coset')
    m = 14038596381612258492094717403681371
    n = (P * m + 287) // Q
    replay((115 * n + 251) // 36, '11100000010110001')
    return f'exhaustive t=0..{end - 1}; cylinders through t=16; exact witnesses'
