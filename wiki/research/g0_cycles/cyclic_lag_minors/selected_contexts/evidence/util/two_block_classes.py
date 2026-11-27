"""Test the best two-ended repair: an exactly integral interior charge."""
import json
from fractions import Fraction as F
from pathlib import Path
from paths import OUTPUT, EVIDENCE, require
from pairs import source
from coupled_links import two_ends
HERE = OUTPUT

def ballot_words(k, a):
    ceilings = [(3 ** t).bit_length() - 1 for t in range(k)]

    def visit(prefix, b, s):
        t = len(prefix)
        if t == k - 1:
            e = a - b
            if e >= 1:
                yield (prefix + [e], 3 * s + 2 ** b)
            return
        for e in range(1, ceilings[t + 1] - b + 1):
            yield from visit(prefix + [e], b + e, 3 * s + 2 ** b)
    yield from visit([], 0, 0)

def main():
    trials = []
    for k in range(3, 16):
        a = (3 ** k).bit_length()
        h = 2 ** a + 3 ** k
        seen = {}
        total = 0
        for word, s in ballot_words(k, a):
            total += 1
            r = s % h
            if r in seen and s != seen[r][0]:
                s0, w0 = seen[r]
                if s < s0:
                    s, s0, word, w0 = (s0, s, w0, word)
                gap = F(s - s0, h)
                require(gap.denominator == 1 and int(gap) % 2 == 0, 'gap.denominator == 1 and int(gap) % 2 == 0')
                n, bits, d = source(word + w0)
                require(F(n[a] - n[0], d) == gap, 'F(n[a] - n[0], d) == gap')
                require(n[0] == min(n), 'n[0] == min(n)')
                require(len(set(n)) == len(n), 'len(set(n)) == len(n)')
                report = two_ends(word + w0)
                out = {'half_A': a, 'half_K': k, 'S1': s, 'S2': s0, 'h': h, 'd': 2 ** a - 3 ** k, 'first_word': word, 'second_word': w0, 'integral_gap': int(gap), 'minimum': str(F(n[0], d)), 'weak_strong': report, 'tested_before_collision': total, 'previous_trials': trials}
                print(out, flush=True)
                (HERE / 'two_block_classes.json').write_text(json.dumps(out, indent=1))
                return
            seen[r] = (s, word)
        trials.append({'A': a, 'K': k, 'ballot_words': total, 'collisions': 0})
        print(trials[-1], flush=True)
    (HERE / 'two_block_classes.json').write_text(json.dumps({'previous_trials': trials, 'collision': None}, indent=1))
if __name__ == '__main__':
    main()
