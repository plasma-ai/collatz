"""Independent finite diagnostics for the complete-bank short-tail reduction."""
import itertools,json
from pathlib import Path
from .family import need,T,vt
OUT=Path(__file__).resolve().parent.parent/"output"

def affine(w):
 a=0;B=0
 for j,x in enumerate(w):
  if x: a+=1;B=3*B+(1<<j)
 return a,B

def main():
 count=0
 for r in range(10):
  for w in itertools.product((0,1),repeat=r):
   a,B=affine(w)
   need(abs(B-3**a)<=3**r,'word constant bound')
   H=B+(1<<r)-3**a
   need(0<=H<3**r,'shifted word carry bound')
   if r and w[0]==0:need(H>0,'native source has positive shifted carry')
   count+=1
 # The proof's elementary comparison replaces logarithmic approximations.
 for L in range(1,80):
  need(3*9**L>2*6**L,'valuation gap')
  need(27**L>24**L,'original-price slope gap')
 # Complete actual panels. All odd originals q+1 < 2^N are included,
 # which is more than any one original n < 2^N can afford.
 meetings=[];panels=0
 for N in range(5,18):
  L=N//5;source=[3**N-1]
  long_source=[3**N-1]
  for _ in range(N//3):long_source.append(T(long_source[-1]))
  for _ in range(L):source.append(T(source[-1]))
  for q in range(1,(1<<N)-1,2):
   b=vt(q+1);c=(q+1)>>b;y=3**b*c-1
   mid=q
   for j in range(b):
    need(mid not in long_source,'no originally affordable donor meeting inside first O burst')
    mid=T(mid)
   so=0
   for s in range(L+1):
    for r,x in enumerate(source):
     if x!=y:continue
     e=0;z=c
     while z%3==0:z//=3;e+=1
     need(z==1,'every actual short payer has pure ternary cofactor')
     need(r==s,'short original-bank merger has equal tail clocks')
     B=b+e
     need(N-3*L<B<N,'full effective bank interval')
     qp=(1<<B)-1
     need(qp<=q and (3**B-1)==3**b*c-1,'cheaper power replacement')
     meetings.append([N,q,r,s,b,c,B])
    y=T(y)
   panels+=1
 (OUT/'short_bank.json').write_text(json.dumps({'word_bounds':count,'originals':panels,'meetings':meetings,'scope':'finite diagnostics for written unbounded reduction'},indent=2)+'\n')
 print(json.dumps({'word_bounds':count,'originals':panels,'meetings':len(meetings)}))
if __name__=='__main__':main()
