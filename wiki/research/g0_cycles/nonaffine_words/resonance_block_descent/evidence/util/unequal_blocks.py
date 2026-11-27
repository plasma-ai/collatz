"""First test of replacing equal words by equal-count blocks."""
from block_redistribution import compositions, carry, orbit, need
from itertools import product
from math import gcd
from pathlib import Path
import json


def assemble(blocks, offsets):
    return tuple(x for u,s in zip(blocks, offsets) for x in u[:-1]+(u[-1]+s,))


def main():
    tested = 0
    failure = None
    rank_failure = None
    for h in range(2, 6):
        for B in range(h+1, min(2*h+4,h+5)):
            choices = [tuple(e+1 for e in t) for t in compositions(B-h,h)]
            if len(choices)**5 > 200000:
                continue
            D = (1 << (5*B+4))-3**(5*h)
            if D <= 0:
                continue
            for blocks in product(choices, repeat=5):
                if len(set(blocks)) == 1:
                    continue
                sw = assemble(blocks,(0,0,0,0,4))
                tw = assemble(blocks,(0,0,2,1,1))
                CS, CT = carry(sw),carry(tw)
                G = gcd(D,CS)
                d = D//G
                tested += 1
                if CT % G:
                    if failure is None:
                        X = orbit(sw,d)
                        need(X is not None, 'counterexample source admission')
                        failure = dict(h=h,B=B,blocks=blocks,D=D,source_C=CS,target_C=CT,
                                       source_G=G,target_G=gcd(D,CT),forcing=d,
                                       source_word=sw,target_word=tw,source_values=X,
                                       target_denominator=G//gcd(G,CT))
                elif rank_failure is None:
                    X,Y = orbit(sw,d),orbit(tw,d)
                    need(X is not None and Y is not None, 'admitted comparison')
                    if len(set(X)) == len(sw) and (len(set(Y)),max(Y)) >= (len(X),max(X)):
                        rank_failure = dict(h=h,B=B,blocks=blocks,forcing=d,
                                            source_word=sw,target_word=tw,
                                            source_values=X,target_values=Y)
                if failure is not None and rank_failure is not None:
                    break
            if failure is not None and rank_failure is not None:
                break
        if failure is not None and rank_failure is not None:
            break
    data = dict(tested=tested,admission_failure=failure,rank_failure=rank_failure)
    (Path(__file__).resolve().parents[1] / 'output' / 'unequal_blocks.json').write_text(json.dumps(data,indent=2)+'\n')
    print(json.dumps(data,indent=2))


if __name__ == '__main__':
    main()
