"""First literal test of a run-conditioned odd-conductor repair.
Every row retains its original run-stripped source. Anchors never replace it.
"""
from original_sources import F, I, J, OUT, req, lift, literal, height
import json

def clearing(q):
    x=-F(1,3**q);w=''
    while x.denominator!=1:
        bit=x.numerator%2
        w+=str(bit);x=(3*x+1)/2 if bit else x/2
        req(len(w)<10*q*q+100,'clearing cap')
    req(x>0 and w.count('1')==q,'positive q-odd clearing')
    return int(x),w
rows=[]
for ell in range(1,17):
    anchor,w=clearing(2*ell);K=len(w);r=(K+2*ell+9)//3;k=18
    head=I*k+J+I*ell+J*r+I
    Z=lift(head,1);M=(Z+4)//2**(k+1)
    req((Z+4)%2**(k+1)==0 and height(M)<height(Z),'unchanged original bank source')
    X=literal(Z,I*k+J+I*ell)
    Y=literal(M,'1'*(2*k)+'011'+'0'*(3*ell))
    req(Y==1+F(X+4,2*9**ell),'retained old debt')
    U=literal(Y,w);V=literal(X,(J*r)[:K]);oi=(J*r)[:K].count('1')
    a=F(1,2*3**oi)
    # Rational input pole -6 follows the same finite J prefix exactly.
    pole=F(-6)
    for bit in (J*r)[:K]:pole=3*pole/2 if bit=='1' else (pole+1)/2
    b=anchor+1-a*pole
    req(U==anchor+1+F(X+6,2**(K+1)),'complete primitive cancellation')
    req(U==a*V+b,'both actual affine coordinates')
    input_time=3*(k+1+ell)+K;source_time=2*k+3+3*ell+K
    input_odds=2*(k+1+ell)+oi;source_odds=2*k+2+2*ell
    req(a==F(1,2**(k+1))*F(3)**(source_odds-input_odds)*F(2)**(input_time-source_time),'original gain relation')
    req(F(0)<b/(a*V)<F(1,32),'uniform original relative-carry price')
    rows.append(dict(ell=ell,K=K,r=r,anchor=anchor,clearing_word=w,
                     original_input_z=str(Z),original_source_z=str(M),
                     input_clock=input_time,source_clock=source_time,
                     input_odd_count=input_odds,source_odd_count=source_odds,
                     slope=str(a),offset=str(b),relative_carry=float(b/(a*V))))
(OUT/'first_clearing.json').write_text(json.dumps(rows,indent=2)+'\n')
print('literal same-original clearings',len(rows))
print([(r['ell'],r['K'],r['anchor'],r['relative_carry']) for r in rows])
