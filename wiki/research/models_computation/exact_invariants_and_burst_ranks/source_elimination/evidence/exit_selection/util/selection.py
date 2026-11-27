"""Exact finite probes of the native exit-suffix decoder and proposed repairs."""
import json
import math
import random
from fractions import Fraction
from pathlib import Path

EVIDENCE = Path(__file__).resolve().parents[2]
DATA = json.loads((EVIDENCE / 'late_boundary/assets/fixed_source.json').read_text())
N0, PERIOD, JSTAR = DATA['N0'], DATA['P'], DATA['j']
POW3 = [1]

def parameters(j):
    n = N0 + PERIOD*j
    return n, 2*n//3+2

def bits_at(j, length):
    _, a = parameters(j)
    x = (pow(3, a, 1 << length)-10) % (1 << length)
    bits = []
    for _ in range(length):
        p = x & 1
        bits.append(p)
        x = (3*x+1)//2 if p else x//2
    return bits

def first_hit(bits, delta=0, center=1):
    r = delta
    while len(POW3) < len(bits)+abs(delta)+2:
        POW3.append(3*POW3[-1])
    p3 = POW3
    den = max(0, -r)
    num = 10*p3[r]-center if r >= 0 else 10-center*p3[den]
    for i in range(len(bits)+1):
        if r == num == 0:
            return i
        if i == len(bits):
            break
        if num % 2 == 0:
            if bits[i]:
                num = (3*num+1-p3[r])//2 if r >= 0 else (3*num+p3[den]-1)//2
            else:
                num //= 2
        elif bits[i]:
            if r >= 1:
                num = (num-p3[r-1])//2
            else:
                num = (3*num-1)//2
                den += 1
            r -= 1
        else:
            if r >= 0:
                num = (3*num+1)//2
            else:
                num = (num+p3[den-1])//2
                den -= 1
            r += 1
    return None

def design_j(length, center):
    a0, u = 2*N0//3+2, PERIOD//6
    modulus = 1 << length
    target = (10-center)*pow(9, -1, modulus) % modulus
    if target % 16 != 1:
        raise ValueError('Target outside the actual A = 2 mod 4 image')
    t = 0
    for bit in range(length-4):
        m = 1 << (bit+5)
        if pow(81, t, m) != target % m:
            t += 1 << bit
    j = ((2+4*t-a0)//4 * pow(u, -1, 1 << (length-4))) % (1 << (length-4))
    if (pow(3, parameters(j)[1], modulus)-10+center) % modulus:
        raise ValueError('Bad prescribed source')
    return j

def source_numerators(bits):
    # Shifted affine shadow H_i=(3^(A+o_i)+M_i)/2^i, M_0=-9.
    m, o = -9, 0
    out = [(m, o)]
    for i, bit in enumerate(bits):
        if bit:
            m *= 3
            o += 1
        else:
            m += 1 << i
        out.append((m, o))
    return out

def native_representations(j, length):
    """Complete polynomial decoder for this source: enumerate donor odd count."""
    _, a = parameters(j)
    sm, so = source_numerators(bits_at(j, length))[-1]
    modulus = 1 << length
    results=[]
    residue = pow(3, a+so, modulus)
    inv3=pow(3,-1,modulus)
    for b in range(length+1):
        x=(residue-1)%modulus
        dm=0
        count=0
        for t in range(length):
            if x&1:
                x=(3*x+1)//2
                dm*=3
                count+=1
            else:
                x//=2
                dm+=1<<t
        if count==b and dm==sm:
            results.append(b)
        residue=residue*inv3%modulus
    return results

def algebra():
    # Both positive canonical heads, both literal OOE, and a closed defect state.
    records=[]
    for m in (9, 15, 33):
        a, b = 3*2**m-5, 2**m-5
        r, phi = -1, Fraction(-10, 3)
        a0, b0 = a, b
        for _ in range(m//3):
            for bit in (1, 1, 0):
                if a % 2 != bit or b % 2 != bit:
                    raise ValueError('nonliteral OOE block')
                a = (3*a+1)//2 if bit else a//2
                b = (3*b+1)//2 if bit else b//2
            if b != Fraction(a, 3)+phi:
                raise ValueError('defect not periodic')
        records.append({'reserve':m, 'source_rank':a0+1, 'donor_rank':b0+1,
                        'blocks':m//3, 'size_growth':str(Fraction(a+5,a0+5)),
                        'defect':[r,str(phi)]})
    return records

def cancellation_tests():
    out = []
    for j in (25, JSTAR):
        bits = bits_at(j, 1200)
        rows = source_numerators(bits)
        crossing = next(i for i,(m,o) in enumerate(rows) if m >= 0)
        probes = sorted(set([crossing, crossing+1, crossing+2, 100 if j==25 else 1165]))
        results=[]
        for i in probes:
            m,o = rows[i]
            counts=native_representations(j,i)
            result = {'clock':i, 'M_sign':(m>0)-(m<0), 'M_bits':abs(m).bit_length(),
                      'odd_source':o, 'representable':bool(counts), 'odd_donor_counts':counts}
            if counts:
                delta = o-counts[0]
                result.update(shift=delta)
                if first_hit(bits,delta,1) is None:
                    raise ValueError('representation failed native chain')
            results.append(result)
        out.append({'source':'j25' if j==25 else 'jstar','first_nonnegative_shadow':crossing,
                    'growth_bits_to_payer':rows[probes[-1]][1]*math.log2(3)-probes[-1],
                    'probes':results})
    return out

def delays():
    rows=[]
    for length in (32,64,128,256,512):
        for c in (1,17):
            j=design_j(length,c)
            bits=bits_at(j,length+1400)
            hits=[]
            for center in (1,5,7,10):
                for delta in range(-64,65):
                    if center==10 and delta==0:
                        continue
                    hit=first_hit(bits,delta,center)
                    if hit is not None:
                        hits.append((hit,center,delta))
            hits.sort()
            rows.append({'L':length,'cycle':c,'j':str(j), 'first':hits[0] if hits else None,
                         'delay':hits[0][0]-length if hits else None,
                         'first_power':next((h for h in hits if h[1]==1),None)})
    return rows

def tail():
    rng=random.Random(4826)
    lengths=(100,400,1600,6400)
    hits=[]
    for _ in range(256):
        bits=[rng.getrandbits(1) for i in range(lengths[-1])]
        hits.append(first_hit(bits,0,1))
    return {'trials':len(hits),'horizons':list(lengths),
            'survivors':[sum(h is None or h>n for h in hits) for n in lengths],
            'max_hit':max(h for h in hits if h is not None)}

def nonperiodic_prefix():
    w='OOOO'
    for k in range(100):
        w += 'OOOE' if k.bit_count()%2 else 'OOE'
    w=w[:256]
    o=k=0
    for i,ch in enumerate(w):
        if ch=='O':
            o+=1
            k=3*k+(1<<i)
    modulus=1<<len(w)
    y=(-k*pow(3**o,-1,modulus))%modulus
    target=(y+10)*pow(9,-1,modulus)%modulus
    if target%16!=1:
        raise ValueError('Source prefix does not lie in exponential image')
    t=0
    for bit in range(len(w)-4):
        m=1<<(bit+5)
        if pow(81,t,m)!=target%m:
            t+=1<<bit
    a0=2*N0//3+2
    u=PERIOD//6
    j=((2+4*t-a0)//4*pow(u,-1,1<<(len(w)-4)))%(1<<(len(w)-4))
    bits=bits_at(j,len(w))
    if ''.join('O' if b else 'E' for b in bits)!=w:
        raise ValueError('Prescribed nonperiodic block prefix is not native')
    ms=source_numerators(bits)
    if not all(m<0 for m,_ in ms):
        raise ValueError('Negative shadow condition failed')
    return {'j':str(j),'length':len(w),'word':w,'all_shifted_numerators_negative':True,
            'odd_count':o,'last_shadow_upper_bound':-10,
            'statement':'A finite prefix only; different prefix lengths change the ordinary source.'}

def nearby_donors():
    # An entrance not in the fixed homogeneous power/offset panel: Q=R-2d.
    length=1000
    modulus=1<<length
    n=(-DATA['C0']*pow(DATA['D'],-1,modulus))%modulus
    x=n
    so=sk=0
    source=[]
    for i in range(length):
        if x&1:
            x=(3*x+1)//2
            so+=1
            sk=3*sk+(1<<i)
        else:
            x//=2
        source.append((so,sk))
    powers=[3**i for i in range(length+1)]
    hits=[]
    count=0
    for d in range(1,5001):
        if d%3==2:
            continue
        count+=1
        z=(n-2*d)%modulus
        od=kd=0
        for i,(os,ks) in enumerate(source):
            if z&1:
                z=(3*z+1)//2
                od+=1
                kd=3*kd+(1<<i)
            else:
                z//=2
            if od==os and kd-ks==2*d*powers[os]:
                hits.append([d,i+1,os])
                break
    return {'clock_bound':length,'d_bound':5000,'canonical_donors':count,
            'hits':hits,'source_bits':'Actual fixed-source prefix, equal to its negative rational shadow in this window.'}
