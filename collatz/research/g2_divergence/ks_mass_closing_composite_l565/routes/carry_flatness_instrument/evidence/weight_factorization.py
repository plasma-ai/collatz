#!/usr/bin/env python3
import argparse,json,math,time
from fractions import Fraction
from pathlib import Path

def Ecanon(g):return (3**g).bit_length()
def arrays(g,E):
 lower=[0]+[Ecanon(t) for t in range(1,g)]+[E]
 F=[[0]*(E+1) for _ in range(g+1)];F[0][0]=1
 for t in range(1,g+1):
  lo=E if t==g else lower[t];hi=E-(g-t);run=0;pre=[0]
  for z in F[t-1]:run+=z;pre.append(run)
  for V in range(lo,hi+1):F[t][V]=pre[V]
 Q=[[0]*(E+1) for _ in range(g+1)];Q[g][E]=1;T=[[0]*(E+2) for _ in range(g+1)];T[g][E]=1
 for V in range(E-1,-1,-1):T[g][V]=T[g][V+1]+Q[g][V]
 for t in range(g-1,-1,-1):
  nt=t+1;bar=E if nt==g else lower[nt];hi=E-(g-nt)
  for V in range(E+1):
   lo=max(V+1,bar);Q[t][V]=T[nt][lo] if lo<=hi else 0
  run=0
  for V in range(E,-1,-1):run+=Q[t][V];T[t][V]=run
 return lower,F,T

def lg(q):return math.log2(q.numerator)-math.log2(q.denominator)
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--q1-verdict',required=True);ap.add_argument('--max-seconds',type=float,default=120);a=ap.parse_args();start=time.monotonic()
 old={r['g']:r for r in json.load(open(a.q1_verdict))['dp_rows']};rows=[];fail=[]
 for g in [25,30,40,50,75,100,150,200]:
  E=Ecanon(g);d=math.floor(1.5*g)+2;n=d-2;lower,F,T=arrays(g,E);K=F[g][E];P=0;S=Fraction(0);cells=[]
  for k in range(0,min(g-1,n)+1):
   nt=k+1;bar=E if nt==g else lower[nt];hi=E-(g-nt);lo=max(d,bar);b=T[nt][lo] if lo<=hi else 0
   Fk=sum(F[k][V] for V in range(d)) if b else 0
   if not Fk:continue
   Kk=Fk*b;Pk=Fk*b*b;Bk=math.comb(n,k);P+=Pk;S+=Fraction(Kk*Kk,Bk);cells.append((k,Kk,Fk,Bk))
  X=Fraction((1<<n)*P,K*K);A=Fraction((1<<n),K*K)*S;corr=X/A
  if not (A<=X<=(n+1)*A):fail.append({'kind':'bounds','g':g})
  if P!=old[g]['P_chosen']:fail.append({'kind':'q1_total','g':g,'new':P,'old':old[g]['P_chosen']})
  rows.append({'g':g,'E':E,'d':d,'n':n,'weight_cells':len(cells),'log2_collision_multiplier':lg(X),
               'D2_weight':lg(A),'log2_ballot_correction':lg(corr),'ballot_correction':float(corr),
               'bound_n_plus_1':n+1})
  if time.monotonic()-start>a.max_seconds:fail.append({'kind':'timeout','g':g});break
 result={'factorisation_ok':not fail,'rows':rows,'failures':fail,
         'memo':'At chosen depth, the all-code collision exponent equals the Renyi-2 divergence of the actual weight law from Binomial(n,1/2), up to the explicitly polynomial ballot correction.',
         'elapsed_seconds':time.monotonic()-start}
 here=Path(__file__).resolve().parent;(here/'weight_factorization_verdict.json').write_text(json.dumps(result,indent=2)+'\n')
 with (here/'weight_factorization_table.txt').open('w') as f:
  f.write('g d cells log2X D2weight log2ballot ballot nplus1\n')
  for r in rows:f.write(f"{r['g']} {r['d']} {r['weight_cells']} {r['log2_collision_multiplier']:.12f} {r['D2_weight']:.12f} {r['log2_ballot_correction']:.12f} {r['ballot_correction']:.9f} {r['bound_n_plus_1']}\n")
 print(json.dumps(result,indent=2))
if __name__=='__main__':main()
