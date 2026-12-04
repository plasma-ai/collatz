"""Exact first tests for the original-bank construction; author checks, not independent review."""
import json
from fractions import Fraction as F
from pathlib import Path
import os

HERE = Path(__file__).resolve().parent
OUT = Path(os.environ["COMPARISON_OUTPUT"])
ASSETS = HERE.parent / "assets"


def require(ok, msg):
    if not ok:
        raise AssertionError(msg)


def odd_path(m, mult=3, off=1, cap=10000):
    n, A, C, power = m, 0, 0, 1
    rows = []
    for t in range(cap + 1):
        x = F(2**A, power)
        rows.append(dict(t=t, n=n, A=A, C=C, p=power, x=x,
                         W=x*(n-1), mass=x*(n+1), j=n.bit_length()-1))
        if n == 1:
            return rows
        z = mult*n+off
        a = (z & -z).bit_length()-1
        C = mult*C+off*2**A
        A += a
        power *= mult
        n = z >> a
    raise RuntimeError(('censored orbit', m, cap))


def unit_prices(rows):
    starts = [0] + [i for i in range(1, len(rows)-1)
                   if rows[i]['A']-rows[i-1]['A'] >= 2 and rows[i]['n'] % 4 == 3]
    records = []
    for pos, i in enumerate(starts):
        q = rows[i]['n']
        ell = ((q+1) & -(q+1)).bit_length()-2
        top = i+ell
        end = starts[pos+1] if pos+1 < len(starts) else len(rows)-1
        tr = rows[top]
        require(all(rows[k]['mass'] == rows[i]['mass'] for k in range(i, top+1)), 'climb mass')
        upper = tr['t']+8*tr['j']+2+F(8,3)*tr['W']
        old = upper+tr['x']
        actual = max(r['t']+8*r['j']+r['mass'] for r in rows[i:end+1])
        require(actual <= upper, ('improved unit price', rows[0]['n'], i))
        records.append(dict(start=i, q=q, top=top, end=end, actual=actual, upper=upper, old=old))
    return records


def branch(word):
    # T(n) = (3n+1)/2 on odd n, n/2 on even n.
    P, C, Q = 1, 0, 1
    for e in word:
        if e == '1':
            C, P = 3*C+Q, 3*P
        Q *= 2
    return P, Q, C


def restricted_source(bits, P=9, Q=8, R=1):
    N = len(bits)
    mod = Q**N
    carry = sum(e*P**(N-1-i)*Q**i for i,e in enumerate(bits))
    y = -R*carry*pow(P, -N, mod) % mod
    return y or mod


def restricted_path(y, bits, P=9, Q=8, R=1):
    values = [y]
    for e in bits:
        z = P*values[-1]+R*e
        require(z % Q == 0, 'integer restricted path')
        values.append(z//Q)
    return values


def controls():
    out=[]
    for a,b,m in ((3,-1,5),(3,-1,17),(5,1,13),(5,1,17)):
        K=3*(m+5)+12*(m+5).bit_length()+36
        n,A,C,power,t,lap=m,0,0,1,0,0
        first_lap=None
        while True:
            cost=t+8*(n.bit_length()-1)+F(2**A,power)*(n+1)
            if cost>K:
                out.append(dict(a=a,b=b,m=m,K=K,first_lap=first_lap,
                                exhausted_t=t,completed_laps=lap,cost=cost))
                break
            z=a*n+b
            val=(z&-z).bit_length()-1
            C=a*C+b*2**A
            A+=val
            power*=a
            n=z>>val
            t+=1
            if n==m:
                lap+=1
                if first_lap is None:
                    first_lap=dict(t=t,A=A,C=C,D=2**A-C-power)
            require(t<=K+1,'finite control exhaustion')
    require([v['first_lap']['D'] for v in out]==[4,2224,-36,-48],'control D values')
    require([v['first_lap']['t'] for v in out]==[2,7,3,3],'control periods')
    return out


def coupled_lift(rows,K):
    previous=None
    exchanges=0
    for i in range(len(rows)-1):
        r,s=rows[i:i+2]
        h0=K-r['t']-8*r['j']
        h1=K-s['t']-8*s['j']
        require(h0>=r['mass'] and h1>=s['mass'],'same original bank is solvent')
        U=2**(s['A']+1)
        lower=max(rows[0]['n']+1,h0,h1)
        gross=U*((lower+U-1)//U)
        if previous is not None:
            old_gross,old_liability=previous
            require((gross-h0)-old_liability==gross-old_gross,'no income on center exchange')
            exchanges+=gross!=old_gross
        for row,h in ((r,h0),(s,h1)):
            center=F(gross,row['x'])-row['n']
            liability=gross-h
            require(center.denominator==1 and center>=1 and center.numerator%2==1,'compatible odd center')
            require(liability>=0 and liability<=row['x']*(center-1),'matched liability bound')
            D=2**row['A']-row['C']-row['p']
            c0=gross-rows[0]['n']
            require(2**row['A']*(center+1)==row['p']*(c0+1)+D,'joint center form')
            require(2**row['A']*(row['n']-1)==row['p']*(rows[0]['n']-1)-D,'joint original form')
        require(h0-h1==1+8*(s['j']-r['j']),'unit cost paid exactly once')
        previous=gross,gross-h1
    return exchanges


def shadow_interval(values, P=9, Q=8, width=F(1,8)):
    # a_i=floor(xi*(P/Q)^i). Require 0 <= xi*(P/Q)^i-a_i <= width.
    low = max(F(a)*(F(Q,P)**i) for i,a in enumerate(values))
    high = min(F(a+width)*(F(Q,P)**i) for i,a in enumerate(values))
    return low, high


def main():
    fixtures = [9,27,41,63,3739]
    fixtures += [(2**(6*k+2)-13)//9 for k in range(1,25)]
    fixtures += [(-19*pow(11,-1,2**d)) % 2**d for d in (8,16,32,64)]
    fixtures += [14038596381612258492094717403681371]
    ledgers, two_sided = [], []
    first_fail = None
    for m in list(dict.fromkeys(fixtures+list(range(3,2048,2)))):
        rows = odd_path(m)
        units = unit_prices(rows)
        bank = 3*(m+5)+12*(m+5).bit_length()+36
        worst = max(r['upper'] for r in units)
        if worst > bank and first_fail is None:
            first_fail = dict(m=m, bank=bank, worst=worst)
        if m in fixtures:
            exchanges=coupled_lift(rows,bank)
            ledgers.append(dict(m=m, units=len(units), maximum=worst, bank=bank,
                                margin=bank-worst, true_max=max(r['actual'] for r in units),
                                center_exchanges=exchanges))
            # Least compatible source modulo 2^(A+1); endpoint modulo 3^t.
            gains = []
            for r in rows[1:]:
                M, P, C = 2**r['A'], r['p'], r['C']
                src = (M-C)*pow(P,-1,2*M) % (2*M)
                dst = C*pow(M,-1,P) % P
                require(src % 2 == 1 and 0 < src < 2*M, 'least odd source')
                endpoint = (P*src+C)//M
                require((P*src+C) % M == 0 and endpoint % 2 == 1, 'endpoint at source')
                require(endpoint > 0 and endpoint % P == dst, 'endpoint congruence')
                require(m >= src and (m-src) % (2*M) == 0, 'same original source')
                require(r['n'] == endpoint+2*P*((m-src)//(2*M)), 'joint fiber')
                # All sources src+2*M*k, k>=0, satisfy endpoint positivity/parity/congruence.
                gains.append(0)
            two_sided.append(dict(m=m, prefixes=len(gains), improved_lower_bound=sum(gains)))
    require(first_fail is None, ('small sweep failure', first_fail))
    price5 = unit_prices(odd_path(5))[0]
    require(price5['actual'] == 22 and price5['upper'] == F(86,3), 'price is not necessary')
    dictionaries = {w: branch(w) for w in ('110','101','11110111000','11110110100')}
    native_dictionaries=0
    for pp,qq,scale,offset,words in ((9,8,2,-5,('110','101')),
                                    (2187,2048,128,-17,('11110111000','11110110100'))):
        for bits_code in range(256):
            bits8=[(bits_code>>i)&1 for i in range(8)]
            g=restricted_source(bits8,P=pp,Q=qq)
            n=scale*g+offset
            require(n>0,'positive dictionary source')
            for digit in bits8:
                for parity in words[digit]:
                    require(n%2==int(parity),'native shortcut block')
                    n=(3*n+1)//2 if n%2 else n//2
                require((pp*g+digit)%qq==0,'dictionary integer recurrence')
                g=(pp*g+digit)//qq
                require(n==scale*g+offset,'dictionary endpoint')
            native_dictionaries+=1
    # A single native integer whose finite word contains 00 and 11 violates the proposed local balancedness.
    bits = [0,0,1,1]
    y = restricted_source(bits)
    values = restricted_path(y,bits)
    interval = shadow_interval(values)
    # A finite native path with both 0 u 0 and 1 u 1, u=0^18, even after
    # imposing the stronger real-window guard of width 1/8.
    word = '1'+'0'*18+'1'+'0'*20
    ds = list(map(int,word))
    z = restricted_source(ds)
    path = restricted_path(z,ds)
    lo,hi = shadow_interval(path)
    require(lo < hi, 'guarded nonbalanced finite native word')
    require('0'*20 in word and '1'+'0'*18+'1' in word, 'unbalanced factors')
    xi = (lo+hi)/2
    errors = [xi*F(9,8)**i-a for i,a in enumerate(path)]
    require(all(0 < e < F(1,8) for e in errors), 'guarded errors')
    guarded = dict(word=word, source=z, path=path, low=lo, high=hi, xi=xi,
                   error_min=min(errors),error_max=max(errors))
    # For width w and two factors 0u0/1u1 of length h, contradiction needs
    # w < (lambda^(h-1)+1)/(Q*(lambda^h+1)). At w=1/8 it fails for all h.
    lam = F(9,8)
    thresholds = {h: (lam**(h-1)+1)/(8*(lam**h+1)) for h in (2,3,10,50)}
    require(all(F(1,9) < r < F(1,8) for r in thresholds.values()), 'Sturmian threshold')
    require(F(8,9)**19 < F(1,9) < F(8,9)**18, 'gap-19 subshift')
    result = dict(ledgers=ledgers, small_sweep=1023, first_bank_failure=first_fail,
                  unnecessary_price=price5, dictionaries=dictionaries,
                  two_sided=two_sided,
                  balancedness=dict(word='0011', source=y, path=values, interval=interval,
                                    guarded=guarded, thresholds=thresholds),controls=controls(),
                  native_dictionary_paths=native_dictionaries)
    (OUT/'bank_checks.json').write_text(json.dumps(result,indent=2,default=str)+'\n')
    print(json.dumps(dict(small_sweep=1023, fixtures=len(ledgers), price5=price5,
                         bank_failure=first_fail, dictionaries=dictionaries,
                         balanced=guarded, thresholds=thresholds,
                         two_sided_prefixes=sum(r['prefixes'] for r in two_sided)),indent=2,default=str))


if __name__ == '__main__':
    main()
