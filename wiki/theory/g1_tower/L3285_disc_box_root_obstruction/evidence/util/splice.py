"""A cyclic prefix followed by increasing odd runs: formal H1, no integer claimed."""
import json

from .windows import C, check, ck, run_windows


def build(cutoff=256, stop=1024):
    a,b,state,time=27,-1,26,0
    records=[]
    while time<cutoff or state%2==0:
        odd=state%2
        if odd:
            records.append((a,b,time))
            a,b=3*a,3*b+(1 << time)
            state=(3*state+1)//2
        else:
            state//=2
        time+=1
    splice=time
    for depth in range(1,10000):
        for _ in range(depth):
            records.append((a,b,time))
            a,b=3*a,3*b+(1 << time)
            time+=1
        time+=1
        if time>=stop:
            break
    modulus=1 << time
    bank=-b*pow(a,-1,modulus)%modulus
    ck('cyclic prefix retained',bank%(1 << splice)==1)
    ck('every recorded odd state exact',all(C.v2(aa*bank+bb)==tt for aa,bb,tt in records))
    return splice,bank,records


def select(records,start,length=19,spacing=7):
    eligible=start
    chosen=[]
    for row in records:
        if row[2]>=eligible:
            chosen.append(row)
            eligible=row[2]+spacing
            if len(chosen)==length:
                break
    ck('enough sampled points',len(chosen)==length)
    return chosen


def splice_test():
    splice,bank,records=build()
    early=select(records,64)
    control=C.samples(19,7,3,1,27,-1,check)
    ck('all six early lattices coincide with cyclic control',early==control)
    ck('entire early window lies before the splice',early[-1][2]<splice)
    print(json.dumps(dict(test='splice',splice=splice,early_last=early[-1][2],bank_residue_bits=bank.bit_length())),flush=True)
    run_windows('H1 splice, cyclic prefix',early,bank)
    run_windows('H1 splice, increasing-depth tail',select(records,splice+64),bank)
