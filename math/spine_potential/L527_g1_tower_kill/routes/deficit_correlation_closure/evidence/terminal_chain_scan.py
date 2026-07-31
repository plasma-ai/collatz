#!/usr/bin/env python3
"""The rigid terminal chain (1^D 0)^B 0^L -> 1 has no tape-legal instance.

Filed claim (the route's failed-approach section): over 2 <= D <= 10,
4 <= B <= 60, m = 3, the exact inverse formula u_0 = (c^B(2^L+1) - b S_B)/a^B
admits NO positive integral seed with the suffix starting at/after the seed
bitlength -- the integrality congruence 2^L == b c^-B S_B - 1 (mod 3^(DB))
pins L to one class per (D,B) while the tape bound caps the window linearly.

For u=x+1 one depth-D block maps u to (3^D u+2^D)/2^(D+1).
The script searches the exact inverse formula for positive integral seeds and
checks whether a designated suffix begins at/after the seed bitlength.
Exploration only; every candidate is replayed exactly.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent


def T(x: int) -> int:
    return (3*x+1)//2 if x&1 else x//2


def inverse_seed(constants: tuple[int, int, int, int], L: int) -> int | None:
    cB,bS,den,_h=constants
    num=cB*((1<<L)+1)-bS
    if num<=den or num%den:
        return None
    return num//den-1


def replay(n: int, word: str) -> tuple[bool,int]:
    x=n
    for bit in word:
        if (x&1)!=int(bit): return False,x
        x=T(x)
    return x==1,x


def main() -> None:
    ap=argparse.ArgumentParser()
    ap.add_argument('--D-max',type=int,default=10)
    ap.add_argument('--B-max',type=int,default=60)
    ap.add_argument('--m',type=int,default=3)
    ap.add_argument('--output',type=Path,default=None)
    args=ap.parse_args()
    # Firing controls for the inverse formula and divisibility gate.
    Da,Ba=2,1
    aa=3**Da; ba=2**Da; ca=2**(Da+1)
    Sa=1
    fixture_constants=(ca**Ba,ba*Sa,aa**Ba,0)
    fixture=inverse_seed(fixture_constants,2)
    if fixture != 3 or replay(fixture,('1'*Da+'0')*Ba+'0'*2) != (True,1):
        raise AssertionError('positive inverse/replay firing control')
    if inverse_seed(fixture_constants,1) is not None:
        raise AssertionError('L mutation failed to break divisibility')
    rows=[]
    for D in range(2,args.D_max+1):
        found=None
        tested=0
        for B in range(args.m+1,args.B_max+1):
            h=(B-args.m)*(D+1)
            a=3**D; b=2**D; c=2**(D+1)
            den=a**B
            cB=c**B
            S=sum(a**(B-1-t)*c**t for t in range(B))
            constants=(cB,b*S,den,h)
            L=2
            # The real inverse seed is strictly increasing in L.  The loop
            # condition is exactly n < 2^h before integrality is imposed, so
            # stopping makes the finite no-witness assertion exhaustive.
            while cB*((1<<L)+1)-b*S < den*((1<<h)+1):
                tested+=1
                n=inverse_seed(constants,L)
                if n is None:
                    L+=1
                    continue
                word=('1'*D+'0')*B+'0'*L
                ok,end=replay(n,word)
                if not ok: raise AssertionError((D,B,L,n,end))
                if n.bit_length()<=h:
                    found={'D':D,'B':B,'m':args.m,'L':L,'n':n,
                           'bits':n.bit_length(),'h':h,'word_length':len(word)}
                    break
                L+=1
            if found: break
        row={'D':D,'tested':tested,'found':found}
        rows.append(row)
        print('FOUND' if found else 'NONE',row)
    total=sum(r['tested'] for r in rows)
    hits=[r for r in rows if r['found']]
    if args.output is not None:
        report={
            'parameters':{k:(str(v) if isinstance(v,Path) else v)
                          for k,v in vars(args).items()},
            'controls':{
                'D2_B1_L2_seed':fixture,
                'replay_word':'11000',
                'L1_mutation_integral':False,
            },
            'rows':rows,
        }
        args.output.write_text(json.dumps(report,indent=2)+'\n')
    print(f"{'FAIL' if hits else 'PASS'} terminal-chain scan: triples={total}, "
          f"tape-legal instances={len(hits)} (controls: fixture seed 3 replayed, "
          f"L-mutation non-integral)")
    raise SystemExit(1 if hits else 0)


if __name__=='__main__': main()
