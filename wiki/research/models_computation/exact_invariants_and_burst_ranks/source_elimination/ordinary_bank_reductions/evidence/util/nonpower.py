"""Reconstruct the long-tail nonpower payer and its exact ternary guard."""
import json
from pathlib import Path
from .family import T,need,vt,rv
OUT=Path(__file__).resolve().parent.parent/"output"
W='EEOOEEOOOOOEOEOEOOEOOOOO'

def affine(w,m=3,c=1):
 A,B,D=1,0,1
 for z in w:
  if z=='O':A*=m;B=m*B+c*D
  D*=2
 return A,B,D

def native(w,x,m=3,c=1):
 for j,z in enumerate(w):
  need((x&1)==(z=='O'),'native letter '+str(j))
  x=T(x,m,c)
 return x

def main():
 a=16469;period=2*3**14
 N0=(527+243*pow(2,3940,period)*a)%period
 need(N0>=527,'literal finite exponent representative')
 need(pow(2,N0+23,3**15)==29697163%3**15,'exact defining ternary guard')
 step=243*(1<<3940)
 need(pow(2,step*3**9,3**15)==1,'guard repeats on t modulo 3^9')
 need(pow(2,step*3**8,3**15)!=1,'guard period exactly 3^9')
 A,B,D=affine(W[::-1]);need((A,B,D)==(3**16,72314273,2**24),'independent whole word affine triple')
 # Materialize only the finite representative exponent N0, not the true N(t).
 Z=1<<N0;n=(512*Z-1129)//729;q=((1<<(N0+23))-29697163)//3**15
 need((512*Z-1129)%729==0,'finite original integral')
 need(((1<<(N0+23))-29697163)%3**15==0,'finite donor integral')
 need(0<q<n,'finite ordinary full price')
 y=3*(1<<(N0-1))-1
 need(native('OOOOEOOOEE',n)==native(W[::-1],q)==y,'literal full merger at clocks 10 and24')
 need(vt(q+1)==5,'actual maximal odd burst length5')
 c=(q+1)>>5;need(c%8==5,'cofactor is not a power of3')
 need(n-q==(1689088*Z+7475056)//3**15,'exact positive original-price difference')
 # Each native control is a disjoint cycle; neither altered map admits
 # the +1 source word even through its second proposed O.
 control=[]
 for m,k,cyc in [(3,-1,[5,7,10]),(3,-1,[17,25,37,55,82,41,61,91,136,68,34]),(5,1,[13,33,83,208,104,52,26]),(5,1,[17,43,108,54,27,68,34])]:
  need(all(T(x,m,k)==cyc[(i+1)%len(cyc)] for i,x in enumerate(cyc)),'native control cycle')
  need(1 not in cyc,'control stays disjoint from1')
  control.append([m,k,cyc])
 for m,k in [(3,-1),(5,1)]:
  need(n%4==3 and T(n,m,k)%2==0,'second source O is not native on control')
 # Intersect the ternary payer with every tested exact binary delay.
 delays=[];unit=rv(1,3501)
 for h in (0,1,2,3,7,15,31,39,40,41,50,51,61,73,128,512,3500):
  M=1<<(h+1);u=((-3+(1<<h))*pow(unit,-1,M))%M
  tt=u+M*((a-u)*pow(M,-1,3**9)%(3**9))
  need(tt%3**9==a,'unchanged ternary payer guard')
  need(rv(tt,h+1)==(-3+(1<<h))%M,'exact desired binary shadow delay')
  need((512*pow(2,527+step*tt,6561)-1129)%6561==0,'elementary n mod9 guard remains absent')
  delays.append({'h':h,'t':str(tt),'t_bits':tt.bit_length()})
 data={'inverse_word':W,'forward_word':W[::-1],'t_residue':a,'t_modulus':3**9,'N_representative':N0,
       'q_formula':'(2^(N+23)-29697163)/3^15','n_minus_q':'(1689088*2^N+7475056)/3^15',
       'burst':5,'cofactor':'(2^(N+18)-479633)/3^15','cofactor_mod8':5,
       'source_clock':10,'donor_clock':24,'source_cut_from_burst':0,'donor_tail_to_burst':'N+18',
       'delays':delays,'controls':control,
       'scope':'one complete ternary payer class, compatible with every finite binary delay; not all t or a payer for a different prescribed t'}
 (OUT/'bulk_certificate.json').write_text(json.dumps(data,indent=2)+'\n')
 print(json.dumps({k:v for k,v in data.items() if k not in ['delays','controls']}))
if __name__=='__main__':main()
