"""Pay the extra doubled conductor first, then seek a small dyadic source map."""
from .attack_tests import carry, words, rotations, F, OUT
from .carry_triplets import decode
from .press_tests import peak_certificate, primitive_period
from itertools import combinations
import json

def panel(l, A):
    D = 2 ** A - 3 ** l
    E = 2 ** A + 3 ** l
    vals = {carry(w) for w in words(l, A)}
    groups = {}
    for C in vals:
        groups.setdefault(C % E, []).append(C)
    cycles = {}
    for bucket in groups.values():
        for ca, cb in combinations(sorted(bucket), 2):
            a, b = (decode(ca, l, A), decode(cb, l, A))
            v = a + b
            if primitive_period(v) < 2 * l:
                continue
            v = min(rotations(v))
            cycles[v] = [carry(t) // E for t in rotations(v)]
    candidates = []
    passed = []
    cache = {}
    for v, rs in cycles.items():
        for h, R in enumerate(rs):
            target = v[h:] + v[:h]
            for j in (1, 2, 3):
                Q = 2 ** j
                for p in range(1, 2 * Q, 2):
                    for s in range(1 - Q, Q, 2):
                        num = Q * R - s * D
                        if num % p or num // p not in vals:
                            continue
                        C = num // p
                        if C not in cache:
                            w = decode(C, l, A)
                            cache[C] = (w, [carry(t) for t in rotations(w)])
                        w, cs = cache[C]
                        if max(rs) >= max(cs):
                            continue
                        if Q * carry(target) != E * (p * C + s * D):
                            raise AssertionError('full doubled matching')
                        row = {'source': w, 'target': target, 'p': p, 'Q': Q, 's': s, 'D': D, 'E': E, 'source_native_states': cs, 'target_native_states': rs[h:] + rs[:h], 'native_source_max': max(cs), 'native_target_max': max(rs)}
                        candidates.append(row)
                        margin = peak_certificate(w + w, target, p, Q, s, s)
                        if margin:
                            row = dict(row, uniform_peak_margin=margin)
                            passed.append(row)
                            if len(passed) <= 3:
                                print('doubled packet', json.dumps(row), flush=True)
    rec = {'l': l, 'A': A, 'source_words': len(vals), 'new_balanced_half_cycles': len(cycles), 'native_peak_candidates': len(candidates), 'uniform_peak_packets': len(passed), 'examples': passed[:5], 'nonuniform_examples': candidates[:2]}
    print('doubled packet panel', l, A, 'cycles', len(cycles), 'candidates', len(candidates), 'uniform', len(passed), flush=True)
    return rec
if __name__ == '__main__':
    data = [panel(l, (3 ** l).bit_length()) for l in range(7, 11)]
    (OUT / 'doubled_packets.json').write_text(json.dumps(data, indent=2) + '\n')
