"""Exact ternary-log batch for every moving reserve at first E length4.

The finite list of reserves is a theorem-backed reduction in moving_reserve.py.
All logarithms below are finite residues, evaluated with an explicit tail bound.
This decides r=4 only, not arbitrary first E lengths or arbitrary originals.
"""
from fractions import Fraction as F
from functools import lru_cache
from .common import write_result
from .full_normal_form import N,need,sign

def val3(k):
    j=0
    while k%3==0:k//=3;j+=1
    return j,k

def floor_log3(k):
    e=0;p=1
    while p*3<=k:p*=3;e+=1
    return e

class Logs:
    def __init__(self,P):
        self.P=P
        self.powers=[3**k for k in range(P+1)]
        self.mod=self.powers[P-1]
        self.terms=0
        self.inv=lru_cache(None)(lambda u,e:pow(u,-1,self.powers[e]))

    def log_minus_div3(self,U,d):
        """log(1-3**d*U)/3 modulo3**(P-1), d>=1."""
        need(d>=1,'ternary log convergence')
        L=self.P-1
        U%=self.mod
        total=0;uk=1;k=1
        # k*d-floor(log_3(k)) is nondecreasing for k>=1. Once it is
        # >=P, every subsequent omitted term has valuation>=P-1.
        while k*d-floor_log3(k)<self.P:
            uk=uk*U%self.mod
            t,unit=val3(k)
            e=k*d-1-t
            need(e>=0,'all series terms are ternary integers after division by3')
            if e<L:
                rem=L-e
                coefficient=(uk%self.powers[rem])*self.inv(unit,rem)%self.powers[rem]
                total=(total-self.powers[e]*coefficient)%self.mod
                self.terms+=1
            k+=1
        return total

    def least_base(self):
        """Least positive a with11*2**a=1 modulo3**P."""
        mod=self.powers[self.P]
        a=1;M=2;p=3;z=22;g=4
        for v in range(1,self.P):
            need((z-1)%p==0,'base least-exponent guard')
            ts=[t for t in range(3) if ((z%(p*3))*pow(g,t,p*3)-1)%(p*3)==0]
            need(len(ts)==1,'base lift unique')
            t=ts[0];a+=t*M
            z=z*pow(g,t,mod)%mod;g=pow(g,3,mod);M*=3;p*=3
        need(1<=a<=M and (11*pow(2,a,mod)-1)%mod==0,'full base guard')
        return a

    def setup(self):
        self.base=self.least_base()
        self.inv_log4=pow(self.log_minus_div3(-1,1),-1,self.mod)

    def least(self,U,d):
        # 11*2**a=1 and y=-11*(1-3**d*U). Then
        # (s-a)/2 = -log(1-3**d*U)/log4 modulo3**(P-1).
        delta=(-self.log_minus_div3(U,d)*self.inv_log4)%self.mod
        M=2*self.mod
        s=(self.base+2*delta)%M
        return s or M

def check_small():
    count=0
    for P in range(2,19):
        logs=Logs(P);logs.setup()
        for d in range(1,P):
            for U in [1,2,4,5,7,11,17,53]:
                s=logs.least(U,d)
                y=-11*(1-3**d*U)
                need((pow(2,s,3**P)*y+1)%3**P==0,'series-derived exponent has its exact native guard')
                need(1<=s<=2*3**(P-1),'series exponent is least positive representative')
                if P<=6:
                    literal=next(a for a in range(1,2*3**(P-1)+1) if (2**a*y+1)%3**P==0)
                    need(s==literal,'independent exhaustive logarithm check')
                count+=1
    return count

def price_tests(a,P,d):
    """Every least exponent s<v below P, by monotone jumps."""
    v=1;tests=[]
    while v<P:
        M=2*3**(v-1)
        s=a%M or M
        if s>=P:break
        if s>=v:
            v=s+1
            continue
        # y_d=3**d*2**(N+4-d)-11. Native q+1 is2**v(2**s*y_d+1)/3**v.
        qa=F(2**(s+v+4)*3**d,2**d*3**v)
        qb=F(2**v*(1-11*2**s),3**v)
        relation=sign(qa-F(512,729),qb+F(400,729))
        tests.append({'d':d,'v':v,'s':s,'q_plus_one_A':str(qa),'q_plus_one_B':str(qb),'relation_to_original':relation})
        v+=1
    return tests

def run(cutoff):
    small=check_small()
    # Use an exact integer precision choice, with margin for common closure.
    p=3;P=1
    while 2*(p//3)<N:p*=3;P+=1
    P+=10
    logs=Logs(P);logs.setup()
    mod=3**P
    U=pow(2,N+4,mod)*pow(11,-1,mod)%mod
    arows=[];tests=[];open_rows=[];direct=[]
    need((16*pow(2,N,3)-11)%3==0,'d=0 intermediate has no inverse O')
    for d in range(1,cutoff):
        U=U*pow(2,-1,mod)%mod
        a=logs.least(U,d)
        # This one high-precision exponent determines EVERY lower least
        # exponent, with the residue-zero convention retained.
        cases=price_tests(a,P,d)
        tests.extend(cases)
        if a<N:open_rows.append({'d':d,'least_s':str(a)})
        arows.append(str(a))
        if d<=12 or d%128==0 or d==cutoff-1 or cases or a<N:
            y=(-11*(1-3**d*U))%mod
            need((pow(2,a,mod)*y+1)%mod==0,'direct high-precision replay of series exponent')
            direct.append(d)
    payers=[r for r in tests if r['relation_to_original']<0]
    result={'P':P,'small_log_checks':small,'reserve_cutoff':cutoff,
            'd_range':[1,cutoff-1],'least_exponents':arows,'price_tests':tests,
            'payers':payers,'not_closed_at_P':open_rows,'direct_guard_replays':direct,
            'series_terms':logs.terms,
            'complete':not open_rows,
            'scope':'every genuinely separated two-E-block word with first E length4 at the unchanged fixture, conditional on the stated exact series and reserve reductions; no claim for r>=5'}
    need(not open_rows, 'every moving reserve closes at the declared finite precision')
    write_result('moving_log', result)
    return result
