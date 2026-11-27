"""Guarded native failure of all 70 offset layouts, then a word-changing repair."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent / 'util'))
from block_redistribution import carry, compositions, orbit, need
from unequal_blocks import assemble
from math import gcd, log2
from pathlib import Path
import random
import json

OUT = Path(__file__).resolve().parent / 'output'
OUT.mkdir(exist_ok=True)
P = 83
OFFSETS = list(compositions(4,5))
SOURCE = (0,0,0,0,4)


def modular_carry(u, p):
    c, scale = 0, 1
    for e in u:
        c = (3*c+scale) % p
        scale = (scale << e) % p
    return c


def prefix_weights(s, a, b, p):
    weights = []
    scale = 1
    for j in range(5):
        weights.append(pow(a,4-j,p)*pow(b,j,p)*scale % p)
        scale = (scale << s[j]) % p
    return weights


def main():
    rng = random.Random(831704)
    for h in range(3,20001):
        B = int(h*log2(3)-0.8)+1
        if not h < B < 2*h or not 0 < 5*B+4-5*h*log2(3) < 0.12:
            continue
        if (pow(2,5*B+4,P)-pow(3,5*h,P)) % P:
            continue
        K,A=5*h,5*B+4
        D=(1<<A)-3**K
        if D > 0 and 3**K-(1<<K) > 10*D:
            break
    else:
        raise ArithmeticError('no parameter found in first-test range')
    a,b = pow(3,h,P),pow(2,B,P)
    weights = {s:prefix_weights(s,a,b,P) for s in OFFSETS}
    library = {}
    tries = 0
    while len(library) < P and tries < 5000:
        u = [1]*h
        for j in rng.sample(range(h-1),B-h):
            u[j] = 2
        u = tuple(u)
        library.setdefault(modular_carry(u,P),u)
        tries += 1
    need(len(library)==P, 'all block carry residues are actually realized')
    source_v = weights[SOURCE]
    for attempt in range(10000):
        residues = [rng.randrange(P) for _ in range(4)]
        residues.append(-sum(x*y for x,y in zip(residues,source_v))*pow(source_v[4],-1,P) % P)
        if any(sum(x*y for x,y in zip(residues,v)) % P == 0
               for s,v in weights.items() if s != SOURCE):
            continue
        blocks = tuple(library[r] for r in residues)
        sw = assemble(blocks,SOURCE)
        C = carry(sw)
        G = gcd(D,C)
        if G == P:
            break
    else:
        raise ArithmeticError('no residue obstruction found')
    d=D//G
    X=orbit(sw,d)
    need(X is not None and len(set(X))==K, 'primitive integer source')
    need(min(X)>10*d, 'guarded normalized source minimum')
    # Check every layout on the complete integer words, independently of
    # the residue-vector search. Only the original layout is admitted.
    admitted = []
    for s in OFFSETS:
        tw = assemble(blocks,s)
        if carry(tw) % G == 0:
            admitted.append(s)
        else:
            need(orbit(tw,d) is None, 'all rejected layouts really nonintegral')
    need(admitted==[SOURCE], 'complete 70-layout rejection certificate')
    repair = None
    # Allow a single block to change its word while retaining its counts.
    # Its carry is selected at the full G=83, not merely at a prime radical.
    ordered_targets = [(0,1,0,1,2)] + [s for s in OFFSETS if s != (0,1,0,1,2)]
    for s in ordered_targets:
        if s == SOURCE:
            continue
        v = weights[s]
        for j in range(5):
            remainder = sum(residues[i]*v[i] for i in range(5) if i != j) % P
            required = -remainder*pow(v[j],-1,P) % P
            new_blocks = list(blocks)
            new_blocks[j] = library[required]
            if new_blocks[j] == blocks[j]:
                continue
            tw = assemble(new_blocks,s)
            changed = [i for i,(e,f) in enumerate(zip(sw,tw)) if e != f]
            gaps = [changed[(i+1)%len(changed)]-changed[i] if i+1<len(changed)
                    else changed[0]+K-changed[i] for i in range(len(changed))]
            edit_span = K-max(gaps)+1
            if edit_span <= K//2:
                continue
            Y = orbit(tw,d)
            need(Y is not None, 'whole repaired target admission')
            period = len(set(Y))
            if period > 1 and (period,max(Y)) < (K,max(X)):
                repair = dict(offsets=s,replaced_block=j,required_residue=required,
                              replacement_twos=[i for i,e in enumerate(new_blocks[j]) if e==2],
                              target_period=period,target_G=gcd(D,carry(tw)),
                              source_max=str(max(X)),target_max=str(max(Y)),
                              target_min_floor=min(Y)//d,changed_exponents=len(changed),
                              least_cyclic_edit_span=edit_span)
                break
        if repair is not None:
            break
    vp_D, reduced = 0,D
    while reduced % P == 0:
        vp_D += 1
        reduced //= P
    prefixes=[0]
    for e in sw+sw: prefixes.append(prefixes[-1]+e)
    half_anchor = next((i for i in range(K) if prefixes[i+K//2]-prefixes[i] == A//2),None) if K%2==0 and A%2==0 else None
    data = dict(p=P,h=h,B=B,K=K,A=A,G=G,source_floor=min(X)//d,
                universal_floor=(3**K-(1<<K))//D,residue_library_size=len(library),
                vp_D=vp_D,counts_gcd=gcd(K,A),equal_half_anchor=half_anchor,
                p_in_half_minus=(pow(2,A//2,P)-pow(3,K//2,P))%P==0,
                library_trials=tries,source_carry_residues=residues,
                source_block_twos=[[i for i,e in enumerate(u) if e==2] for u in blocks],
                full_forcing=str(d),admitted_offsets=admitted,repair=repair)
    (OUT/'residue_counterexample.json').write_text(json.dumps(data,indent=2)+'\n')
    print({k:data[k] for k in ('p','h','B','K','A','G','source_floor','universal_floor','source_carry_residues','admitted_offsets')},flush=True)
    print('repair',None if repair is None else {k:repair[k] for k in ('offsets','replaced_block','required_residue','target_period','target_min_floor')},flush=True)


if __name__ == '__main__':
    main()
