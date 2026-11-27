"""Replay the full-cofactor adaptive compiler using the unique decoders."""
from pathlib import Path
import importlib.util
import json
import sys
from fractions import Fraction as Q
from functools import lru_cache

P = Path(__file__).with_name('zero_decoder.py')
spec = importlib.util.spec_from_file_location('decoder', P)
Z = importlib.util.module_from_spec(spec)
spec.loader.exec_module(Z)
C = Z.C
E = Z.E


@lru_cache(maxsize=None)
def finish(excess):
    return Z.cycle_head(1, excess-1, 2*excess-1)


def one(h, budget):
    t = h+3
    bits = budget+3
    modulus = 2**bits
    B = 1
    for j in range(1, min(h, bits-1)):
        B = B*(1+2**(j+1)*B) % modulus
    x = (pow(3, t, modulus)*B-1) % modulus
    C.require(x % 2 == 0, 'end of complete initial odd run')
    g = ''
    D = ag = bg = 0
    while bg+2 <= budget:
        c = 'o' if x % 2 else 'u' if x % 4 == 0 else 'p'
        g += c
        if c == 'o':
            D *= 3
            ag += 1
            x = (3*x+1)//2
            bnew = bg+1
        elif c == 'u':
            D = 3*D+2**bg
            ag += 1
            x = 3*x//4
            bnew = bg+2
        else:
            D += 2**bg
            x = (x-2)//4
            bnew = bg+2
        bits -= bnew-bg
        bg = bnew
        x %= 2**bits
        for excess in range(2, min(t, bg-ag-1)+1):
            J = finish(excess)
            if J is None:
                continue
            H = Z.decode(D, bg, ag+excess)
            if H is None:
                continue
            aJ, bJ = C.counts(J)
            if aJ > 2**h or 1-excess+bJ < 0:
                continue
            d = -excess
            T = t-excess
            G = H+'V'*T+J
            C.require(E.replay(Q(-D, 2**bg), H) == 0, 'exact zero head')
            C.require(E.replay(E.state('o'*t+g), G) == 2, 'compiler identity')
            C.require(C.actual_tail(h, g), 'actual full-cofactor guard')
            Knew = 2**h-aJ
            ratio = Q(2)**(d+bJ+3*(Knew//2-2**(h-1)))*3**(Knew % 2)
            change = 2*d+2*bJ-3*aJ
            C.require(0 < ratio < 1 and change < 0, 'original-index payment')
            return dict(h=h, g=g, H=H, J=J, t=t, T=T, d=d, change=change,
                        ag=ag, bg=bg, aH=ag+excess, bH=bg, min_t=excess,
                        binary_precision=bg, shifted_original_ratio=str(ratio),
                        within_stable_precision=(bg <= h+1))
    return dict(h=h, status='unresolved', binary_budget=budget,
                last_binary_cost=bg, tested_tail=g)


if __name__ == '__main__':
    (Path(__file__).resolve().parents[1] / 'output').mkdir(exist_ok=True)
    budget = int(sys.argv[1])
    lo, hi = map(int, sys.argv[2:4])
    result = []
    for h in range(lo, hi+1):
        r = one(h, budget)
        result.append(r)
        print(json.dumps(r), flush=True)
    (Path(__file__).resolve().parents[1] / 'output' / f'adaptive_{budget}_{lo}_{hi}.json').write_text(json.dumps(result, indent=2)+'\n')
