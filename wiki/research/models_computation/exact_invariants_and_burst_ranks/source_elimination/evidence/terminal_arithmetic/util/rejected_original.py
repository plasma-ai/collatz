"""Reconstruct the fixed large original, with no selectable exponent lift."""
from pathlib import Path
import json,sys
ROOT=next(p for p in Path(__file__).resolve().parents if (p/'pyproject.toml').is_file())
BASE=ROOT/'wiki/research/models_computation/recursive_source_guards/evidence'
sys.path.insert(0,str(BASE))
from util.steering_core import retained_profile,step,ZERO,word_map,RETURN_WORD,ti
from util.steering_guard_steering import steer
OUT=Path(__file__).resolve().parents[1]/'output'

def need(x,s):
    if not x:raise ArithmeticError(s)
def main():
    old=json.loads((BASE/'assets/steering_cofactor_original.json').read_text())
    frozen=json.loads((BASE/'assets/steering_reset_steering.json').read_text())
    j=old['original_guard']['j'];N=181549864782+188286357654*j;A=2*N//3+2
    aa,cc,hh=word_map(map(int,RETURN_WORD));B=256
    x=(aa*pow(3,A,2**(639+B))+cc-10*aa)//hh%2**B
    profiles=retained_profile();bits=[];hits=[];s129=None
    for t in range(B):
        p=x%2;bits.append(p)
        profiles={d:step(s,p) for d,s in profiles.items()}
        hit=[d for d,s in profiles.items() if s==ZERO]
        if hit:hits.append((t+1,hit))
        if t+1==129:s129=profiles[31]
        x=ti(x)
    suffix=''.join(map(str,bits[129:142]));chosen=steer((2,127))['source']
    need(s129==(2,127),'same rejected state')
    need(suffix==frozen['actual_suffix']=='1101010100101','same original suffix')
    need(chosen=='1010101000001','chosen suffix')
    need(not [h for h in hits if h[0]<=161],'retained complete bounded profile')
    # This replay checks formal compact states only. Pointwise contacts,
    # unequal clocks, and omitted offsets require the separate retained
    # qualification; no new affine-root height exclusion is asserted here.
    need(A>20000,'same large positive original exponent')
    need(not hits,'no retained-profile formal hit through256')
    out=dict(original_j=j,N=N,A=A,state129=s129,source_bits=''.join(map(str,bits)),
             actual_suffix=suffix,chosen_suffix=chosen,formal_hits=hits,
             prefix_scope=161,retained_offsets=[-639,639],
             scope='Fixed original; retained-profile formal tests through256. The separate corpus qualification has a complete offset bound only through161; this script does not reprove that bound or exclude all pointwise/asynchronous meetings.')
    (OUT/'rejected_original.json').write_text(json.dumps(out,indent=2)+'\n')
    print('r75 fixed original reconstructed; state129',s129,'actual',suffix)
    print('formal hits through256',[(t,len(ds)) for t,ds in hits[:4]])
    print('N bitlength',N.bit_length(),'A bitlength',A.bit_length())
if __name__=='__main__':main()
