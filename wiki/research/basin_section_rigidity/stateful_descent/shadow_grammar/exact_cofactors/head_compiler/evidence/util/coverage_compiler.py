"""Compile guarded long-odd tails into exact dyadic classes of h.

Coverage is only for h >= 2*depth-1. No infinite rigidity or density-to-
coverage claim is made. This is the first test of an adaptive tail grammar.
"""
from fractions import Fraction as Q
from itertools import product
import importlib.util
from pathlib import Path
import json
import sys

P = Path(__file__).with_name('long_odd_compiler.py')
spec = importlib.util.spec_from_file_location('compiler', P)
C = importlib.util.module_from_spec(spec)
spec.loader.exec_module(C)
E = C.E


def main(depth):
    cover = {}
    history = []
    for length in range(1, depth+1):
        candidates = 0
        for first in 'up':
            for rest in product('oup', repeat=length-1):
                g = first+''.join(rest)
                # A trailing o cannot be the first productive tail: undoing
                # that last affine o preserves the compiler d. Nevertheless
                # include it here, so this shortcut is not an input.
                v = Q(0)
                for c in g:
                    v = E.F[c](v)
                ag, bg = C.counts(g)
                best = None
                for aH, H in E.zero_spectrum(v.numerator, v.denominator.bit_length()-1):
                    _, bH = C.counts(H)
                    d = (bH-aH)-(bg-ag)
                    if d >= 0:
                        continue
                    start = Q(2)**(d+1)
                    J = E.head(start.numerator, start.denominator.bit_length()-1, -2*d-1)
                    if J is None:
                        continue
                    change = 2*d+sum(E.C[c] for c in J)
                    row = dict(g=g, H=H, J=J, ag=ag, bg=bg, aH=aH, bH=bH,
                               d=d, change=change, min_t=max(0, aH-ag))
                    if best is None or change < best['change']:
                        best = row
                if best is None:
                    continue
                cl = C.actual_class(best)
                if cl is None:
                    continue
                candidates += 1
                e = cl['h_period'].bit_length()-1
                r = cl['h_residue']
                if any((j, r % 2**j) in cover for j in range(e+1)):
                    continue
                for key in list(cover):
                    if key[0] >= e and key[1] % 2**e == r:
                        del cover[key]
                best['class'] = cl
                # Prove the entire arithmetic class by the written recurrence;
                # independently test one admissible h using modular guards.
                h = r
                while h < max(cl['h_min'], 2*depth-1):
                    h += 2**e
                C.require(C.actual_tail(h, g), 'class replay')
                cover[(e, r)] = best
        measure = sum((Q(1, 2**e) for e, r in cover), Q(0))
        row = dict(length=length, guarded_candidates=candidates,
                   retained_classes=len(cover), dyadic_measure=str(measure))
        history.append(row)
        print(json.dumps(row), flush=True)
    max_e = max((e for e, r in cover), default=0)
    missing = [h for h in range(512)
               if not any(h % 2**e == r for e, r in cover)]
    output = dict(depth=depth, h_min=2*depth-1, history=history,
                  max_exponent=max_e, uncovered_below_512=missing,
                  classes=[cover[key] for key in sorted(cover)])
    (Path(__file__).resolve().parents[1] / 'output' / f'coverage_{depth}.json').write_text(json.dumps(output, indent=2)+'\n')


if __name__ == '__main__':
    (Path(__file__).resolve().parents[1] / 'output').mkdir(exist_ok=True)
    main(int(sys.argv[1]))
