"""Evaluate the frozen switch-uniform inequality on full-root GE staircases.

The finite C=1 verdict is calibration, not a uniform constant. The primitive
gcd and the complete non-{2,3} parts of both endpoints are retained.
"""
from checks import require

import itertools
import math

from fixtures import least_t0, pred, native_ok, history, Rstar, chain

P,Q,R=243,128,115


def prime_free(n):
    for p in (2,3):
        while n%p==0:
            n//=p
    return n


def frozen_sources():
    out=[]
    for name,t0,word in (
            ('direct',1510035,'001'),
            ('L4292_and_real_gap',389961010600340513669297705657816,
             '111100000010110001')):
        root=t0
        older=[]
        while True:
            v,d=pred(root)
            if v is None:
                break
            older.insert(0,d)
            root=v
        full=older+[9-int(c) for c in word]
        ts,actual=chain(root,len(full))
        require(actual == full and native_ok(root, full), 'staircases: actual == full and native_ok(root, full)')
        B=len(full)
        a,b=R*root-full[0],R*ts[-1]-full[-1]
        terms=[P**B*a,-Q**B*b]+[-(full[i]-full[i-1])*Q**i*P**(B-i)
                for i in range(1,B) if full[i]!=full[i-1]]
        require(sum(terms) == 0, 'staircases: sum(terms) == 0')
        g=math.gcd(*terms)
        M=max(abs(x//g) for x in terms)
        price=prime_free(a)*prime_free(b)
        r=len(terms)-2
        require(M ** 1000 <= (1 << 5990 * r) * price ** 1001, 'staircases: M ** 1000 <= (1 << 5990 * r) * price ** 1001')
        out.append(dict(name=name,unchanged_t0=str(t0),complete_root=str(root),
                        older_digits=older,B=B,r=r,a=str(a),b=str(b),gcd=str(g),
                        M=str(M),nonunit_P=str(price),finite_C=1,
                        pass_frozen_USU=True))
    return out


def main():
    count=0
    switches=0
    extra=0
    stronger_failures=0
    candidate_failures=[]
    worst=None
    for length in range(1,13):
        for digits0 in itertools.product((8,9),repeat=length):
            t=least_t0(digits0)
            digits=list(digits0)
            while True:
                old,d=pred(t)
                if old is None:
                    break
                digits.insert(0,d)
                t=old
            count+=1
            extra+=len(digits)>length
            require(native_ok(t, digits), 'staircases: native_ok(t, digits)')
            root=t
            endpoints=[t]
            for d in digits:
                z=P*t-d
                require(z % Q == 0, 'staircases: z % Q == 0')
                t=z//Q
                endpoints.append(t)
            B=len(digits)
            a=R*root-digits[0]
            b=R*t-digits[-1]
            terms=[P**B*a,-Q**B*b]
            deltas=[j for j in range(1,B) if digits[j]!=digits[j-1]]
            terms.extend(-(digits[j]-digits[j-1])*Q**j*P**(B-j) for j in deltas)
            r=len(deltas)
            require(sum(terms) == 0 and all((x > 0 for x in endpoints)), 'staircases: sum(terms) == 0 and all((x > 0 for x in endpoints))')
            require(history(t) == (B, r, root), 'staircases: history(t) == (B, r, root)')
            if r==0:
                require(a % Q ** B == 0, 'staircases: a % Q ** B == 0')
                continue
            switches+=1
            g=math.gcd(*terms)
            require(prime_free(g) == 1 and g <= a * b, 'staircases: prime_free(g) == 1 and g <= a * b')
            normalized=[x//g for x in terms]
            require(math.gcd(*normalized) == 1, 'staircases: math.gcd(*normalized) == 1')
            M=max(map(abs,normalized))
            endpoint_price=prime_free(a)*prime_free(b)
            require(endpoint_price == math.prod((prime_free(abs(z)) for z in normalized)), 'staircases: endpoint_price == math.prod((prime_free(abs(z)) for z in normalized))')
            require(M * b >= P ** B, 'staircases: M * b >= P ** B')
            # Freeze epsilon=1/1000 and kappa=599/100. Most checks use the
            # stronger exact bound M<=2^(5r)*price and need no large powers.
            strong=M<=(1<<(5*r))*endpoint_price
            if not strong:
                stronger_failures+=1
                if M**1000>(1<<(5990*r))*endpoint_price**1001:
                    candidate_failures.append(dict(root=str(root),B=B,r=r,
                                                   M=str(M),price=str(endpoint_price)))
            gap=math.log2(M)-1.001*math.log2(endpoint_price)-5.99*r
            row=dict(requested_length=length,B=B,r=r,root=str(root),endpoint=str(t),
                     a=str(a),b=str(b),gcd=str(g),primitive_M=str(M),
                     nonunit_price=str(endpoint_price),diagnostic_log2_ratio=gap,
                     Rstar=Rstar(t),word=''.join(str(9-d) for d in digits))
            if worst is None or gap>worst['diagnostic_log2_ratio']:
                worst=row
    require(count == 8190 and switches == 8166 and (extra == 67), 'staircases: count == 8190 and switches == 8166 and (extra == 67)')
    require(stronger_failures == 0 and candidate_failures == [], 'staircases: stronger_failures == 0 and candidate_failures == []')
    # Exact sufficient switch margin after paying both endpoints and gcd.
    # 4.15+2*log2(243/128)-5.99 - .001*(1.9-log2(243/128)) >0.
    # Equivalently (243/128)^20010 > 2^18419.
    require(P ** 20010 > Q ** 20010 * 2 ** 18419, 'staircases: P ** 20010 > Q ** 20010 * 2 ** 18419')
    out=dict(words=count,full_roots_with_extra_predecessors=extra,
             switched_staircases=switches,stronger_bound_failures=stronger_failures,
             frozen_kappa='599/100',frozen_epsilon='1/1000',finite_C=1,
             candidate_failures=candidate_failures,worst_diagnostic=worst,
             frozen_sources=frozen_sources(),
             common_asymptotic_constant_proved=False)
    return out
