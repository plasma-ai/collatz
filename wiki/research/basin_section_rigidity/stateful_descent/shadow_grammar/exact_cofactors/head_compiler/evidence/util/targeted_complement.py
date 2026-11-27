"""First test of adaptive exact-cofactor tails on missing h classes."""
from fractions import Fraction as Q
from pathlib import Path
import importlib.util
import json
import sys
from functools import lru_cache
from itertools import product

P = Path(__file__).with_name('long_odd_compiler.py')
spec = importlib.util.spec_from_file_location('compiler', P)
C = importlib.util.module_from_spec(spec)
spec.loader.exec_module(C)
E = C.E


@lru_cache(maxsize=None)
def extrema(d, weight):
    """Exact extrema, not interval membership, of -2^d g(0).

    First departure is u or p, giving (d,weight,numerator)=(2,1,1)
    or (2,0,1). Subsequent maps on the positive numerator are
    o: 3D, u: 3D+2^d, p: D+2^d. Monotonicity proves the bounds.
    """
    if d == 2 and weight in (0, 1):
        return (1, 1)
    if d < 3 or weight < 0 or weight >= d:
        return None
    choices = []
    for dd, ww, mult, extra in ((d-1, weight-1, 3, 0),
                                (d-2, weight-1, 3, 2**(d-2)),
                                (d-2, weight, 1, 2**(d-2))):
        bounds = extrema(dd, ww)
        if bounds is not None:
            choices.append((mult*bounds[0]+extra, mult*bounds[1]+extra))
    return (min(x[0] for x in choices), max(x[1] for x in choices)) if choices else None


@lru_cache(maxsize=400000)
def weighted_zero(a, d, weight):
    if d == 0:
        return '' if a == 0 and weight == 0 else None
    if weight < 0 or weight > d-1 or d == 1 or -4*a < 2**d or -a > 3**(d-2):
        return None
    bounds = extrema(d, weight)
    if bounds is None or not bounds[0] <= -a <= bounds[1]:
        return None
    for c, (aa, dd) in E.branches(a, d):
        tail = weighted_zero(aa, dd, weight-(c != 'P'))
        if tail is not None:
            return c+tail
    return None


def selfcheck():
    checked = 0
    for length in range(1, 7):
        for first in 'up':
            for rest in product('oup', repeat=length-1):
                v = Q(0)
                for c in first+''.join(rest):
                    v = E.F[c](v)
                d = v.denominator.bit_length()-1
                full = dict(E.zero_spectrum(v.numerator, d))
                for weight in range(d):
                    word = weighted_zero(v.numerator, d, weight)
                    C.require((word is not None) == (weight in full), 'weighted/full spectrum comparison')
                    if word is not None:
                        C.require(E.replay(v, word) == 0 and C.counts(word)[0] == weight,
                                  'weighted witness')
                    checked += 1
    print(json.dumps(dict(complete_spectrum_comparisons=checked)), flush=True)


def one(h, budget=64):
    t = h+3
    bits = t+budget+3
    x = (2*pow(3, 2**h, 2**bits)-3) % 2**bits
    for _ in range(t):
        C.require(x % 2 == 1, 'initial odd run')
        x = ((3*x+1)//2) % 2**(bits-1)
        bits -= 1
    C.require(x % 2 == 0, 'complete initial run')
    g = ''
    v = Q(0)
    while bits >= 5:
        c = 'o' if x % 2 else 'u' if x % 4 == 0 else 'p'
        g += c
        v = E.F[c](v)
        if c == 'o':
            x = (3*x+1)//2
            bits -= 1
        elif c == 'u':
            x = 3*x//4
            bits -= 2
        else:
            x = (x-2)//4
            bits -= 2
        x %= 2**bits
        ag, bg = C.counts(g)
        heads = []
        for excess in range(2, t+1):
            aH = ag+excess
            Jstart = Q(2)**(1-excess)
            if E.head(Jstart.numerator, Jstart.denominator.bit_length()-1, 2*excess-1) is None:
                continue
            H = weighted_zero(v.numerator, v.denominator.bit_length()-1, aH)
            if H is not None:
                heads.append((aH, H))
                break
        for aH, H in heads:
            _, bH = C.counts(H)
            T = t+ag-aH
            if T < 0:
                continue
            d = (bH-aH)-(bg-ag)
            if d >= 0:
                continue
            start = Q(2)**(d+1)
            J = E.head(start.numerator, start.denominator.bit_length()-1, -2*d-1)
            if J is None:
                continue
            aJ, bJ = C.counts(J)
            C.require(2**h >= aJ and 1+d+bJ >= 0, 'actual reserve and binary exponent')
            G = H+'V'*T+J
            C.require(E.replay(E.state('o'*t+g), G) == 2, 'complete shadow head')
            C.require(C.actual_tail(h, g), 'actual full-cofactor tail')
            change = 2*d+2*bJ-3*aJ
            Knew = 2**h-aJ
            ratio = Q(2)**(d+bJ+3*(Knew//2-2**(h-1)))*3**(Knew % 2)
            C.require(0 < ratio < 1 and change < 0, 'original payment')
            row = dict(h=h, g=g, H=H, J=J, T=T, d=d, change=change,
                       binary_precision=bg, shifted_original_ratio=str(ratio),
                       ag=ag, bg=bg, aH=aH, bH=bH, min_t=max(0, aH-ag))
            row['stable_class'] = C.actual_class(row)
            row['within_stable_precision'] = bg <= h+1
            return row
    return dict(h=h, status='unresolved at tested precision', binary_budget=budget,
                last_checked_binary_cost=C.counts(g)[1], tested_tail=g)


if __name__ == '__main__':
    (Path(__file__).resolve().parents[1] / 'output').mkdir(exist_ok=True)
    if len(sys.argv) > 1 and sys.argv[1] == 'check':
        selfcheck()
        raise SystemExit(0)
    budget = int(sys.argv[1]) if len(sys.argv) > 1 else 64
    inputs = (19, 22) if budget > 64 else range(19, 25)
    result = []
    for h in inputs:
        row = one(h, budget)
        result.append(row)
        print(json.dumps(row), flush=True)
        E.head.cache_clear()
        E.zero_spectrum.cache_clear()
        weighted_zero.cache_clear()
    filename = f'targeted_complement_{budget}.json' if budget > 64 else 'targeted_complement.json'
    (Path(__file__).resolve().parents[1] / 'output' / filename).write_text(json.dumps(result, indent=2)+'\n')
