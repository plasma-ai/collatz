"""Actual suffixes, with symbolic H retained by the complete count decoder."""
import json
import sys
import time
from fractions import Fraction as F
from pathlib import Path
from symbolic_decoder import compile_B, at_k, eventual, materialize
from coupled_runs import step, affine


def one(h, D):
    H = h+1
    hh = min(h, D-2)
    A = (pow(9, 1 << hh, 1 << (hh+3+D))-1) >> (hh+3)
    x = (pow(3, H, 1 << D)*A-1) % (1 << D)
    B = ''
    cost = queries = 0
    answer = None
    start = time.monotonic()
    while cost < D:
        x, c = step(x)
        dc = 1 if c == 'o' else 2
        if cost+dc > D:
            break
        cost += dc
        B += c
        rows = at_k(B, H)
        queries += len(compile_B(B))
        rows = [r for r in rows if (r['rmin']-1).bit_length() <= h]
        if rows:
            row = min(rows, key=lambda r: F(r['price']))
            answer = {k: v for k,v in row.items() if k != 'trace'}
            if H < 1000:
                forward_head = materialize(row, H)
                answer['inverse_head'] = ''.join({'o':'V','u':'U','p':'P'}[c]
                                               for c in forward_head[::-1])
            break
        compile_B.cache_clear()
        eventual.cache_clear()
    out = dict(h=h,H=H,binary_cost=cost,exit_length=H+1+len(B),
               B=B,answer=answer,queries=queries,seconds=time.monotonic()-start)
    print(json.dumps({k:v for k,v in out.items() if k != 'answer'}),flush=True)
    print('answer',json.dumps(answer),flush=True)
    compile_B.cache_clear()
    eventual.cache_clear()
    return out


if __name__ == '__main__':
    D = int(sys.argv[1])
    rows = [one(int(h), D) for h in sys.argv[2:]]
    (Path(__file__).resolve().parents[1] / 'output' / 'continuation.json').write_text(json.dumps(rows,indent=2)+'\n')
