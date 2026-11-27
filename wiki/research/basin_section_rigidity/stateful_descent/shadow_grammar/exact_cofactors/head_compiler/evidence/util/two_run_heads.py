"""Exact first tests of mixed cycle heads after two full odd runs.

The exponent K=2^h is used only through modular exponentiation to obtain
literal guards. No 2-adic limit replaces the integer cofactor.
"""
from fractions import Fraction
from pathlib import Path
import importlib.util
import json
import sys

UTIL = Path(__file__).resolve().parents[3] / 'evidence/util/exact_heads.py'
spec = importlib.util.spec_from_file_location('exact_heads', UTIL)
E = importlib.util.module_from_spec(spec)
spec.loader.exec_module(E)


def require(ok, message):
    if not ok:
        raise ValueError(message)


def check_head(f):
    vv = E.state(f)
    H = E.paying_head(f)
    if H is None:
        return None
    require(E.replay(vv, H) == 2, 'head endpoint')
    af = sum(E.AB[c][0] for c in f)
    bf = sum(E.AB[c][1] for c in f)
    aH = sum(E.AB[c][0] for c in H)
    bH = sum(E.AB[c][1] for c in H)
    change = 2*(bH-bf)+3*(af-aH)
    require(change < 0, 'strict weight payment')
    return dict(f=f, head=H, change=change, af=af, bf=bf, aH=aH, bH=bH)


def first_two_runs(h, precision):
    K = 2**h
    x = (2*pow(3, K, 2**precision)-3) % 2**precision
    bits = precision
    f = ''
    runs = []
    for _ in range(2):
        t = 0
        while x % 2:
            if bits < 3:
                return None
            x = ((3*x+1)//2) % 2**(bits-1)
            bits -= 1
            f += 'o'
            t += 1
        if bits < 3:
            return None
        g = 'u' if x % 4 == 0 else 'p'
        x = (3*x//4 if g == 'u' else (x-2)//4) % 2**(bits-2)
        bits -= 2
        f += g
        runs.append((t, g))
    return f, runs


def main():
    # First-run obstruction: the full cycle-head recursion agrees with the
    # symbolic no-cheaper-head proof for all tested t, including both tails.
    for t in range(1, 65):
        for g in ('u', 'p'):
            f = 'o'*t+g
            require(check_head(f) is None, ('one-run obstruction', t, g))
            H = g.upper() + 'V'*t
            require(E.replay(E.state(f), H) == 2, 'cancelling head')
    symbolic = {}
    for g in ('u', 'p'):
        for z in ('u', 'p'):
            found = []
            for t in range(2, 17):
                for k in range(0, 17):
                    f = 'o'*t+g+'o'*k+z
                    H = check_head(f)
                    if H is not None:
                        found.append(dict(t=t, k=k, **H))
            symbolic[g+z] = dict(count=len(found), examples=found[:10])
    actual = []
    for h in range(1, 65):
        precision = max(128, 4*h+32)
        while True:
            result = first_two_runs(h, precision)
            if result is not None:
                break
            precision *= 2
        f, runs = result
        require(runs[0][0] == h+3, 'first run formula')
        H = check_head(f)
        row = dict(h=h, runs=runs, f=f, precision=precision, paid=H is not None)
        if H:
            require(H['aH'] <= 2**h+H['af'], 'actual ternary reserve')
            require(1+H['bH']-H['bf'] >= 0, 'actual binary integrality')
            row.update(H)
        actual.append(row)
        E.head.cache_clear()
    print(json.dumps(dict(one_run_tests=128, symbolic=symbolic, actual=actual), indent=2))


if __name__ == '__main__':
    main()
