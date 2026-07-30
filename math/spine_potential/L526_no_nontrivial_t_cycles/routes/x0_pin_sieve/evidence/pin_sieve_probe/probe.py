#!/usr/bin/env python3
"""Exact x0-pin demo plus a refutation of the finite-state=>periodic bridge."""
from __future__ import annotations
import argparse,json,signal,time
from pathlib import Path
DIG=[1,1,1,2,2,3,1,5,2,23,2,2,1,1,55,1,4,3]
def cf():
 pm2,pm1=0,1;qm2,qm1=1,0;P=[];Q=[]
 for a in DIG:
  p=a*pm1+pm2;q=a*qm1+qm2;P.append(p);Q.append(q);pm2,pm1=pm1,p;qm2,qm1=qm1,q
 return P,Q
def rho(w):
 x=0;e=0
 for letter in w:x=3*x+(1<<e);e+=letter
 return x
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--timeout-seconds',type=int,default=60);ap.add_argument('--out',required=True);a=ap.parse_args();signal.signal(signal.SIGALRM,lambda *_:(_ for _ in()).throw(TimeoutError()));signal.alarm(a.timeout_seconds);t=time.monotonic();out=Path(a.out);out.mkdir(parents=True,exist_ok=True)
 P,Q=cf();words=[(1,),(2,)]
 for n in range(2,6):words.append(words[n-1]*DIG[n]+words[n-2])
 R=[rho(w) for w in words];D=[(1<<P[n])-3**Q[n] for n in range(6)]
 j=5;mod=abs(D[4]);window=Q[5]*Q[6];pin=R[j]*pow(D[j],-1,mod)%mod
 candidates=[x for x in range(1,window+1) if x%mod==pin]
 # Twin 3n-1 cycle: denominator 3^7-2^11=139, rho=2363=17*139.
 twin_D=3**7-2**11;twin_rho=2363;twin_x=twin_rho//twin_D
 twin=[]
 for shallow in (13,7153):
  cls=twin_rho*pow(twin_D,-1,shallow)%shallow
  twin.append({'modulus':shallow,'pin_class':cls,'x0_modulus':twin_x%shallow,'consistent':cls==twin_x%shallow})
 # Runnable countermodel to the inference finite range => eventual periodicity.
 # s_n=1 at powers of two and 0 otherwise has two states but no eventual period:
 # for any proposed P,N choose 2^k>N+P; periodicity would force 2^k+P to be a power of two,
 # impossible because it lies strictly between consecutive powers for 0<P<2^k.
 checks=[]
 for period in range(1,65):
  k=10
  while (1<<k)<=1000+period:k+=1
  n=1<<k
  checks.append({'period':period,'witness_n':n,'s_n':1,'s_n_plus_period':1 if (n+period)&(n+period-1)==0 else 0})
 assert all(x['s_n_plus_period']==0 for x in checks)
 # Nonautonomous recurrence witness: identical current state, different next coefficient => different successor.
 state=(1,1);next_a=(1*state[1]+1*state[0])%5;next_b=(2*state[1]+1*state[0])%5
 assert next_a!=next_b
 result={
  'elapsed_seconds':time.monotonic()-t,
  'j5':{'rho5':R[5],'D5':D[5],'D4':D[4],'pin_class_mod_7153':pin,'window_upper':window,'candidates':candidates},
  'twin':{'rho':twin_rho,'D':twin_D,'x0':twin_x,'checks':twin},
  'finite_orbit_obstruction':{
    'finite_range_counterexample':'s_n=1 iff n is a power of two; range {0,1}, not eventually periodic',
    'period_witnesses_checked':checks,
    'nonautonomous_same_state':state,'successor_coeff_1_1':next_a,'successor_coeff_2_1':next_b,
    'application':'The K/rho/D recurrence at level n is driven by the fresh CF digit a_n (through A_n,B_n). No rule making that input a function of the proposed modular state is supplied. Finite state range therefore does not imply an eventually periodic orbit or a finite all-j check.'
  }
 }
 (out/'result.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
if __name__=='__main__':main()
