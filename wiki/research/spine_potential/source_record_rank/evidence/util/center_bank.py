"""Exact tests for primitive pulled-back negative-cycle centers."""
from fractions import Fraction
from itertools import product
from math import gcd
from pathlib import Path
import json

def need(ok,why):
 if not ok:raise RuntimeError(why)
def v3(n):
 e=0
 while n and n%3==0:e+=1;n//=3
 return e
def affine(word):
 A,D,b=1,1,0
 for letter in word:
  a,d,c=(3,2,1) if letter=="A" else (9,8,10)
  A,D,b=a*A,d*D,a*b+c*D
 return A,D,b
def inverse_center(c,letter):
 return (2*c+1)/3 if letter=="A" else (8*c+10)/9
integral=set(); cases=0; max_content=0; samples=[]
for length in range(13):
 for word in map("".join,product("AB",repeat=length)):
  A,D,b=affine(word)
  joint=gcd(A,gcd(b+D,b+10*D));need(joint<=9,"joint bank content");max_content=max(max_content,joint)
  for end in [1,10]:
   c=Fraction(end)
   for letter in reversed(word):
    old=c;c=inverse_center(c,letter)
    need(1<=c<=10,"real window")
    if old.denominator>1:
     need(c.denominator==old.denominator*(3 if letter=="A" else 9),"primitive denominator growth")
    if c.denominator==1:integral.add(int(c))
   need(c==Fraction(b+end*D,A),"pullback affine formula")
   need(c.denominator==3**v3(c.denominator),"only ternary denominator")
   cases+=1
  if word in ["AB"*k for k in range(1,7)]:
   center=Fraction(b,A-D)
   need(1<=center<=10,"periodic expanding center")
   samples.append(dict(word=word,terminal1=str(Fraction(b+D,A)),terminal10=str(Fraction(b+10*D,A)),periodic_center=str(center),joint_content=joint))
need(integral=={1,2,5,7,10},"complete integral state inventory in finite test")
# The full finite integral-state graph is checked directly, not inferred from the panel.
graph=[]
for c in [1,2,5,7,10]:
 for letter in "AB":
  out=inverse_center(Fraction(c),letter)
  graph.append(dict(center=c,letter=letter,result=str(out)))
  need(out.denominator!=1 or int(out) in [1,2,5,7,10],"integral closure")
# A^d reaches infinitely many distinct precharged centers.
heads=[]
for d in range(1,65):
 c=1+9*Fraction(2,3)**d
 need(c.denominator==3**max(d-2,0),"A-head primitive center")
 heads.append(dict(d=d,center=str(c)))
report=dict(word_pairs=cases,largest_joint_content=max_content,integral_states=sorted(integral),integral_graph=graph,alternating_samples=samples,distinct_A_heads=heads)
p=Path(__file__).resolve().parent.parent / "output" / "center_bank.json";p.write_text(json.dumps(report,indent=2)+"\n")
print(json.dumps({k:v for k,v in report.items() if k!="distinct_A_heads"},indent=2))
