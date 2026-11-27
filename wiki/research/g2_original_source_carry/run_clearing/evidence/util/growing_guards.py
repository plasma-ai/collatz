"""Twelve exact growing guards, all on one originally paid source."""
from run_transport import F,I,J,OUT,req,lift,literal,height,fullD,floor_check,guard,advance
import json

e=-2;B=-F(1,9);p=-6;k=18
head=I*k+J+I;out='1'*36+'011'+'000';rows=[]
for j in range(1,13):
    g=guard(e,B,bits=j+5);r=g['r']+1
    rows.append(dict(j=j,e=e,shadow=str(B),K=g['K'],A=g['A'],r=r,
                     input_clock=len(head)+g['K'],source_clock=len(out)+g['K']))
    head+=(I if p==-4 else J)*r
    e,B,p,w,C=advance(e,B,p,r);out+=w
head+=(I if p==-4 else J)
Z=lift(head,1);M=(Z+4)//2**19
req(height(M)<height(Z) and floor_check(Z,head),'original price and floor')
req(literal(M,out)>0,'whole original output')
for row in rows:
    ti=row['input_clock'];si=row['source_clock'];v=literal(Z,head[:ti]);u=literal(M,out[:si])
    a=F(1,2**19)*F(3)**(out[:si].count('1')-head[:ti].count('1'))*2**(ti-si)
    rho=abs((u-a*v)/(a*v))
    req(rho<F(1,2**(row['j']+5)),'growing guard')
    req(u>2**row['j'],'unbounded lower certificate')
    row.update(rho=str(rho),source_z=str(u),source_full_D=fullD(u))
res=dict(input_z=str(Z),source_z=str(M),input_bits=Z.bit_length(),head=head,output=out,runs=rows)
(OUT/'growing_guards.json').write_text(json.dumps(res,indent=2)+'\n')
print('twelve unchanged-original clearings; input bits',Z.bit_length())
print([(r['j'],r['e'],r['K'],r['A'],r['r'],r['source_full_D']) for r in rows])
