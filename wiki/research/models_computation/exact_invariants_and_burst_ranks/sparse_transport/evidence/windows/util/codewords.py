"""Deterministic finite binary test words."""
import random

def codes(length):
    rng = random.Random(19)
    out = {'random': [rng.randrange(2) for _ in range(length)]}
    out['thue_morse'] = [1 - i.bit_count()%2 for i in range(length)]
    runs=[]
    k=1
    while len(runs)<length:
        runs.extend([1]*k+[0]); k+=1
    out['runs']=runs[:length]
    vals=[]; z=-1
    for _ in range(length):
        e=z%2; vals.append(e); z=3*(z-e)//2
    out['negative_2_3']=vals
    return out
