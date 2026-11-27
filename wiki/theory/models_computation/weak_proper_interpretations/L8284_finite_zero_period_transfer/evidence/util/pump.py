"""Exact replay of the period-four transfer and its residue classes."""
from pathlib import Path
import json
import sys

def require(test, label):
    if not test:
        raise AssertionError(label)

def step(n):
    return n//2 if n%2==0 else (3*n+1)//2

def stats(n):
    zeros=0
    tail=0
    counts=[0]*4
    for bit in reversed(bin(n)[2:]):
        if bit=='0':
            zeros+=1
        elif zeros==0:
            tail+=1
        else:
            counts[zeros%4]+=1
    return (n.bit_length(), zeros, tail, tuple(counts))

table=((1,6,0,1),(1,2,4,1),(1,2,0,5),(5,2,0,1))
for b in range(16,144):
    n=(15<<b)+1094
    y=(135<<(b-3))+1232
    nxt=(15<<(b+1))+1094
    actual=n
    for _ in range(3):
        actual=step(actual)
    require(actual==y, 'three literal edges')
    require(stats(y)==stats(nxt)==(b+5,b-3,0,table[b%4]), 'period-four statistics')
    require(n.bit_length()+1==nxt.bit_length(), 'length gain')

# Check the universal state formula in Z[X]/(X^5-X), keeping the
# coefficients of s,c,v separate. This is an interface check, not induction.
def add(a,b): return [x+y for x,y in zip(a,b)]
def shift(a): return [0,a[0]+a[4],a[1],a[2],a[3]]
def power(j):
    z=[0]*5
    z[0 if j==0 else 1+(j-1)%4]=1
    return z
for n in range(1,4097):
    bits=bin(n)[3:]
    s=power(0);c=[0]*5;v=[0]*5
    for bit in bits:
        if bit=='0':
            s=shift(s);c=add(shift(c),power(0));v=shift(v)
        else:
            v=add(v,power(0))
    Z=bits.count('0')
    ec=[0]*5
    for j in range(Z):ec=add(ec,power(j))
    ev=[0]*5
    for j,bit in enumerate(bits):
        if bit=='1':ev=add(ev,power(bits[j+1:].count('0')))
    require((s,c,v)==(power(Z),ec,ev), 'universal state expansion')
out=Path(sys.argv[1]);out.mkdir(parents=True,exist_ok=True)
(out/'pump.json').write_text(json.dumps(dict(native_segments=128,phase_table=table,quotient_ring_checks=4096),indent=2))
print('128 native transfer segments; four exact residue classes; 4096 quotient-ring checks')
