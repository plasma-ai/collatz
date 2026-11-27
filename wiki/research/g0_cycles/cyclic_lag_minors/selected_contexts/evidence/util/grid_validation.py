"""Cross-check the complete grid, controls, and the scaled-pair distinction."""
import itertools
import json
import random
from fractions import Fraction as F
from pathlib import Path
from paths import OUTPUT, EVIDENCE, require
from pairs import core, grid, source
from control_sources import SOURCES, CTRL, shortcut_from_bits
HERE = OUTPUT

def brute(ns, d, nonintegral=False):
    vals = [core(b - a)[0] for a, b in itertools.combinations(ns, 2) if a != b and (not nonintegral or (b - a) % d)]
    return min(vals) if vals else None

def main():
    rng = random.Random(904)
    checks = 0
    for _ in range(80):
        ns = rng.sample(range(-10000, 10000), rng.randrange(2, 35))
        for flag in [False, True]:
            actual, b = grid(ns, 35, nonintegral=flag)
            require((None if b is None else b[0]) == brute(ns, 35, flag), '(None if b is None else b[0]) == brute(ns, 35, flag)')
            checks += 1
    counter = None
    for word in [json.loads((EVIDENCE / 'assets/inputs.json').read_text())['scaled_pair_word']]:
        a, k = (65, 41)
        ns, bits, d = source(word)
        ordinary_min = brute(ns, d)
        xs = [x for x, bit in zip(ns, bits) if bit]
        for L in [1, 2, 3]:
            B = [sum((word[(i + s) % k] for s in range(L))) for i in range(k)]
            H = max(B)
            scaled = [x * 2 ** (H - b) for x, b in zip(xs, B)]
            sm = brute(scaled, d)
            if sm < ordinary_min:
                pair = min(itertools.combinations(range(k), 2), key=lambda ij: core(scaled[ij[0]] - scaled[ij[1]])[0])
                counter = {'word': word, 'A': a, 'K': k, 'L': L, 'pair': pair, 'weights': [B[i] for i in pair], 'pair_norm': ordinary_min / d, 'scaled_norm': sm / d, 'pair_core': ordinary_min, 'scaled_core': sm, 'D': d}
                break
        if counter:
            break
    require(counter is not None, 'scaled pair strictly beats every actual pair')
    controls = []
    for name, word, mu, c in SOURCES:
        if len(word) > 10:
            continue
        ns, bits, d = source(word, mu, c)
        integral = all((x % d == 0 for x in ns))
        for L in [1, 2, 3]:
            xs = [x for x, bit in zip(ns, bits) if bit]
            K = len(word)
            B = [sum((word[(i + s) % K] for s in range(L))) for i in range(K)]
            H = max(B)
            scaled = [x * 2 ** (H - b) for x, b in zip(xs, B)]
            if len(scaled) < 2:
                continue
            least = min((core(y - x, (2, mu))[0] for x, y in itertools.combinations(scaled, 2)))
            if integral:
                require(least >= d, 'least >= d')
            controls.append([name, L, least / d, integral])
    require(F(31 - 49, 4) == F(-9, 2), 'F(31 - 49, 4) == F(-9, 2)')
    out = {'grid_vs_brute_checks': checks, 'scaled_pair_counterexample': counter, 'scaled_controls': controls, 'inverse_dyadic_integrality_counterexample': '(31-49)/4=-9/2'}
    print(out, flush=True)
    (HERE / 'grid_validation.json').write_text(json.dumps(out, indent=1))
if __name__ == '__main__':
    main()
