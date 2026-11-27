"""Small exact checks for the S3 Fourier and rational-tail proofs.

Trial division, modular powers and integer inequalities certify the long
carry periods. No loop through the multi-billion-bit periods is needed.
"""
from math import gcd
from pathlib import Path
import json


from support_checks_common import CHECKER, require as need, output_file


def compose(p, q):
    return tuple(q[p[i]] for i in range(3))


I, S, R = (0,1,2), (1,0,2), (1,2,0)
H, K = compose(S,R), compose(R,S)
trace_standard = lambda p: sum(i == p[i] for i in range(3))-1
need(compose(S,S) == I and compose(compose(R,R),R) == I,
     'reflection and order-three rotation')
need(trace_standard(H) == trace_standard(K) == 0 and
     trace_standard(compose(H,K)) == -1,
     'exact standard-representation traces in the Fourier norm identity')


def multiply_coefficients(a, b):
    out = [0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            out[i+j] += x*y
    return out


need(multiply_coefficients([1,6,9], [5,-3]) == [5,27,27,-27],
     'sign-representation two-factor maximum: (3x+1)^2(5-3x)')
need(16*4 < 27*3, 'sign contraction is stronger than sqrt(3)/2')
need(3**5 < 2**8 and 3**12 > 2**19,
     'exact logarithmic bounds used in the proofs')


def factor(n):
    out = {}
    p = 2
    while p*p <= n:
        while n % p == 0:
            out[p] = out.get(p,0)+1
            n //= p
        p = 3 if p == 2 else p+2
    if n > 1:
        out[n] = out.get(n,0)+1
    return out


def coefficients(K):
    word = '110'*K+'10'
    b = 0
    for i,bit in enumerate(word):
        if bit == '1':
            b = 3*b+(1 << i)
    m, a = len(word), 3**word.count('1')
    return word,m,a,b,a-(1 << m)


periods = []
for count in (6,10,11):
    word,m,a,b,D = coefficients(count)
    fD, fP = factor(D), factor(D-1)
    need(fD == {D:1}, 'denominator prime by complete trial division')
    need(gcd(b,D) == 1, 'nonzero tail numerator modulo the prime denominator')
    order_checks = {p:pow(2,(D-1)//p,D) for p in fP}
    need(pow(2,D-1,D) == 1 and all(v != 1 for v in order_checks.values()),
         'full multiplicative order by all prime divisors of D-1')
    need(pow(2,(D-1)//2,D) == D-1, 'half period complements all digits')
    record = {'K':count, 'word':word, 'm':m, 'a':a, 'b':b, 'D':D,
              'period':D-1, 'period_factors':fP, 'order_checks':order_checks}
    if count == 10:
        need(5*(D-1) > 128*2**27,
             'positive drift for every contiguous pattern of length at most 27')
        record['certified_all_pattern_lengths_through'] = 27
    if count == 11:
        need(17*(D-1) > 420*2**31,
             'positive drift for every contiguous pattern of length at most 31')
        record['certified_all_pattern_lengths_through'] = 31
    periods.append(record)

D, k = 545747, 16
pattern_value = -pow(D,-1,1 << k) % (1 << k)
pattern = f'{pattern_value:016b}'
count = (D-2)//(1 << k)+1  # c=-1-t*2^k in [-D+1,-1].
need(pattern == '1000001110100101' and count == 9, 'exact adverse pattern and frequency')
need(104*(D-1) < 900*2**16,
     'log2(3^13)/2^16 - 20*9/(D-1) is strictly negative')

cycles = {'3x-1':(3,-1,[5,7,10]), '5x+1':(5,1,[17,43,108,54,27,68,34])}
for name,(a,b,cycle) in cycles.items():
    for i,n in enumerate(cycle):
        following = (a*n+b)//2 if n % 2 else n//2
        need(following == cycle[(i+1)%len(cycle)] and n > 0,
             'finite positive control cycle '+name)

# First test of separating a fixed modulo-3 mask from the S3 action.
a0,b0,D0,m0 = 1594323,4301599,545747,20
b1 = (3*b0-D0)//2
need(b1 == 6179525 and gcd(b1,D0) == 1, 'shifted rational tail is in the same carry cycle')
for numerator,width in ((b0,64),(b1,63)):
    c = -numerator
    for _ in range(width):
        bit = c % 2
        c = (c-bit*D0)//2
    need(-D0 < c < 0, 'the prescribed suffix is past its finite tail preperiod')
L,R,s = 2,3,64
residue = b0*pow(2,-(s+m0*R*L),D0) % D0
z0 = next(residue+k*D0 for k in range(6) if (residue+k*D0) % 6 == 3)
z = z0+6*D0*((1 << 200)+17)
shifted = []
for j in range(L+1):
    S = s+m0*R*(L-j)
    numerator = (a0**(R*j)*z << S)-b0
    need(numerator % D0 == 0, 'unshifted integral phase-test endpoint')
    n = numerator//D0
    following = (3*n+1)//2
    shifted_numerator = (3*a0**(R*j)*z << (S-1))-b1
    need(n % 2 == 1 and n % 3 == 1 and following % 3 == 2 and
         shifted_numerator == D0*following,
         'the actual first shortcut step selects the other unit mask')
    shifted.append(following)
for j in range(L):
    n = shifted[j]
    for _ in range(m0*R):
        look = n
        for __ in range(5):
            need(look > 0 and look % 3 != 0 and look % 8 != 7, 'shifted E4 guard')
            look = (3*look+1)//2 if look % 2 else look//2
        n = (3*n+1)//2 if n % 2 else n//2
    need(n == shifted[j+1], 'every shifted shortcut segment is connected')

out = {'checks':'PASS', 'standard_traces':[trace_standard(H), trace_standard(K),
                                        trace_standard(compose(H,K))],
       'period_certificates':periods,
       'adverse_pattern':{'word':pattern, 'frequency_numerator':count,
                          'frequency_denominator':D-1,
                          'standing':'negative gain coefficient on the K=6 wall'},
       'control_cycles':{name:data[2] for name,data in cycles.items()},
       'unit_mask_phase_test':{'b_shifted':b1,'L':L,'R':R,'s':s,
                               'z_hex':hex(z),'shifted_endpoint_hex':[hex(n) for n in shifted]}}
output_file('rational_tail_certificates.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out),flush=True)

raise SystemExit(CHECKER.finish())
