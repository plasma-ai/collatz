"""Native-shaped thin spikes satisfying the coarse fixed-window budgets.

The unchanged source 1 here gives positive rational, not integer, banks.
One separately constructed positive integer realizes the entire finite word;
it loses the thin-bank geometry. This is explicitly not an H1 counterexample.
"""
from pathlib import Path
from fractions import Fraction as F
from math import ceil, log2, log1p, log
import json
import sys

sys.set_int_max_str_digits(0)
from common import OUT as HERE
alpha=log2(3)


def need(x,label):
    if not x:raise AssertionError(label)


def main(J=18):
    P=K=C=0
    power=1
    rows=[]
    depths=[6]
    logbanks=[0.0]
    stages=[]
    endpoints=[]

    def add(d,dn,g):
        nonlocal P,K,C,power
        need(depths[-1]==d,'same depth at adjoining rows')
        need(3*dn>2*g and 3*dn<5*d+2*g,'positive clearance and decreasing anchor scores')
        A=2**g-1;k=g+dn
        C=3**d*C+2**K*A
        power*=3**d;P+=d;K+=k
        rows.append((d,A,k));depths.append(dn)
        need(power+C>=2**K, 'every positive rational bank is at least one')
        logbanks.append(log2(power+C)-K)

    for h in range(6,J+1):
        s=h**3
        # Minimal plateau length crossing Gamma >= (7/2)s, certified by integers.
        L=max(0,ceil((3.5*s-(alpha*P-K))/(alpha*h-h-1)))
        def crosses(t):
            pp=P+t*h;kk=K+t*(h+1)
            return 3**(2*pp)>=2**(2*kk+7*s)
        while not crosses(L):L+=1
        while L>0 and crosses(L-1):L-=1
        for _ in range(L):add(h,h,1)
        g=(3*s-h)//2
        add(h,s,g)
        spike_index=len(rows)
        thin=alpha*s-logbanks[-1]
        need(power+C<3**s*2**K,'actual thin bank in the positive rational model')
        endpoints.append((spike_index,power,C,K,s))
        add(s,h+1,1)
        Z=log1p(float(F(C,power)))/log(2)
        stages.append(dict(h=h,spike_depth=s,plateau_rows=L,spike_index=spike_index,
                           spike_gap=g,thin_excess=thin,phase=alpha*P-K,K=K,
                           Z=Z,bank_after_spike=logbanks[-1]))
    need((3**6+1)%2**7!=0,'source one fails integer realization immediately')
    # One fixed ordinary source realizes every prefix of this complete finite word.
    modulus=2**(K+1)
    rho=((2**K-C)*pow(power,-1,modulus))%modulus
    need(rho>0 and rho%2,'positive odd terminal-parity source')
    need((power*rho+C)%modulus==2**K,'terminal odd bank and complete native word')
    for index,pp,cc,kk,s in endpoints:
        value=pp*rho+cc
        need(value%2**kk==0 and value//2**kk%2,'same integer source at every spike')
        bank=value//2**kk
        need(bank>3**s,'integer realizer loses thin bank at every tested spike')
    beta=(5-3*alpha)/2
    prefix=[0]
    for d in depths:prefix.append(prefix[-1]+d)
    ratios={}
    for r in (1,2,4,8,16,32):
        vals=[]
        for i in range(stages[2]['spike_index'],len(rows)-r):
            future=prefix[i+r+1]-prefix[i+1]
            vals.append(beta*future/logbanks[i])
        ratios[str(r)]=max(vals)
    report=dict(stages=stages,rows=len(rows),K=K,phase=alpha*P-K,
                sum_spike_thin_excess=sum(s['thin_excess'] for s in stages),
                thin_excess_over_K=sum(s['thin_excess'] for s in stages)/K,
                asymptotic_ratio=(alpha-1)/((2.5-alpha)/(alpha-1)+2.5),
                window_budget_ratios=ratios,finite_integer_source_bits=rho.bit_length(),
                all_integer_realizer_spikes_fat=True,
                source_one_first_bank=str(F(3**6+1,2**7)),
                scope='rational-bank native-shaped model, not an infinite integer H1 orbit')
    (HERE/'thin_spikes.json').write_text(json.dumps(report,indent=2))
    print({k:v for k,v in report.items() if k!='stages'},flush=True)


if __name__=='__main__':main(int(sys.argv[1]) if len(sys.argv)>1 else 18)
