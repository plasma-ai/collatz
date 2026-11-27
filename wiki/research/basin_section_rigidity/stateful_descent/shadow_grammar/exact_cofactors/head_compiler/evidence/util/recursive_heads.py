"""First tests of greedy and terminal-contraction zero-head reductions."""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from pathlib import Path
import importlib.util
import json

P = Path(__file__).with_name('long_odd_compiler.py')
spec = importlib.util.spec_from_file_location('compiler', P)
C = importlib.util.module_from_spec(spec)
spec.loader.exec_module(C)
E = C.E


def greedy(v):
    word = ''
    while v.denominator > 1:
        candidates = []
        for c, (a, d) in E.branches(v.numerator, v.denominator.bit_length()-1):
            vv = Q(a, 2**d)
            if vv <= -Q(1, 4) or vv == 0:
                candidates.append((c, vv))
        if not candidates:
            return None
        c, v = candidates[0]
        word += c
    return word if v == 0 else None


def main():
    tested = 0
    failed = []
    suboptimal = []
    absorption = 0
    for length in range(1, 9):
        for first in 'up':
            for rest in product('oup', repeat=length-1):
                g = first+''.join(rest)
                v = Q(0)
                for c in g:
                    v = E.F[c](v)
                full = dict(E.zero_spectrum(v.numerator, v.denominator.bit_length()-1))
                H = greedy(v)
                row = dict(g=g, v=str(v), exact=dict(full), greedy=H)
                if H is None:
                    if len(failed) < 8:
                        failed.append(row)
                elif C.counts(H)[0] < max(full):
                    if len(suboptimal) < 8:
                        suboptimal.append(row)
                # On (-3/8,-1/4), every successful zero head starts P.
                if -Q(3, 8) < v < -Q(1, 4):
                    nextv = E.F['p'](v)
                    nextfull = dict(E.zero_spectrum(nextv.numerator, nextv.denominator.bit_length()-1))
                    C.require(set(full) == set(nextfull), 'P absorption spectrum')
                    for weight in full:
                        C.require(nextfull[weight][0] == 'P', 'forced first P')
                    absorption += 1
                tested += 1
    print(json.dumps(dict(tested=tested, greedy_dead_ends=failed,
                         greedy_suboptimal=suboptimal,
                         absorbed_p_extensions=absorption), indent=2))


if __name__ == '__main__':
    main()
