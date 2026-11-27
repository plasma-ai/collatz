"""First test of unpriced finite waypoints between power companions."""
import json
import sys
import random
from pathlib import Path

HERE = Path(__file__).resolve().parents[1] / "output"
from terminal_panel import T, require, affine


def chain(residue, bits, gaps):
    modulus=2**bits
    unit=3**(2*gaps)
    U=residue+modulus*((-residue)*pow(modulus,-1,unit)%unit)
    if U==0:U+=modulus*unit
    ns=[U//3**(2*j)-1 for j in range(gaps+1)]
    require(all(n>0 and n%2==0 for n in ns),'positive native representative')
    words=['' for n in ns]
    matched=[None]*gaps
    for t in range(bits+1):
        forms=[affine(w) for w in words]
        for j in range(gaps):
            if matched[j] is not None:continue
            a,b,d=forms[j];aa,bb,dd=forms[j+1]
            if 9*a==aa and b-a==bb-aa:
                require(ns[j]==ns[j+1] and d==dd,'literal edge merger')
                matched[j]=t
        if all(t is not None for t in matched):
            require(len(set(ns))==1,'finite path composes by deterministic continuation')
            a,b,d=forms[0];aa,bb,dd=forms[-1]
            require(3**(2*gaps)*a==aa and b-a==bb-aa and d==dd,
                    'full-gap exact merger identity')
            return {'edge_clocks':matched,'clock':t,'source_word':words[0],
                    'final_word':words[-1],'residue':residue,'bits':bits,
                    'shifted_carry':b-a,'source_odds':words[0].count('O')}
        if t==bits:break
        for j,n in enumerate(ns):
            words[j]+='O' if n%2 else 'E'
            ns[j]=T(n)
    return None


def main():
    seeds=[('fifteen',37811,16),('thirtythree',5709692851,34)]
    rows=[]
    for name,r,b in seeds:
        for m in (1,2,3):
            found=None;tested=0;inputs=[]
            # A bounded first test, retaining every unsolved lift as unclassified.
            for j in range(256):
                rr=r+j*2**b;tested+=1
                inputs.append({'residue':rr,'bits':b+8})
                result=chain(rr,b+8,m)
                if result:
                    found=result;break
            rows.append({'seed':name,'half_gap_count':m,'tested_lifts':tested,
                         'attempted_guards':inputs,'first_certificate':found})
    rng=random.Random(20261028)
    for m in (3,4,5):
        found=None;tested=0;inputs=[]
        for bits in (40,56):
            for j in range(256):
                rr=37811+2**16*rng.getrandbits(bits-16);tested+=1
                inputs.append({'residue':rr,'bits':bits})
                found=chain(rr,bits,m)
                if found:break
            if found:break
        rows.append({'seed':'fifteen_extended','half_gap_count':m,
                     'tested_lifts':tested,'attempted_guards':inputs,'first_certificate':found})
    (HERE/'power_chain.json').write_text(json.dumps({'rows':rows,
        'scope':'Finite waypoint first test; failed bounded searches imply no all-word exclusion.'},indent=2)+'\n')
    print([(r['seed'],r['half_gap_count'],r['tested_lifts'],
            None if r['first_certificate'] is None else r['first_certificate']['edge_clocks']) for r in rows])


if __name__=='__main__':main()
