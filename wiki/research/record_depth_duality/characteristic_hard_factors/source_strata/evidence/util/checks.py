"""Exact finite signed-residue, dilation and counting checks."""
import itertools
from util import gaps as st
def st_boundary_tests():
    count = 0
    for k in range(1, 7):
        for word in itertools.product('AB', repeat=k):
            w = ''.join(word)
            p = sum((1 + (c == 'B') for c in w))
            pos, acc = ([], 0)
            for i, c in enumerate(w):
                acc += 1 + (c == 'B')
                if c == 'B':
                    pos.append((i, acc))
            mod = 3 ** k
            residues = set()
            for eps in itertools.product((-1, 0, 1), repeat=len(pos)):
                val = sum((e * 3 ** i * 2 ** (p - s) for e, (i, s) in zip(eps, pos)))
                residues.add(val * pow(2, -p, mod) % mod)
            direct = {d for d in range(mod) if st.survives(d, w) is not None}
            if not residues == direct:
                raise ArithmeticError('Certificate obligation failed: residues == direct')
            mu = min((d or mod for d in residues))
            if not st.survives(mu, w) is not None:
                raise ArithmeticError('Certificate obligation failed: st.survives(mu, w) is not None')
            if not all((st.survives(d, w) is None for d in range(1, mu))):
                raise ArithmeticError('Certificate obligation failed: all((st.survives(d, w) is None for d in range(1, mu)))')
            for h, r in ((0, 0), (1, 1), (2, mod // 2), (3, mod - 1)):
                y = h * mod + r
                exact = sum(((y - a) // mod + 1 for a in residues if a <= y)) - 1
                if not exact == h * len(residues) + sum((0 < a <= r for a in residues)):
                    raise ArithmeticError('Certificate obligation failed: exact == h * len(residues) + sum((0 < a <= r for a in residues))')
            count += 1
    return {'exhaustive_words': count, 'zero_class_example': {'word': 'A', 'mu': 3}}

def count_tests():
    words = st.standard_words(8)
    cuts = [2 ** e for e in (12, 16, 20, 24, 28, 32, 36)]
    result, long_survivors = ({}, {})
    for n in range(1, 7):
        w = words[n]
        modulus = 3 ** len(w)
        if n <= 4:
            residues = [0] + st.survivors_upto(w, modulus - 1)
            counts = [sum(((y - r) // modulus + 1 for r in residues if r <= y)) - 1 for y in cuts]
        else:
            survivors = st.survivors_upto(w, cuts[-1])
            long_survivors[n] = survivors
            counts = [sum((d <= y for d in survivors)) for y in cuts]
        result[str(n)] = {'length': len(w), 'counts': dict(zip(map(str, cuts), counts))}
    pairs = []
    for d in long_survivors[6]:
        image = st.survives(d, words[6])
        if not image is not None:
            raise ArithmeticError('Certificate obligation failed: image is not None')
        fails = st.survives(image, words[6]) is None
        z = image
        failure = None
        for i, symbol in enumerate(words[6]):
            zz = st.step(z, symbol)
            if zz is None:
                failure = {'index': i, 'letter': symbol, 'state': z, 'residue': z % 3}
                break
            z = zz
        unit, v3 = (d, 0)
        while unit % 3 == 0:
            unit //= 3
            v3 += 1
        pairs.append({'source': d, 'image': image, 'second_pass_fails': fails, 'v3_source': v3, 'second_failure': failure})
    if not all((row['second_pass_fails'] for row in pairs)):
        raise ArithmeticError("Certificate obligation failed: all((row['second_pass_fails'] for row in pairs))")
    if not not st.survivors_upto(words[6] * 2, cuts[-1]):
        raise ArithmeticError('Certificate obligation failed: not st.survivors_upto(words[6] * 2, cuts[-1])')
    return {'counts': result, 'S6_pairs': pairs, 'S5_survivors_to_2pow36': long_survivors[5], 'S6_square_empty_to': cuts[-1]}

def zero_valuation_test():
    cases = 0
    for k in range(1, 7):
        for word in itertools.product('AB', repeat=k):
            w = ''.join(word)
            bound = 500
            reconstructed = set(range(3 ** k, bound + 1, 3 ** k))
            total = 0
            for j, c in enumerate(w):
                if c == 'B':
                    for a in range(1, bound // 3 ** j + 1):
                        if a % 3:
                            tail_output = st.survives(2 ** total * a, w[j:])
                            if tail_output is not None:
                                original = 3 ** j * a
                                if not st.survives(original, w) == tail_output:
                                    raise ArithmeticError('Certificate obligation failed: st.survives(original, w) == tail_output')
                                reconstructed.add(original)
                total += 1 + (c == 'B')
            direct = {d for d in range(1, bound + 1) if st.survives(d, w) is not None}
            if not reconstructed == direct:
                raise ArithmeticError('Certificate obligation failed: reconstructed == direct')
            cases += 1
    if not st.survives(2, 'BA') == 2:
        raise ArithmeticError("Certificate obligation failed: st.survives(2, 'BA') == 2")
    if not st.survives(8, 'BA') is None:
        raise ArithmeticError("Certificate obligation failed: st.survives(8, 'BA') is None")
    if not st.survives(6, 'BBA') is None:
        raise ArithmeticError("Certificate obligation failed: st.survives(6, 'BBA') is None")
    return {'cases': cases, 'max_source': 500, 'dropping_dilation_counterexample': {'word': 'BBA', 'source': 6, 'v3': 1, 'unit': 2, 'required_tail_input': 8}}
