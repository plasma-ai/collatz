"""Replay retained sparse and full rows, duals, and ordinary counterexamples."""
from fractions import Fraction as F
from functools import reduce
from math import gcd
import json
from shared import need, ASSETS, OUTPUT
from first_return_price import prefixes
from full_content_transport import raw_output
from check_bridge_windows import trajectory

def main():
    rows=json.loads((ASSETS/'envelopes.json').read_text())
    need(len(rows)==9 and sum(r['nonsingular_triples'] for r in rows)==11850, 'exact finite envelope domain')
    fresh=json.loads((OUTPUT/'odd_scalar_envelope.json').read_text())
    need(rows==fresh, 'all retained optimum witnesses match exact re-enumeration')
    for r in rows:
        z,T,end,N=r['z'],r['T'],r['end'],r['N']
        ps,_=prefixes(z,end+1)
        cs=[0]*(end-T+1)
        for t,c in zip(r['support'],r['integer_coefficients']):cs[t-T]=c
        f0=raw_output(ps,T,cs,0); f1=raw_output(ps,T,cs,1)
        g=gcd(*f1); den=r['scalar_denominator']
        need(den%2==1 and g==den and f0[0]%2==1, 'odd complete content and root')
        need(f0[0]*z+f0[1]==0 and f1[0]*z+f1[1]==-den*2**N, 'literal first failure')
        y=list(map(F,r['dual']))
        for t in range(T,r['actual_end']+1):
            col=(ps[t][0]*z+ps[t][1],ps[t+1][0],ps[t+1][0]*z+ps[t+1][1])
            need(abs(sum(v*w for v,w in zip(col,y)))<=1,'exact prefix dual inequality')
        need(sum(map(abs,cs))*F(1,den)==F(r['price_over_scalar']), 'normalized sparse price')
    for r in json.loads((ASSETS/'window_rows.json').read_text()):
        z,T,cs=r['z'],r['T'],r['cs']; ps,_=prefixes(z,T+len(cs))
        f0=raw_output(ps,T,cs,0); f1=raw_output(ps,T,cs,1)
        need(f0[0]%2==1 and f0[0]*z+f0[1]==0, 'literal full-window root')
        need(gcd(*f1)==r['scalar'] and f1[0]*z+f1[1]==-r['scalar']*2**r['N'], 'full-window content and failure')
        need(reduce(gcd,cs)==r['rowg'] and sum(map(abs,cs))==r['raw_price'],'separate row content and price')
        j=T+max(i for i,c in enumerate(cs) if c)
        need(j==r['actual_end'] and sum(ps[j+1])==r['endpoint_norm'], 'actual support clock')
        need(F(2**r['N']*r['scalar'],sum(ps[j+1])*sum(map(abs,cs)))==F(r['paid_bound']), 'full original price bound')
    d=json.loads((ASSETS/'debruijn.json').read_text()); code=d['code']; n=d['ordinary_source']
    need(n>0 and n.bit_length()==791,'positive ordinary de Bruijn source')
    need(len({code[i:i+8] for i in range(256)})==256,'256 distinct length-eight factors')
    trajectory(n,''.join(('110','101')[int(e)] for e in code)+'110')
    need(9**18>8**19 and 18*8<256,'exact finite recurrence threshold comparison')
    z=61356; ps,ys=prefixes(z,6)
    beta=(F(-55,1656616),F(-5061925,9),F(15185665,1656616))
    col=(ps[5][0]*z+ps[5][1],ps[6][0],ps[6][0]*z+ps[6][1])
    need(ys[5]==51770 and F(sum(a*b for a,b in zip(beta,col)),sum(ps[6]))==F(5,3), 'actual next-step fixed-dual counterexample')
    # A canonical m*C section is not the least scalar when 3 divides u.
    ps,_=prefixes(2,3); cs=[30,2,-9]
    f0=raw_output(ps,0,cs,0); f1=raw_output(ps,0,cs,1)
    need(f0[0]*2+f0[1]==0 and f0[0]%2, 'smaller scalar control root')
    need(f1==(15,-50) and gcd(*f1)==5, 'target (3,-10) needs scalar 5, not canonical 15')
