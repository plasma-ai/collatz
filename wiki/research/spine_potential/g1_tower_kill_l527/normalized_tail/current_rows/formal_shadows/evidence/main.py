"""Exact full-source shadow and root-specific finite direction comparisons.

Full: 19 shadow cuts, 17 direction searches; exact Fraction/python-flint and
retained L3356/L3353 helpers. Seconds to a minute. --quick retains only the
12 actual direction controls. Finite searches do not claim global minima.
"""
from pathlib import Path
import sys
import json
from tools import Checker,evidence_parser

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE/'util'))
import rational_shadows as shadow
import root_directions as directions
CHECKER=Checker(quiet=True)

def check(ok,message):
    if not CHECKER.check(message,bool(ok)):
        raise RuntimeError(message)

def main():
    args=evidence_parser(__doc__).parse_args()
    output=HERE/'output'
    output.mkdir(exist_ok=True)
    shadow.OUT.write_text('')
    directions.OUT.write_text('')
    shadow.require=check
    directions.require=check
    if not args.quick:
        word,_=shadow.critical_entropic(6000,11)
        for n,N in [(n,N) for n in (24,32,48,64,80,100) for N in (8*n//5,2*n)]+[(n,2*n) for n in (128,160,181,200)]:
            row=shadow.inspect('critical_seed_11',word,n,N,list(range(n+1)))
            shadow.emit(row)
            expected={(80,128):(160,0,160),(80,160):(192,0,213),(200,400):(516,4,602)}.get((n,N))
            if expected:
                first=row['rows'][0]
                check((row['M'],first['v2_u'],first['agreement'])==expected,'declared slope-adjusted shadow row')
        word,_=shadow.critical_entropic(6000,3)
        data=json.loads((shadow.ROOT/'wiki/theory/g1_tower/L3356_short_contact_primitive_witness/evidence/assets/short_contact_n181.json').read_text())
        prefix=list(map(int,data['parity_prefix']))
        check(prefix==word[:len(prefix)],'entire retained witness prefix reproduced')
        for a,eta in ((3,1),(3,-1),(5,1)):
            row=shadow.inspect('retained_support',word,181,289,data['support_odd_ordinals'],a,eta)
            shadow.emit(row)
            if a==3:
                first=row['rows'][0]
                check((row['M'],first['v2_u'],first['agreement'])==(353,13,400),'retained signed shadow row')
        word,_=shadow.critical_entropic(4000,11)
        for n,N in ((48,96),(80,160),(100,200),(181,362),(200,400)):
            directions.candidates('critical_seed_11',word,n,N,2**89)
    actual_count=0
    for seed,a,eta,ns in ((27,3,1,(12,24,32)),(97,3,1,(12,24,32)),(871,3,1,(24,40)),(7,5,1,(8,16)),(17,3,-1,(4,8))):
        word=shadow.k.c.Q.word_integer(seed,3000,a,eta)
        for n in ns:
            row=directions.candidates('actual_'+str(seed),word,n,2*n,(a-2)*seed+eta,a,eta,True)
            actual_count+=1
            if a==3 and eta==1:
                check(row['first']['zero_at_bank'],'declared actual shortest direction is the original root')
    check(actual_count==12,'all twelve actual direction controls')
    return CHECKER.finish()

if __name__=='__main__':
    raise SystemExit(main())
