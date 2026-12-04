"""The same complete-word phase transfer also supplies future coefficients.

Independent endpoint phases reconstruct complete future sets and one native
full type. No real interval is reset and the selected ternary phase is fixed.
"""
from collections import Counter
from itertools import combinations
import json
import sys

from straightening_check import HERE, PRIOR, ROOT, state, forward, need

sys.path.insert(0,str(ROOT/"wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/affine_translation_energy/evidence/util"))
from arithmetic import future_set


def from_backward(word,lower,upper,q=3,sign=1):
    j,k,c=state(word,q);modulus=2**(j+4);inverse=pow(q**k,-1,modulus)
    result={}
    for terminal in (4,8,12):
        a=((2**j*terminal-sign*c)*inverse)%modulus
        # Tests use a positive interval strictly inside one modulus period.
        need(0<=lower<=upper<modulus,"literal unshifted future interval")
        if not lower<=a<=upper:continue
        end=(q**k*a+sign*c)//2**j
        if q>3 and (a%(q-2)!=sign%(q-2) or end%(q-2)!=sign%(q-2)):continue
        need(forward(a,len(word),q,sign)==(end,tuple(word)),"future endpoint reconstruction full replay")
        need(end%16==terminal,"terminal D residue retained")
        result[a]=(tuple(word),end,terminal)
    return result


def full_band(b):
    x=2**b;lower=17*x//16;upper=31*x//16;values={};words=0
    def walk(j,word):
        nonlocal words
        if j>=b+1:
            words+=1
            for a,history in from_backward(tuple(reversed(word)),lower,upper).items():
                need(a not in values,"one complete future word per literal integer")
                values[a]=history
            return
        for d in (2,3):walk(j+d+1,word+(d,))
    walk(0,())
    expected={a for a in future_set(b)[0] if lower<=a<=upper}
    need(set(values)==expected,"independent endpoint phase equals complete future CRT")
    return dict(b=b,formal_words=words,ordinary_values=len(values))


def native_type():
    b=60;n2,n3=14,5;n=n2+n3;x=2**b;lower=17*x//16;upper=31*x//16
    j,k,_=state((2,)*n2+(3,)*n3)
    found={};words=0
    for threes in combinations(range(n),n3):
        three=set(threes);word=tuple(3 if i in three else 2 for i in range(n))
        if not j-(word[0]+1)<b+1<=j:continue
        words+=1
        for a,history in from_backward(word,lower,upper).items():
            need(a not in found,"future full type ownership")
            found[a]=history
    original=json.loads((PRIOR/"aggregate_60.json").read_text())
    expected={}
    for a in original["F"]:
        if not lower<=a<=upper:continue
        value=a;cost=0;word=[]
        while cost<b+1:
            d=(value&-value).bit_length()-1
            need(d in (2,3),"independent native future depth")
            word.append(d);value=(3**d*value+2**d)//2**(d+1);cost+=d+1
        if (word.count(2),word.count(3))==(n2,n3):expected[a]=(tuple(reversed(word)),value,value%16)
    need(found==expected,"native full future type recovered including terminal rows")
    prefix=(3,3);jp,kp,cp=state(prefix);ell=6
    cells=[]
    for r in (8,12):
        for d,cd in ((2,23),(3,14)):
            phase=((cp+cd*3**kp)*pow(2**jp,-1,3**(ell+3)))%3**(ell+3)
            a=[sum(z%16==r and z%3**(ell+h)==phase%3**(ell+h) for z in found) for h in range(4)]
            aa=[sum(z%16==r and z%3**(ell+h)==phase%3**(ell+h) for z in expected) for h in range(4)]
            need(a==aa,"fixed selected ternary phase in all four future coefficients")
            cells.append(dict(r=r,next_depth=d,phase=phase,coefficients=a))
    need(any(c["coefficients"][3] for c in cells),"nonzero native selected future coefficient")
    native_a,native_p=1496361244528650920,2286524905468081880
    need(native_a in found and (native_a-native_p)%(16*3**9)==0,"retained nonzero native alignment")
    return dict(b=b,type=[n2,n3],formal_words=words,ordinary_values=len(found),
                terminal_sizes=dict(Counter(v[2] for v in found.values())),selected_prefix=prefix,cells=cells)


def main():
    small=[full_band(b) for b in (12,18,27,40)]
    native=native_type()
    signed=from_backward((2,),4,7,sign=-1)
    need(4 in signed and signed[4][1]==4,"signed positive cycle survives future phase transfer")
    quinary=from_backward((2,),16,31,q=5)
    need(28 in quinary and quinary[28][1]==88,"quinary ordinary no-skip control survives")
    out=dict(full_bands=small,native=native,signed_cycle=signed[4],quinary=quinary[28],
             standing="Exact bilateral transfer inputs, not a uniform selected-count estimate.")
    (HERE/"future_phase_transfer_result.json").write_text(json.dumps(out,indent=2)+"\n")
    print(json.dumps(out))


if __name__=="__main__":main()
