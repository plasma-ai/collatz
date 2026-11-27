"""Probe mixed-prime residual rank on exact small-offset integer cycles."""

import json
from math import gcd
from pathlib import Path
from .families import trial
from .ledger import need

OUTPUT=Path(__file__).resolve().parents[1] / 'output'


def main():
    OUTPUT.mkdir(parents=True, exist_ok=True)
    cycles=[]
    tested=states=0
    truncated=0
    for c in range(5,102,2):
        if c%3==0: continue
        finished=set()
        found=set()
        for seed in range(1,5001,2):
            if seed in finished: continue
            track=[]; positions={}; x=seed
            for _ in range(2000):
                if x in positions:
                    cyc=track[positions[x]:]
                    key=min(cyc)
                    if key not in found:
                        found.add(key)
                        if gcd(c,*cyc)==1:
                            start=cyc.index(key)
                            cyc=cyc[start:]+cyc[:start]
                            word=[]
                            for y in cyc:
                                z=3*y+c
                                word.append((z&-z).bit_length()-1)
                            tested+=1
                            rec,count=trial(word,f'offset_{c}_seed_{key}')
                            states+=count
                            cycles.append({'offset':c,'minimum':key,'word':word,
                                           'surviving_states':count})
                            if rec:
                                rec['cleared_cycle']=cyc
                                rec['offset']=c
                                rec['cycle_count']=tested
                                rec['surviving_states']=states
                                (OUTPUT/'low_denominator.json').write_text(json.dumps(rec,default=str,indent=2)+'\n')
                                print('COUNTEREXAMPLE',rec['name'],'K',len(word),'d',rec['d'],'q',rec['q'])
                                print('word',word,'rho6',rec['rho6'])
                                print('cycles',tested,'states',states)
                                raise ValueError('dependent pair in the stated finite test')
                    break
                if x in finished: break
                positions[x]=len(track); track.append(x)
                z=3*x+c
                x=z//(z&-z)
                if x.bit_length()>256:
                    truncated+=1
                    break
            else:
                truncated+=1
            # A truncated track is only a search shortcut, never an absence proof.
            finished.update(track)
        print('offset',c,'cycles',tested,'surviving_states',states,flush=True)
    (OUTPUT/'low_denominator_search.json').write_text(json.dumps({'cycles':cycles,'count':tested,'states':states,'truncations':truncated},indent=2)+'\n')
    need((tested, states, truncated) == (94, 4, 0), 'offset discovery coverage with no guard truncations')
    print('NO WITNESS',tested,states,'truncated paths',truncated)


if __name__=='__main__':
    main()
