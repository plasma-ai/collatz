"""First tests of a native-block repair for the nonbinary temporal remainder."""

from __future__ import annotations

from fractions import Fraction as F
from itertools import combinations, product

P, Q, D = 243, 128, 115
WORDS = ['1101110', '1110110']


def need(ok, message):
    if not ok:
        raise ArithmeticError(message)


def deposit(word):
    p, e = 1, 0
    for j, bit in enumerate(word):
        if bit == '1':
            p *= 3
            e *= 3
        else:
            e += 2**j
    return p, e


def literal_z(z, length):
    word = ''
    state = z
    for _ in range(length):
        bit = 1 if state % 2 == 0 else 0
        word += str(bit)
        state = 3 * state // 2 if bit else (state + 1) // 2
    p, e = deposit(word)
    need(2**length * state == p * z + e, 'native shifted-coordinate replay')
    return state, word, p, e


def source_lift(bits):
    modulus = Q ** len(bits)
    r = (
        D
        * sum(s * Q**i * pow(P, -i - 1, modulus) for i, s in enumerate(bits))
        % modulus
    )
    y = r + modulus * ((107 - r) * pow(modulus, -1, D) % D)
    z = (36 * y - 172) // D
    need(z % 36 == 32, 'native original source class')
    final, word, p, e = literal_z(z, 7 * len(bits))
    need(word == ''.join(WORDS[s] for s in bits), 'native binary word')
    return z, final, word, p, e


def remainder_control():
    all_deposits = []
    for zeros in combinations(range(7), 2):
        w = ''.join('0' if i in zeros else '1' for i in range(7))
        p, e = deposit(w)
        all_deposits.append((e, w))
    need(
        100 not in {e for e, _ in all_deposits}
        and 208 not in {e for e, _ in all_deposits},
        'switch deposits have no seven-step five-odd realization',
    )
    rows = []
    for s, t in product((0, 1), repeat=2):
        z, _, _, _, _ = source_lift((s, t))
        z1 = (P * z + 172 - 36 * s) // Q
        z2 = (P * z1 + 172 - 36 * t) // Q
        r0, r1 = 2 * z - z1, 2 * z1 - z2
        actual, word, pp, ee = literal_z(r0, 7)
        rows.append(
            {
                'pair': [s, t],
                'native_remainder': r0,
                'formal_next': r1,
                'formal_deposit': 172 - 36 * (2 * s - t),
                'actual_next': actual,
                'actual_word': word,
                'actual_odd_count': word.count('1'),
                'actual_deposit': ee,
                'same_clock_alignment': actual == r1,
            }
        )
    return {'five_odd_deposits': sorted(all_deposits), 'switch_tests': rows}


def affine_code_test(k):
    # z=32+36u -> z'=m+delta*u.  For a k-block code with k>=2,
    # gcd of the two independent input deposit differences is 36.
    # Thus an affine slope common to every word has 36*alpha integral.
    # For k=1 the same conclusion follows from the two deposits directly.
    fixtures = [source_lift(bits) for bits in product((0, 1), repeat=k)]
    pk, qk = P**k, Q**k
    # Every native length-7k, weight-5k deposit lies between 0 and
    # (2^(2k)-1)*3^(5k).  This bounds beta and therefore m without a guess.
    max_e = (2 ** (2 * k) - 1) * 3 ** (5 * k)
    input_e = fixtures[0][-1]
    hits = []
    trials = 0
    for delta in range(1, 36):
        alpha = F(delta, 36)
        beta_low = (alpha * input_e - max_e) / (pk - qk)
        beta_high = alpha * input_e / (pk - qk)
        low = (beta_low + 32 * alpha).__ceil__()
        high = (beta_high + 32 * alpha).__floor__()
        for m in range(low, high + 1):
            beta = F(m) - 32 * alpha
            trials += 1
            outputs = []
            good = True
            for z, zn, word, _, _ in fixtures:
                zp = m + delta * ((z - 32) // 36)
                # Negative exceptional representatives can be shifted by the
                # entire native source period without changing their parity.
                if zp <= 1:
                    period = 36 * Q**k
                    shift = (2 - zp + delta * Q**k - 1) // (delta * Q**k)
                    z += period * shift
                    zn = (pk * z + deposit(word)[1]) // qk
                    zp = m + delta * ((z - 32) // 36)
                target = alpha * zn + beta
                actual, output, pp, ee = literal_z(zp, 7 * k)
                if pp != pk or target.denominator != 1 or actual != target:
                    good = False
                    break
                outputs.append(output)
            if good:
                hits.append(
                    {
                        'delta': delta,
                        'm': m,
                        'alpha': str(alpha),
                        'beta': str(beta),
                        'output_words': outputs,
                    }
                )
    return {'block_letters': k, 'trials': trials, 'hits': hits}


def run():
    out = {
        'remainder': remainder_control(),
        'affine_native_codes': [affine_code_test(k) for k in (1, 2, 3)],
    }
    # All three images are different native embeddings of the same y source.
    expected = [(17, 13), (26, 22), (32, 28)]
    for row in out['affine_native_codes']:
        need(
            [(h['delta'], h['m']) for h in row['hits']] == expected,
            'complete affine recoding test gives exactly three contractions',
        )
        for h in row['hits']:
            delta, m = h['delta'], h['m']
            e = 107 * delta - 115 * m
            need(e in (324, 252, 204), 'recoded zero-branch deposit')
            for y in (107, 222, 337):
                z = (36 * y - 172) // 115
                zp = F(h['alpha']) * z + F(h['beta'])
                need(
                    zp == F(delta * y - e, 115) and (115 * zp + e) / delta == y,
                    'canonical source unchanged by native recoding',
                )
            h['zero_branch_deposit'] = e
            h['canonical_y_is_unchanged'] = True
    switches = [
        r for r in out['remainder']['switch_tests'] if r['pair'][0] != r['pair'][1]
    ]
    need(
        sum(r['actual_odd_count'] - 5 for r in switches) == -2,
        'two switch deficits cannot be a two-state phase coboundary',
    )
    return out
