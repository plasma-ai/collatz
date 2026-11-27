"""Check every candidate bit in a finite range using a safe integer bound.

3^5 < 2^8 gives log_2 U <
(24t - 39e - 6a - 35log_2 r + 30)/5.
If p is the preceding set-bit index then log_2 r >= p. Every
nonnegative margin below therefore proves U < 1, without floats.
The remaining states are compared by exact integers.
"""
import json
import numpy as np


def require(ok, text):
    if not ok:
        raise ValueError(text)


def main():
    total = 0
    direct = 0
    worst_margin = None
    worst_high = None
    max_exception_cost = (0, 1)
    exceptional = []
    for a in range(1,2501):
        m = (50*a-1)//11+3
        modulus = 1 << m
        inv = pow(3, -(a+1), modulus)
        for e in range(2,min(48,a+1)+1):
            bmax = (50*(a-e+2)-1)//11
            x = (inv-(inv << (e-1))) % modulus
            bits = np.unpackbits(np.frombuffer(x.to_bytes((m+7)//8,'little'),
                                  dtype=np.uint8),bitorder='little')[:m]
            ones = np.flatnonzero(bits)
            ts,ps = ones[1:],ones[:-1]
            mask = (ts>e) & (ts<=bmax+e)
            ts,ps = ts[mask],ps[mask]
            total += len(ts)
            margins = 35*ps+39*e+6*a-30-24*ts
            if len(ts):
                i = int(np.argmin(margins))
                row = [int(margins[i]),a,e,int(ts[i]),int(ps[i])]
                if worst_margin is None or row[0]<worst_margin[0]:
                    worst_margin = row
                if a>=257 and (worst_high is None or row[0]<worst_high[0]):
                    worst_high = row
            for idx in np.flatnonzero(margins<0):
                direct += 1
                t = int(ts[idx])
                r = x % (1<<t)
                b = t-e
                v,rem = divmod(3**(a+1)*r+2**(e-1)-1,1<<t)
                require(rem==0 and v>0 and v%2==1,'literal row')
                num = 2**(3*b)*(3**(b+1)*v+1)**3
                den = 2**(6*a+6)*r**10
                require(num<=den,'U counterexample '+str([a,b,e,r,v]))
                if num*max_exception_cost[1]>den*max_exception_cost[0]:
                    max_exception_cost=(num,den)
                exceptional.append([a,b,e,r,v])
    require(total==327784431 and direct==3,'complete stated bit-state count')
    require(exceptional==[[1,4,2,7,1],[4,4,2,5,19],[11,5,5,1,519]],
            'exact sufficient-margin exception set')
    return {'a_range':[1,2500],'e_bound':'min(48,a+1)',
            'b_bound':'floor((50(a-e+2)-1)/11)',
            'set_bit_states':total,'exact_cost_comparisons':direct,
            'worst_integer_margin':worst_margin,
            'worst_integer_margin_a_ge_257':worst_high,
            'exceptions_to_sufficient_margin':exceptional,
            'max_cost_among_margin_exceptions':max_exception_cost}


if __name__=='__main__':
    print(json.dumps(main(),indent=2))
