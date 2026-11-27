"""A periodic obstruction to a first-power Bezout-height inverse transfer.

All whole contact matrices and scalars are computed exactly. Larger ring
tests use the explicit 3 by 3 multiplication matrix, not growing contacts.
"""
import json
import math
from pathlib import Path
from flint import fmpq_mat, fmpz_mat
from bezout_test import fam, need
from source_pairs import pair, price


def exponent(matrix):
    inv=fmpq_mat(matrix).inv()
    return math.lcm(*(int(x.denominator) for row in inv.tolist() for x in row))


def mpow(a,n):
    ans=fmpz_mat([[int(i==j) for j in range(a.nrows())] for i in range(a.nrows())])
    while n:
        if n%2:ans=ans*a
        a=a*a;n//=2
    return ans


OUT = Path(__file__).resolve().parents[1] / 'output'

def main():
    OUT.mkdir(exist_ok=True)
    alpha=fmpz_mat([[0,0,-1],[1,0,-1],[0,1,0]])
    ident=fmpz_mat([[int(i==j) for j in range(3)] for i in range(3)])
    need(mpow(alpha,3)+alpha+ident==fmpz_mat(3,3),'alpha^3+alpha+1')
    out=[]
    for d in [5,6,7,8,9,10,11,13,17,21,25,33,41,65,129,257]:
        beta=ident-mpow(alpha,d)
        t=exponent(beta);t2=exponent(beta*beta)
        norm=abs(int(beta.det()))
        need(t**3>=norm,'whole ring quotient annihilator pays its order')
        need(31*t2 % (t*t)==0,'only the ramified prime can lose one square factor')
        if d>=6:
            need(16*3**d*norm>4**d,'explicit exponential norm lower bound')
        row=dict(d=d,ring_norm=str(norm),linear_scalar=str(t),
                 squared_ideal_scalar=str(t2),necessary_c_lower=str(t/(31*d*(d-1)**2)))
        if d<=41:
            j=d-1;per=[1,1,0,1]+[0]*(d-4)
            e=(per*4)[:3*j+1]
            c,_,_,_,_,h=fam.matrices(e,j)
            need(h.det()!=0,'all normal periodic blocks')
            u,v,tau=pair(e,j)
            need(u==[-1]+[0]*(d-1)+[1],'actual periodic recurrence denominator')
            need(tau==t,'Bezout scalar equals complete linear image exponent')
            hv=sum(map(abs,v))
            need(hv<=2*d*t,'unit circle inverse coefficient bound')
            index,delta=fam.image_invariants(c)
            need(delta%t2==0,'whole product image pays squared ideal')
            row.update(J=j,hankel_det=str(h.det()),v=v,hv=hv,
                       product_index=str(index),product_scalar=str(delta),
                       necessary_c=4*delta/(j*j*2*hv))
            if d in [13,25,41]:
                ys=fam.qd.native(e);original=(36*ys[0]-251)//115
                row['periodic_repair']=price(u,e,ys[0],original,contacts=2*j-1)
                content=int(row['periodic_repair']['content'])
                odd=content>>fam.qd.alg.valuation(content)
                row['periodic_repair']['weighted_strict_payer']=(
                    9*(ys[0]+1)*(128**d+243**d)<128**(2*j-1+d)*odd)
                need(not row['periodic_repair']['weighted_strict_payer'],
                     'these finite originals fail even the sharp weighted periodic payer')
                row['source']=str(ys[0]);row['original']=str(original)
        print({k:v for k,v in row.items() if k not in ['v','source','original','periodic_repair']},flush=True)
        out.append(row)
    (OUT / (Path(__file__).stem + '.json')).write_text(json.dumps(out,indent=2)+'\n')


if __name__=='__main__':main()
